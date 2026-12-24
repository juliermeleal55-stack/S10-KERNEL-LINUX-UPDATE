# Driver portability matrix — Linux 6.1.196

Sources and commits: `research/SOURCES.md`. "Port" is chiffathefox 7.4-rc6.

Status values: **absent**, **in analysis**, **portable**, **needs reimplementation**, **validated**.
"Validated" requires a test on SM-G975F. **Nothing is validated.**

Compile results come from a trial on 2026-12-23: files copied unchanged from the port into a
6.1.196 tree, built with aarch64-linux-gnu-gcc 13.3.0 and arm64 `defconfig`. Each file stops at
its first fatal error, so the lists below are a lower bound. Rows for ported drivers describe the state after the patch series.

| Subsystem | Code origin (version) | Dependencies | 6.1 compatibility | Changes needed | Status |
|---|---|---|---|---|---|
| Pinctrl bank data | Port `pinctrl-exynos-arm64.c` (7.4-rc6); cross-checked with vendor 4.14.356 | Samsung pinctrl core | Compiles with patches 0001-0002 | Filter-offset support and suspend/resume | portable (compile-tested) |
| Wakeup interrupts | 6.1 `pinctrl-exynos.c` | Pinctrl, GIC, DTS | Generic code present; 9820 not exercised | DTS must select a supported wakeup compatible (e.g. `samsung,exynos850-wakeup-eint` fallback) | in analysis |
| Clock controller (16 CMU compatibles; 9 register 621 clocks) | Port `clk-exynos9820.c` (7.4-rc6) | Samsung clock core, patches 0003-0005 | Compiles with W=1; full link and hardware not tested | Auto clock gating, DT binding document, clocks for the 7 register-only CMUs, probe `__init` review | portable (compile-tested) |
| ACPM mailbox | Port `exynos-mailbox.c` (7.4-rc6) | `exynos-message.h`; DT binding | Compiles (W=1) and links with patch 0006 | Binding document, hardware test | portable (compile-tested) |
| ACPM IPC | Port `exynos-acpm.c` (7.4-rc6) | Mailbox, APM SRAM, DTS | Compiles and links with patch 0007; SRAM offset 0x7000 matches vendor DTS | Polling only; hardware test | portable (compile-tested) |
| ACPM DVFS and clocks | Port plus gangg111 patch 0110 | ACPM IPC, DTS | Compiles and links with patches 0007-0009 | Hardware test of channel 1 and start rates | portable (compile-tested) |
| ACPM PMIC (protocol only) | Port `exynos-acpm-pmic.c` | ACPM IPC; PMIC MFD and regulator drivers | Compiles with patch 0007 | S2MPS19 drivers not ported | in analysis |
| CPUFreq / OPPs | Generic `cpufreq-dt` plus ACPM clocks | DTS OPP tables | Clock provider ready to compile; no OPPs or DTS | Source OPP tables, write DTS | in analysis |
| PMU (CPU hotplug) | Port `exynos9820-pmu.c` | Newer `exynos-pmu` CPU hotplug hooks (GS101 based) | Fails: `struct exynos_pmu_context` hooks and GS101 macros absent | Backport hooks or rewrite | needs reimplementation |
| FlexPMU / power domains | Vendor `cal-if` (4.14) | Vendor CAL framework | Not portable as is | Design a genpd driver | absent |
| TMU / thermal | Port `acpm-tmu.c`, `exynos-acpm-tmu.c` | ACPM IPC, thermal core | Protocol half compiles (patch 0007); thermal driver not ported | Adapt `acpm-tmu.c` to the 6.1 thermal API | in analysis |
| CPU idle | Generic PSCI cpuidle | Firmware behaviour, DTS idle states | Not tested | Verify on hardware; keep disabled | in analysis |
| UFS PHY | Port `phy-exynos9820-ufs.c` (7.4-rc6) | 6.1 `phy-samsung-ufs`, PMU syscon | Compiles (W=1) and links with patch 0012 | DT node, hardware test | portable (compile-tested) |
| UFS host | Port `ufs-exynos.c` (7.4-rc6) | UFS core, sysreg, PHY | 6.1 has no 9820 compatible | Backport 9820 callbacks and I/O coherency setup | in analysis |
| USB (PHY and DWC3) | Port `phy-exynos5-usbdrd.c`, `dwc3-exynos.c` | PMU, clocks, regulators | 6.1 lacks the `exynos990` PHY and `exynos850` DWC3 compatibles used by the reference DT | Backport both | in analysis |
| SoC DTSI / beyond2lte DTS | U-Boot fork, S10Plus_Linux, vendor overlays | Clocks, pinctrl, board revision | Minimal SoC DTSI and beyond2lte DTS (patches 0010-0011) compile with `dtc` | Verify reserved memory, schema check, hardware test | in analysis |
