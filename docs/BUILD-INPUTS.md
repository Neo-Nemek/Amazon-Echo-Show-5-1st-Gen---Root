# Build inputs and publication status

The repository now includes `tools/build_adbroot_8892.py`.

This is a conservative offline image builder reconstructed from the project Library. It reads a stock BOOT image, a pinned Google Android 7.1.1 ARM32 `adbd`, and the target-specific SELinux policy; it writes a candidate image on the PC only. It never invokes ADB or fastboot and never flashes a device.

## Pinned inputs

| Input | Expected SHA-256 |
|---|---|
| Google Android 7.1.1 ARM32 `adbd` | `cc0178051cbf3fa0c7df5c880abd1becf55ce9f35b60ac851aae2edd106a3c18` |
| Patched target SELinux policy | `f06522676053ee8d7c17de4904f6334dfc9d4068079e6cc958db770ecb20d9d6` |
| Stock policy embedded in source BOOT | `42f119925ba1b2e2d5c0710eddefa1939c059f76153dd8f4661d8a79a6953b8e` |
| Stock `sbin/adbd` embedded in source BOOT | `e21f389a25fe720bd0ea048df465d9f014049959b61f38d2d360d1ca96d6bd8b` |

## Source files located in the project Library

- `/Techo5 Domotica/boot_adbroot_8892_headerfix.img` — 16,777,216 bytes; recorded verified SHA-256: `59a1987891e25c9ada2371af9e6cc7629effe0a98b6f6076f942e32ecfac2d2b`.
- `/Techo5 Domotica/build_adbroot_8892.py` — builder source.
- `/Techo5 Domotica/boot_8892_stock_normalized.img` — normalized stock BOOT input.
- `/TECHO5 CHECKERS/adbd_google_7.1.1` — pinned ADB binary.
- `/Techo5 Domotica/sepolicy_8892_test.bin` — policy input.

The exact installed image is identified by its recorded hash and size, but has not yet been attached to this GitHub repository. The Library's current file interface exposes its metadata but rejected raw-byte export for the IMG and other Project-backed binary inputs. Therefore no binary has been reconstructed, substituted, or uploaded under that filename here.

## Important distinction

The builder produces a candidate and is not, by itself, proof that a newly rebuilt image is byte-identical to the installed image. The installed image's identity remains the separately recorded SHA-256 above. Do not flash a rebuilt candidate unless it has been independently inspected and explicitly approved.

The separate `boot_8892.img` file (16,777,314 bytes; SHA-256 `3f51e60b74ea2f86187cf92d247c6738e9310a356aba393d74e75a09849f290b`) is not the installed root image and is excluded.
