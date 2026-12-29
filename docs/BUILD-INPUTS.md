# Build inputs and publication notes

The repository includes an offline image-builder script for technical reference. It reads a stock BOOT image, a pinned Google Android 7.1.1 ARM32 `adbd`, and the target-specific SELinux policy; it creates a candidate image on the PC only. It does not invoke ADB or fastboot and never flashes a device.

## Pinned inputs

| Input | Expected SHA-256 |
|---|---|
| Google Android 7.1.1 ARM32 `adbd` | `cc0178051cbf3fa0c7df5c880abd1becf55ce9f35b60ac851aae2edd106a3c18` |
| Patched target SELinux policy | `f06522676053ee8d7c17de4904f6334dfc9d4068079e6cc958db770ecb20d9d6` |
| Stock policy embedded in source BOOT | `42f119925ba1b2e2d5c0710eddefa1939c059f76153dd8f4661d8a79a6953b8e` |
| Stock `sbin/adbd` embedded in source BOOT | `e21f389a25fe720bd0ea048df465d9f014049959b61f38d2d360d1ca96d6bd8b` |

## Verified release image

- Published release filename: `Amazon-Echo-Show-5-ROOT-8892.img`.
- Expected size: 16,777,216 bytes.
- SHA-256 of the installed and verified image: `59a1987891e25c9ada2371af9e6cc7629effe0a98b6f6076f942e32ecfac2d2b`.

The exact installed image was written to partition p9 and read back byte-for-byte. The Echo booted successfully and USB ADB returned UID 0. The release filename is simply the public repository name for that verified image; it does not change the image contents.

## Important distinction

The builder produces a candidate and is not, by itself, proof that a newly rebuilt image is byte-identical to the installed image. Do not flash a rebuilt candidate unless it has been independently inspected and explicitly approved.

The separate `boot_8892.img` file (16,777,314 bytes; SHA-256 `3f51e60b74ea2f86187cf92d247c6738e9310a356aba393d74e75a09849f290b`) is not the installed ROOT image and must not be used as a substitute.
