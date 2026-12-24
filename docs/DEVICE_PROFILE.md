# Device profile

## Confirmed project target

| Field | Value |
|---|---|
| Manufacturer | Samsung |
| Commercial device | Galaxy S10+ |
| Exact target model | SM-G975F |
| Device codename | `beyond2lte` |
| Product family | `beyond2` |
| SoC | Exynos 9820 |
| CPU architecture | ARM64 |
| Kernel goal | Linux 6.1 with Android support |

## Not in scope yet

- Snapdragon S10+ variants.
- Galaxy S10 / S10e device trees.
- Other Exynos 9820 family devices.
- Any other model number until its hardware and partition layout are independently checked.

## Hardware inventory status

| Subsystem | Current status | Evidence needed |
|---|---|---|
| CPU / SoC | Identified at project level | Stock device tree and SoC bindings |
| Memory | Unknown | Stock DTS and boot logs |
| Display / panel | Unknown | Panel driver, DSI and DECON source |
| GPU | To verify | Stock GPU driver and device tree |
| UFS storage | Unknown | Controller driver and DTS |
| Wi-Fi / Bluetooth | Unknown | Vendor source, firmware and module interfaces |
| Modem | Unknown | Samsung vendor interface and firmware dependencies |
| Audio | Unknown | Codec, DSP and machine-driver sources |
| Camera | Unknown | Sensor, ISP and vendor interfaces |
| Sensors | Unknown | Sensor-hub and IIO/input drivers |
| Charging / battery | Unknown | Charger, fuel-gauge and power-supply drivers |
| Thermal | Unknown | Thermal zones, cooling devices and trip points |

Do not change a subsystem to “supported” until its source and a device test are recorded.
