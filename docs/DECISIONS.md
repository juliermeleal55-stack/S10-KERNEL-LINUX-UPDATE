# Engineering decisions

## D001 — target device

**Decision:** target only Samsung Galaxy S10+ SM-G975F, codename `beyond2lte`, Exynos 9820.

**Reason:** avoid mixing device trees and hardware variants before the first target boots.

## D002 — Android kernel base

**Decision:** keep Android Common Kernel `android14-6.1`, obtained through manifest branch `common-android14-6.1`, as the candidate base for the Linux 6.1 project.

**Reason:** Android's published compatibility matrix lists `android14-6.1` as supported on Android 16. This preserves the Linux 6.1 target without requiring a move to 6.12 solely because the userspace is Android 16.

**Caveats:**
- The published compatibility applies to the relevant GKI/KMI model; it does not make Samsung's legacy 4.14 vendor modules compatible with this kernel.
- ACK is generic and does not provide S10+ board support or Exynos 9820 drivers automatically.
- The exact One UI 9.5 vendor interface and required kernel features still need to be inventoried before this base is finalized.

**Status:** candidate retained; device/vendor compatibility remains unverified.

## D003 — source storage

**Decision:** keep the full ACK checkout outside this small integration repository.

**Reason:** upstream source and build outputs are large. This repository tracks device-specific work, notes, configs and patches.

## D004 — no guessed hardware data

**Decision:** do not add placeholder DTS values, GPIOs, regulators, clocks, pinctrl settings or fake defconfigs.

**Reason:** incorrect hardware descriptions can prevent boot or break hardware functionality.
