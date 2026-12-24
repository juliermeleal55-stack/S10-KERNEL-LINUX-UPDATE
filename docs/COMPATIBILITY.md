# Kernel hardware support tracker

Target: Samsung Galaxy S10+ SM-G975F (beyond2lte), Exynos 9820, ARM64.
Selected base: upstream Linux stable `linux-6.1.y` (6.1.196 at the first audit).

Statuses below describe source-level inventory only. They do not mean hardware has been tested.

| Area | Initial Linux 6.1 finding | Work required |
|---|---|---|
| ARM64 core | Present in upstream | Confirm boot requirements and platform configuration |
| Generic Exynos support | Partial generic Samsung/Exynos infrastructure exists | Audit compatible IDs, drivers and dependencies |
| Exynos 9820 SoC description | No `exynos9820.dtsi` in checked 6.1 tree | Develop from verified mainline/vendor evidence |
| beyond2lte board description | No `exynos9820-beyond2lte.dts` in checked 6.1 tree | Build board DTS only from verified hardware data |
| DTB build integration | No Exynos 9820 DTB entry in Exynos DT Makefile | Add only after DTS validates |
| Exynos 9820 clocks | Driver added by patches 0003-0005 (manual gating); compile-tested only | DTS, link check, hardware test; see DRIVER_MATRIX |
| Exynos 9820 SoC drivers | No 9820-specific entry in Samsung SoC Makefile | Audit chip ID, PMU, power domains and related blocks |
| CPU topology / cpufreq / idle | Not yet audited | Verify Exynos M4, Cortex-A75 and Cortex-A55 support |
| Interrupt controller / timers | Generic ARM64 drivers exist; board wiring not established | Verify GIC, PSCI and timer descriptions |
| ACPM (mailbox, IPC, clocks) | Patches 0006-0009; compile and link tested | DTS, hardware test |
| Pinctrl | Bank data added by patches 0001-0002; compile-tested only | Suspend/resume, DTS, hardware test |
| Regulators / resets | Not yet audited for this board | Derive exact nodes and drivers from verified sources |
| Memory / reserved memory / IOMMU | Not yet audited | Verify memory map and device dependencies |
| UFS storage | Not yet audited | Verify controller, PHY and board wiring |
| Display / DSI / DECON | Not yet audited | Identify usable upstream drivers and required Samsung ports |
| GPU | Not yet audited | Establish Mali-G76 driver path and interfaces |
| USB | Not yet audited | Verify controller, PHY and role-switch support |
| Wi-Fi / Bluetooth | Not yet audited | Inventory BCM4375 and Bluetooth transport dependencies |
| Audio / DSP | Not yet audited | Inventory codec, DSP and machine drivers |
| Camera / ISP | Not yet audited | Inventory kernel drivers and firmware interfaces |
| Sensors | Not yet audited | Inventory sensors and bus connections |
| Charging / battery | MAX77705 family driver exists, but PASS2 support was separately proposed/tested on S10/S10+; verify exact inclusion in selected 6.1.196 snapshot | Check revision support, DT nodes and dependent charger/fuel-gauge/haptic drivers |
| Thermal / cooling | ACPM TMU protocol compiles; thermal driver not ported | Port `acpm-tmu.c` |
| Suspend / resume | Not yet audited | Map power-management dependencies and test |

## Legacy driver and module warning
The stock S10+ kernel is from the Linux 4.14 generation. Its drivers and out-of-tree modules must not be assumed to work on Linux 6.1. Review APIs, dependencies, exported symbols and licensing individually. Some components may require porting or replacement.

## Scope boundary
Android userspace compatibility, One UI, ROM behavior, TWRP/recovery and userspace bugs are not part of this kernel-only phase.
