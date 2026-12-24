# Patch queue

Keep device-port changes as small, reviewable patches.

## Rules

- One logical change per patch.
- Include source provenance and license information.
- State the ACK base commit to which the patch applies.
- Explain why the patch is needed and what subsystem it changes.
- Include build/test results, or clearly state that it is untested.
- Do not add generated binaries or entire copied driver trees without checking licensing and dependencies.

Suggested naming:
`0001-arm64-dts-exynos-add-beyond2lte-board.patch`

The example name is a future placeholder, not an existing patch.
