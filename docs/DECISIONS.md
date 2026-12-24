# Engineering decisions

## D001 — target device
**Decision:** target only Samsung Galaxy S10+ SM-G975F, codename `beyond2lte`, Exynos 9820.

## D002 — kernel version
**Decision:** Linux 6.1 LTS is the required kernel-version target.

## D003 — kernel source base
**Decision:** use the upstream Linux stable `linux-6.1.y` branch from `gregkh/linux` as the clean kernel base. At the time of this audit, its Makefile identifies Linux **6.1.196**. Track the branch's exact commit whenever a source snapshot is obtained.

**Source:** https://github.com/gregkh/linux/tree/linux-6.1.y

**Reason:** the current phase is kernel development, not Android platform integration. The Android Common Kernel `android14-6.1` branch was checked and has the same key Exynos 9820 gap found in upstream 6.1: no `exynos9820.dtsi`, no `exynos9820-beyond2lte.dts`, no Exynos 9820 DTB entry, and no Exynos 9820-specific clock/SoC entries in the inspected Samsung Makefiles. ACK therefore does not remove the main hardware bring-up work and adds Android-specific changes that are not needed to establish the kernel base in this phase.

**Important limitation:** upstream 6.1 does not currently provide a complete Exynos 9820 / beyond2lte platform description. This is a clean base for controlled bring-up, not a ready-to-boot S10+ kernel.

## D004 — source storage
Keep the full upstream kernel checkout outside this integration repository. This repository tracks device-specific work, notes, configurations and patches.

## D005 — no guessed hardware data
Do not add placeholder DTS values, GPIOs, regulators, clocks, pinctrl settings or fake defconfigs. Incorrect hardware descriptions can prevent hardware initialization or cause instability.

## D006 — scope separation
Android userspace, ROMs, One UI, TWRP/recovery and their bugs are out of scope until the kernel-development phase is complete.

## D007 — S10+ mainline port as a technical reference
Use `gangg111/S10Plus_Linux` as a hardware and driver research reference only; do not copy its kernel patches wholesale. Its documented source pin is Linux 7.2, so patches are not presumed to apply cleanly to 6.1.

## D008 — Exynos 9820 vendor kernel trees audited
The complete Samsung/Android trees checked — `ExtremeXT/android_kernel_samsung_exynos9820`, `GoRhanHee/android_kernel_samsung_exynos9820`, and `CruelKernel/samsung-exynos9820` — all declare Linux **4.14.113**.

- ExtremeXT is the preferred exact-family vendor reference because it lists SM-G975F / beyond2lte.
- GoRhanHee is a secondary 4.14.113 reference.
- CruelKernel is archived and is reference-only.
- None is suitable as the Linux 6.1 base. Do not merge an entire 4.14 tree into 6.1.

## D009 — first audit of the selected 6.1 tree
Inspected `gregkh/linux` branch `linux-6.1.y` and ACK `android14-6.1`:
- Linux 6.1 stable branch Makefile reports 6.1.196 at audit time.
- `arch/arm64/boot/dts/exynos/Makefile` has no Exynos 9820 DTB entry.
- `exynos9820.dtsi` and `exynos9820-beyond2lte.dts` are absent.
- `drivers/clk/samsung/Makefile` has no Exynos 9820 clock-controller entry.
- `drivers/soc/samsung/Makefile` has no Exynos 9820-specific SoC entry.
- The same checks in ACK `android14-6.1` show the same missing platform files/entries.

This is an initial source inventory, not a claim that every generic Samsung/Exynos subsystem driver is absent. Each subsystem must be audited separately.

## D010 — ACK material is historical
Following D003, the ACK `android14-6.1` references in `manifests/`, `device.yaml` and `research/` are not the build base. They are kept or marked as historical.

## D011 — reference pins
Reference trees are pinned in `research/SOURCES.md`. Update the pin and `docs/DRIVER_MATRIX.md` together.

## D012 — Exynos9820 pinctrl without suspend/resume
Patches 0001-0002 add bank data only. Linux 6.1 derives the EINT filter register from `eint_offset`; the 9820 uses separate filter offsets, so the generic suspend/resume callbacks would address the wrong registers. They are omitted until filter offsets are supported.

## D013 — gate refinement
The Milestone 1 gate (no device code before the stock baseline) still applies to DTS and configuration. SoC driver data may be ported earlier when it has pinned provenance, matches the vendor source and is labelled compile-tested only.

## D014 — the kernel is meant to run Android
Stated by the owner on 2026-12-23, together with the choice to continue on 6.1. D006 still keeps userspace work out of this phase. Known risk: Samsung's Android vendor components were built against the 4.14 kernel interfaces; a booting 6.1 kernel does not imply a working Android.

## D015 — 9820 clocks in manual gating mode
The auto clock gating settings of the port are removed instead of backporting the newer core support. Expected cost: higher power use. To revisit once clocks work on hardware.
