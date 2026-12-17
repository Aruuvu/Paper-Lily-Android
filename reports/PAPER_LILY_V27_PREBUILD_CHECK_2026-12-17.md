# Paper Lily 1.1.6 v27 — Pre-Build Double Check
Date: 2026-12-17 · No APK built. Baseline v2.6 verified: 9,479 entries,
380,285,192 B, SHA-256 3c9fd0f9…90c9b, package id.galatpro.paperlily,
versionName 2.6 / versionCode 17, targetSdk 34, resources.arsc STORED.

## Staged items
| # | Item | Verdict | Evidence |
|---|---|---|---|
| 1 | Note 1–3 proposed | PASS (apply at build) | Approved wording in remainder PART1; current lines located in staged ch1.po (e.g. line 74). Proposed NOT yet in .po — build must edit exactly 3 msgstr in ch1.po, then re-run QA (143 files / 8,872 entries / empty 0 / placeholder 0). Shorter lines fit paper (19/25/24 chars vs 36/30/28). |
| 2 | Credit "Translated by GALAT143" | PASS | Staged id.json valid JSON, only Credit changed, Name kept. |
| 3 | GALAT logo 143% | PASS | GalatScreen scene same size 1,717 B, 9 bytes differ from v2.6, SHA ef6770c0…ead9 matches notes. Same float-patch method phone-passed at 124%. |
| 4 | Ported By credits (all languages) | PASS with build-time step | Scene 33,041 B same size, 15 bytes differ, SHA e4ceec59…b28; composite leef_port.png 540×1080 SHA bca5bfc6…a5a; .import hash correct scheme. MUST generate .stex via real Godot 3.5.3 editor at build (editor present in hello-world-android/tools), verify GDST+WEBPRIFF 540×1080. Never hand-build stex (v2.0 black screen). Ship png+.import+stex+scene (3 new entries). |
| 5 | New game icon | PASS | 18 PNGs, every path exists in v2.6 and dimensions match exactly. resources.arsc unchanged, keep STORED+aligned. |
| 6 | Key prompts A/B/X/Y/D-pad | PASS | Captions JSON valid, exactly 12 lines differ from v2.6 entry, SHA 6e5a3980…9197; all xbone textures+.stex already in APK. Caveats: Classic profile must stay selected; footer icon scaling needs phone check. |
| 7 | Hold-to-repeat (look unchanged) | PASS with phone-check caveat | Diff vs v25 source is repeat logic only (A+D-pad, 400ms/100ms, stops on release/cancel/direction change; B/X/Y excluded); no layout/asset/opacity change. Compile-checked. Risk: Godot may ignore echo events (repeatCount>0) — decisive phone test hold A in dialogue + hold D-pad in menu; fallback down/up pulses. Dex rebuild via javac+d8 (both present), from pre-overlay base dex as before. |

## Technical / build pipeline
- Tools present: aapt2, apksigner, zipalign, d8 (android-sdk build-tools 34), JDK17, Godot 3.5.3 editor. PASS
- Signing: same kiki-release.keystore, installs over v2.6, saves carry. PASS
- resources.arsc: must stay STORED + 4-byte aligned (v1.1 lesson). PASS if build script keeps it.
- Entry delta expected: manifest, classes.dex, ch1.po, id.json, GalatScreen,
  CreditsScreen2, captions JSON, 18 icon PNGs replaced; +3 new (leef_port png/.import/stex) = 9,482 entries. No other entries may change; verify diff excl. signing.
- Protected: 29 undecided remainder items untouched (only Note 1–3 + already-approved 7 in payload); positive controls unchanged. PASS
- Rollback: v2.6 APK preserved; install-over only, never uninstall. PASS

## ⏳ One decision needed before build
Version tag "1.1.6 v27": current versionName is "2.6" (same-length manifest
patch). "1.1.6 v27" is longer, so manifest string-pool must be rebuilt
(proven method from v2.0 package rename, aapt2-verify after). versionCode
must increase: 17 → 18. Confirm: versionName exactly "1.1.6 v27",
versionCode 18, file PaperLily-1.1.6-v27.apk?

## Overall
PASS — ready to build once version-tag format confirmed. Phone-check list
after build: logo 143%, note fits paper, Ported By block fully visible in
credits scroll, icon on launcher, key prompt footer not clipped,
hold-repeat actually repeats, install-over saves intact.
