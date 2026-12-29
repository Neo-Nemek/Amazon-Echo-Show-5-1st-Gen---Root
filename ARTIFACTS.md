# Verified artifact manifest

## Installed and verified boot image

| Field | Value |
|---|---|
| Filename | `boot_adbroot_8892_headerfix.img` |
| Size | 16,777,216 bytes |
| SHA-256 | `59a1987891e25c9ada2371af9e6cc7629effe0a98b6f6076f942e32ecfac2d2b` |
| Status | Installed to p9 and read-back verified byte-for-byte |

The exact binary is not yet attached to this repository. Recover it from the original verified build output and re-check its size and hash before publication.

## Verified ramdisk components

| Component | SHA-256 | Description |
|---|---|---|
| `sbin/adbd` | `cc0178051cbf3fa0c7df5c880abd1becf55ce9f35b60ac851aae2edd106a3c18` | Google Android 7.1.1 userdebug ARM32 |
| `sepolicy` | `f06522676053ee8d7c17de4904f6334dfc9d4068079e6cc958db770ecb20d9d6` | Policy adjusted for exact 8892 target |

## Excluded non-matching file

A separate upload named `boot_8892.img` was inspected:

- Size: 16,777,314 bytes
- SHA-256: `3f51e60b74ea2f86187cf92d247c6738e9310a356aba393d74e75a09849f290b`
- Status: **not** the installed verified image; excluded and must not be flashed as this project's verified root image.

## Image format

Android BOOT v0; page size 2048. Stock addresses: kernel `0x40008000`, ramdisk `0x44000000`, second `0x40f00000`, tags `0x48000000`. Original kernel preserved byte-for-byte.

Release rule: publish a binary only after its size and SHA-256 match the verified identity above.
