# Session state

## Current scope
Linux 6.1 kernel for Samsung Galaxy S10+ SM-G975F (beyond2lte), Exynos 9820, ARM64. Android userspace, One UI, ROMs and recovery remain out of scope.

## Confirmed decisions
- Base: upstream `linux-6.1.y`, pinned at `bba45698ca6f` (6.1.196).
- Newer and vendor trees are references; pins in `research/SOURCES.md`.
- No guessed DTS values or defconfig. No reliance on GitHub Actions.

## Work completed (2026-12-23, second session)
- Full repository and history audit; reference trees pinned.
- Ported Exynos9820 pin banks (patches 0001-0002); `scripts/check-patches.sh` applies them to a clean tree and compiles `drivers/pinctrl/samsung/` with W=1. checkpatch: 0 errors (run on the combined diff before splitting the binding patch).
- Trial-compiled port clock, mailbox, ACPM, PMU and TMU files on 6.1: all fail. See `docs/DRIVER_MATRIX.md`.
- No full kernel was built or linked. Nothing was run on hardware. No DTS or defconfig added.

## Later the same day
- Owner confirmed: continue on 6.1; end goal is Android (D014).
- Added patches 0003-0005 (PLL types, clock IDs, CMU driver). W=1 compile is clean; 621 clock IDs are within each CMU's limit with no duplicates.
- Open: `__init` probe with `platform_driver_register` may be unsafe on deferred probe; modpost has not been run. No clock DT binding document.

## Third pass (2026-12-23)
- Full arm64 `Image` linked with patches 0001-0005, then again with 0001-0009 and ACPM enabled (defconfig with unrelated platforms, DRM, sound, media, WLAN and Ethernet disabled). No modpost warnings.
- The `__refdata`/`__init` probe pattern in the clock driver matches `clk-exynos850.c` in 6.1; left unchanged.
- Added mailbox, ACPM protocol and ACPM clocks. The port used DVFS channel 0 and no start rate; gangg111 reports channel 1 and a zero FREQ_GET on hardware (patch 0009). The vendor DTS names channel 5, which is interrupt driven.

## Fourth pass (2026-12-23)
- Added patch 0010: minimal `exynos9820.dtsi`, extracted from the pinned U-Boot fork.
- Checked: preprocesses with `cpp` against the clock headers of patches 0004/0008; every label reference resolves.
- **Not** checked: `dtc`/`dtbs` (no `flex` in the session), bindings, hardware.
- Seen in the U-Boot fork and not yet audited: `exynos9820-beyond2lte.dts`, `-common`, `-pinctrl` and `-tmu` files.

## Fifth pass (2026-12-23): validation
Clean `bba45698ca6f` plus patches 0001-0010, Ubuntu clang 18.1.3 / LLVM (`LLVM=1 ARCH=arm64`).
- All patches apply with `--whitespace=error`.
- Full arm64 `Image` built and linked (24 MB), no warnings in the log. Config: `defconfig` with other ARCH_* platforms, modules, DRM, sound, media, WLAN, wireless, Bluetooth, Ethernet, virtualization and debug info off; mailbox and ACPM options on.
- `W=1` rebuild of `drivers/{pinctrl,clk}/samsung`, `drivers/mailbox`, `drivers/firmware/samsung`: no warnings.
- `exynos9820.dtsi` compiles with `dtc` 1.4.4 (older than the tree's own) through a throwaway `.dts`, no warnings after renaming the GIC node.
- Workarounds, because `flex` was missing: config generated with Kconfiglib (`modules` keyword read as `option modules`), `CONFIG_DTC` dropped from `auto.conf`, `dtc` built from the v4.14 sources. A normal toolchain with `flex` needs none of these; rerun `scripts/check-patches.sh` there to confirm.
- **Not** validated: binding schemas, any behaviour on hardware. The image was never booted.

## Sixth pass (2026-12-23): board DTS
- Added patch 0011: `exynos9820-beyond2lte.dts` (framebuffer, memory, reserved memory, 26 MHz `oscclk`). Compiles with `dtc` 1.4.4.
- `oscclk` has no frequency in the SoC DTSI; the board file sets it. Without it the clock tree cannot work.
- Memory banks come from the vendor's generic `exynos9820.dts` (6 GiB in three banks). The bootloader is assumed, not confirmed, to correct them per variant.
- Reserved regions come from the U-Boot fork. Only `0x80000000` was matched against the vendor tree; the framebuffer and the others were not found there by address. Treat them as unverified.
- Not included: serial, GPIO keys, UFS, USB, PMIC.

## Seventh pass (2026-12-24): storage and USB audit
- Added patch 0012 (UFS PHY). `W=1` clean; full `Image` links with the same reduced config.
- UFS host: 6.1 `ufs-exynos.c` has no 9820 support. USB: 6.1 lacks the compatibles used by the reference DT.
- The owner has a PC for gathering information and testing, not for building. Device data (`getprop`, `config.gz`) is expected from the owner.

## Eighth pass (2026-12-24): UFS, USB, thermal, DVFS, power domains, GPU, suspend
Patches added: 0013-0020 (see `patches/README.md`).

**Checks done** (base `bba45698ca6f`, clang/LLVM 18, reduced config as in the fifth pass):
- All 20 patches apply with `--whitespace=error`.
- Full arm64 `Image` links with the driver patches. `W=1` on the touched driver directories: no warnings from ported code (`dwc3/core.c` and `exynos_tmu.c` warn without being modified).
- Board DTS compiles with `dtc` 1.4.4.
- `checkpatch --no-tree`: every patch lacks `Signed-off-by`. The one other error (`__initconst`, clock driver) is a line-split false positive. Warnings: mostly long lines in the ported clock driver, plus missing MAINTAINERS and binding documents.
- Not run: `dt_binding_check`, `dtbs_check`, the updated `check-patches.sh` as a whole.

**Suspend audit: not supported.** Pinctrl has no suspend/resume (EINT filter offsets). The 9820 clock driver defines no register save list that was checked for resume. Mailbox has no PM handling. UFS resume does not restore the HWACG and I/O coherency settings made at init. USB PHY state was not reviewed for resume. Do not enable suspend.

**Not done, with reason**
- S2MPS19 PMIC/regulators: no 6.1-era source; needs a port from the 4.14 vendor driver.
- CPU hotplug PMU hooks: the port relies on newer `exynos-pmu` cpuhp infrastructure and a new CPU hotplug state; not backported. Effect on secondary CPU boot and idle is unknown.
- UFS inline encryption, USB SuperSpeed/Type-C, G3D power sequencing, FlexPMU.
- CPU idle states stay out of the DTS.

**Needs hardware or logs:** every driver above; OPP and trip values; reserved memory; whether the bootloader leaves the UFS, USB and FMP state these drivers assume.

## Ninth pass (2026-12-24): data from the owner's phone
Source: boot, DTB and DTBO images, live device tree, `/proc` and `dmesg` dumps, config. The raw files are **not** committed (they can carry device identifiers).

**Facts**
- SM-G975F, 8 GB RAM, hardware revision 26, DTBO entry 9 (`beyond2lte eur_open_26`), boot loader `G975FXXSGHWA3`.
- The running kernel is a custom `4.14.356-openela-rc1-OneKERNEL+-9.5`. Its config and frequency tables are **not** stock. Its cpufreq maxima (2106/2400/3016 MHz) must not be used as OPPs.
- Partitions: boot `sda14`, dtb `sda12`, dtbo `sda13`, recovery `sda15`.

**Matches the patches:** ACPM SRAM and mailbox interrupt, PSCI function IDs, timer interrupts and 26 MHz, CPU MPIDRs, UFS register ranges and interrupt, USB interrupt.

**Fixed:** memory banks in patch 0011 were wrong for this phone (patch 0021).

**Open differences**
- Not reserved by our DTS, present in the live tree: `camera_contig` (0x98200000, secure), `sec_rdx_bootdev` (0x880000000, 0xad00000), the other `debug-snapshot` regions. Whether Linux may use them is unverified.
- The vendor UFS node has reset/refclk pinctrl and a `vcc` supply; patch 0014 has neither.
- The vendor tree has CPU idle states; ours has none.

**Checks** (GCC 13.3, base `bba45698ca6f`): `scripts/check-patches.sh` passes on a clean tree with patches 0001-0020. The DTB of 0001-0021 compiles with `W=1`.
A full arm64 `Image` (generic `defconfig` plus the mailbox, ACPM and TMU options) links with 0001-0020. None of this has been booted.

## Tenth pass (2026-12-24): secondary cores and reset
- gangg111 reports that SMP boot of the secondary cores hangs this phone. Added patches 0022-0023: the vendor core power sequences as CPU hotplug callbacks, and `maxcpus=1`. The callbacks register after `smp_init()`, so cores must be onlined through sysfs after boot. Whether a late online works is unknown.
- Patch 0024: the `arm,psci` 0.1 node has no system reset, so reset goes through PMU `SWRESET`; reboot modes `download`, `recovery` and `bootloader` use INFORM3 as the vendor `sec_reboot.c` does. They only work once Linux is running.
- Checks: `scripts/check-patches.sh` passes on a clean tree with 0001-0024; the arm64 `Image` links. Nothing was booted.
- ramoops and reboot modes need `PSTORE_RAM` and `SYSCON_REBOOT_MODE`; the check script enables them.

## Eleventh pass (2026-12-24): keys, safety, boot plan
- Patch 0025: volume and power keys, checked against the live device tree. Bixby key left out.
- Patch 0026: UFS disabled until a boot from RAM works.
- Thermal and OPP values: the DT trips are at or below the vendor live tree's 115 C hot trip, and the OPP maxima do not exceed 1950/2314/2530 MHz. No change.
- Wrote `docs/BOOT_PLAN.md`.

## Current blockers
1. Nothing has run on an SM-G975F.
2. No tested way to load this kernel from the stock boot loader. The S10Plus_Linux reference goes through U-Boot.
3. No PMIC/regulator support; no suspend; no display or GPU power sequencing.
4. No DT binding documents for the new compatibles.

## Exact next action
Review and build U-Boot from the S10Plus_Linux patches, make a minimal initramfs, and document the load layout (see `BOOT_PLAN.md`).

## Twelfth pass (2026-12-24): stage 1 of One UI, Linux side
Goal: the first-boot test initramfs from `docs/BOOT_PLAN.md`. Nothing was run and nothing was flashed.

**Done**
- Checked that `FB_SIMPLE`, `FRAMEBUFFER_CONSOLE`, `BLK_DEV_INITRD`, `PSTORE_RAM`, `KEYBOARD_GPIO` and `SYSCON_REBOOT_MODE` exist in the 6.1.196 Kconfig. Their help text was not read and their dependencies were not solved; that needs a real config run.
- Added `initramfs/`: `init.c` and `start.S` (freestanding aarch64 PID 1, raw syscalls, no libc), `mkcpio.py` (newc archive with `/dev`, `/dev/console` (5:1), `/proc`, `/sys`, `/init`), and `build.sh`.
- The build works here with clang 18 and ld.lld. The ELF is AArch64, static, and has no undefined symbols. The cpio entries were read back and match.

**Not done / not tested**
- No BusyBox. `git.busybox.net` is refused by the sandbox proxy, and `cpio` is not installed. The init prints a banner and loops on `nanosleep`; it mounts nothing and runs no shell.
- Not run under QEMU (not installed). Nothing has been booted on SM-G975F.
- The `/init` banner says "Nothing is validated" on purpose.

**Changed files:** `initramfs/init.c`, `initramfs/start.S`, `initramfs/mkcpio.py`, `initramfs/build.sh`, `docs/SESSION_STATE.md`, `docs/DRIVER_MATRIX.md`.

**Still missing for stage 1**
- Kernel config fragment with the six symbols, built with a full `Image` (not done in this pass).
- Reviewed U-Boot build and the load layout (the same blocker as before).

## Thirteenth pass (2026-12-25): One UI port plan
- Fetched `LineageOS/android_kernel_samsung_exynos9820` @ `a412cfaf86b9` (Linux 4.14) as a shallow clone (71,546 files). It is not committed.
- The vendor tree contains `exynos9820-beyond2lte_eur_open_26.dts`, which matches the DTBO variant of the owner's phone, plus the S10+ common DTSI, PMIC, battery and input files.
- Found in the vendor tree: S2MPS19 MFD/regulator/RTC, MAX77705 DTSI, ACPM/CAL/PMU/PM domains, ACPM TMU, DPU20 and panel code, Mali exynos driver, `tzdev`, `modem_v1`, ABOX audio and Madera codec, camera DTSI, sensors and touch.
- Not found by name: Knox/TIMA/RKP, the Wi-Fi/BT chip driver, the Mali version, the vendor UFS driver location, secure and CP firmware.
- Assessment (untested): One UI needs the vendor 4.14 kernel interfaces, so the base for One UI should be the vendor tree. The 6.1 work stays as reference and for mainline-friendly drivers. This needs the owner's decision.
- Added `docs/ONEUI_PORT_PLAN.md`: base decision, subsystem inventory with vendor paths, stages 0-6 with tests, rules, and owner decisions.
- No code changed, nothing built for a target, nothing validated.

## Fourteenth pass (2026-12-26): S2MPS19 core, first slice of the 6.1 port
Owner chose the 6.1 path for One UI custom ROMs.
- Checked the vendor path: the S2MPS19 driver reads registers through ACPM (`exynos_acpm_read_reg`), not I2C. The ACPM PMIC protocol already exists in 6.1 (patch 0007), with public ops in `struct acpm_pmic_ops`.
- Field widths match: ACPM TYPE and CHANNEL are 4 bits in both trees. The TOP block (address 0x00) holds PMICID at register 0x00.
- Added patch `0027-mfd-add-partial-S2MPS19-PMIC-core-over-ACPM.patch`: `drivers/mfd/s2mps19.c`, `include/linux/mfd/samsung/s2mps19.h`, and entries in `drivers/mfd/Kconfig` and `Makefile`. It reads PMICID through ACPM and records the revision.
- Checks: series 0001-0026 applied; `drivers/mfd/s2mps19.o` and the ACPM PMIC object compile with `W=1` (clang 18, arm64, rc=0, no warnings); checkpatch clean on the new files; `patches/README.md` updated.
- Not done: `scripts/check-patches.sh` could not run here (needs `flex`, `bison` and an aarch64 GCC, none installed). The config was set by hand in a copied `.config`, because Kconfiglib cannot parse this kernel tree (the `modules` construct). A full config and a full `Image` were not built in this step.
- Not done in this patch: regulator, RTC, IRQ, WTSR/SMPL, ADC, the DT node.
- Vendor values are used as in the Samsung source: `acpm-ipc-channel` 2, `acpm-speedy-channel` 0, PMIC node `reg` 0x00 (from `exynos9820-beyond2lte_common.dtsi` in the vendor tree).
- Nothing has run on hardware.

## Fifteenth pass (2026-12-26): S2MPS19 regulators
- Added patch `0028-regulator-add-partial-S2MPS19-voltage-regulators.patch`: `drivers/regulator/s2mps19-regulator.c`, `include/linux/mfd/samsung/s2mps19-regulator.h`, the PMIC block regmap in the MFD core, the `s2mps19-regulator` child cell, and the `sec_opmode` enum.
- Copied from vendor (4.14, `a412cfaf86b9`): register addresses, the regulator enum, voltage constants, the descriptor macros and table, the ramp delay logic. Header values were copied by script, not typed by hand.
- Compile errors found and fixed during the build: missing `sec_opmode` enum; missing `<linux/regulator/machine.h>` for `rdev->constraints`.
- Checks: `drivers/mfd/s2mps19.o` and `drivers/regulator/s2mps19-regulator.o` compile with `W=1` (clang 18, arm64, 0 warnings) on the 6.1 base with 0001-0027 (and 0028 for the regulator). checkpatch clean on new files. The config was set by hand in the copied `.config`/`auto.conf`/`autoconf.h`; a full config and a full `Image` were not built.
- Vendor issue noted for review: the vendor probe indexes `regulators[]` by position, but looks entries up by `id`. With LDO13/LDO14 absent, positions shift. This port avoids the problem by using a compact table and id lookup. To confirm on hardware, not validated.
- Not ported yet: OCP and thermal IRQs, QoS work, debugfs and sysfs nodes, HQM counters, power-on/off source logging, debug snapshot logging.
- Not added: DT regulator nodes for `beyond2lte` (values exist in the vendor DTS `exynos9820-beyond2lte_common.dtsi`; to be added with source citations), `samsung,acpm-ipc` in the PMIC node.
- Nothing has run on hardware.

## Sixteenth pass (2026-12-26): S2MPS19 DT nodes
- Added patch `0029-arm64-dts-exynos-beyond2lte-add-S2MPS19-PMIC-and-regulators.patch`: a `pmic` node in `exynos9820-beyond2lte.dts` with `samsung,acpm-ipc = <&acpm_ipc>`, `acpm-ipc-channel = <2>`, `acpm-speedy-channel = <0>`, and a `regulators` block of 34 nodes.
- Source: `exynos9820-beyond2lte_common.dtsi` in the vendor tree (`a412cfaf86b9`). The regulator properties are copied as they are. The channels come from the same file.
- Placement: this tree has no speedy bus node, so `pmic` is a child of the root. The vendor puts it under the speedy bus. Changing this is a DT placement decision for later.
- Checks: the DTB compiles from the preprocessed DTS with `dtc` 1.4.4 (34 regulator nodes; `pmic` present; the `acpm_ipc` phandle resolves to 0xa). The kernel's own `make dtbs` cannot run here because this dtc does not accept the kernel's default check flags (`interrupt_provider`).
- Name check: all 34 DT node names match a driver descriptor. Driver descriptors not in the vendor DT (BBM, LDO19, LDO20, LDO26, LDO27, LDO29) are not registered, as in the vendor driver. LDO13 and LDO14 stay commented.
- Not done: PMIC interrupts, gpio and pinctrl properties; WTSR/SMPL, OCP and ADC settings; RTC init time; the `samsung,s2mps19mfd` dt-binding schema (so dt_binding_check is not run).
- Nothing has run on hardware.

## Seventeenth pass (2026-12-26): S2MPS19 binding
- Added patch `0030-dt-bindings-mfd-add-Samsung-S2MPS19.patch`: `Documentation/devicetree/bindings/mfd/samsung,s2mps19.yaml`. It describes `samsung,s2mps19mfd`, the ACPM phandle and channels, and a `regulators` node with the regulator names.
- Checked by hand: the YAML parses; all `pmic` properties in the compiled DTB are described; all 34 regulator node names match the binding pattern.
- The ACPM example uses the compatible `samsung,exynos9820-acpm-ipc`, the one in `exynos9820.dtsi`.
- Not done: `dt_binding_check` (dtschema is not installed and pip is blocked here). Maintainers are left empty: the owner must add real names before upstream submission. Interrupts, RTC and the other vendor properties are not described yet.
- Nothing has run on hardware.

## Eighteenth pass (2026-12-26): MAX77705 audit and HSI2C USI
- Wrote `docs/MAX77705_AUDIT.md`: vendor code by function (about 14.5 thousand lines), the beyond2lte wiring (HSI2C_45 at `0x15D60000`, I2C `0x66`, IRQ `gpa1 6`), the dependency chain, what must not be dropped (USB-C firmware update, charger, fuel gauge, MUIC, CCIC), and the order of work.
- Found that the 6.1 HSI2C driver never clears the USI reset (vendor `exynos_usi_init`, USI_CON at 0xC4). Added patch `0031-i2c-exynos5-clear-USI-reset-for-USI-v2-controllers.patch`, gated by DT `samsung,usi-i2c-v2`. `i2c-exynos5.o` compiles with `W=1`. Checkpatch: no new warnings (one warning is in an existing header comment).
- Clock mapping: the vendor `GATE_USI_CMGP3` is a hardware auto-gating virtual clock (excluded by patch 0005). The closest equivalents here are `CLK_GOUT_CMGP_USI_CMGP3_IPCLK` (55) and `_PCLK` (56), with `CLK_DOUT_USI_CMGP3` (20). This is a mapping choice, not verified.
- Found the vendor pinctrl `hsi2c45_bus` (`gpm12-0`, `gpm13-0`, function 2) in `exynos9820-pinctrl.dtsi`.
- Compile config for `i2c-exynos5.o`: `CONFIG_I2C` and `CONFIG_I2C_EXYNOS5` set by hand, as in earlier passes.
- Not done: the HSI2C_45 DTS node and its pinctrl; the MAX77705 MFD core; the IRQ pin check for `gpa1`.
- Nothing has run on hardware.

## Nineteenth pass (2026-12-26): verification of 0027-0031 and PMIC safety
**Checked**
- `scripts/check-patches.sh` (GCC 13.3) now also builds `drivers/mfd`, `drivers/regulator` and `drivers/i2c/busses`. It passes on a clean 6.1.196 tree with 0001-0033, and the full arm64 `Image` links.
- S2MPS19 regulator descriptors (group, select and enable registers) and the header constants match the vendor files at `a412cfaf86b9`.
- The ACPM PMIC message layout and function codes match the vendor `acpm_mfd.h`. The IPC and SPEEDY channels (2, 0) match the live device tree.
- The test `/init` runs under QEMU `virt` with this `Image`: `qemu-system-aarch64 -M virt -cpu cortex-a76 -m 1G -nographic -kernel Image -initrd initramfs.cpio.gz -append console=ttyAMA0`. This says nothing about the phone.

**Fixed**
- Linux 6.1 switches off, 30 s after boot, every enabled regulator that has no consumer and is not always-on. With 0029 that was 11 rails (LDO2, 10-12, 15, 18, 22-25, 28). 0032 skips disabled nodes and 0033 disables those rails.
- Register read-modify-write now uses the firmware update command (0032).
- The PMIC node is disabled until a first boot has worked (0033).

**Exact next action**
Review and build U-Boot for this model and document the load layout. MAX77705 work can continue in parallel, compile-only.

## Twentieth pass (2026-12-26): direct boot images
Owner decision: a kernel for custom ROMs, booted by S-Boot, without U-Boot.

**Added:** `configs/beyond2lte-test.config`, `scripts/build-images.sh`, `scripts/make-images.py`; the test init now logs to kmsg and reboots to Download mode after 15 s.

**Checked**
- Build from a clean 6.1.196 tree with patches 0001-0033, arm64 `defconfig` + upstream `android-base.config` and `android-recommended.config` + the test fragment.
- These symbols from the upstream Android fragments do not exist or cannot be set in 6.1: ASHMEM, ANDROID_LOW_MEMORY_KILLER, BACKLIGHT_LCD_SUPPORT, CPU_SW_DOMAIN_PAN, ENABLE_DEFAULT_TRACERS, INET_XFRM_MODE_TUNNEL, INPUT_GPIO, NETFILTER_TPROXY, NF_CONNTRACK_IPV4/6, PM_RUNTIME, SUSPEND_TIME, SYNC, TIMER_STATS, USB_OTG_WAKELOCK.
- `boot.img`, `dtb.img`, `dtbo.img` parse back; all ten overlays apply to our DTB with `fdtoverlay`; each image fits its partition.
- The `Image` boots in QEMU `virt`, runs `/init` and asks for a `download` restart after 15 s.

**Not done:** nothing was flashed or run on the phone. A custom ROM will not boot on this kernel: display, storage in the DT, GPU, modem and the vendor HAL interfaces are missing.

**Exact next action:** owner test of `odin-test.tar` after backups, with `odin-restore.tar` ready.
