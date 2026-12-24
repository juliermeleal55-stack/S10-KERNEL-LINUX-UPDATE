# Exynos 9820 foundation audit — Linux 6.1

Date: 2026-12-23

Target: Samsung Galaxy S10+ SM-G975F / beyond2lte, Exynos 9820, ARM64.
Selected base: upstream stable `gregkh/linux`, branch `linux-6.1.y`.

## Evidence sources

- Linux 6.1 stable source: https://github.com/gregkh/linux/tree/linux-6.1.y
- Exynos 9820 mainline bring-up reference: https://github.com/chiffathefox/exynos-9820-mainline-linux/tree/exynos9820-7.2-rc2
- Exynos 9820 reference DTSI carried in the U-Boot fork: https://github.com/chiffathefox/u-boot/blob/exynos9820/dts/upstream/src/arm64/exynos/exynos9820.dtsi
- Samsung 4.14 device kernel reference: https://github.com/LineageOS/android_kernel_samsung_exynos9820
- S10+ device-specific audit notes and source pins: https://github.com/gangg111/S10Plus_Linux

The U-Boot DTSI and newer Linux 7.2 port are reference material only. They are not approved as drop-in Linux 6.1 DTS or driver code.

## Findings

| Foundation block | Evidence / current 6.1 state | Classification |
|---|---|---|
| ARM64 architecture | Generic ARM64 architecture support exists in Linux 6.1 | Present, board bring-up still required |
| CPU topology | Reference DTSI describes 3 clusters: four Cortex-A55, two Cortex-A75, two Samsung Mongoose M4; M4 CPU nodes use `samsung,mongoose-m4` | Device description absent from 6.1; CPU identification and cluster support require audit |
| CPU bring-up | Reference DTSI uses PSCI `smc` calls for CPU on/off/suspend | Generic PSCI framework exists; exact Samsung firmware behavior must be verified |
| Interrupt controller | Reference DTSI describes a GIC-400 / GICv2-compatible controller | Generic GICv2 driver exists; exact register/interrupt description and wiring need validation |
| Architectural timer | Reference DTSI uses `arm,armv8-timer`; it records a 26 MHz clock-frequency because the stock bootloader does not set CNTFRQ_EL0 | Generic ARMv8 timer support exists; 26 MHz workaround must be verified against exact boot path before use |
| CPU idle | Reference DTSI contains PSCI idle states, some marked disabled | Not ready to enable; power-state behavior and timer-stop semantics need proof |
| CPU frequency / DVFS | Reference DTSI uses ACPM IPC clock IDs for three CPU clusters and OPP tables | Major gap: Linux 6.1 base has no Exynos 9820-specific ACPM CPUFreq driver/device integration identified |
| Clocks | Linux 6.1 has Samsung common clock framework and older Exynos clock drivers, but no Exynos 9820 clock driver or 9820 binding header. The newer 9820 reference driver registers six CMU groups: PERIS, TOP, FSYS1, PERIC0, FSYS0A, APM | Missing SoC driver; port/adaptation required; clock coverage is incomplete even in reference (no G3D CMU block in its audit) |
| PMU / power domains | Reference DTSI describes an Exynos9820 PMU/system-controller and FlexPMU debug region | No complete 9820-specific Linux 6.1 PMU/power-domain integration established |
| Memory map | SoC DTSI defines a bus window, but board RAM/reserved-memory must come from exact SM-G975F source | Unresolved; do not invent values |
| Pin control | Samsung pinctrl infrastructure exists; exact 9820 pinctrl data is external/newer reference material | Needs driver and pin-bank audit |
| Thermal | Separate Exynos9820 TMU DTSI is included by reference | Needs TMU driver/thermal trip and sensor calibration audit |

## Important technical notes

1. The SoC DTSI in the U-Boot fork is a useful structural reference but is not the board DTS for SM-G975F. The exact board memory map, reserved memory, regulators, pinctrl, clocks and peripherals must be traced to verified SM-G975F sources.
2. The decompiled 4.14 `exynos9820.dts` is not a clean source DTS. Do not copy its raw phandles or opaque register values directly into a new DTS.
3. The 9820 clock driver in the newer mainline port is approximately 2,500 lines and still documents missing clock coverage (including a G3D CMU block). Do not treat it as complete.
4. An ACPM CPUFreq patch series surfaced in 2026 for Exynos850 and Google gs101. That is evidence of the general ACPM DVFS architecture, not proof of Exynos9820 compatibility. Its protocol, firmware endpoints and OPP tables must be checked independently.
5. CPU cluster topology and reported core frequencies are confirmed at device-reference level, but no Linux 6.1 CPUFreq implementation or successful runtime test is established.

## Current classification

- Generic architecture primitives: available in Linux 6.1.
- Exact Exynos 9820 device description: absent from the selected 6.1 tree.
- Exact beyond2lte board description: absent.
- Clock controller: missing 9820-specific implementation.
- CPU DVFS: missing 9820-specific ACPM integration.
- PMU/power domains: incomplete/unverified.
- Memory map and reserved memory: unresolved.
- CPU idle and suspend: must remain disabled/unclaimed until verified.

## Next audit

Inspect the Samsung 4.14 source and newer mainline port for the exact implementations and dependencies of:
1. ACPM IPC transport and CPU-cluster DVFS;
2. Exynos9820 clock driver and binding IDs;
3. PMU, FlexPMU and power-domain sequencing;
4. pinctrl and wakeup interrupt controller;
5. TMU and CPU idle states.

For each component, record source commit, license, dependencies, 6.1 API differences and whether a safe selective backport is possible. Do not write DTS or defconfig values before the memory map and register sources are independently verified.

## Addendum — 2026-12-23, second pass

The findings above remain as a record. These points supersede them:

- The port now has a `7.4-rc6` branch. Its clock driver is 3862 lines with 16 CMU compatibles, including G3D. The "six CMU groups / no G3D" statement described the older 7.2-rc2 snapshot.
- That branch carries 9820 pin banks, an ACPM match entry, a PMU file and thermal support. No Exynos 9820 DTS was found under `arch/arm64/boot/dts/exynos/` there.
- Vendor versions differ: ExtremeXT is 4.14.113; current LineageOS is 4.14.356 (4.14.316 is the older commit pinned by S10Plus_Linux).
- The 64 pin banks in the port match the LineageOS vendor tables (name, size, offsets). The port may derive from vendor code, so this is consistency, not independent proof.
- Trial compile results are in `docs/DRIVER_MATRIX.md`.
- Vendor trees contain beyond2lte overlays for several board revisions (`eur_open_04` ... `eur_open_26`). The target phone's revision is unknown.
- ExtremeXT has `arch/arm64/configs/extreme_beyond2lte_defconfig`. It is a custom-kernel config, not proof of the stock configuration.
