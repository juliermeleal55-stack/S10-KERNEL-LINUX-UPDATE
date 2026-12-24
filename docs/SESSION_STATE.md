# Session state

## Current scope
Develop a Linux 6.1 kernel for Samsung Galaxy S10+ SM-G975F (beyond2lte), Exynos 9820, ARM64.

Out of scope until the kernel phase is complete: Android 16, One UI, ROM development/porting, TWRP/recovery integration, and userspace bug fixing.

## Confirmed decisions
- Device target: SM-G975F / beyond2lte / Exynos 9820 only.
- Kernel version target: Linux 6.1.
- Use evidence-based, layered kernel configurations; do not enable every Kconfig option.
- Planned config layers: ARM64 baseline, Exynos 9820, beyond2lte board, validated subsystem drivers, development diagnostics, and a separate release profile.
- Derive configuration from the exact stock defconfig and the selected 6.1 tree's actual Kconfig symbols.
- Do not invent hardware data or assume stock 4.14 modules work unchanged on 6.1.
- Keep the full upstream kernel checkout outside this integration repository.
- Resolve architecture/source conflicts before editing device code.
- User works from an Android phone; do not rely on GitHub Actions for compilation.
- `gangg111/S10Plus_Linux` is a directly relevant SM-G975F mainline bring-up reference, but it is a patch/device-adaptation project pinned to Linux 7.2, not a complete 6.1 source tree.
- Three complete Samsung/Android Exynos 9820 trees were checked: ExtremeXT, GoRhanHee and CruelKernel. All three are Linux 4.14.113, not 6.1.
- Preferred vendor-kernel reference: `ExtremeXT/android_kernel_samsung_exynos9820`, because its README explicitly lists SM-G975F / beyond2lte and it has the complete kernel tree layout. Reference only; not the Linux 6.1 base.
- CruelKernel tree is archived/read-only; secondary reference only.

## Open conflict
Choose the actual Linux 6.1 base: upstream Linux 6.1 LTS or ACK 6.1. No complete S10+ Exynos 9820 vendor tree audited so far is already Linux 6.1. Need inspect Linux 6.1 upstream/ACK support and compare subsystem-by-subsystem before deciding.

## Repository status
Documentation/scaffold only. No validated S10+ Linux 6.1 kernel, device tree, defconfig or driver port is established. No final Kconfig fragments are approved.

## Work completed this session
- Audited the complete kernel trees from ExtremeXT, GoRhanHee and CruelKernel.
- Read the top-level Makefile from each: all report VERSION=4, PATCHLEVEL=14, SUBLEVEL=113.
- Confirmed ExtremeXT explicitly lists SM-G975F / beyond2lte among supported devices.
- Confirmed CruelKernel is archived.
- Compared the S10Plus_Linux mainline bring-up repository: directly targets SM-G975F but its pinned Linux source is 7.2 and it is not a full 6.1 tree.
- Updated D008 in docs/DECISIONS.md. No kernel source or device configuration changed.

## Exact next action
Inspect the actual Linux 6.1 upstream and ACK source trees for Exynos 9820 SoC/DTS support and required subsystems. Use the ExtremeXT 4.14.113 tree as a reference inventory, not as the base. Produce a subsystem matrix and then decide upstream 6.1 versus ACK 6.1.

## Session close checklist
At the end of each work session, update this file with completed work, changed files, decisions, unresolved conflicts and the exact next action.
