# Build system

## Selected source
- Repository: https://github.com/gregkh/linux
- Branch: `linux-6.1.y`
- Version observed during initial audit: Linux 6.1.196
- Architecture target: ARM64

The full kernel checkout stays outside this integration repository. Record the exact commit SHA whenever the source is fetched; the stable branch advances over time.

## Build status
No device build target or defconfig is approved yet. The first task is source and platform inventory, not compilation.

## Future work
- identify the generic ARM64 build target and required toolchain;
- add device-specific DTS/DTSI only after hardware data is verified;
- define DTB/DTBO outputs after the board description exists;
- inventory modules and firmware dependencies;
- establish a reproducible build environment and record tool versions.

Do not assume Android Kleaf/Bazel definitions from ACK apply to the selected upstream stable tree. Do not create a guessed device build target.

## Compile check (not a device build)
`scripts/check-patches.sh <clean-linux-6.1-tree>` compiles the patched drivers with a generic arm64 `defconfig`. Tested on x86-64 Ubuntu 24.04 with aarch64-linux-gnu-gcc 13.3.0. It has not been tried on Android.
