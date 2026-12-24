# Device configuration work area

No defconfig is committed yet.

Selected kernel base: upstream Linux stable `linux-6.1.y`.

The correct configuration must be derived from:
1. the exact SM-G975F stock kernel configuration;
2. Kconfig symbols present in the selected Linux 6.1 source revision;
3. hardware drivers and device-tree support actually implemented for beyond2lte.

Record the source firmware, source kernel commit and extraction method for every imported configuration. Do not rename an old 4.14 defconfig to imply it is valid for 6.1. Do not add Android-specific options merely by copying an ACK config; justify each option against the current kernel scope.
