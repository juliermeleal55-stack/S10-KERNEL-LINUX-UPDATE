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
- The public `gangg111/S10Plus_Linux` project is an exact-model mainline reference for SM-G975F / beyond2lte, but its source manifest pins Linux v7.2.0; it is not a drop-in source for the fixed Linux 6.1 target.

## Open conflict
Select the kernel source base: upstream Linux 6.1 LTS versus Android Common Kernel 6.1. Compare actual Exynos 9820/S10+ support, required drivers, device-tree coverage, build system, maintenance and licensing before deciding. Also determine which patches from the v7.2 S10+ mainline reference can be backported safely to 6.1.

## Repository status
Scaffold and documentation exist. No validated S10+ Linux 6.1 kernel, device tree, defconfig or driver port is established. No final Kconfig fragments are approved.

## Work completed this session
- Found and inspected a public mainline-based Linux port specifically for SM-G975F / beyond2lte.
- Verified its README reports working display, touch, BCM4375 Wi-Fi, audio, camera path, video decode and partial sensors/fingerprint in its full Droidian image.
- Inspected its `SOURCES.md`: the pinned kernel base is Linux v7.2.0, with an Exynos 9820 port at `exynos9820-7.2-rc2`; it also lists Samsung/LineageOS 4.14 files used as hardware evidence.
- Recorded this reference and the version incompatibility in D007. No source code or device configuration was changed.

## Exact next action
Audit the reference project's patch series and source manifest by subsystem. Build a table showing each component, whether Linux 6.1 already contains it, whether the v7.2 port adds it, whether a Samsung 4.14 driver is still needed, and the likely backport risk. Only after this audit, finish the upstream 6.1 versus ACK 6.1 decision.

## Session close checklist
At the end of each work session, update this file with completed work, changed files, decisions, unresolved conflicts and the exact next action.
