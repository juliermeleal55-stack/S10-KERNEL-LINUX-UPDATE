# Samsung Galaxy S10+ — beyond2lte

Device-specific integration area for **SM-G975F / Exynos 9820**.

## Intended contents

- `device.yaml` — target identity and source branch metadata.
- `dts/` — verified device-tree source and notes.
- `config/` — device configuration and defconfig provenance.

## Rules

- Do not copy a DTS from another S10 variant without checking the board and SoC differences.
- Do not guess GPIO, regulator, clock, pinctrl, memory reservation or interrupt values.
- Keep original source headers and license notices.
- Record the exact stock firmware/kernel source from which each device-specific item was derived.
- Keep vendor binaries outside this repository unless redistribution rights are clear.
