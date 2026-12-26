# One UI kernel: assembly and adaptation plan (draft)

Status: plan only. Nothing here is implemented, built on a target, or validated on SM-G975F.
Every value below must come from a cited source, the owner's live device dump, or a test on the phone.

## 1. Base decision (needs the owner's decision)

| | A. Vendor 4.14 base (Samsung tree) | B. Mainline 6.1 base (current repo) |
|---|---|---|
| Source | `LineageOS/android_kernel_samsung_exynos9820` @ `a412cfaf86b9` (Linux 4.14, pinned in `ref/vendor`) | `gregkh/linux` @ `bba45698ca6f` (6.1.196) |
| Matches the phone's running kernel | Yes: the owner's custom kernel is `4.14.356`, derived from this family | No |
| Has `beyond2lte` DTS for the owner's variant | Yes: `exynos9820-beyond2lte_eur_open_26.dts` (plus `_common`, `_camera`, `_mst`, `_motor`, `_input_common`, PMIC and battery dtsi) | Only a minimal DTS we wrote (patch 0011) |
| Drivers One UI needs (display, PMIC, TEE, modem, audio, camera, sensors) | Present in the tree | Absent; all would be ported |
| Upstream-friendly | No | Yes |
| Effort to reach a usable kernel | Lower: adapt and keep the vendor interfaces | Very high: write every Samsung driver |

**Assessment (not tested):** One UI is Android userspace. Its vendor partition and Samsung HALs expect the vendor kernel's interfaces (sysfs, ioctls, device nodes, TrustZone calls). A 6.1 mainline kernel without those interfaces cannot run One UI, even with every driver ported. So the One UI target points to **A**. The 6.1 work in `patches/` stays as a reference and as a source for drivers that are already mainline-friendly (UFS, pinctrl, clocks, PMU). It is not the base for One UI.

The owner decides A or B. The rest of this plan assumes A and marks where B changes it.

## 2. Inventory of the vendor tree (what exists, from `ref/vendor`)

| Subsystem | Vendor path | Action under A | Notes |
|---|---|---|---|
| Device tree, beyond2lte eur_open_26 | `arch/arm64/boot/dts/samsung/exynos9820-beyond2lte_eur_open_26.dts` + `_common` | Use as base; check against owner's live DTB | Vendor DTS is Samsung's source, not the phone's state; the live tree wins on conflict |
| SoC DTSI | `arch/arm64/boot/dts/exynos/exynos9820.dts`, `exynos9820-pinctrl.dtsi`, `-pm-domains.dtsi`, `-rmem*.dtsi`, `-sysmmu.dtsi`, `-camera.dtsi`, `-mfc.dtsi`, `-mali_common.dtsi` | Use | Reserved memory (`rmem`) must match the live tree (open items in SESSION_STATE, ninth pass) |
| PMIC S2MPS19 (MFD, regulators, RTC, power meter) | `drivers/mfd/s2mps19_*.c`, `drivers/regulator/s2mps19_*.c`, `drivers/rtc/rtc-s2mps19.c`, `include/linux/mfd/samsung/s2mps19*.h` | Port (copy, then adapt to the 4.14 regulator API) | Regulator names and voltages come from the DTS; do not copy numbers from memory |
| Charger/PMIC MAX77705 | `arch/.../beyond2lte_if-pmic-max77705.dtsi`, `drivers/*/max77705*` (audit) | Port | Not audited yet |
| Clocks / PMU / ACPM | `drivers/soc/samsung/acpm`, `cal-if`, `exynos-pmu.c`, `exynos-pd.c`, `pm_domains.c`, `exynos-cpuhp.c`, `exynos-cpupm.c` | Port; ACPM is the firmware IPC for clocks, DVFS and PMIC | Keep as one vendor block; do not mix with the 6.1 ACPM from `patches/0007-0009` |
| Thermal (ACPM TMU) | `drivers/thermal/samsung` | Port | Compare with `patches/0018-0019` |
| UFS | `drivers/scsi/ufs/` (Exynos glue, if present in this tree; verify) | Port | Patches 0012-0014 are a 6.1 backport; under A use the vendor driver |
| USB | `drivers/usb/dwc3/*exynos*`, `drivers/phy/samsung/` | Port | |
| Display (DPU) | `drivers/video/fbdev/exynos/dpu20`, `dpu_9810`, `panel/` | Port. Largest display item | Panel init sequences must come from vendor DTS/panel code; no values invented |
| GPU (Mali) | `drivers/gpu/arm/exynos` (Mali driver, with `workarounds`, `backend`, `frontend`) | Port. The Mali version is not yet identified; check before porting | G76 MP12 per the 6.1 notes; confirm in vendor code |
| DRM/exynos glue | `drivers/gpu/drm/exynos`, `drivers/gpu/exynos/g2d` | Check | |
| TrustZone / TEE | `drivers/tee` (OP-TEE), `drivers/misc/tzdev` (Samsung TZDEV) | Port `tzdev`; needs the matching secure firmware | Secure firmware is not in the repo. Without it, TEE does not run |
| Knox / TIMA / RKP | Not found by name in this search | **Open**: search more before planning | Knox trips on unlock (see BOOT_PLAN). Do not design around it until the code is located |
| Modem (IPC) | `drivers/misc/modem_v1`, `modem_v1_dual`, `link_ctrlmsg_iosm.c` | Port only if calls/data are in scope; stage 5+ | Depends on CP firmware (not in repo) |
| Audio (ABOX, codec) | `sound/soc/samsung/abox`, `exynos9820_madera.c`, `madera` codec driver | Port in stage 4+ | Codec wiring comes from the DTS |
| Camera | `drivers/media/platform/exynos`, `exynos9820-beyond2lte_camera.dtsi` | Stage 5+ | |
| Wi-Fi / BT | Not found as a Samsung driver under `drivers/net/wireless` | **Open**: identify the chip from the owner's dump before planning | Vendor Wi-Fi may be a module elsewhere in the tree |
| Sensors / touch / fingerprint | `drivers/sensors`, `drivers/input/touchscreen/sec_ts`, `drivers/fingerprint` | Stage 4+ | |
| Keys | `*_input_common.dtsi` | Use (patch 0025 is the 6.1 equivalent) | |
| Battery | `battery_data_beyond2lte_*.dtsi` | Stage 4+ | |

## 3. Assembly order

Each stage needs a test on the phone before the next one is called done. Stages 0-2 can be done here with no phone logs beyond what the owner already gave.

**Stage 0 — Base and references (here)**
- Pin the vendor tree at `a412cfaf86b9`; record the `beyond2lte` DTS file list.
- Diff the vendor `beyond2lte_eur_open_26.dts` against the owner's live DTB (from the device dump). Every difference is either a vendor value the live tree does not use, or a live value the vendor does not have. Record both lists in `DRIVER_MATRIX.md`.
- Output: a diff report. No code changes.

**Stage 1 — Boot to a screen (BOOT_PLAN)**
- Build the vendor 4.14 kernel with the config fragment (`FB_SIMPLE`, `FRAMEBUFFER_CONSOLE`, `BLK_DEV_INITRD`, `PSTORE_RAM`, `KEYBOARD_GPIO`, `SYSCON_REBOOT_MODE`; these exist in 4.14 as well as 6.1 — check first).
- Use `initramfs/` (current freestanding init) as the first userspace.
- Test: needs the boot path decision and a physical test. **Blocked** until the boot path is decided (see SESSION_STATE, the U-Boot/`userdata` route erases data).

**Stage 2 — Storage**
- UFS vendor driver + PHY, with the vendor pinctrl and regulators. Test: block devices appear and a read matches the vendor's partition layout.

**Stage 3 — Userspace on Linux**
- Input keys, network (only what the owner's dump proves the chip is), a shell. Test: keys produce events; a command runs.

**Stage 4 — Power, PMIC, display**
- S2MPS19 MFD and regulators, MAX77705, ACPM clocks/DVFS, TMU, power domains, DPU + panel, Mali. Test: each is checked with the live `dmesg`/sysfs values of the owner's kernel.

**Stage 5 — Samsung services**
- TZDEV, modem, ABOX audio, camera, sensors, touch, fingerprint, battery. Each one depends on secure or CP firmware that must come from the owner's stock firmware files (not from this repo).

**Stage 6 — One UI**
- Import the vendor partition from the owner's stock firmware into the same layout, and boot One UI on the 4.14 kernel. This is only possible once stages 1-5 are tested. Knox is an owner decision before this stage.

## 4. Rules that apply to every step

- Every hardware value (address, voltage, frequency, GPIO, IRQ) comes from a file in `ref/vendor` (cite path and commit) or from the owner's live dump. Nothing is written from memory.
- A driver is "ported" when it compiles in the target tree. It is "validated" only after a test on SM-G975F, with the log attached.
- Do not delete features to make a build pass; mark them as disabled and say why.
- Log each stage in `docs/SESSION_STATE.md` and each driver in `docs/DRIVER_MATRIX.md`.
- Do not redistribute Samsung's proprietary firmware, the vendor partition, or `efs`. Strip IMEI/serial/MAC from any log.

## 5. What the owner must provide or decide

1. A or B (base). This plan assumes A.
2. Knox: accept that unlocking trips it permanently, or stop the boot-path work.
3. Stock firmware for `G975FXXSGHWA3` (the vendor partition and CP/secure firmware are needed for stages 5-6).
4. The live `dmesg`, DTB and `/proc` dump already sent is the reference for stage 0. Ask for more only for what the dump lacks: the Wi-Fi/BT chip, the panel model, the modem and the Knox state.
5. Who tests on the phone, and when.

## 6. Open items found in this pass

- Knox/TIMA/RKP code not located by name.
- The Mali driver version is not identified.
- The Wi-Fi/BT driver for this phone is not identified.
- The vendor UFS driver location is not confirmed.
- The secure (TZ) and CP firmware files are not in the repo and not located.

## 7. Decision (2026-12-26): base is 6.1, for One UI custom ROMs

The owner chose the longer path: 6.1 base, One UI as the target. Section 1's option B is now the plan. Section 1's 4.14 recommendation is kept as a fallback only.

### 7.1 Work breakdown on 6.1 (in order)

1. **S2MPS19 PMIC (in progress: patches 0027-0029 are compile-tested; IRQs, RTC and the dt-binding schema are still to do)**
   - The vendor driver is about 4,000 lines in four files: `mfd/s2mps19_core.c` (625), `mfd/s2mps19_irq.c` (333), `regulator/s2mps19_regulator.c` (1,529), `rtc/rtc-s2mps19.c` (981), plus two headers (145 and 443 lines).
   - Access: the vendor core reads and writes registers through ACPM (`exynos_acpm_read_reg` and friends), not direct I2C. Our 6.1 tree has the ACPM PMIC protocol only (patch 0007), so the MFD core must use that protocol. The direct-I2C fallback in the vendor file is not the path on this phone.
   - Vendor-only dependencies to replace with 6.1 APIs or to remove behind a disabled option (never silently): `debug-snapshot`, `sec_hqm_device`, `cmucal` (CAL-IF), `cpufreq` hooks, `pinctrl-samsung` internals, and `sec` debugfs/sysfs helpers.
   - Register map and regulator table come from `include/linux/mfd/samsung/s2mps19*.h` in `ref/vendor`. They are copied with the source commit cited, not typed from memory.
   - Device tree: PMIC node, regulator nodes and IRQ come from the vendor beyond2lte DTS and must be checked against the owner's live DTB.
   - Test: needs the phone. Compile first in the 6.1 tree.
2. MAX77705 (charger and USB-C PMIC): audit, then port.
3. DVFS and CPUFreq on ACPM (patches 0007-0009 exist; hardware test pending).
4. Display: DPU20 and the panel code. Largest item after the PMIC.
5. GPU: Mali exynos driver. Identify the version first.
6. Security: `tzdev` and TEE, which need the secure firmware (not in the repo).
7. Modem, audio (ABOX and the Madera codec), camera, sensors, touch, fingerprint, battery.
8. One UI: import the stock vendor partition and check which interfaces the HALs call.

### 7.2 Rules for the port
- Every register, address, voltage and IRQ is copied from a cited file in `ref/vendor` or checked against the owner's dump.
- Each vendor-only API is listed in `DRIVER_MATRIX.md` with its replacement or its disabled option.
- A driver is "ported" when it compiles in the 6.1 tree with `W=1`. It is "validated" only after a test on SM-G975F.
- Stock firmware and the secure/modem firmware are not redistributed.
