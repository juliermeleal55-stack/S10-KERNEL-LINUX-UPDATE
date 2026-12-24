# S10-KERNEL-LINUX-UPDATE

Device-specific bring-up workspace for a Linux 6.1 Android kernel targeting the **Samsung Galaxy S10+ Exynos 9820 (SM-G975F / beyond2lte)**.

> **Status: scaffolding only — not a bootable kernel.** No device drivers, DTS, defconfig, vendor modules, or boot image have been validated for Linux 6.1 yet.

## Target

| Item | Target |
|---|---|
| Device | Samsung Galaxy S10+ |
| Model | SM-G975F |
| Device codename | `beyond2lte` |
| Product family | `beyond2` |
| SoC | Samsung Exynos 9820 |
| Architecture | ARM64 |
| Kernel target | Linux 6.1 |
| Android kernel base | Android Common Kernel (ACK), `android14-6.1` |
| Manifest branch | `common-android14-6.1` |

The ACK branch is a generic Android kernel base, **not** an S10+ device kernel. Android's compatibility matrix lists `android14-6.1` as supported on Android 16, but this does not make legacy Samsung 4.14 vendor modules compatible. Device-specific support must be researched and ported separately.

## Repository layout

- `device/samsung/beyond2lte/` — device-specific metadata, DTS notes and configuration notes.
- `configs/` — configuration fragments and defconfig tracking.
- `patches/` — reviewed, ordered device-port patches.
- `modules/` and `vendor/` — module and vendor-interface inventories; do not add unlicensed proprietary binaries.
- `build/` — build-system notes and later device build definitions.
- `docs/` — project scope, hardware profile, plan and compatibility tracking.
- `manifests/` — instructions for obtaining the upstream ACK source.
- `tests/` — bring-up and regression test records.

The full ACK source is intentionally **not** copied into this repository. It is a large upstream source checkout and should be obtained separately using the official Android kernel manifest. This repository will contain the S10+ integration work and our changes.

## First source checkout

See [manifests/README.md](manifests/README.md). The candidate manifest branch is `common-android14-6.1`; its common kernel project uses the `android14-6.1` branch. This remains subject to validation against the S10+ vendor interface and module requirements.

## Development rules

1. Do not invent device-tree nodes, GPIOs, regulators, clocks or pin settings. Derive them from verified device sources.
2. Keep the target limited to **SM-G975F / Exynos 9820** until other variants are separately validated.
3. Record every imported source, patch origin and license.
4. Keep vendor modules separate from the ACK tree and check ABI compatibility before attempting to load them.
5. Mark unknown hardware support as **unknown**, not supported.
6. Do not describe an artifact as bootable until it has passed documented tests on the target device.

## Current milestone

**Milestone 0 — repository scaffold.** Next: obtain the official ACK source, record its exact revision, then inventory the S10+ stock kernel configuration, device tree and required vendor interfaces.

## References

- [Android Common Kernels](https://source.android.com/docs/core/architecture/kernel/android-common)
- [Kernel branches and build systems](https://source.android.com/docs/setup/reference/bazel-support)
- [Building Android kernels](https://source.android.com/docs/setup/build/building-kernels)
- [Android kernel manifest](https://android.googlesource.com/kernel/manifest)
