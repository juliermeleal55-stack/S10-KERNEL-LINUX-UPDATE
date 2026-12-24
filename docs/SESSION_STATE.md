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

## Open conflict
Select the kernel source base: upstream Linux 6.1 LTS versus Android Common Kernel 6.1. Compare actual Exynos 9820/S10+ support, required drivers, device-tree coverage, build system, maintenance and licensing before deciding.

## Repository status
Scaffold and documentation exist. No validated S10+ Linux 6.1 kernel, device tree, defconfig or driver port is established. No final Kconfig fragments are approved.

## Next action
Research and compare the two candidate Linux 6.1 source bases, then document the evidence and decision before changing source code.

## Session close checklist
At the end of each work session, update this file with completed work, changed files, decisions, unresolved conflicts and the exact next action.
