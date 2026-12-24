# Driver portability matrix — Linux 6.1.196

Sources and commits: `research/SOURCES.md`. "Port" is chiffathefox 7.4-rc6.

Status values: **absent**, **in analysis**, **portable**, **needs reimplementation**, **validated**.
"Validated" requires a test on SM-G975F. **Nothing is validated.**

Compile results come from a trial on 2026-12-23: files copied unchanged from the port into a
6.1.196 tree, built with aarch64-linux-gnu-gcc 13.3.0 and arm64 `defconfig`. Each file stops at
its first fatal error, so the lists below are a lower bound.

| Subsystem | Code origin (version) | Dependencies | 6.1 compatibility | Changes needed | Status |
|---|---|---|---|---|---|
| Pinctrl bank data | Port `pinctrl-exynos-arm64.c` (7.4-rc6); cross-checked with vendor 4.14.356 | Samsung pinctrl core | Compiles with patches 0001-0002 | Filter-offset support and suspend/resume | portable (compile-tested) |
| Wakeup interrupts | 6.1 `pinctrl-exynos.c` | Pinctrl, GIC, DTS | Generic code present; 9820 not exercised | DTS must select a supported wakeup compatible (e.g. `samsung,exynos850-wakeup-eint` fallback) | in analysis |
| Clock controller (16 CMU compatibles) | Port `clk-exynos9820.c` (7.4-rc6, 3862 lines) | `samsung_cmu_info`, PLL types, `exynos9820.h` | Fails: missing `option_offset`, `gate_dbg_offset`, `auto_clock_gate`, `drcg_offset`, `memclk_offset`; missing `pll_0817x`, `pll_0818x`, `pll_1018x` | Extend Samsung clock core, or strip auto-gating | needs reimplementation (core support) |
| ACPM mailbox | Port `exynos-mailbox.c` | `linux/mailbox/exynos-message.h`, DT binding | Fails: header absent | Backport header and audit mailbox API | in analysis |
| ACPM IPC | Port `exynos-acpm.c` | Mailbox, firmware SRAM layout | Fails: same header | Backport with mailbox | in analysis |
| ACPM DVFS | Port `exynos-acpm-dvfs.c`, `clk-acpm.c` | ACPM IPC, newer headers | Fails: `__counted_by_ptr`, `acpm_xfer.rxd` (protocol header mismatch in trial), `linux/device/devres.h` | Backport a consistent ACPM set | in analysis |
| ACPM PMIC | Port `exynos-acpm-pmic.c` | ACPM IPC | Fails, same causes | Same | in analysis |
| CPUFreq / OPPs | Generic `cpufreq-dt` plus ACPM clocks (to be confirmed) | ACPM DVFS, clocks, OPP tables, regulators | Not tested | Confirm how the port wires OPPs | in analysis |
| PMU (CPU hotplug) | Port `exynos9820-pmu.c` | Newer `exynos-pmu` CPU hotplug hooks (GS101 based) | Fails: `struct exynos_pmu_context` hooks and GS101 macros absent | Backport hooks or rewrite | needs reimplementation |
| FlexPMU / power domains | Vendor `cal-if` (4.14) | Vendor CAL framework | Not portable as is | Design a genpd driver | absent |
| TMU / thermal | Port `acpm-tmu.c`, `exynos-acpm-tmu.c` | ACPM IPC, thermal core | Fails: `linux/device/devres.h`, `__counted_by_ptr` | Backport and adapt to 6.1 thermal API | in analysis |
| CPU idle | Generic PSCI cpuidle | Firmware behaviour, DTS idle states | Not tested | Verify on hardware; keep disabled | in analysis |
| SoC DTSI / beyond2lte DTS | U-Boot fork, S10Plus_Linux, vendor overlays | Clocks, pinctrl, board revision | No files in 6.1 | Write after clocks and bindings exist | absent |
