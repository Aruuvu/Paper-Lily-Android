# Paper Lily Stage 4.4 — Controlled Implementation Plan
Date: 2026-12-16 · Mode: PLANNING AND ANALYSIS ONLY · Status: NO IMPLEMENTATION AUTHORIZED

## 1. Executive Summary
Verified: Stage 1 (30 samples) 8.04/10 Good; Stage 2 (40 new hard samples) 7.70/10, weaknesses confirmed; Stage 3 decision TARGETED SYSTEM CLARIFICATION REQUIRED (~70% application / ~30% system); Stage 4 design approved in principle; profanity Option 3 character-differentiated, refined 4.1→4.2 (E/P separate axes, observed ranges not absolute ceilings, attribution confidence gating), consolidated 4.3, architecture separation 4.3.1 accepted with owner decision log authoritative: U1–U10 universal candidates (not yet cross-project validated), E/P optional universal framework with per-project calibration, Paper Lily configuration isolated, Modules A–D boundaries approved / E unchanged, **no implementation authorized**.
This plan designs a controlled, evidence-supported, owner-approved sweep that fixes P0/P1 lines, protects positive controls, and regression-tests before any build. Nothing was changed in producing it.

## 2. Reference Material Review
All 9 required documents available and reviewed: Stage 1 audit; Stage 2 stress test; Stage 3 diagnosis; Stage 4 improvement design; 4.1 profanity proposal; 4.2 verification; 4.3 final standard; universal-vs-project-specific separation; 4.3.1 owner decision log. No required document unavailable. Corpus context: 143 .po files, 8,872 entries; audits sampled 70 lines (<1%) — estimates below are not whole-corpus claims. Speaker metadata largely absent in .po; attribution is contextual and confidence-flagged.

## 3. Consolidated Issue Register
Format per issue: EN / current ID / location / evidence / root cause / severity / confidence / strategy. Representative verified examples; full sample lists remain in Stage 1/2 reports.

### A. Idiomatic equivalence
1. EN "You're dead meat, jerk." ID "Kamu sudah jadi tamat kamu, bajingan." `events_Ch1_Forest_Lakeside_Tent_Interior.po:68` Stage1#11 4.5. Cause: novel idiom literal mapping under batch load. Severity P0 (broken grammar). Confidence high. Strategy: function-first reconstruction (Stage 4 Module A fallback), owner-approved wording.
2. EN "Do you have a screw loose?" ID "Apa ada sekrup yang lepas di kepalamu?" `events_Ch1_Facility_Main_Hall.po:612` Stage2#1 6.8. Calque. P1. Reconstruct natural equivalent.
3. EN "Give me a break man…" ID "Beri aku kelonggaran, kawan…" `events_Ch1_Facility_Main_Hall.po:325` Stage1#17 6.5. Formal calque. P1.
4. EN "(Joke's on you…)" ID "(Sayang sekali buatmu…)" `events_Ch1_MK_B2F_Cages.po:95` Stage1#14 6.0. Backfire humor lost. P1.
5. EN "That was pretty metal." ID "Itu tadi cukup metal." Tent_Interior:176-area Stage2#3 6.8; "a shiny"→"sesuatu yang berkilau" Stage2#14; "hearing things"→"mendengar sesuatu" Stage2#25; "bad with words" stiff Stage2#21. P1/P2. Slang-noun/intensifier reconstruction, ⏳ where no equivalent.

### B. Indonesian naturalness / fluency
6. EN "How... Why can't you just go away..." ID "Bagaimana... Kenapa kamu nggak bisa pergi saja..." `events_Ch1_Global.po:2609` Stage1#2 6.8. Source-frame calque, emotion weakened. P1.
7. Tautology/causative/bureaucratic casual lines: "melakukan apa yang kamu lakukan" Stage2#31; "apa yang membuatmu melakukan…" #32; "memastikan energiku tetap terjaga" #33; "menurutku pribadi" #37 (+twin); "titik di mana" #40; formal "tidak BENAR-BENAR berpikir" in casual source #35. P2 (P1 where rhythm/voice breaks). Strategy: Module C Native Speaker Test checklist, casual-dialogue scope only; narration/formal exempt.

### C. Profanity calibration
8. Inconsistent bitch: "You're a real bitch Kat"→"brengsek" (8.5, positive control) vs "Red's being a little bitch"→"bersikap menyebalkan" `events_Ch1_Red_B1F.po:473` 6.3. P1. Strategy: Stage 4.3 E/P + character range; brengsek/bajingan contextual, neither universal.
9. Softening: "Piss off, Kat"→"Pergi sana" Stage2#7 6.6; "What. The. FUCK."→"SIALAN" #4 (contextual FUCK-tier, SIALAN acceptable, stronger only where voice+source support); dropped profanity "doing shit for free" Stage1#9, "darn" Stage2#20, "What the-!" Stage1#24. P1/P2. Never add unsupported profanity; never erase meaningful source profanity.
10. Positive controls to protect: threat caps+kau Stage1#6 9.0; Saki brengsek line; moth/prisoner strong voices per 4.2 observed ranges.

### D. Semantic / contextual accuracy
11. EN "I wasn't going to do this ritual without a plan" ID "aku tidak akan melakukan…" `events_Ch1_Home_Exterior_Back.po:58` Stage2#36 5.9. Past intention read as future refusal. P0/P1. Module D temporal-anchor check.
12. EN "more lively" ID "lebih hidup" `events_Prologue_Nightmare_Office.po:93` Stage2#38 5.7. Lively/alive ambiguity. P1.
13. Narrowing/shifts: "something off"→"sesuatu yang salah" Stage1#30; "put up with it"→"menahannya" #28; "have this site"→"punya situs ini" #7; bunny "It"→"Dia" Stage2#39. P2. Dictionary-first trap review.

### E. Character voice / register
14. Formal drift into casual dialogue (tidak/melakukan/menurutku pribadi/di mana) vs strong register contrasts elsewhere (Artist saya Stage1#12; forum wkwk #16). P2, P1 when voice identity blurs. Strategy: one register line per recurring character in Paper Lily configuration only; spot-check QA; INSUFFICIENT EVIDENCE characters get no invented profile.

### F. Ambiguity / subtext
15. Form-dependent humor weakened (bode wordplay Stage2#2, ambitious idiot #12) while content sarcasm transfers (#11). Ambiguity both directions: do not resolve intentional ambiguity; do not create unintended ambiguity (lebih hidup). P2/P1.

### G. Terminology consistency
16. Verified strong (Stage1 terminology 8.6): Berkah, Situs Terkunci, Gerbang Siang Hari, Jalan Buntu, Daftar Keinginan, iblis, item names translated per owner decision, Kuncir. Residual: vas/toples-type inconsistencies flagged in deep verification; brand names kept. P2. Strategy: glossary check only, no bulk replace (blind sweeps previously caused berkaha-type side effects — word-boundary + protected phrases mandatory).

## 4. Priority and Scope Assessment
- **P0 Critical:** meaning-changing, broken grammar, wrong temporal/negation, incorrect attribution affecting rules. Verified candidates: dead-meat line; wasn't-going-to line (borderline P0/P1, owner confirms). Estimate: very small count; corpus not fully audited.
- **P1 High:** significant idiom/emotion/voice/profanity problems (Stage1/2 samples <7.0: 4 + 14 = 18 of 70 sampled, hard-sample biased). Candidate extraction targets idiom/profanity/register-dense lines only.
- **P2 Moderate:** awkward-but-understandable, minor drift. Batch only if owner approves scope; taste alone never justifies change.
Scope estimate (not a corpus claim): evidence-supported candidate set plausibly dozens to low hundreds of lines, not thousands; extraction phase must report actual counts before approval. Whole-corpus retranslation explicitly out of scope.

## 5. Controlled Sweep Design
1. Candidate extraction by evidence patterns (idiom list, profanity markers, formal-drift markers, temporal traps) + Stage1/2 weak samples; each candidate carries EN, current ID, file:line, ±context, speaker+confidence, E/P scores where relevant.
2. Changelog-first in owner format: issue plain words, scene context, EN / current / proposed / alternative, ungrouped, split phone-readable parts.
3. Owner decides per line (proposed/keep/alternative/own wording/explain/⏳). No decision = no change.
4. Apply only approved lines, preserving order, msgid, placeholders `${item:}`, `${var:}`, `{0}`, BBCode, newlines; structural QA reparse 8,872, placeholder/empty counts zero-change.
5. Uncertain attribution: scene-register review only, no character-specific strengthening; flag ⏳, never invent speaker.
6. Baseline never overwritten: snapshot + hash before apply; changelog records every modification; idempotent apply script; dry-run diff count must equal approved count.

## 6. Profanity Implementation Plan
Per 4.3 standard + decision log: score E and P independently; character calibration only with attribution confidence; observed ranges not ceilings; contextual equivalence not word mapping; sialan/brengsek/bajingan selected by function/voice/relationship; FUCK-tier contextual; unknown speaker = scene evidence only; both-direction guard (no addition, no erasure); frequency audit so strong voices stay strong and mild voices (Lacie/Kat band) stay mild; INSUFFICIENT EVIDENCE profiles unchanged. Paper Lily mappings remain project configuration, never universal defaults.

## 7. Positive Control Protection
Controls: Stage1#3,13,19,25,29; Stage2#9,13,16,19,23,24,29,30; threat-caps and brengsek lines. Criteria: score ≥8.5 or named excellent adaptation. Protection: frozen list with hashes; any sweep diff touching a control = automatic stop + owner review; semantic/voice/naturalness/format checks before-after; stylistic preference alone insufficient to change.

## 8. Regression Test Plan
Frozen set from Stage 4 design: weak idioms, profanity tiers, casual-naturalness, temporal/pragmatic, voice, ambiguity, positive controls, format/control-code integrity. Acceptance: no control drops >0.5 or below 8.0; weak-sample mean improves ≥1.0 with idiomatic dimension ≥8.0; zero CRITICAL; profanity within approved character band; placeholder/newline structural QA clean; per-dimension drops reported ⏳, never averaged away. Not run in this stage.

## 9. Implementation Safeguards
Baseline backup + SHA-256 manifest; versioned staged copy; approval checkpoints at extraction, changelog, apply, regression, build (build separately authorized, never implied); rollback = restore snapshot if structural QA fails, control touched, or diff ≠ approved; scope limit = approved candidate list only, expansion needs new approval; unexpected errors stop work and report, no silent fixes; no automatic bulk replacement; final acceptance requires regression pass + owner sign-off.

## 10. Execution Roadmap
- Phase 1 Preparation/baseline: inputs this plan + decision log; output snapshot/hashes/control list; gate owner authorizes extraction; done when baseline verified restorable.
- Phase 2 Candidate extraction: output candidate register with counts by P0/P1/P2; gate owner approves scope; done when every candidate evidence-linked.
- Phase 3 Owner review: changelog parts; gate per-line decisions complete; done when no undecided P0/P1.
- Phase 4 Controlled implementation: apply approved only; gate diff=approved + structural QA; done when changelog applied-verbatim.
- Phase 5 Regression: frozen set scored; gate acceptance criteria met; done when report delivered.
- Phase 6 Final verification/acceptance: frequency/terminology/format audit; gate owner acceptance; build only on separate explicit approval.

## 11. Risks and Mitigations
Over-reconstruction (meaning drift) → function-first + alternative=keep; profanity overuse → E/P + frequency audit; checklist fatigue → candidate-only scope; blind-sweep side effects → word-boundary/protected phrases/dry-run; attribution error → confidence gating; regression gaming → frozen controls + per-dimension reporting; universal leakage → Paper Lily config isolation per decision log; scope creep → phase gates.

## 12. Decisions Requiring Owner Approval
⏳ Authorize Phase 1–2 extraction (planning→candidate list, still no edits). ⏳ P2 inclusion scope. ⏳ FUCK-tier peak usage in specific strong-voice lines (per-line in changelog). ⏳ Uncertain-attribution lines handling confirmation. ⏳ Regression as acceptance gate before any v2.6 build. ⏳ Any Module A–D clarification writing (Level 5 freeze; separate authorization). ⏳ Build timing (translation sweep vs logo124/credit-restore build order).

## 13. Final Recommendation
Proceed only to Phase 1–2 on explicit authorization: protect baseline, extract evidence-supported candidates, present changelog for per-line owner decisions. Do not implement, sweep, regress, modify modules/configuration, or build until each gate is separately approved. Foundation is sufficient; targeted application improvement is the path.

---
Explicit statement: no implementation occurred in Stage 4.4. No translated text, files, Master Prompt, Modules A–E, or Paper Lily configuration were modified; no sweep, regression test, or APK build was performed. Baseline untouched. Stop and wait for further authorization.
