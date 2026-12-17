# Paper Lily v2.6 Build Report — Stage 4.8.1 Option B

Date: 2026-12-17 WIB · Owner authorization: one controlled v2.6 build, Option B only. **APK built, NOT installed.** Personal/research only, do not distribute.

## Contents (Option B)
- Full staged Indonesian translation: 143 `.po`, 8,872 entries, including the 7 Stage 4.6 owner-approved lines (each verified present exactly once, exact wording).
- `id.json`: Name "Bahasa Indonesia - by GALAT143", Credit restored "GALAT143".
- GALAT logo 124%: staged GalatScreen display-box enlargement (135→176.21px, uncropped), file SHA-256 `fe229ee6d70ab41be131087422d92443c05fd15e26c1c8e98963e6c2af33c275`, matching staged notes. On-device unproven.
- No dialogue-box, font, UI, Master Prompt, or Module A–E changes. Base = v2.5 proven shell (balanced VND pad, version line, pad-after-logo).

## Pre-build structural QA gate — PASS
- 143 `.po` parse, 8,872 entries, empty msgstr 0, placeholder mismatches 0.
- 7 approved lines exact, once each.
- Staged tree vs Stage 4.5 baseline backup: exactly 4 files differ (the Stage 4.6 files) — 15 positive controls and all protected material byte-identical.
- Logo scene hash matches staged record; manifest package asserted `id.galatpro.paperlily`.

## APK
- File: `boot-test/build/PaperLily-v2.6.apk`
- Package `id.galatpro.paperlily`, versionName 2.6 / versionCode 17, targetSdk 34, minSdk 19, arm64-v8a (inherited from v2.5 shell).
- Size: 380,285,192 bytes · Entries: 9,479 (same as v2.5, no dupes)
- SHA-256: `3c9fd0f9ca81290c303b456034606a3f3f9c74f297f4c2c15a06bc248ba90c9b`
- Signing: apksigner verify — v1 true, v2 true, v3 true, 1 signer, same keystore as v2.5 (installs over v2.5).
- `resources.arsc`: STORED (compress_type 0), zipalign `-p` check OK.
- Entry diff vs v2.5 excl. signing: exactly 146 = manifest + id.json + GalatScreen + 143 `.po`. Payload in APK byte-identical to staged tree (0 mismatches).
- Build errors/warnings: none. Unsigned/aligned intermediates removed; v2.5 APK preserved untouched (SHA-256 `8fa6e2b5…f2d2`).
- Build script: `boot-test/v26/build_v26.py`.

## Save protection (investigation, before any install)
- Saves live in the app's internal storage (`user://`, incl. `engine.cfg` language choice). Installing v2.6 **over** v2.5 (same package + same signing key, higher versionCode) preserves app data — saves carry over, as in every v2.x update so far.
- No in-game save export is known; without root/debug access there is no direct file backup route from the phone. **Unresolved risk:** uninstalling, or downgrading back to v2.5 (versionCode 16 < 17, Android may force uninstall first), would delete saves. Do not uninstall v2.5; install-over only.
- Runtime plan per owner: Prologue lines first, existing legitimate save if available, no save editing, no Debug Room/shortcuts, unreachable lines marked UNVERIFIED.

## Status
Build complete and verified structurally. **Not installed, runtime not tested.** STOP — waiting explicit owner authorization before installation and runtime testing.
