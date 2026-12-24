# Upstream Android Common Kernel source

> **Historical.** Superseded by decision D003: the base is upstream `linux-6.1.y`. See `research/SOURCES.md`.

The upstream kernel source is intentionally not vendored into this repository.

## Planned source

- Android kernel manifest: https://android.googlesource.com/kernel/manifest
- Manifest branch: `common-android14-6.1`
- Common kernel project branch: `android14-6.1`

The manifest branch and the checked-out common kernel project branch have different names. Keep both recorded.

## Official checkout procedure

Run this in a separate workspace, not inside this repository:

```sh
mkdir -p ~/kernel-work/ack-6.1
cd ~/kernel-work/ack-6.1
repo init -u https://android.googlesource.com/kernel/manifest -b common-android14-6.1
repo sync
```

After syncing, record:
- manifest revision;
- `common` project commit;
- `build/kernel` project commit;
- toolchain/Bazel versions;
- date of checkout.

Do not start a long download until available storage, RAM and network limits on the Android device have been checked.

## Why this base

Android Common Kernel contains Android-specific patches on top of upstream Linux. The `android14-6.1` branch is the planned 6.1 base. It is not a Samsung S10+ kernel and must be combined with verified device support.

Official documentation:
- https://source.android.com/docs/core/architecture/kernel/android-common
- https://source.android.com/docs/setup/reference/bazel-support
- https://source.android.com/docs/setup/build/building-kernels
