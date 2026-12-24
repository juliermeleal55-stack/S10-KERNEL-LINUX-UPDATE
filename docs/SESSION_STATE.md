# Session state

## Current scope
Develop a Linux 6.1 kernel for Samsung Galaxy S10+ SM-G975F (beyond2lte), Exynos 9820, ARM64.

Out of scope until the kernel phase is complete: Android userspace, One UI, ROM development/porting, TWRP/recovery integration, and userspace bug fixing.

## Confirmed decisions
- Target device: SM-G975F / beyond2lte / Exynos 9820 only.
- Kernel target: Linux 6.1 LTS.
- Selected clean source base: upstream stable repository https://github.com/gregkh/linux, branch `linux-6.1.y`.
- The branch Makefile reported Linux 6.1.196 during this audit; record the exact commit SHA when a source checkout is obtained.
- ExtremeXT 4.14.113 is a hardware/driver/config reference only, not the source base.
- S10Plus_Linux is a device mainline reference; its documented source pin is newer than 6.1 and is not a drop-in tree.
- Use evidence-based layered configuration; no guessed defconfig or hardware values.
- Keep full kernel checkout outside the integration repository.
- User works from Android phone; do not rely on GitHub Actions for compilation.

## Initial 6.1 source audit
Checked upstream `gregkh/linux` branch `linux-6.1.y` and ACK `aosp-mirror/kernel_common` branch `android14-6.1`.
Both lack:
- `arch/arm64/boot/dts/exynos/exynos9820.dtsi`
- `arch/arm64/boot/dts/exynos/exynos9820-beyond2lte.dts`
- Exynos 9820 DTB entry in the Exynos DTS Makefile
- Exynos 9820-specific entries in the inspected Samsung clock and SoC Makefiles

The generic ARM64 and Samsung/Exynos infrastructure exists in part, but a full subsystem audit is still required. This does not prove all Exynos 9820 drivers are absent.

## Main problems identified
1. No SoC-level Exynos 9820 device-tree description in the selected 6.1 tree.
2. No board-level beyond2lte device-tree description.
3. No DTB build integration for this device.
4. No 9820-specific clock-controller integration found in the inspected Samsung clock Makefile.
5. No 9820-specific SoC integration found in the inspected Samsung SoC Makefile.
6. All device-critical subsystems remain unaudited: CPU/idle/frequency, PMU/power domains, regulators, pinctrl, UFS, display, GPU, USB, Wi-Fi/BT, audio, camera, sensors, charging and thermal.

## Documentation changed this session
- `docs/DECISIONS.md`: selected upstream Linux 6.1.y and recorded initial gaps.
- `docs/COMPATIBILITY.md`: recorded observed source gaps and unverified subsystems.
- `docs/PORTING_PLAN.md`: updated milestones and gates.
- `build/README.md`: removed the incorrect assumption that ACK/Kleaf is the selected build base.
- `device/samsung/beyond2lte/config/README.md`: config must follow actual upstream 6.1 Kconfig and verified drivers.

No kernel source code, DTS, defconfig or drivers were modified.

## Exact next action
Obtain or inspect the selected upstream Linux 6.1.y source snapshot and record its exact commit. Then audit the mainline S10+ reference and Samsung 4.14.113 tree subsystem by subsystem, beginning with SoC boot foundations: CPU topology, PSCI/GIC/timer, memory map, clocks, PMU and pinctrl. Do not write DTS values until cross-checked against reliable device sources.

## Session close checklist
At the end of each work session, update this file with completed work, changed files, decisions, unresolved conflicts and the exact next action.
