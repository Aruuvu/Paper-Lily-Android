# Paper Lily Stage 4.2 — Profanity Calibration Verification & Refinement

Date: 2026-12-16. Mode: evidence-based verification only. Approved direction: Option 3 — character-differentiated profanity ceiling. No translated files, Modules A–E, or Master Prompt modified. No sweep, calibration implementation, or correction applied.

## 1. Executive Summary

Stage 4.1's core direction is supported: profanity is concentrated in a few habitual voices, protagonists use a mild band, and identical source intensity is rendered inconsistently. However, Stage 4.1 overstated several ceilings as if absence of profanity proved a Level 0 limit, and it merged emotional intensity with profanity intensity.

Refined conclusion: use **observed ranges**, not absolute ceilings, and score every line on two independent axes: emotional intensity and profanity intensity. Cluster-level calibration for the moth siblings and prisoner is reliable; individual sibling, Juli, and some Global attributions remain uncertain and must not drive implementation. Sai, Kett, Rune, Miss Knives, Hiro, Iris, Juli, Kaya, Alba individually, Red, Glen, and Spider do not have enough attributable profanity evidence for strict ceilings.

## 2. Stage 4.1 Findings Reassessment

Supported: 64 marker hits concentrated in moth tent, Red B1F prisoner, and Prologue occult club; `bitch` rendered brengsek once and menyebalkan twice; dropped profanity in casual lines; caps+kau threat lines and Lacie/Kat apa-apaan band are positive controls.

Needs refinement:
- “Ceiling 0” for Sai/Kett is unsupported as an absolute; correct label is no observed profanity / insufficient evidence for a strict ceiling.
- Level 3 in Stage 4.1 mixed caps, threats, panic, and vulgarity. Caps alone do not prove profanity level.
- Saki attribution for Club_Occult:674/780 is high confidence from the girl1/key/notebook event chain, not confirmed by explicit speaker metadata on those exact entries.
- Prisoner attribution in Red B1F is high confidence from event_prisoner context and alternating Lacie lines; Rune is not evidenced as speaker of those strong lines.
- Juli attribution for Club_Occult:285 remains uncertain: neighbouring lines establish Juli/Saki/Kaya introduction, but no msgctxt on the line and multiple peers are present.

## 3. Speaker Attribution Verification

| Case | Evidence | Classification |
|---|---|---|
| Moth siblings individual lines, Tent_Interior:68,224 etc. | Scene cluster clear; exact sibling not encoded; neighbouring lines show sibling bickering and Lacie reaction | Cluster CONFIRMED; individual UNCERTAIN |
| Prisoner Red_B1F:67,209,473,531 | event_prisoner msgctxt nearby, Lacie alternation, “Hey girlie”, curse discussion, Red contempt continuity | HIGH CONFIDENCE prisoner; not Rune |
| Rune strong profanity | No attributable strong line found in Red B1F chain | UNATTRIBUTABLE / insufficient |
| Club_Occult:285 about Saki | Juli introduces group at 261, peers present, no speaker msgctxt | UNCERTAIN (Juli possible, not confirmed) |
| Club_Occult:674,780 | item_key_on_girl1 / notebook chain, key owner conflict, Saki established antagonist in scene | HIGH CONFIDENCE Saki |
| Global.po tent/forum lines | File aggregates many scenes; some context recoverable, speaker often absent | Mixed: cluster HIGH where scene known, otherwise UNCERTAIN/UNATTRIBUTABLE |
| Lacie/Kat mild lines | Protagonist scenes and internal monologue context | HIGH CONFIDENCE for representative band, not every Global line |

Implementation rule proposed: confirmed/high-confidence lines may be calibrated by character; uncertain lines only by scene register; unattributable lines flagged ⏳ and excluded from ceiling evidence.

## 4. Emotional vs Profanity Intensity

Two independent axes:

- Emotional intensity E0–E3: calm, annoyed, angry/frightened, panic/desperate/threatening.
- Profanity intensity P0–P3: non-profane/mild, casual profanity, direct insult/contempt, strong vulgar outburst.

Examples: “GET THE HELL OUT!!!” is E3/P1; “You're a real bitch Kat” is E2/P2; “What. The. FUCK.” is E3/P3; “Red's being a little bitch about it” is E1–E2/P2, so softening to menyebalkan loses contempt despite low emotion; Lacie panic can be E3/P0–P1 and must not be “fixed” by adding vulgarity.

## 5. Character Ceiling Validation

Observed normal behaviour, observed profanity, observed outbursts, supported range, exceptional range, and unknown behaviour are separated in Section 7. Absence in scan is recorded as “none observed”, never as proof of impossibility. Strict avoidance lists from Stage 4.1 are downgraded to strategies unless repeated evidence supports them.

## 6. Revised Profanity Intensity Ladder

- P0 Non-profane/mild: apa-apaan, astaga, ya ampun, sial as filler, descriptive contempt. Function: surprise/annoyance without vulgarity.
- P1 Casual profanity: sial, sialan, benda sialan, omong kosong only where contempt is genuinely low. Function: punctuation/intensifier, not directed personal attack.
- P2 Direct insult/contempt: brengsek, bajingan, dasar + insult, kau-shift where relationship supports it. Choice depends on voice: brengsek is established for Saki peer insult; bajingan is established for prisoner/moth contempt. Neither is a universal one-to-one equivalent of bitch/asshole/jerk.
- P3 Strong profanity/extreme verbal intensity: source FUCK-tier or equivalent vulgar peak plus context. Caps/threats raise emotional intensity, not automatically P level. Current SIALAN caps is P1–P2 wording at E3 presentation, one band softer in vulgarity.

Evaluate equivalents by meaning, pragmatic force, voice, relationship, emotion, and naturalness together; no word always equals one level.

## 7. Revised Character Calibration Table

| Character/cluster | Attribution confidence | Normal profanity range observed | Anger range observed | Exceptional | Evidence | ID strategy | Limitations |
|---|---|---|---|---|---|---|---|
| Moth siblings cluster | Cluster confirmed; individual uncertain | P1–P2 | P2–P3 | FUCK line P3 | Tent exterior/interior, Global tent lines | sialan, bajingan, kau+caps for threats | Do not split siblings |
| Prisoner Red B1F | High | P1–P2 | P2 observed | Unknown | Red_B1F:67,209,473,531 | bajingan band, gruff syntax | No P3 evidence; unknown ≠ impossible |
| Saki | High for key/notebook lines | P1–P2 | P2, panic E3/P1 | Caps panic | Club_Occult:674,780,877,917 | brengsek anchor for her peer insult | Exact speaker metadata absent |
| Lacie | High representative | P0–P1 | P0–P1 observed | Unknown | apa-apaan/sial band | Preserve rarity; emotion via fragmentation | No strict ceiling proven |
| Kat | High representative | P0–P1 | P0–P1 observed | Unknown | Prologue mild band | Dry sarcasm, mild exclamation | Receives stronger insults than she uses in evidence |
| Rune | Insufficient for profanity | None observed strong | Unknown | Unknown | Playful/Nona Lacie voice | No calibration beyond source | INSUFFICIENT EVIDENCE |
| Sai | Insufficient for ceiling | None observed | Unknown | Unknown | Controlled/teasing register | Preserve restraint | INSUFFICIENT EVIDENCE for Level 0 absolute |
| Kett | Insufficient for ceiling | None observed | Unknown | Unknown | Formal saya/Anda | Preserve formality | INSUFFICIENT EVIDENCE |
| Miss Knives/Wisteria | Insufficient/mixed | P0–P1 literal curse | E high, P low | BURN IN HELL literal | MK_Wisteria:471 | Polite menace, literal neraka | Do not treat curse as casual profanity |
| Hiro/Iris/Juli/Kaya/Alba individual/Red/Glen/Spider | Insufficient/uncertain | — | — | — | No attributable set | — | INSUFFICIENT EVIDENCE |

## 8. Unresolved Issues

- Juli speaker at Club_Occult:285.
- Individual moth sibling ownership.
- FUCK-tier Indonesian convention.
- Brengsek vs bajingan anchor scope.
- Whether uncertain lines are excluded from any future sweep or reviewed scene-by-scene.
- Overuse prevention: calibrate to source P level and character observed range; never add profanity to raise emotion alone; audit frequency per character after any approved sweep.

## 9. Final Recommendations

1. Adopt two-axis E/P scoring and observed-range language.
2. Keep Option 3, but only for confirmed/high-confidence clusters: moth siblings, prisoner, Saki, and mild protagonist band.
3. Mark all other ceilings INSUFFICIENT EVIDENCE until attributable lines are verified.
4. Recommendation on FUCK-tier: either explicitly accept SIALAN caps as a documented softer convention, or reserve a stronger peak only for P3 lines from already-strong voices; do not apply to Lacie/Kat/Sai/Kett. Owner decides.
5. Recommendation on anchors: brengsek for Saki-style peer direct insult, bajingan for prisoner/moth contempt; not a single global anchor. Owner decides.
6. Uncertain attribution should block character-specific strengthening; scene-register review only, flagged ⏳.
7. Prevent overuse by source-tier matching, frequency audit, and positive-control protection.

## 10. Decisions Requiring Project Owner Approval ⏳

1. Approve revised observed-range table or amend.
2. FUCK-tier convention: SIALAN caps accepted, or stronger peak for strong voices only.
3. Anchor scope: brengsek/bajingan character-differentiated as recommended, or single anchor.
4. Uncertain-attribution handling in any future implementation.
5. Separate authorization for implementation — not requested or assumed.

Stop. Waiting explicit project owner approval. Do not proceed to Stage 4.3 or implementation.
