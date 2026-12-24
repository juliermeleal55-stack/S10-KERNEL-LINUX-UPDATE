# Build system

The planned base is ACK `android14-6.1`. The Android build-system reference lists Kleaf/Bazel support for this branch; the legacy `build/build.sh` path is not the supported build method for Android 14-and-newer common kernel branches.

Do not add a device build target until the upstream checkout has been inspected.

Future work:
- identify the correct ARM64 Kleaf target;
- add the smallest device-specific build definition;
- define required DTB/DTBO outputs;
- define module build and installation rules;
- make output reproducible and record tool versions.

References:
- https://source.android.com/docs/setup/reference/bazel-support
- https://source.android.com/docs/setup/build/building-kernels
