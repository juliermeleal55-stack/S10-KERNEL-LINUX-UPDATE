# Pinned reference sources (checked 2026-12-23)

None of these is vendored here. License is per file; check SPDX headers before copying.

| Role | Repository | Ref | Commit | Kernel version |
|---|---|---|---|---|
| Base | gregkh/linux | `linux-6.1.y` | `bba45698ca6fbf59c8640ade52f99d6085ef2b71` | 6.1.196 |
| Mainline port (drivers) | chiffathefox/exynos-9820-mainline-linux | `exynos9820-7.4-rc6` | `ec457b75a109b3ac8e55287ac580fd57915b481c` | 7.4-rc6 |
| Board port | gangg111/S10Plus_Linux | `port-2026-09-28` | `b194b70acf90c0f2d0b9b312aa0f6288cf0a710c` | patches on 7.2.0 |
| Vendor | LineageOS/android_kernel_samsung_exynos9820 | `lineage-24.0` | `a412cfaf86b980ce35cae96a35f678c8ea551575` | 4.14.356 |
| Vendor | ExtremeXT/android_kernel_samsung_exynos9820 | `main` | `2f7b0aa3e501fabeaea679e3d1bde49a1e13be46` | 4.14.113 |
| Device tree reference | chiffathefox/u-boot | `exynos9820` | `c07be9b63f378aeed1e4c2bdf24e5243d5e24b70` | not inspected in this audit |

Notes:
- S10Plus_Linux pins older commits of its own (LineageOS `7d08ec36`, 4.14.316; chiffathefox `0aeca03f`, 7.2-rc2). See its `SOURCES.md`.
- Patch 0009 takes the DVFS channel and start rates from S10Plus_Linux `patches/0110-*`.
- S10Plus_Linux's README reports a daily-usable system (display, Wi-Fi, modem, audio, suspend) on its mainline kernel. **Not verified by this project.**
