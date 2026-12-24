# Engineering decisions

## D001 — target device

**Decision:** target only Samsung Galaxy S10+ SM-G975F, codename `beyond2lte`, Exynos 9820.

**Reason:** avoid mixing device trees and hardware variants before the first target boots.

## D002 — Android kernel base

**Decision:** investigate Android Common Kernel `android14-6.1`, obtained through manifest branch `common-android14-6.1`.

**Reason:** use an Android-maintained 6.1 base rather than trying to turn a Samsung 4.14 tree into a 6.1 tree by changing version strings.

**Caveat:** ACK is generic. It does not provide S10+ board support or Samsung proprietary drivers automatically.

## D003 — source storage

**Decision:** keep the full ACK checkout outside this small integration repository.

**Reason:** upstream source and build outputs are large. This repository tracks device-specific work, notes, configs and patches.

## D004 — no guessed hardware data

**Decision:** do not add placeholder DTS values, GPIOs, regulators, clocks, pinctrl settings or fake defconfigs.

**Reason:** incorrect hardware descriptions can prevent boot or break hardware functionality.
