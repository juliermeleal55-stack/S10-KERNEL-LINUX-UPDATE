# Compatibility tracker

All entries begin as **unknown**. Update this table only with source evidence or a repeatable test.

| Area | Linux 6.1 status | Required evidence / test |
|---|---|---|
| ARM64 boot | Unknown | Successful boot log on SM-G975F |
| Exynos 9820 SoC | Unknown | Required clock, reset, interrupt and power drivers |
| Device tree | Not ported | Validated S10+ DTS/DTSI and overlays |
| Android Binder | Upstream ACK feature; device integration untested | Config and runtime test |
| Storage / UFS | Unknown | Mount system/vendor and sustained I/O test |
| Display / DSI / DECON | Unknown | Panel initialization and stable display |
| GPU | Unknown | Driver/API compatibility and graphics test |
| Wi-Fi | Unknown | Firmware, driver and connectivity test |
| Bluetooth | Unknown | Driver, firmware and pairing test |
| Modem / mobile data | Unknown | Vendor interface and network test |
| Audio | Unknown | Playback, capture and routing test |
| Camera / ISP | Unknown | Camera service and sensor test |
| Sensors | Unknown | Sensor enumeration and readings |
| Charging / battery | Unknown | Charge state and fuel-gauge test |
| Thermal / cooling | Unknown | Temperature reporting and throttling test |
| Suspend / resume | Unknown | Repeated suspend and wake tests |
| TWRP / recovery | Unknown | Recovery-specific boot and mount test |
| One UI 9.5 / Android 16 userspace | ACK `android14-6.1` is listed as Android 16-compatible at the GKI platform level; S10+ integration unknown | Verify vendor interface, required kernel features, module ABI/KMI and boot test |

## Important ABI note

A Linux version number does not make old vendor modules compatible. Android's published matrix includes `android14-6.1` for Android 16, but GKI/KMI compatibility does not transfer automatically to Samsung's legacy 4.14 vendor modules. Those modules may need source-level porting and rebuilding, replacement, or may not be reusable. One UI 9.5 vendor integration remains unverified.
