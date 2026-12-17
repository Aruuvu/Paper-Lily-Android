# PAPER LILY — STAGE 3 TARGETED TRANSLATION DIAGNOSIS
Date: 2026-12-16. Evaluation/diagnosis only. No translated files, Modules A–E, or Master Prompt modified. No corrections applied.

## 1. Executive Summary
Stage 1 (30 samples, 8.04/10) and Stage 2 (40 new hard samples, 7.70/10) agree: semantic/contextual/terminology performance is good (Stage 1 semantic 8.3, contextual 8.4, terminology 8.6; Stage 2 contextual ~8.1, semantic ~8.1), while idiomatic equivalence (7.4 → ~7.0), naturalness (7.9 → ~7.4), emotional/pragmatic accuracy (~7.6), and voice/register (~7.5) lag. The pattern is not general incompetence and not missing principles: the skill already states "never literal structure", a named calque sweep, Native Speaker Test, emotional-intensity matching, and dictionary-first as the failure mode. Failures cluster where (a) no ready Indonesian equivalent exists, (b) profanity intensity has no approved ceiling/ladder, (c) casual dialogue was drafted in formal written Indonesian, and (d) QA effort concentrated on structural/terminology consistency (which scored highest) over read-aloud pragmatic checks. One critical grammar break exists. Diagnosis: application failure + two targeted clarifications needed (profanity ladder; idiom fallback procedure), not a system-level revision and no Module F.

## 2. Diagnostic Methodology
- Re-read Stage 1 and Stage 2 reports in full; treated their 70 samples as diagnostic evidence, not re-scored.
- Re-read integrated skill (Modules A–E, workflow A–J, QA severity, precedence) as the operative form of the Master Prompt package; Master Prompt itself not modified or re-litigated.
- Spot-verified cited lines exist unchanged in staged .po (e.g. sekrup lepas Facility_Main_Hall.po:613; tamat kamu Tent_Interior.po:69; tidak akan ritual Home_Exterior_Back.po:59; lebih hidup Nightmare_Office.po:94).
- Classified each recurring failure by cause: instruction limitation / incorrect application / insufficient context / source interference / voice-register / semantic error.
- Limitations: Stage 2 samples 31–40 deliberately problem-selected (average depressed, not whole-game estimate); .po has no speaker metadata, attribution contextual; single-evaluator scores; no runtime/width check; batch authorship per line not recorded, so per-batch cause attribution is inferential.

## 3. Findings by Diagnostic Area

### 3.1 Idiomatic equivalence
Success when a ready equivalent exists: cold feet→ciut (S1#13, 9.0), startled the soul out of me→kaget setengah mati (S1#19, 9.5), buddy-buddy→sok akrab (S2#16, 8.7), out of your hair→nggak akan mengganggumu lagi (S2#23, 9.0), your toast→kamu tamat (S2#9, 8.8). Failure when none exists: screw loose→sekrup lepas (S2#1, 6.8), dead meat→broken tamat kamu (S1#11, 4.5), give me a break→beri aku kelonggaran (S1#17, 6.5), joke's on you→sayang sekali buatmu (S1#14, 6.0), pretty metal→cukup metal (S2#3, 6.8), a shiny→sesuatu yang berkilau (S2#14, 7.3), hearing things→mendengar sesuatu (S2#25, 7.08), bad with words→seburuk ini dalam berkata-kata (S2#21, 7.97). Cause: Module A says prefer equivalent, otherwise "fluent meaning-based translation, never literal structure" — but gives no operational fallback when the translator cannot retrieve an equivalent under batch pressure; literal structure becomes the default. Incorrect application, aggravated by missing procedure, not missing principle.

### 3.2 Natural Indonesian fluency / source interference
Calqued syntax in casual lines: melakukan apa yang kamu lakukan (S2#31), titik di mana (S2#40), menurutku pribadi (S2#37), membuatmu melakukan (S2#32), memastikan energiku tetap terjaga (S2#33), kamu tidak BENAR-BENAR berpikir (S2#35), Bagaimana... for How... (S1#2, 6.8), menahannya for put up with it (S1#28). Formal tidak akan inside nggak-register dialogue (S2#35/#36). Cause: drafting from English sentence frame; Native Speaker Test (workflow I) evidently not run line-by-line on casual dialogue, or run silently. Module C covers narration fluency well; casual dialogue fluency has no equally explicit checklist — a genuine small instruction gap.

### 3.3 Profanity and emotional intensity
Inconsistent ladder: bitch→brengsek strong (S2#6, 8.5) vs little bitch→menyebalkan weak (S2#5, 6.3); FUCK→SIALAN (S2#4), piss off→pergi sana (S2#7, 6.6), shit for free→apa pun secara gratis (S1#9), crap→benda menjijikkan (S2#27), darn dropped (S2#20), What the-!→Apa—! (S1#24). Yet threat caps/kau preserved well (S1#6, 9.0). Cause: no approved profanity ceiling/ladder exists in project decisions (flagged ⏳ since translation); each batch improvised softening. This is an instruction/decision gap, not translator error alone. Stronger is not always better — but variance for the same source word by the same register is the defect.

### 3.4 Contextual and semantic accuracy
Mostly strong (pronouns, hypotheticals, stutters: S1#25/#29). Sharp misses are pragmatic/temporal: wasn't going to (past intention) → tidak akan (future refusal) S2#36, 5.9; more lively → lebih hidup (alive ambiguity) S2#38, 5.7; desperate→putus asa adds despair S1#23; off→salah narrows S1#30; punya situs = own vs exist S1#7; bunny it→dia personified S2#39. Cause: dictionary-first diction (Module D names this failure mode) + tense/intention not on QA checklist explicitly. Application failure.

### 3.5 Character voice and register
Register contrasts work at macro level (formal Artist saya S1#12; forum wkwk S1#16; menacing kau S1#6). Micro drift: tidak/nggak mixing within casual speakers, bureaucratic verbs in peer dialogue (bersikap menyebalkan, melakukan, memastikan), pengecut harsher than chicken out (S1#18). Cause: voices developed per batch without a per-character register sheet enforced in QA; terminology QA (8.6) outran voice QA. Application/process gap.

### 3.6 Ambiguity and subtext
Content sarcasm transfers (cheap plastic S2#11, 8.8; exhibit sign S1#5); form-dependent humor weakens (bode wordplay S2#2, ambitious idiot label S2#12, Big Doorknob S1#7). Ambiguity sometimes resolved wrongly (lebih hidup) or flattened (hearing things hallucination implication lost). Module B/D principles sufficient; execution under batch load is the issue.

### 3.7 Module application analysis
- A Idioms: principle sufficient, procedure insufficient — no fallback steps, no pre-flagging of idiom-dense lines. Weakest, consistent Level 3→4→5→Stage1→2.
- B Emotion: sufficient; failures are intensity calibration (profanity) which B does not ladder.
- C Narrative fluency: working (narration samples score high); casual-dialogue fluency not explicitly covered.
- D Diction: sufficient and correctly predicts failures; QA diction-trap check apparently not applied to temporal/pragmatic traps.
- E Cross-language: not applicable (single EN source); no evidence of harm.
No module contradicts another; no new module justified. Two clarifications inside existing modules would close the gaps.

## 4. Evidence and Examples
Representative pairs (full sets in Stage 1/2 reports):
- events_Ch1_Facility_Main_Hall.po:612 EN "Do you have a screw loose?" ID "Apa ada sekrup yang lepas di kepalamu?" Intent: are you crazy. Problem: literal image, unnatural. Cause: no-equivalent fallback missing. Principle: Module A never literal structure.
- events_Ch1_Forest_Lakeside_Tent_Interior.po:68 EN "You're dead meat, jerk." ID "Kamu sudah jadi tamat kamu, bajingan." Critical broken grammar; idiom recognized (tamat) but sentence frame collapsed — QA severity CRITICAL missed pre-delivery.
- events_Ch1_Red_B1F.po:473 EN "Red's being a little bitch about it." ID "Red bersikap menyebalkan soal itu." Contempt/pettiness lost; vs Club_Occult.po:674 bitch→brengsek. Cause: no profanity ladder.
- events_Ch1_Home_Exterior_Back.po:58 EN "I wasn't going to do this ritual without a plan" ID "aku tidak akan melakukan ritual ini tanpa rencana." Past intention → future refusal; temporal QA gap.
- events_Prologue_Nightmare_Office.po:93 EN "make an effort to be more lively" ID "berusaha lebih hidup." Lively/alive ambiguity created.
- Positive controls: Prologue_Global.po:352 cold feet→ciut; Global.po:3576 kaget setengah mati; Red_B1F.po:404 sok akrab — system works when equivalent retrieved.

## 5. Root Cause Analysis
1. Retrieval-under-load: 8,872 entries in batches; ready equivalents succeed, novel idioms default to structure copy. 2. QA allocation skew: structural/terminology audits (zero placeholder errors, 183 fixes) consumed review; read-aloud/pragmatic sweep thinner. 3. Missing project decisions: profanity ceiling ⏳ unresolved forced improvisation. 4. No idiom fallback procedure or pre-flag list. 5. Register sheets not enforced per character in QA. Not causes: Master Prompt principles, Module E, terminology system, story comprehension (accepted separately).

## 6. Modules A–E Assessment
A: clarify with fallback procedure. B: clarify intensity ladder reference. C: extend fluency checklist to casual dialogue. D: add temporal/intention traps to QA list. E: unchanged. All clarifications, no rewrite, no Module F — subject to Aru authorization (Level 5 freeze noted; nothing changed here).

## 7. Recurring Failure Patterns
Novel-idiom calque; profanity softening variance; formal written forms in casual speech (tidak/melakukan/menurutku pribadi/di mana); dictionary-first pragmatic misses; form-humor flattening; occasional register drift. Success patterns: ready equivalents, register macro-contrast, formatting/stutter/caps transfer, terminology consistency.

## 8. System-Level vs Application-Level
System-level: profanity ladder absent; idiom fallback procedure absent; casual-dialogue fluency checklist absent. Application-level: calque sweep/Native Speaker Test not evidenced per casual line; temporal QA; voice-sheet enforcement; one CRITICAL grammar line shipped to staged. Ratio roughly 30/70 — foundation sound, execution and two decisions are the bottleneck.

## 9. Recommended Improvements (not applied; require authorization)
1. Aru decides profanity ceiling/ladder per register; record as project decision. 2. Targeted sweep scope: idiom/profanity/register lines only, changelog-first full format, approval before apply. 3. Add idiom fallback steps to Module A clarification: identify function → paraphrase function naturally → read-aloud test → flag if unsure. 4. Casual-dialogue fluency checklist (Module C clarification). 5. QA additions: tense/intention, negation scope, ambiguity-created check. 6. Per-character register sheet checked in QA. 7. Regression on frozen Stage 1/2 weak samples after any clarification, per-dimension.

## 10. Final Evaluation Decision
**TARGETED SYSTEM CLARIFICATION REQUIRED.**
Foundation sufficient; application improvement required as well, but two clarifications (profanity ladder decision; idiom fallback + casual-fluency checklist) are prerequisites for consistent execution. No system-level revision, no Module F, no Master Prompt rewrite justified by evidence. Stop, wait authorization.
