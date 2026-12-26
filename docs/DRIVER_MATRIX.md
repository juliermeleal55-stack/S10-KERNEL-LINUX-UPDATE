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
| CPUFreq / OPPs | `cpufreq-dt`, ACPM clocks, OPPs from U-Boot fork | ACPM IPC, TMU for thermal limits | Generic driver built; OPPs in patch 0019 | Check OPPs against vendor tables; hardware test | portable (compile-tested) |
| PMU (CPU hotplug) | Vendor `flexpmu_cal_cpu_exynos9820.h`; same registers as `exynos9820-pmu.c` | PMU and interrupt generator syscons | Small 6.1 driver (patches 0022-0023) compiles and links; DT boots with `maxcpus=1` | Hardware test; does not cover SMP boot or CPU idle | reimplemented (compile-tested) |
| Power domains | Port `exynos-pm-domains.c` | PMU registers | Compiles and links with patch 0017; nodes in 0019 | G3D sequencing and FlexPMU not ported; unused domains are turned off at boot by genpd, untested | portable (compile-tested) |
| TMU / thermal | Port `acpm-tmu.c` | ACPM IPC, thermal core, PERIS clocks | Compiles (W=1) and links with patch 0018; zones in 0019 | Polling mode only; trip points unverified; hardware test | portable (compile-tested) |
| CPU idle | Generic PSCI cpuidle | Firmware behaviour, DTS idle states | Not tested | Verify on hardware; keep disabled | in analysis |
| UFS PHY | Port `phy-exynos9820-ufs.c` (7.4-rc6) | 6.1 `phy-samsung-ufs`, PMU syscon | Compiles (W=1) and links with patch 0012 | DT node, hardware test | portable (compile-tested) |
| UFS host | Port `ufs-exynos.c` (7.4-rc6) | UFS core, FSYS1 sysreg, PHY | Compiles (W=1) and links with patch 0013 | Inline encryption (FMP) not ported; no regulators or pin states; hardware test | portable (compile-tested) |
| USB high speed | Port `phy-exynos5-usbdrd.c`, `dwc3-exynos.c` | PMU, FSYS0A clocks | Compiles (W=1) and links with patch 0015 | SuperSpeed, Type-C role/orientation, VBUS supply; hardware test | portable (compile-tested) |
| PMIC S2MPS19 (MFD core over ACPM) | Vendor `s2mps19_core.c` and headers (4.14, `a412cfaf86b9`) | ACPM PMIC protocol (0007), DTS node with `samsung,acpm-ipc` | Compiles with W=1 (patch 0027). Chip ID read only | RTC, IRQ, WTSR/SMPL, ADC not ported; DT node added in 0029 (no IRQ or pinctrl yet); hardware test | in progress (compile-tested) |
| PMIC regulators (S2MPS19) | Vendor `s2mps19_regulator.c` and `s2mps19-regulator.h` (4.14, `a412cfaf86b9`) | MFD core (0027, 0028) | Compiles with W=1 (patch 0028). Descriptors, ops, ramp, DT matching ported | OCP/thermal IRQs, QoS, debugfs/sysfs, HQM, power-source logging not ported; DT regulator nodes added in 0029; vendor indexing of `regulators[]` to check on hardware; hardware test Full `Image` links with 0001-0033. PMIC node disabled in DT (0033). | in progress (compile-tested) |
| Charger, fuel gauge (MAX77705) | Port `max77705` drivers | I2C/USI, DTS | Not audited against 6.1 | Audit and backport | in analysis |
| GPU Mali-G76 | 6.1 `panfrost` (has G76, id 0x7001) | G3D power domain, ACPM clock | Driver exists upstream; node in patch 0020, disabled | G3D power-on sequence; userspace needs Mesa, not the Android Mali blob | in analysis |
| Suspend / resume | All drivers | Pinctrl filters, PMU, drivers | Not supported | See SESSION_STATE | absent |
| SoC DTSI / beyond2lte DTS | U-Boot fork, S10Plus_Linux, vendor overlays | Clocks, pinctrl, board revision | Minimal SoC DTSI and beyond2lte DTS (patches 0010-0011) compile with `dtc`; memory map and ramoops from the phone (0021) | Verify remaining reserved memory, schema check, hardware test | in analysis |
| First-boot test init (`initramfs/`) | Written here (freestanding, no libc) | aarch64 clang, ld.lld | Builds and links; cpio layout read back | Builds; runs as PID 1 on our 6.1 `Image` in QEMU `virt` | No shell or mounts; not run on the phone |
