# PAPER LILY — STAGE 4.8.1 RUNTIME VALIDATION PLAN

Date: 2026-12-17 (WIB) · Mode: **PLANNING ONLY** · Status: planning completed, awaiting explicit owner authorization before building or modifying anything.

References: Stage 4.5.6 Final Owner Adjudication + Owner Decision Log; Stage 4.6 Controlled Implementation Report; Stage 4.7 Controlled Regression Report (**A. ACCEPTED — REGRESSION TEST PASSED**).

---

## 1. Objective and scope

Verify the actual in-game presentation of the seven owner-approved, implemented Indonesian lines — dialogue-box boundaries, text wrapping, line breaks, character display, punctuation rendering, dialogue timing, text overflow, screen compatibility, visual consistency, functional integrity.

| ID | File | Implemented Indonesian (exact) | Length vs EN |
|---|---|---|---|
| PL45-V001 | events_Ch1_Forest_Lakeside_Tent_Interior.po | Diam kau. Habis kau, bajingan. | shorter |
| PL45-V004 | events_Ch1_MK_B2F_Cages.po | (Kena kau... aku memang nggak berteman.) | similar |
| PL45-V009 | events_Prologue_Club_Occult.po | Minggat, Kat. Siniin itu! | shorter |
| PL45-V011 | events_Ch1_Forest_Lakeside_Tent_Interior.po | ...Sial. Itu tadi lumayan metal. | similar |
| PL45-V012 | events_Ch1_Global.po | Kok... Kenapa kamu nggak pergi saja... | similar |
| PL45-S008 | events_Ch1_Global.po | Gila, ini kejadian paling kocak minggu ini. | similar |
| PL45-S010 | events_Prologue_Club_Occult.po | Jangan pedulikan Saki. Aslinya dia nggak sebrengsek itu, cuma pura-pura. | **longest — highest wrap risk** |

None of the seven contains placeholders, BBCode, or control codes (verified Stage 4.7), so runtime risk is presentational, not structural. S010 is the only line materially longer than typical single-box dialogue and is the priority visual check.

**Out of scope:** any wording change, dialogue-box/font/UI change, fix application, Master Prompt / Modules A–E, broader translation QA. A defect found here is documented and reported, never fixed in this stage.

## 2. Can an existing build be reused? — No

- Latest delivered build **v2.5** (`PaperLily-v2.5.apk`, 380,141,832 B, SHA-256 `8fa6e2b5…f2d2`, package `id.galatpro.paperlily`, version 2.5/code 16) contains Bahasa Indonesia as a **visible no-op** (empty msgstr, English fallback). It cannot display any of the seven lines.
- Therefore runtime validation requires **one new build** (proposed v2.6) wiring the staged translation tree. This needs separate explicit owner build authorization per standing project rules — this plan does not grant it.

## 3. Exact build requirements (for the future authorized build)

1. **Base:** v2.5 proven tree/shell (Godot 3.5.3 Mono, VND-exact balanced pad, no LB/RB, version line `v1.1.6 © Leef 6010 (2024)`, pad-after-logo timing). No shell changes.
2. **Translation payload:** staged tree `translation-full-id/staged/` — 143 `.po` files (8,872 entries, including the 7 Stage 4.6 lines) + `id.json` with Credit restored to `"GALAT143"` (owner correction 2026-12-16; v2.5 still has empty Credit). Payload verified against Stage 4.5 baseline manifest: exactly the 4 known files differ, exactly 7 msgstr lines.
3. **Version bump:** versionName 2.6 / versionCode 17, same package `id.galatpro.paperlily` and same signing key, so it installs over v2.5 and saves carry over.
4. **Packaging invariants (learned the hard way, must re-verify):** `resources.arsc` STORED + 4-byte aligned (compressed arsc = "App not installed" on targetSdk ≥30); targetSdk 34; apksigner v1+v2+v3 verify; entry count and size recorded; SHA-256 published in build report.
5. **⏳ Owner decision — bundle or isolate the GALAT logo 124%?** Staged source-only in `boot-test/v26/` (display-box enlargement, preview approved, on-device unproven). Options:
   - **A (recommended for validation purity):** v2.6 = translation + Credit only; logo 124% in a later build. One variable at a time — the v1.7 crash lesson.
   - **B:** v2.6 = translation + Credit + logo 124% (the previously intended v2.6 contents). Fewer builds; if boot misbehaves, cause is ambiguous between payload and scene patch.
6. **Pre-build gate:** re-run structural QA on payload (parse 143 .po, 8,872 entries, placeholder/empty = 0, 7 lines exact, 15 positive controls byte-identical) and record hashes before packaging. No build if any check fails — report instead.

## 4. Files and tools required

- Staged translation tree + `id.json`; Stage 4.5 baseline backup (`stage4_5-baseline/paper-lily-id-baseline-2026-12-16.zip`, SHA-256 `eadc7d64…714fb`) + `SHA256_MANIFEST.txt` (rollback reference).
- v2.5 APK + its build tree/scripts (`boot-test/`), signing keystore (password never printed), JDK 17 at `~/workspace/jdk-17/bin/java` (not on PATH — prefix PATH for sign/align scripts).
- Owner's Android phone (the only runtime target; 2048×921-class display, pillarboxed 640×360 game canvas), screenshot + screen-record capability, Android "Show taps" optional for tap-evidence video.
- Evidence folder (to be created only after authorization): `paper-lily/runtime-validation-4_8/` for screenshots, video, and the results log.

## 5. Backup and rollback

- **Before build:** snapshot current staged tree hash set; keep v2.5 APK untouched as the known-good install.
- **Rollback path 1 (device):** reinstall v2.5 over v2.6 (same package/key; versionCode downgrade may require uninstall first — saves then at risk, so export/keep save backup if the game exposes it; note this explicitly to owner before install).
- **Rollback path 2 (source):** restore staged tree from Stage 4.5 baseline zip + re-apply Stage 4.6 seven lines from the implementation report (exact wording recorded there and in §1 above).
- No baseline, backup, manifest, or positive control is modified at any point.

## 6. Reproducible runtime test procedure

**Setup (once):** install v2.6 over v2.5 → confirm boot order Leef → GALAT143 → Title, pad appears only after logo → Settings → Language → select **Bahasa Indonesia - by GALAT143** → confirm title credit shows GALAT143 and menu text is Indonesian (proves payload live; in v2.5 this was a no-op).

**Per line (all seven):** navigate to the scene, advance dialogue to the target line, wait for typewriter completion, screenshot; then advance once more and screenshot the following line (proves no stuck/overflow state). Record: line ID, screenshot filename, pass/fail per §7, any anomaly verbatim.

**Reachability plan (honest effort note):**
- **Prologue Club Occult (V009, S010):** early game, reachable in a fresh New Game within the opening segment — test first.
- **Ch1 Global (V012, S008):** context-dependent; exact trigger scenes to be confirmed from surrounding `.po` context before the session so no aimless play. ⏳ May need a save near the trigger.
- **Ch1 Forest Lakeside Tent Interior (V001, V011)** and **MK B2F Cages (V004):** mid/late Chapter 1 locations; reaching them legitimately may take substantial playtime. Options for owner: (a) play through (also serves as general translation phone-check), (b) supply/use an existing save near those points if available, (c) defer those lines' runtime check and mark UNVERIFIED rather than claim coverage. **No save-editing/debug shortcuts without explicit owner approval** (Debug Room was deliberately removed from the menu).

**Timing check:** screen-record at least one short line (V009) and the longest (S010) from first character to completion; confirm typewriter speed feels consistent with neighbouring lines and the advance prompt appears only after completion. Ellipses lines (V004, V011, V012) checked for pause rendering — `...` must display as three dots, not collapse or clip.

**Screen compatibility:** test on owner's phone in landscape as-is (pillarboxed); rotate/background-resume once mid-dialogue; confirm pad does not cover dialogue text and text stays inside the box at the phone's native resolution. No other devices in scope unless owner asks.

## 7. Visual acceptance criteria (per line)

PASS requires all of:
1. Exact approved wording displayed, character-for-character (incl. punctuation, parentheses in V004, leading `...` in V011).
2. Text fully inside dialogue-box boundaries; no clipping at any edge, no overflow into pad/UI.
3. Wrapping breaks at word boundaries; no orphan single character, no mid-word break, line count ≤ box capacity with the advance indicator visible.
4. No missing-glyph boxes/tofu; apostrophe-free Indonesian renders in the game font.
5. Nameplate/speaker presentation unchanged vs neighbouring lines; visual style consistent.
6. Dialogue advances normally to the next line; no freeze, crash, or repeated line.
7. Typewriter/timing indistinguishable in behaviour from adjacent unmodified lines.

Any failure = documented defect with screenshot evidence; **no fix applied** — reported for separate owner decision (wording vs box/font vs accept).

## 8. Technical risks

| Risk | Likelihood / impact | Mitigation in plan |
|---|---|---|
| S010 wraps to an extra line / clips | Medium / low | Priority screenshot; criteria §7.2–7.3 |
| Translation payload wiring error (wrong path/locale) → English fallback | Low / high (invalidates session) | Menu-language proof step before line tests; pre-build hash gate §3.6 |
| Bundled logo-124% scene patch misbehaves at boot | Low / medium | Option A isolation recommended §3.5 |
| Late-game lines unreachable in session | High for V001/V004/V011 / medium | Reachability options §6; UNVERIFIED marking, never claimed |
| Install-over fails / save loss on rollback | Low / medium | Same package+key; save-risk warning §5 |
| Phone-specific rendering differs from other devices | Unknown / low | Scope stated as owner's device only |
| Dialogue width generally (15 segments >1.5× EN growth noted in audit) | Medium / low | Out of scope here; playthrough option (a) would surface it — flag, don't fix |

## 9. Evidence collection

- One screenshot per line at full typewriter completion + one of the following line (14 images minimum), named `PL45-<ID>_01.png` / `_02.png`, unedited, native resolution.
- Screen recordings for V009 + S010 timing.
- Results log `RUNTIME_VALIDATION_RESULTS.md`: per-line PASS/FAIL/UNVERIFIED against §7, build SHA-256, device, date, language setting proof screenshot.
- Evidence stored under `paper-lily/runtime-validation-4_8/`; summary + key screenshots delivered to owner.

## 10. Failure reporting

- Stop-on-crash: if the build crashes/freezes (v1.7 precedent), stop testing, record exact point + screenshot/video, force-stop guidance, report before any retry. No improvised rebuild.
- Per-line failure: candidate ID, expected wording, observed rendering (screenshot), criterion violated, severity (cosmetic / readability / functional), recommended next step — owner decides; nothing changed.
- UNVERIFIED is a valid, explicit outcome for unreachable lines; it is never reported as PASS.

## 11. Decisions requiring owner authorization ⏳

1. Authorize building v2.6 at all (separate from this plan).
2. Bundle logo 124% (Option B) or isolate (Option A, recommended).
3. Reachability route for late lines: playthrough / existing save / defer as UNVERIFIED.
4. Accept save-risk note for install-over/rollback, or request save backup attempt first.

## 12. Final status

**Planning completed.** No APK built, no project/translation/UI/font files modified, no fixes applied, Master Prompt and Modules A–E untouched. Waiting for explicit owner authorization before building or modifying anything.
