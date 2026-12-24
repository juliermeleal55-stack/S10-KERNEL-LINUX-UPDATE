# Device configuration work area

No defconfig is committed yet.

The correct configuration must be derived from:
1. the exact SM-G975F stock kernel configuration;
2. the selected ACK 6.1 Kconfig options;
3. Android-required features;
4. drivers actually ported for this board.

Record the source firmware, source kernel commit and extraction method for every imported configuration. Do not rename an old 4.14 defconfig to imply it is valid for 6.1.
