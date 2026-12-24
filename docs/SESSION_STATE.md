# Session state

## Current scope
Develop a Linux 6.1 kernel for Samsung Galaxy S10+ SM-G975F (beyond2lte), Exynos 9820, ARM64. Android userspace, One UI, ROMs, recovery and userspace bugs remain out of scope.

## Confirmed decisions
- Kernel base: upstream stable `gregkh/linux`, branch `linux-6.1.y`.
- Linux 6.1.196 was the version observed in the previous source audit; pin exact commit when obtaining source snapshot.
- ExtremeXT/LineageOS 4.14.113 is a hardware/driver reference only.
- `gangg111/S10Plus_Linux` and `chiffathefox/exynos-9820-mainline-linux` are mainline bring-up references based on newer Linux; no wholesale copying.
- No guessed DTS values, defconfig or unverified hardware register data.
- No reliance on GitHub Actions for compilation.

## Work completed this session
- Audited generic Linux 6.1 ARM64, cpufreq, IRQ chip, timer, Samsung clock and Samsung SoC build integration.
- Verified generic GIC, ARMv8 timer and PSCI infrastructure exists in Linux 6.1.
- Inspected Exynos9820 reference DTSI: three CPU clusters (4x Cortex-A55, 2x Cortex-A75, 2x Samsung Mongoose M4), PSCI SMC calls, GIC-400/GICv2 description, ARMv8 timer and 26 MHz timer frequency workaround note.
- Inspected 9820 clock driver in newer mainline port: six registered CMU groups (PERIS, TOP, FSYS1, PERIC0, FSYS0A, APM); the reference audit notes G3D CMU coverage is still absent.
- Identified ACPM IPC/OPP-based CPU DVFS as a major integration gap. A 2026 ACPM CPUFreq patch for Exynos850/gs101 is not assumed compatible with Exynos9820.
- Recorded that PMU/FlexPMU, memory map/reserved memory, pinctrl, TMU and idle-state data remain unverified.
- Created `docs/FOUNDATION_AUDIT.md`.
- No kernel source, DTS, defconfig or driver code was modified.

## Current blockers
1. No Exynos9820 DTSI or beyond2lte board DTS in Linux 6.1.
2. No 9820-specific clock controller/bindings in Linux 6.1.
3. No verified 9820 ACPM CPU DVFS implementation for Linux 6.1.
4. PMU/power domains and FlexPMU sequencing need source audit.
5. Exact SM-G975F RAM map/reserved-memory, regulators and pinctrl must be traced to authoritative sources.
6. Mongoose M4 CPU identification and cluster DVFS support require explicit validation.
7. CPU idle and suspend must not be enabled based only on reference DTSI.

## Exact next action
Inspect the Samsung 4.14.316 source and the newer Exynos9820 mainline port for ACPM IPC, CPU cluster DVFS, clocks, PMU/FlexPMU, pinctrl and TMU. For each subsystem compare code/API/dependencies against Linux 6.1 and record whether to backport, reimplement or replace. Only after this audit should we draft SoC DTSI and board DTS.

## Session close checklist
At the end of each session, update this file with completed work, changed files, decisions, unresolved conflicts and the exact next action.
