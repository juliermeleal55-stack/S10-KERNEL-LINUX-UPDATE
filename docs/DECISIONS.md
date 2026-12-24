# Engineering decisions

## D001 — target device

**Decision:** target only Samsung Galaxy S10+ SM-G975F, codename `beyond2lte`, Exynos 9820.

**Reason:** avoid mixing device trees and hardware variants before the target hardware support is understood.

## D002 — kernel version

**Decision:** Linux 6.1 is the required kernel-version target.

**Status:** fixed project requirement.

## D003 — kernel base selection

**Decision:** unresolved. Compare upstream Linux 6.1 LTS with Android Common Kernel (ACK) 6.1 before choosing the source base.

**Reason:** the current phase is kernel development only. Android 16, One UI, ROM integration and recovery compatibility are not selection criteria in this phase.

**Required comparison:**
- Exynos 9820 and S10+ hardware support available in each source.
- Required Samsung downstream driver availability and porting effort.
- ARM64 platform support, device-tree support and build-system requirements.
- Source revision, maintenance status and license provenance.

No source base is approved until this comparison is documented.

## D004 — source storage

**Decision:** keep the full upstream kernel checkout outside this integration repository.

**Reason:** upstream source and build outputs are large. This repository tracks device-specific work, notes, configurations and patches.

## D005 — no guessed hardware data

**Decision:** do not add placeholder DTS values, GPIOs, regulators, clocks, pinctrl settings or fake defconfigs.

**Reason:** incorrect hardware descriptions can prevent hardware initialization or cause unstable behavior.

## D006 — scope separation

**Decision:** Android userspace, ROMs, One UI, TWRP/recovery and their bugs are out of scope until the kernel-development phase is complete.

**Reason:** avoid mixing kernel bring-up with userspace and recovery integration.

## D007 — S10+ mainline port as a technical reference

**Decision:** use `gangg111/S10Plus_Linux` as a hardware and driver research reference only; do not copy its kernel patches wholesale into this Linux 6.1 project.

**Evidence:** its source manifest pins the mainline base to Linux v7.2.0 and references an Exynos 9820 mainline port on branch `exynos9820-7.2-rc2`. That is newer than the project's fixed Linux 6.1 target, so its patches are not presumed to apply cleanly or be API-compatible.

**Next requirement:** identify which device-support components are already in Linux 6.1, which are added by the v7.2 port, and which Samsung downstream drivers would need independent backporting. Preserve provenance and licensing for every reused patch.


## D008 — Exynos 9820 vendor kernel trees audited

**Finding:** the three complete Samsung/Android kernel trees checked — `ExtremeXT/android_kernel_samsung_exynos9820`, `GoRhanHee/android_kernel_samsung_exynos9820`, and `CruelKernel/samsung-exynos9820` — all declare Linux **4.14.113** in their top-level Makefile.

**Assessment:**
- `ExtremeXT/android_kernel_samsung_exynos9820` is the preferred first reference for the exact S10+/Exynos 9820 family because its README explicitly lists SM-G975F / beyond2lte and it has a complete kernel source layout. It is a Samsung 4.14 tree, not a Linux 6.1 base.
- `CruelKernel/samsung-exynos9820` is another complete unified S10/Note10 4.14.113 tree, but the repository is archived/read-only; use only as a secondary code/config reference.
- `GoRhanHee/android_kernel_samsung_exynos9820` is also a complete 4.14.113 tree for S10/Note10 families; useful for cross-checking, not as the 6.1 base.
- `gangg111/S10Plus_Linux` is the most directly device-specific mainline bring-up reference found, but it is a patch/device-adaptation project rather than a complete Linux 6.1 kernel source tree; its documented source pin is Linux 7.2, so it is not a drop-in 6.1 base.

**Decision:** none of the complete Exynos 9820 Samsung trees audited is suitable as the required Linux 6.1 source base. Use the ExtremeXT tree as a hardware/driver/configuration reference only. Keep Linux 6.1 source selection open; evaluate upstream 6.1 and ACK 6.1 independently, then plan selective, reviewed driver/DTS backports. Do not merge entire 4.14 trees into 6.1.
