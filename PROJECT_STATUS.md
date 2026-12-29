# Project status

Last updated: 2026-12-29

## Target

- Amazon Echo Show 5, first generation
- Model H23K37; hardware codename CHECKERS
- Fire OS 7.1.2, build NS65751
- Tested bootloader build: `44072a3-20240709_170103`

## Device preparation

The tested device was prepared with **Amonet Checkers v2.0.2** on Windows:

- Package: `amonet-checkers-v2.0.2.zip`
- Launcher: `fastbrick.bat`
- Payload selected for the tested LK build: `bin/fastbrick-20240709.img`
- The procedure unlocked the bootloader and installed **TWRP 3.7.0_9-0** in the same process.
- FASTBOOT button combination: Volume Down + Volume Up + Microphone Off while reconnecting power.
- TWRP startup: hold Volume Up while reconnecting power.

The public beginner guide documents these prerequisites and the sequence before installing the ROOT image. Use only the CHECKERS first-generation package; packages for other Echo models are not interchangeable.

## Confirmed implementation

| Item | Status |
|---|---|
| Amonet CHECKERS v2.0.2 bootloader unlock | Complete on tested device |
| TWRP 3.7.0_9-0 installed | Complete on tested device |
| ROOT boot image prepared | Complete |
| Original kernel preserved byte-for-byte | Verified |
| Stock boot addresses restored | Verified |
| Ramdisk ADB/root configuration | Verified |
| TCP ADB listener removed | Verified |
| Boot partition p9 written | Complete |
| p9 read-back comparison | Byte-for-byte verified |
| Fire OS boot | Successful |
| USB ADB shell UID 0 | Verified |
| SELinux context `u:r:su:s0` | Verified |
| Bilingual project documentation | Updated |
| ROOT image release filename | `Amazon-Echo-Show-5-ROOT-8892.img` |

## Technical summary

The installed image is Android BOOT v0 with 2048-byte pages. The original kernel is unchanged. The ramdisk uses Google Android 7.1.1 userdebug ARM32 `sbin/adbd`, a target-specific SELinux policy adjustment, and USB ADB properties. Amazon's root-labelled ADB service is retained. No TCP ADB listener is exposed.

This is ADB shell root, not Magisk/MagiskSU and not root for arbitrary Android applications.

## Remaining documentation work

- Publish a complete reproducible build recipe only after all inputs and commands are confirmed.
- Validate a backup-based restoration guide against the actual original backup.
- Review redistribution rights for third-party binaries before redistributing source components.
