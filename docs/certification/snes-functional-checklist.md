# SNES Functional Certification Checklist

## Purpose

Operational checklist to complete SNES functional certification in RetroHub.

## Scope

- System: Nintendo - SNES
- Core: Snes9x 1.63 (185488c)
- RetroArch: 1.22.2
- Platforms: Windows, macOS, Android

---

## Test Matrix

| ID | Test | Windows | macOS | Android | Status | Evidence |
|----|------|---------|-------|---------|--------|----------|
| F-001 | Local ROM loading | ⏳ | ⏳ | ✅ | Partial | 2026-07-25 manual cable copy from RetroLibrary |
| F-002 | Save creation after local run | ⏳ | ⏳ | ⏳ | Pending | |
| F-003 | Save loading after restart | ⏳ | ⏳ | ✅ | Partial | 2026-07-25 manual cable copy from RetroLibrary |
| F-004 | Save State creation after local run | ⏳ | ⏳ | ⏳ | Pending | |
| F-005 | Save State loading after restart | ⏳ | ⏳ | ✅ | Partial | 2026-07-25 manual cable copy from RetroLibrary |
| F-006 | Cross-platform Save Windows <-> macOS | ✅ | ✅ | N/A | Validated | 2026-07-25 validation |
| F-007 | Cross-platform Save State Windows <-> macOS | ✅ | ✅ | N/A | Validated | 2026-07-25 validation |
| F-008 | Cross-platform Save Windows <-> Android | ⏳ | N/A | ⏳ | Pending | |
| F-009 | Cross-platform Save State Windows <-> Android | ⏳ | N/A | ⏳ | Pending | |
| F-010 | Cross-platform Save macOS <-> Android | N/A | ⏳ | ⏳ | Pending | |
| F-011 | Cross-platform Save State macOS <-> Android | N/A | ⏳ | ⏳ | Pending | |
| F-012 | Library file compatibility on Android (ROM/Save/State) | N/A | N/A | ✅ | Validated | 2026-07-25 manual transfer by cable |

---

## Execution Protocol

For every test case:

1. Use identical ROM file across platforms.
2. Confirm identical core and RetroArch versions before launching.
3. Execute ROM from local runtime only.
4. Record result and evidence immediately.
5. If a failure appears, register probable root cause and retry steps.

---

## Evidence Template

Use this block for each executed test:

- Test ID:
- Date:
- Platform(s):
- ROM:
- Core version:
- RetroArch version:
- Result: Pass / Fail
- Notes:

---

## Exit Criteria

SNES can be marked as functionally certified when:

- All local runtime tests are completed on Windows, macOS and Android.
- All cross-platform save/save state tests are completed.
- No blocking compatibility issue remains open.
- Manifest and SNES certification document are updated.
