# Paper Lily — Stage 4.7 Controlled Regression Report
Date: 2026-12-17 (WIB) · Mode: evaluation only · No translation/file/config/module modification, no build/APK, no broader sweep

## 1. Executive Summary
Independent regression evaluation of the seven Stage 4.6 implemented entries against the Stage 4.5 baseline backup, plus all 15 protected positive controls. **Decision: A. ACCEPTED — REGRESSION TEST PASSED.** All seven match owner-approved wording exactly; full-tree diff vs baseline shows exactly 7 msgstr lines changed in 4 files and nothing else; all 15 positive controls are byte-unchanged (quality delta 0.0); no critical semantic error introduced; structural checks pass. Remaining items are documented taste/attribution uncertainties already adjudicated in Stages 4.5.5–4.5.6, not regressions. Runtime/in-game display was not tested in this stage (UNVERIFIED, see §16).

## 2. Documents and Baselines Reviewed
Stage 4.5.6 Final Owner Adjudication; Stage 4.5.6 Owner Decision Log (exact approved wording); Stage 4.5.5 Selective Final Refinement; Stage 4.6 Controlled Implementation Report; Stage 4.4 Controlled Implementation Plan; Stage 4.5 Candidate Extraction (positive-control register, baseline manifest) and Stage 4.5.1 verification. Baseline: `stage4_5-baseline/paper-lily-id-baseline-2026-12-16.zip` (144 entries), independently re-hashed this stage: SHA-256 `eadc7d64a63638eb9d76c0e2bfe0755147fa9fa3e2a46f260e80b72c670714fb` — matches Stage 4.5/4.6 records. Current tree: `translation-full-id/staged/` (144 files). Reported Stage 4.6 results were not assumed; every claim below was re-derived from the files.

## 3. Testing Methodology
(1) Byte-level comparison of every baseline-zip file against the current staged tree; unified line diff of differing files. (2) Exact string match of each implemented msgstr against the Stage 4.5.6 Owner Decision Log wording, with source–target pairing checked in-file. (3) Positive-control verification: presence in current tree + recorded SHA-256(EN+"\0"+ID) recomputation + absence from the baseline diff. (4) Structural checks: UTF-8 decode of all files, PO line syntax, entry/file counts, placeholder/control-code scan of changed lines. (5) Linguistic scoring (1–10, seven criteria) per entry against source, baseline wording, and Stage 4.5.1 corrected attribution/context; owner approval treated as authorization, not as a score input.

## 4. Seven Approved Entry Results
Verified facts (diff evidence, §14): exactly these 7 msgstr lines changed; each new wording equals the owner-approved wording character-for-character; each old wording is absent; msgid lines untouched.

| ID | File | EN source | Baseline ID | Implemented ID (= approved) | Match |
|---|---|---|---|---|---|
| PL45-V001 | events_Ch1_Forest_Lakeside_Tent_Interior.po | You shut the hell up. You're dead meat, jerk. | Kamu diam saja. Kamu sudah jadi tamat kamu, bajingan. | Diam kau. Habis kau, bajingan. | ✅ exact |
| PL45-V004 | events_Ch1_MK_B2F_Cages.po | (Joke's on you... I don't make friends.) | (Sayang sekali buatmu... aku tidak mencari teman.) | (Kena kau... aku memang nggak berteman.) | ✅ exact |
| PL45-V009 | events_Prologue_Club_Occult.po | Piss off, Kat. And give me that! | Pergi sana, Kat. Dan berikan itu padaku! | Minggat, Kat. Siniin itu! | ✅ exact |
| PL45-V011 | events_Ch1_Forest_Lakeside_Tent_Interior.po | ...Damn. That was pretty metal. | ...Sial. Itu tadi cukup metal. | ...Sial. Itu tadi lumayan metal. | ✅ exact |
| PL45-V012 | events_Ch1_Global.po | How... Why can't you just go away... | Bagaimana... Kenapa kamu nggak bisa pergi saja... | Kok... Kenapa kamu nggak pergi saja... | ✅ exact |
| PL45-S008 | events_Ch1_Global.po | This is the funniest shit that happened all week. | Ini hal terlucu yang terjadi sepanjang minggu. | Gila, ini kejadian paling kocak minggu ini. | ✅ exact |
| PL45-S010 | events_Prologue_Club_Occult.po | Don't mind Saki. She's not the bitch she pretends to be. | Jangan pedulikan Saki. Dia nggak semenyebalkan yang dia pura-purakan. | Jangan pedulikan Saki. Aslinya dia nggak sebrengsek itu, cuma pura-pura. | ✅ exact |

Speaker attribution (Stage 4.5.1 corrected, retained): V001 moth cluster (individual sibling uncertain), V004 Lacie internal, V009 Kat's peer/club context, V011–V012 scene context as adjudicated, S008 Sai (P1 profanity evidence recorded Stage 4.5.1), S010 speaker UNCERTAIN — no identity invented; wording kept neutral accordingly.

## 5. Individual Scoring Tables
Scale 1–10. Criteria: Sem(antic), Ctx, Idiom, Nat(uralness), Emo(tional/pragmatic), Voice, Info. Baseline column = overall judgement of the pre-change line for comparison (interpretation, not a prior-stage score).

| ID | Sem | Ctx | Idiom | Nat | Emo | Voice | Info | Mean | Baseline overall | Δ |
|---|---|---|---|---|---|---|---|---|---|---|
| V001 | 9.0 | 9.0 | 9.5 | 9.5 | 9.5 | 9.0 | 9.5 | 9.29 | ~3.5 (broken grammar) | +5.8 |
| V004 | 8.5 | 8.5 | 8.5 | 9.0 | 8.5 | 9.0 | 8.5 | 8.64 | ~6.0 | +2.6 |
| V009 | 9.0 | 9.0 | 9.0 | 9.0 | 9.5 | 8.5 | 9.0 | 9.00 | ~6.5 | +2.5 |
| V011 | 9.0 | 8.5 | 8.5 | 9.0 | 8.5 | 9.0 | 9.0 | 8.79 | ~7.5 | +1.3 |
| V012 | 8.5 | 9.0 | 8.5 | 9.0 | 9.5 | 9.0 | 8.5 | 8.86 | ~6.5 | +2.4 |
| S008 | 8.5 | 9.0 | 9.0 | 9.5 | 9.0 | 9.0 | 8.5 | 8.93 | ~6.5 | +2.4 |
| S010 | 9.0 | 9.0 | 8.5 | 9.0 | 8.5 | 8.5 | 9.0 | 8.79 | ~6.5 | +2.3 |

Notes (interpretation): V001 fixes a P0 broken-grammar line; "Habis kau" is the performative spoken threat. V004 "memang nggak berteman" preserves habitual disposition; "Kena kau" keeps dry irony without gloating. V009 "Minggat" restores dismissive force; faint colloquial edge is the known residual. V011 "lumayan" matches "pretty" degree without overshoot; delivery-dependent. V012 "Kok..." preserves confusion→plea progression. S008 "Gila," renders "shit" as amused intensifier, not insult. S010 restores degree + persona-vs-actual contrast. No score is 10: residual taste/attribution uncertainty (§16) is real and not hidden by approval.

## 6. Positive Control Results
All 15 controls (PL45-PC01–PC15, Stage 4.5 register, prior scores 8.5–9.67): present in current tree; **none appears in the baseline diff** — byte-identical to baseline, so quality delta = 0.0 for every control (criterion: no decrease >0.5 — PASS with margin). Recorded SHA-256(EN+"\0"+ID) recomputed and matched for PC01–PC14. PC15's recorded hash did not reproduce from the register's escaped `\n` representation (representation difference in the register text); its line is nevertheless proven unchanged by the byte-level diff, which is the stronger evidence. No control was reopened or rescored downward.

## 7. Semantic Accuracy Findings
No meaning loss or addition in any of the seven. Negation preserved (V004, V012, S010); no temporal shift; implied intention preserved (threat V001, dismissal+demand V009, reassurance S010). V004 habitual-vs-seeking distinction improved. No critical semantic error introduced.

## 8. Idiomatic Equivalence Findings
Calques removed: "sudah jadi tamat kamu" (V001), "Sayang sekali buatmu" for "Joke's on you" (V004), "cukup metal" degree calque (V011), "Bagaimana..." for fragmented "How..." (V012). Pragmatic equivalents used instead of lexical mapping (minggat, gila, kena kau). "Metal" slang retained, not flattened to "keren".

## 9. Indonesian Naturalness Findings
All seven pass the Native Speaker Test as spoken Indonesian: abrupt commands (V001, V009), dry internal aside (V004), understated reaction (V011), fragmented plea (V012), amused exclamation (S008), peer reassurance (S010). No source-syntax interference remains in these lines; formal drift ("tidak mencari", "berikan itu padaku") removed.

## 10. Emotional and Pragmatic Findings
Intensity matched, not inflated: V001 contempt/threat full force; V009 hostility restored without added swear noun; V011 admiration kept understated ("pretty" ≠ "banget"); V012 despair progression preserved with punctuation; S008 humour preserved; S010 softening-of-judgement preserved. Stronger wording was not rewarded where source is weaker (V011, S008).

## 11. Character Voice Findings
Consistent with Stage 4.5.1 corrected attributions and observed registers: moth-cluster aggression (V001), Lacie dry internal voice (V004), casual peer anger (V009), Sai casual humour (S008, consistent with recorded P1 evidence). S010 speaker UNCERTAIN — wording introduces no character-specific strengthening. No voice regression detected.

## 12. Profanity Calibration Findings
E/P separation honoured: V001 bajingan proportionate to E3/P2 source ("hell" + "jerk" + threat); V009 pragmatic profanity ("piss off") carried by dismissal verb, no unsupported swear added; V011 "Sial" matches mild "Damn"; S008 intensifier-"shit" rendered "Gila," — meaningful intensity preserved without lexical forcing; S010 "sebrengsek" matches "bitch" degree in peer register (softer "sejahat" remains the documented owner-ceiling alternative, not a defect). No unsupported addition, no meaningful erasure. Paper Lily mappings remain project-specific.

## 13. Structural Integrity Results
PASS: all 144 files decode as UTF-8; 143 .po files, PO msgid/msgstr line syntax intact; entry count unchanged (8,872 entries; 9,015 msgid lines incl. 143 headers); file count unchanged (144); changed lines contain no placeholders, escape sequences, or control codes before or after; whitespace/line-break structure unchanged (single-line msgstr replacements only); metadata/msgctxt untouched (diff shows msgstr lines only).

## 14. Baseline Comparison
Independently derived full-tree diff vs baseline zip: **exactly 4 files differ, exactly 7 msgstr lines changed** (7 removed / 7 added), listed in §4. Improvements: one P0 broken-grammar fix, six idiom/naturalness/intensity fixes. Regressions: none detected. Unchanged: 140 files byte-identical, including all protected material. New issues: none. Remaining uncertainties: §16.

## 15. Regression Findings
Acceptance criteria: (1) all seven match approved wording — PASS; (2) no unauthorized entries changed — PASS (diff = 7 lines); (3) all 15 positive controls unchanged — PASS; (4) no control quality decrease >0.5 — PASS (delta 0.0); (5) no critical semantic error introduced — PASS; (6) structural integrity — PASS; (7) no protected material modified — PASS (12 B incl. V026, 9 C, other 17 candidates byte-identical via diff); (8) no unrelated configuration changed — PASS within the staged tree (Master Prompt/Modules A–E/configuration are outside the diff scope and were not touched by this evaluation; their state is as recorded in Stage 4.6).

## 16. Unverified Items and Limitations
- UNVERIFIED: in-game runtime display, line width/wrap, and phone rendering of the seven lines (no build/run in this stage, per restrictions).
- UNVERIFIED: PC15 recorded-hash reproduction (register escape representation); unchanged status itself is verified by byte diff.
- Residual taste uncertainties (owner-adjudicated, not defects): V001 "Habis kau" preference; V009 "minggat" colloquial edge; V011 degree delivery-dependence; S008 "Gila" vs visible "Sialan"; S010 "sebrengsek" vs "sejahat" ceiling; S010/V001 individual-speaker uncertainty.
- Scope: 7 implemented lines + 15 controls only; no whole-corpus quality claim. Scores are evaluator judgement against source/context, not runtime evidence.

## 17. Overall Acceptance Decision
**A. ACCEPTED — REGRESSION TEST PASSED.** Evidence: exact approved-wording match (7/7), diff confined to the 7 authorized lines, positive controls byte-identical (delta 0.0), structural checks pass, mean scores 8.64–9.29 with every line improved over baseline and no criterion failed. Minor residual uncertainties are pre-documented owner choices, not regressions, so conditional acceptance is not required.

## 18. Recommendations for the Next Stage
Await owner authorization. Options, none started: (a) phone/runtime check of the seven lines in a future approved build (with staged logo 124% + credit restore, separate build approval); (b) adjudicate remaining 17 Stage 4.5.4 candidates and/or 12 B candidates incl. V026 under the same controlled process; (c) record Sai P1 evidence into Paper Lily configuration (separate authorization). No fixes are recommended from this stage.

---
STOP. Evaluation only: no translations edited, no .po/config/module/Master Prompt modified, no sweep, no APK/build, Stage 4.8 not started. Waiting explicit owner review and authorization.
