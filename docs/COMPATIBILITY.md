# Kernel hardware support tracker

This tracker concerns Linux 6.1 kernel development for the Samsung Galaxy S10+ SM-G975F (beyond2lte), Exynos 9820. Entries begin as **unknown** and require source evidence or a repeatable kernel-level test.

| Area | Linux 6.1 status | Required evidence |
|---|---|---|
| ARM64 platform and early boot | Unknown | Architecture support and documented boot path |
| Exynos 9820 SoC | Unknown | SoC drivers, bindings and dependencies |
| Device tree | Not ported/verified | S10+ DTS/DTSI derived from verified sources |
| CPU frequency / idle | Unknown | CPU topology, cpufreq and cpuidle support |
| Interrupt controller / timers | Unknown | Correct platform drivers and DT description |
| Clocks / resets / regulators | Unknown | Verified driver and hardware descriptions |
| Memory / reserved memory / IOMMU | Unknown | Verified memory map and device dependencies |
| UFS storage | Unknown | Controller driver and hardware description |
| Display / DSI / DECON | Unknown | Relevant kernel drivers and panel description |
| GPU | Unknown | Exynos/Mali driver source and interface requirements |
| USB | Unknown | Controller, PHY and role-switch support |
| Wi-Fi / Bluetooth | Unknown | Source availability, firmware interface and dependencies |
| Modem interface | Unknown | Kernel-side interface dependencies |
| Audio | Unknown | Codec, DSP and machine-driver source |
| Camera / ISP | Unknown | Kernel driver and firmware-interface inventory |
| Sensors | Unknown | Sensor and bus driver inventory |
| Charging / battery | Unknown | Charger, fuel-gauge and power-supply drivers |
| Thermal / cooling | Unknown | Thermal zones, cooling devices and trip points |
| Suspend / resume | Unknown | Power-management dependencies and kernel tests |

## Legacy driver and module warning

The stock S10+ kernel is from the Linux 4.14 generation. Its drivers and out-of-tree modules must not be assumed to work on Linux 6.1. Each component needs source-level review for API changes, dependencies, exported symbols and licensing. Some components may require porting or replacement; others may not be reusable.

## Out of scope in this phase

Android userspace compatibility, One UI, ROM behavior, TWRP/recovery and userspace bugs are intentionally not tracked here.
