# MAX77705 audit (PMIC + USB-C + charger + fuel gauge), 2026-12-26

Source: Samsung vendor tree (Linux 4.14), LineageOS/android_kernel_samsung_exynos9820 @ `a412cfaf86b9` (`ref/vendor`). Nothing here is tested on SM-G975F.

## 1. What the chip does and the vendor code size

The MAX77705 is one chip with several functions. The vendor code is split by function:

| Function | Vendor file(s) | Lines |
|---|---|---|
| MFD core (I2C, IRQ, firmware path) | `drivers/mfd/max77705.c`, `max77705-irq.c`, `include/linux/mfd/max77705*.h` | 1356 + 496 + 430 + 90 |
| USB-C controller (CCIC) | `drivers/ccic/max77705_usbc.c`, `max77705_cc.c`, `max77705_pd.c`, `max77705_alternate.c`, `max77705_debug.c` | 3767 (usbc) + others |
| MUIC (cable detection) | `drivers/muic/max77705-muic*.c` | 2669 (+ AFC, CCIC) |
| Charger | `drivers/battery_v2/max77705_charger.c` | 2842 |
| Fuel gauge | `drivers/battery_v2/max77705_fuelgauge.c` | 2844 |
| Haptic motor | `drivers/motor/max77705_haptic.c` | - |
| RGB LED | `drivers/leds/leds-max77705-rgb.c` | - |

Total: about 14.5 thousand lines. Nothing for the chip exists in the 6.1 tree.

## 2. Wiring on beyond2lte (vendor DTS)

From `exynos9820-evt1-beyond2lte_if-pmic-max77705.dtsi` (the `beyond2lte_eur_open_26.dts` includes it):
- Bus: `hsi2c_45` (`hsi2c@15D60000`), compatible `samsung,exynos5-hsi2c`.
- I2C address `0x66`, `reg = <0x66>`.
- IRQ GPIO: `max77705,irq-gpio = <&gpa1 6 1>`, pinctrl `max77705_irq` (`gpa1-6`, function `0xf`), wakeup.
- Firmware product id: `max77705,fw_product_id = <0x02>`.
- Audio support flag: `max77705,support-audio`.

## 3. Dependency chain for the MFD

1. **HSI2C controller.** The 6.1 driver (`drivers/i2c/busses/i2c-exynos5.c`) already binds `samsung,exynos5-hsi2c`, and the vendor node uses the same compatible. The vendor driver also writes the USI wrapper register (USI_CON). **Done in patch 0031**: the write runs only when the node has `samsung,usi-i2c-v2`.
2. **Clocks.** The vendor node uses `DOUT_CLK_USI_CMGP3` and `GATE_USI_CMGP3`. Vendor `GATE_USI_CMGP3` is a hardware auto-clock-gating virtual clock (HWACG_VCLK), which this port leaves out on purpose (patch 0005). Our 6.1 clock header has the closest equivalents: `CLK_DOUT_USI_CMGP3` (20) for the divider and `CLK_GOUT_CMGP_USI_CMGP3_IPCLK` (55) and `_PCLK` (56) for the gates. **This mapping is a choice, not verified on hardware.**
3. **Pins.** `hsi2c45_bus` (`gpm12-0`, `gpm13-0`, function 2, pud 0, drv 0) is in `exynos9820-pinctrl.dtsi`, and the 6.1 pinctrl data has the `gpm12`/`gpm13` banks (patch 0002). The IRQ pin set `max77705_irq` (`gpa1-6`, function 0xf) needs a `gpa1` bank check in our pinctrl data before use.
4. **MFD core.** I2C device at 0x66 with `regmap_i2c` and `regmap_irq`. The Samsung core is built on hand-written read/write helpers (`max77705_read_reg` and so on); a `regmap` port replaces them with the same register accesses.

## 4. What must not be dropped silently

- **USB-C firmware update** (`max77705.c`, `__max77705_usbc_fw_update`, `fw_work`, `FW_CMD_*`). It is a real feature (firmware flash through I2C). It goes in its own patch, after the core works. It needs the firmware image from the stock firmware, which is not in the repository.
- **Charger and fuel gauge**: they depend on the MFD core and on the battery data in `battery_data_beyond2lte_*.dtsi`. Separate patches.
- **MUIC and CCIC**: they depend on the MFD core and on the IRQs. Separate patches.

## 5. Recommended order (not started except where marked)

1. [done, patch 0031] HSI2C USI reset, gated by `samsung,usi-i2c-v2`.
2. HSI2C_45 node in our DTS with the clock mapping above and `hsi2c45_bus` (add the pinctrl node to our pinctrl dtsi, with the vendor values).
3. MAX77705 MFD core: `regmap_i2c` + `regmap_irq` + the `mfd_add_devices` cell list (empty at first, then MUIC/CCIC/charger/fuel gauge).
4. MAX77705 DT node at `0x66`, IRQ on `gpa1-6`.
5. Sub-drivers, one at a time: charger, fuel gauge, MUIC, CCIC. Haptic and RGB LED last.
6. Firmware update for the USB-C controller.

## 6. Open items

- Whether the vendor HSI2C per-transfer USI write is needed (vendor does it on every transfer; this port does it at probe and resume only).
- `samsung,check-transdone-int`, `samsung,scl-clk-stretching`, `samsung,usi-i2c-v2`, `default-clk` on the HSI2C node: the 6.1 driver ignores them. Checked by reading the driver; not tested.
- The `gpa1` bank in our 9820 pinctrl data must be confirmed before the IRQ pin set is used.
