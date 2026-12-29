#!/usr/bin/env python3
"""Build a NON-FLASHED Android boot image for Echo Show 5 CHECKERS / Fire OS 8892.

This is a reconstructed, conservative builder. It only reads input files and writes
an output image on the PC. It never contacts ADB/fastboot or a device.

Inputs:
  --boot   Original stock BOOT image (16 MiB; trailing dd text is tolerated)
  --adbd   Google Android 7.1.1 ARM32 adbd (SHA-256 pinned)
  --policy SELinux policy patched offline (SHA-256 pinned)
Output: exactly 16 MiB by default.

IMPORTANT: Building an image does not establish that it boots. Do not flash without
independent review and an explicit decision to test it.
"""

import argparse
import gzip
import hashlib
import os
import struct
import sys
import tempfile
from pathlib import Path

EXPECTED_BOOT_SIZE = 16 * 1024 * 1024
EXPECTED_ADBD_SHA256 = "cc0178051cbf3fa0c7df5c880abd1becf55ce9f35b60ac851aae2edd106a3c18"
EXPECTED_POLICY_SHA256 = "f06522676053ee8d7c17de4904f6334dfc9d4068079e6cc958db770ecb20d9d6"
EXPECTED_STOCK_POLICY_SHA256 = "42f119925ba1b2e2d5c0710eddefa1939c059f76153dd8f4661d8a79a6953b8e"
EXPECTED_STOCK_ADBD_SHA256 = "e21f389a25fe720bd0ea048df465d9f014049959b61f38d2d360d1ca96d6bd8b"

# Android boot image v0 header fields used by this device.
ANDROID_MAGIC = b"ANDROID!"
HEADER_MIN = 608


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def align(value: int, page: int) -> int:
    return (value + page - 1) // page * page


def parse_boot(raw: bytes):
    if len(raw) < HEADER_MIN or raw[:8] != ANDROID_MAGIC:
        raise ValueError("El archivo no parece una imagen Android BOOT válida.")
    kernel_size, = struct.unpack_from("<I", raw, 8)
    ramdisk_size, = struct.unpack_from("<I", raw, 16)
    second_size, = struct.unpack_from("<I", raw, 24)
    page_size, = struct.unpack_from("<I", raw, 36)
    if page_size not in (2048, 4096, 8192, 16384):
        raise ValueError(f"Page size no reconocida: {page_size}")
    if kernel_size == 0 or ramdisk_size == 0:
        raise ValueError("Kernel o ramdisk vacío.")
    pos = page_size
    kernel = raw[pos:pos + kernel_size]
    if len(kernel) != kernel_size:
        raise ValueError("Kernel truncado.")
    pos = align(pos + kernel_size, page_size)
    ramdisk = raw[pos:pos + ramdisk_size]
    if len(ramdisk) != ramdisk_size:
        raise ValueError("Ramdisk truncado.")
    pos = align(pos + ramdisk_size, page_size)
    second = raw[pos:pos + second_size] if second_size else b""
    if len(second) != second_size:
        raise ValueError("Segundo stage truncado.")
    # Header v0 layout includes the 16-byte name and 512-byte cmdline.
    name = raw[48:64]
    cmdline = raw[64:576]
    ident = raw[576:608]
    return {
        "kernel": kernel, "ramdisk": ramdisk, "second": second,
        "page": page_size, "name": name, "cmdline": cmdline,
        "ident": ident, "kernel_size": kernel_size,
        "ramdisk_size": ramdisk_size, "second_size": second_size,
    }


def parse_newc(blob: bytes):
    """Parse a gzip-expanded SVR4 newc CPIO archive, preserving entry metadata."""
    entries = []
    pos = 0
    trailer_seen = False
    while pos + 110 <= len(blob):
        magic = blob[pos:pos + 6]
        if magic not in (b"070701", b"070702"):
            # Permit only zero padding after trailer.
            if trailer_seen and not blob[pos:].strip(b"\0"):
                break
            raise ValueError(f"CPIO inválido en offset 0x{pos:x}: {magic!r}")
        h = blob[pos + 6:pos + 110]
        vals = [int(h[i:i+8], 16) for i in range(0, 104, 8)]
        (ino, mode, uid, gid, nlink, mtime, filesize, devmajor, devminor,
         rdevmajor, rdevminor, namesize, check) = vals
        name_start = pos + 110
        name_end = name_start + namesize
        if namesize < 1 or name_end > len(blob):
            raise ValueError("Nombre CPIO truncado.")
        name_raw = blob[name_start:name_end]
        name = name_raw[:-1].decode("utf-8", "surrogateescape")
        data_start = (name_end + 3) & ~3
        data_end = data_start + filesize
        if data_end > len(blob):
            raise ValueError(f"Contenido CPIO truncado: {name}")
        content = blob[data_start:data_end]
        entries.append({"name": name, "fields": vals, "content": content,
                        "magic": magic})
        pos = (data_end + 3) & ~3
        if name == "TRAILER!!!":
            trailer_seen = True
            break
    if not trailer_seen:
        raise ValueError("No se encontró TRAILER!!! en CPIO.")
    return entries


def make_newc(entries) -> bytes:
    out = bytearray()
    ino_counter = 1
    for e in entries:
        name = e["name"]
        if name == "TRAILER!!!":
            content = b""
            vals = list(e["fields"])
        else:
            content = e["content"]
            vals = list(e["fields"])
        vals[0] = ino_counter
        ino_counter += 1
        vals[6] = len(content)
        vals[11] = len(name.encode("utf-8", "surrogateescape")) + 1
        vals[12] = 0
        out += e["magic"] + b"".join(f"{v:08x}".encode("ascii") for v in vals)
        out += name.encode("utf-8", "surrogateescape") + b"\0"
        out += b"\0" * ((-len(out)) & 3)
        out += content
        out += b"\0" * ((-len(out)) & 3)
    return bytes(out)


def gunzip_ramdisk(ramdisk: bytes) -> tuple[bytes, int]:
    # The stock CHECKERS ramdisk is gzip-compressed CPIO.
    try:
        return gzip.decompress(ramdisk), 1
    except OSError:
        # Accept an uncompressed CPIO only if its magic is present.
        if ramdisk[:6] in (b"070701", b"070702"):
            return ramdisk, 0
        raise ValueError("No se pudo descomprimir el ramdisk como gzip/CPIO.")


def gzip_ramdisk(cpio: bytes, was_gzip: int) -> bytes:
    if not was_gzip:
        return cpio
    # Deterministic gzip metadata; Android init accepts standard gzip streams.
    return gzip.compress(cpio, compresslevel=9, mtime=0)


def entry_map(entries):
    return {e["name"].lstrip("./"): e for e in entries}


def update_entry(entries, name, content):
    target = name.lstrip("./")
    for e in entries:
        if e["name"].lstrip("./") == target:
            e["content"] = content
            return
    raise ValueError(f"No existe la entrada requerida en ramdisk: {name}")


def build_header_and_image(parts, new_ramdisk: bytes) -> bytes:
    page = parts["page"]
    kernel = parts["kernel"]
    second = parts["second"]
    # Reconstruct the v0 header from the original 608-byte header to preserve
    # board-specific name/cmdline/unused bytes, then update sizes and SHA1 ID.
    header = bytearray(608)
    header[:8] = ANDROID_MAGIC
    struct.pack_into("<I", header, 8, len(kernel))
    struct.pack_into("<I", header, 16, len(new_ramdisk))
    struct.pack_into("<I", header, 24, len(second))
    struct.pack_into("<I", header, 36, page)
    header[48:64] = parts["name"][:16].ljust(16, b"\0")
    header[64:576] = parts["cmdline"][:512].ljust(512, b"\0")
    # Legacy Android boot image ID: SHA1(kernel || ramdisk || second || sizes).
    digest = hashlib.sha1()
    digest.update(kernel)
    digest.update(new_ramdisk)
    digest.update(second)
    for size in (len(kernel), len(new_ramdisk), len(second), 0):
        digest.update(struct.pack("<I", size))
    header[576:596] = digest.digest()
    out = bytearray(header)
    out += b"\0" * (page - len(out))
    out += kernel
    out += b"\0" * (align(len(out), page) - len(out))
    out += new_ramdisk
    out += b"\0" * (align(len(out), page) - len(out))
    if second:
        out += second
        out += b"\0" * (align(len(out), page) - len(out))
    return bytes(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--boot", required=True, help="BOOT original stock")
    ap.add_argument("--adbd", required=True, help="adbd Google ARM32")
    ap.add_argument("--policy", required=True, help="sepolicy parcheada")
    ap.add_argument("--output", default="boot_8892_adbroot_CANDIDATE.img")
    ap.add_argument("--allow-unpinned-inputs", action="store_true",
                    help="Permite hashes distintos (NO recomendado)")
    args = ap.parse_args()

    boot_path, adbd_path, policy_path = map(Path, (args.boot, args.adbd, args.policy))
    for p in (boot_path, adbd_path, policy_path):
        if not p.is_file():
            raise SystemExit(f"ERROR: no existe el archivo: {p}")

    boot_raw = boot_path.read_bytes()
    adbd = adbd_path.read_bytes()
    policy = policy_path.read_bytes()
    if len(boot_raw) < EXPECTED_BOOT_SIZE:
        raise SystemExit("ERROR: BOOT original menor de 16 MiB.")
    boot_raw = boot_raw[:EXPECTED_BOOT_SIZE]
    if len(boot_raw) != EXPECTED_BOOT_SIZE:
        raise SystemExit("ERROR: tamaño BOOT normalizado incorrecto.")

    hashes = {"adbd": sha256(adbd), "policy": sha256(policy)}
    print("SHA256 adbd:", hashes["adbd"])
    print("SHA256 policy:", hashes["policy"])
    if not args.allow_unpinned_inputs:
        if hashes["adbd"] != EXPECTED_ADBD_SHA256:
            raise SystemExit("ERROR: SHA-256 de adbd no coincide con el binario Google validado.")
        if hashes["policy"] != EXPECTED_POLICY_SHA256:
            raise SystemExit("ERROR: SHA-256 de policy no coincide con la policy de prueba validada.")

    parts = parse_boot(boot_raw)
    print("BOOT: page_size", parts["page"], "kernel", len(parts["kernel"]),
          "ramdisk", len(parts["ramdisk"]))
    stock_cpio, was_gzip = gunzip_ramdisk(parts["ramdisk"])
    entries = parse_newc(stock_cpio)
    emap = entry_map(entries)

    required = ("default.prop", "sepolicy", "sbin/adbd", "init.checkers.rc",
                "init.usb.rc", "init.fosflags.sh")
    missing = [n for n in required if n not in emap]
    if missing:
        raise SystemExit("ERROR: faltan entradas requeridas: " + ", ".join(missing))

    stock_policy_hash = sha256(emap["sepolicy"]["content"])
    stock_adbd_hash = sha256(emap["sbin/adbd"]["content"])
    print("SHA256 policy stock:", stock_policy_hash)
    print("SHA256 adbd stock:", stock_adbd_hash)
    if stock_policy_hash != EXPECTED_STOCK_POLICY_SHA256:
        raise SystemExit("ERROR: la sepolicy stock del BOOT no coincide con la 8892 analizada.")
    if stock_adbd_hash != EXPECTED_STOCK_ADBD_SHA256:
        raise SystemExit("ERROR: el adbd stock no coincide con el BOOT 8892 analizado.")

    # default.prop: only the four ADB properties established during analysis.
    prop = emap["default.prop"]["content"].decode("utf-8", "replace")
    updates = {
        "ro.adb.secure": "0",
        "ro.secure": "0",
        "ro.debuggable": "1",
        "persist.sys.usb.config": "mtp,adb",
    }
    lines = prop.splitlines()
    seen = set()
    new_lines = []
    for line in lines:
        stripped = line.strip()
        if "=" in stripped:
            key = stripped.split("=", 1)[0].strip()
            if key in updates:
                new_lines.append(f"{key}={updates[key]}")
                seen.add(key)
                continue
        new_lines.append(line)
    for key, value in updates.items():
        if key not in seen:
            new_lines.append(f"{key}={value}")
    update_entry(entries, "default.prop", ("\n".join(new_lines).rstrip("\n") + "\n").encode())

    # Remove only the known stock TCP/5555 activation line; retain all other init logic.
    checkers = emap["init.checkers.rc"]["content"].decode("utf-8", "replace")
    kept = []
    removed = []
    for line in checkers.splitlines():
        if "5555" in line and ("tcp" in line.lower() or "service.adb" in line.lower()):
            removed.append(line)
        else:
            kept.append(line)
    if not removed:
        raise SystemExit("ERROR: no se encontró la activación TCP/5555 esperada; se cancela para revisión.")
    update_entry(entries, "init.checkers.rc", ("\n".join(kept).rstrip("\n") + "\n").encode())
    print("Líneas TCP/5555 retiradas:", len(removed))

    # Replace only the two intended binaries. Preserve init.fosflags.sh unchanged.
    update_entry(entries, "sbin/adbd", adbd)
    update_entry(entries, "sepolicy", policy)

    new_cpio = make_newc(entries)
    new_ramdisk = gzip_ramdisk(new_cpio, was_gzip)
    candidate = build_header_and_image(parts, new_ramdisk)
    if len(candidate) > EXPECTED_BOOT_SIZE:
        raise SystemExit(f"ERROR: imagen reconstruida excede 16 MiB: {len(candidate)} bytes")
    candidate = candidate.ljust(EXPECTED_BOOT_SIZE, b"\0")

    # Re-open and verify the resulting image and its preserved kernel.
    check = parse_boot(candidate)
    check_cpio, _ = gunzip_ramdisk(check["ramdisk"])
    check_entries = parse_newc(check_cpio)
    check_map = entry_map(check_entries)
    if check["kernel"] != parts["kernel"]:
        raise SystemExit("ERROR: el kernel cambió durante la reconstrucción.")
    if sha256(check_map["sbin/adbd"]["content"]) != hashes["adbd"]:
        raise SystemExit("ERROR: adbd no coincide en la imagen reconstruida.")
    if sha256(check_map["sepolicy"]["content"]) != hashes["policy"]:
        raise SystemExit("ERROR: sepolicy no coincide en la imagen reconstruida.")
    if b"5555" in check_map["init.checkers.rc"]["content"]:
        raise SystemExit("ERROR: aún aparece 5555 en init.checkers.rc.")
    for key, value in updates.items():
        text = check_map["default.prop"]["content"].decode("utf-8", "replace")
        if f"{key}={value}" not in text:
            raise SystemExit(f"ERROR: propiedad no verificada: {key}")
    out_path = Path(args.output).resolve()
    if out_path.exists():
        raise SystemExit(f"ERROR: el archivo de salida ya existe; no se sobrescribe: {out_path}")
    out_path.write_bytes(candidate)
    print("\nBUILD CORRECTO (NO FLASHEADO)")
    print("Salida:", out_path)
    print("Tamaño:", len(candidate))
    print("SHA256 BOOT candidato:", sha256(candidate))
    print("SHA256 kernel preservado:", sha256(check["kernel"]))
    print("init.fosflags.sh: preservado sin cambios")
    print("No se ha contactado con ningún dispositivo.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, struct.error) as exc:
        print("ERROR:", exc, file=sys.stderr)
        sys.exit(2)