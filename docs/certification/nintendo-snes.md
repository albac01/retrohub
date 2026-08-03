# Nintendo - Super Nintendo Entertainment System (SNES)

## Status

Core Certified

System Certification In Progress

---

## Core Information

| Field | Value |
|-------|-------|
| RetroArch | 1.22.2 |
| Core | Snes9x |
| Version | 1.63 (185488c) |

---

## Platforms

| Platform | Status |
|----------|--------|
| Windows | Core verified |
| macOS | Core verified |
| Android | Core verified |

---

## BIOS

Not required.

---

## Extensions

- .sfc
- .smc
- .zip

---

## Functional Tests

### ROM Loading (Local Runtime)

Partially validated: Android manual execution succeeded after cable copy from RetroLibrary.

### Save Compatibility

Validated in Windows <-> macOS scenario (shared RetroLibrary test).

Additionally validated on Android by loading Save files copied from RetroLibrary via cable.

### Save State Compatibility

Validated in Windows <-> macOS scenario (shared RetroLibrary test).

Additionally validated on Android by loading Save State files copied from RetroLibrary via cable.

### Cross-platform Windows <-> Android

Pending

### Cross-platform Windows <-> macOS

Validated

### Cross-platform macOS <-> Android

Pending

---

## Observations

Core certification is complete in RetroHub.

Validated:
- RetroArch 1.22.2
- Snes9x 1.63 (185488c)
- Windows
- macOS
- Android

Important discovery (2026-07-25):
- Saves and Save States were compatible between Windows and macOS when using identical RetroArch/core/ROM.
- Direct ROM execution from shared RetroLibrary introduced noticeable latency and is not suitable as runtime model.
- Android successfully executed Super Mario World using ROM, Save and Save State files manually copied by cable from RetroLibrary.
- This confirms file compatibility and functional feasibility for library-derived assets on Android.

Architecture decision:
- RetroLibrary remains the source of truth.
- RetroHub synchronizes to a local runtime per device.
- RetroArch executes ROMs locally on each platform.