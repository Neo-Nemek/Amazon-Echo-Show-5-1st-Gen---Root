# Amazon Echo Show 5 (1st Gen) — CHECKERS ADB Root

Independent documentation for USB ADB root on the first-generation Amazon Echo Show 5, hardware codename CHECKERS, model H23K37.

**Tested target:** Fire OS 7.1.2, build NS65751.

## Result

The installed boot image provides root in the USB ADB shell: UID 0, SELinux context `u:r:su:s0`. It is not Magisk or MagiskSU and does not grant root to arbitrary Android apps. No ADB TCP listener on port 5555 is enabled.

The original kernel is preserved byte-for-byte. The modifications are in the boot ramdisk and boot image metadata.

## Verified image identity

- File: `boot_adbroot_8892_headerfix.img`
- Size: 16,777,216 bytes
- SHA-256: `59a1987891e25c9ada2371af9e6cc7629effe0a98b6f6076f942e32ecfac2d2b`

The exact binary is **not yet published**. A separate upload named `boot_8892.img` has a different hash and is expressly excluded. Never flash an image based only on a similar filename.

## Technical notes

- Android BOOT v0, page size 2048 bytes.
- Stock addresses: kernel `0x40008000`, ramdisk `0x44000000`, second `0x40f00000`, tags `0x48000000`.
- Ramdisk `sbin/adbd`: Google Android 7.1.1 userdebug ARM32.
- Properties: `ro.secure=0`, `ro.adb.secure=0`, `ro.debuggable=1`, `persist.sys.usb.config=mtp,adb`.
- Amazon service `/sbin/adbd --root_seclabel=u:r:su:s0` retained.
- TCP ADB listener removed; original `init.fosflags.sh` preserved.
- SELinux policy adjusted for the exact 8892 target.

The installed partition p9 (`/dev/block/mmcblk0p9`) was read back and verified byte-for-byte. Fire OS booted successfully and USB ADB reported UID 0.

## Safety and compatibility

This documentation is specific to H23K37 / CHECKERS, Fire OS 7.1.2 build NS65751. No compatibility with other Echo models, hardware revisions, or builds is claimed. Boot modification can make a device unbootable. Preserve a full original partition backup and verify artifact hashes before any write.

A complete reproducible build recipe, exact verified binary, and backup-based restoration procedure remain to be published after their source materials are recovered and checked.

## Project boundary

This repository is only for CHECKERS ADB root. TWRP CHECKERS is a separate project. TECHO5 Smart Life and other Echo modifications are out of scope.

No license has been assigned; all rights are reserved by default.
