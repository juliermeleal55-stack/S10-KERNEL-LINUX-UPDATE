# S10-KERNEL-LINUX-UPDATE

Development workspace for a **Linux 6.1 kernel targeting Samsung Galaxy S10+ Exynos 9820 (SM-G975F / beyond2lte)**.

> **Status: planning and source-inventory stage.** This repository does not contain a validated, buildable or bootable S10+ kernel yet.

## Target

| Item | Target |
|---|---|
| Device | Samsung Galaxy S10+ |
| Model | SM-G975F |
| Device codename | `beyond2lte` |
| Product family | `beyond2` |
| SoC | Samsung Exynos 9820 |
| Architecture | ARM64 |
| Kernel goal | Linux 6.1 |

The immediate goal is to establish and develop the kernel itself: choose the correct upstream base, obtain and compare source trees, identify hardware support, and build a coherent device-specific kernel tree.

## Explicitly out of scope for this phase

- Android 16, One UI 9.5, or any other Android userspace target.
- ROM construction, porting or customization.
- TWRP and recovery compatibility or packaging.
- Fixing userspace, ROM or interface bugs.
- Claiming that the kernel will boot or work on the phone before evidence exists.

These topics can be reconsidered only after the kernel development phase reaches an appropriate milestone.

## Repository layout

- `device/samsung/beyond2lte/` — device-specific metadata, DTS notes and configuration notes.
- `configs/` — configuration fragments and defconfig tracking.
- `patches/` — reviewed, ordered device-port patches.
- `modules/` and `vendor/` — module and vendor-source inventories; do not add unlicensed proprietary binaries.
- `build/` — build-system notes and later build definitions.
- `docs/` — project scope, hardware profile, decisions and plan.
- `manifests/` — upstream source acquisition notes.
- `tests/` — kernel-level validation records.

The full upstream kernel source is intentionally not copied into this integration repository. It should be obtained separately and pinned to an exact revision.

## Development rules

1. Do not invent device-tree nodes, GPIOs, regulators, clocks or pin settings.
2. Keep the target limited to **SM-G975F / Exynos 9820**.
3. Record source provenance, exact revisions and licenses.
4. Do not assume Samsung 4.14 drivers or modules can be reused on Linux 6.1.
5. Mark unknown hardware support as **unknown**, not supported.
6. Do not describe an artifact as buildable or bootable until the corresponding checks have passed.

## Current milestone

**Source inventory and first driver port.** Base: upstream `linux-6.1.y` (6.1.196). Exynos9820 pin banks, clock driver and ACPM are compile-tested, and a generic arm64 `Image` links with them. Nothing has been booted.

- State and next action: `docs/SESSION_STATE.md`
- Driver status: `docs/DRIVER_MATRIX.md`
- Source pins: `research/SOURCES.md`
- Check the patches: `scripts/check-patches.sh <linux-6.1-tree>`
