# Research references

Pinned source commits are in `SOURCES.md`.

Use primary sources first and record the exact commit/release when importing code.

## Android kernel

- Android Common Kernel: https://source.android.com/docs/core/architecture/kernel/android-common
- Kernel branches and build systems: https://source.android.com/docs/setup/reference/bazel-support
- Building kernels: https://source.android.com/docs/setup/build/building-kernels
- Kernel manifest: https://android.googlesource.com/kernel/manifest
- Common kernel source: https://android.googlesource.com/kernel/common

## Device-specific research checklist

- Samsung open-source release matching SM-G975F and its firmware generation;
- stock kernel config and kernel release string;
- Exynos 9820 DTS/DTSI and driver source;
- stock boot image and partition metadata;
- vendor modules, firmware and symbol dependencies;
- Android userspace/vendor interface requirements.

Do not treat a third-party tree as verified until its device variant, source revision, license and actual hardware support are checked.
