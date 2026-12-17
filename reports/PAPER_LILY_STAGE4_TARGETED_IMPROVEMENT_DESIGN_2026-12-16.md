# PAPER LILY TRANSLATION SYSTEM — STAGE 4 TARGETED IMPROVEMENT DESIGN
Date: 2026-12-16. **Design only.** No Modules A–E edited, no Master Prompt edited, no Module F created, no translated files modified, no corrections applied, no regression test run, no project decisions changed. Nothing in this report is authorized for implementation until Aru approves it.

## 1. Executive Summary
Stage 3's decision was **TARGETED SYSTEM CLARIFICATION REQUIRED**: the foundation (Master Prompt principles + Modules A–E) is sound; roughly 30% of the recurring weakness is missing procedure/decision, 70% is application under batch load. This report designs the clarifications Stage 3 identified, as insertions/clarifications *inside* existing modules and QA — never replacements:

1. **Module A:** an operational idiom fallback procedure for when no ready Indonesian equivalent is retrieved (the single largest failure cluster).
2. **Module B:** a profanity/emotional-intensity calibration framework with an intensity ladder — presented as options; the ceiling itself remains Aru's decision.
3. **Module C:** a casual-dialogue naturalness checklist (Native Speaker Test made explicit for dialogue, distinct from narration/formal speech).
4. **Module D:** a temporal/pragmatic QA checklist (past intention, negation scope, conditionals, dictionary-first traps).
5. **Character voice:** a lightweight register-sheet verification step inside existing QA, using project memory that already exists — no new profile bureaucracy.
6. **Regression test design:** a frozen sample set drawn from Stage 1/2 weak *and* successful samples, with measurable per-dimension acceptance criteria, to be run only after any approved clarification.

Core principle preserved throughout: **existing principles stay; only procedure and checklists are added.** Every design below names (a) the existing principle it operationalizes, (b) the proposed addition, and (c) what remains an owner decision.

## 2. Reference Materials Reviewed
- Master Translation System Prompt (Aru-supplied, 214 lines) — read as reference; not modified, not re-litigated.
- Integrated skill `indonesian_translation_intelligence/SKILL.md` (366 lines): precedence, core principle, evidence priority, workflow A–J, Modules A–E, project memory structure, QA system incl. severity and existing regression procedure, technical constraints.
- Stage 1 audit: 30 samples, **8.04/10**; semantic 8.3, contextual 8.4, terminology 8.6, idiomatic 7.4, fluency 7.9; 1 critical grammar break.
- Stage 2 stress test: 40 new hard samples, **7.70/10**; idiomatic ~7.0, naturalness ~7.4, contextual/semantic ~8.1; 14 samples <7.0; samples 31–40 deliberately problem-selected.
- Stage 3 diagnosis (primary reference): root causes = retrieval-under-load, QA allocation skew toward structural/terminology, missing profanity decision, no idiom fallback procedure, register sheets not enforced in QA.

Existing principles this design must not weaken: source is ultimate reference; naturalness never changes meaning; never literal structure (Module A); named calque sweep; Native Speaker Test (workflow I); emotional-intensity matching (Module B / QA); dictionary-first named as failure mode (Module D); ambiguity preserved / flag ⏳; changelog-first, approval before apply; regression judged per-dimension against source, textual difference alone is not regression.

## 3. Improvement Design — Module A: Idiomatic Fallback Procedure
**Existing principle:** identify intended meaning + communicative function; prefer natural equivalent preserving meaning/tone/function; otherwise fluent meaning-based translation, never literal structure; QA calque sweep.
**Gap (Stage 3 §3.1):** no operational steps for the "otherwise" branch. When no equivalent is retrieved under batch pressure, literal structure becomes the default (screw loose→sekrup lepas 6.8; dead meat→broken tamat kamu 4.5; give me a break→beri aku kelonggaran 6.5; joke's on you→sayang sekali buatmu 6.0; pretty metal→cukup metal 6.8; hearing things→mendengar sesuatu, hallucination implication lost).

**Proposed procedure (insertion into Module A, ~10 lines):**
When an idiom/figurative expression has no immediately retrieved Indonesian equivalent, stop and run, in order:
1. **Function first:** state in plain words what the line *does* (threatens, teases, dismisses, confesses fear, lands a joke) and its emotional register — before choosing any wording.
2. **Scene meaning:** paraphrase the intended meaning using only scene facts (speaker, recipient, what just happened). If the paraphrase needs information not in the scene, the interpretation is wrong or uncertain → flag ⏳.
3. **Equivalent search, time-boxed:** look for an Indonesian expression with the same function+register (not same image). Ready equivalents are the proven success path (cold feet→ciut 9.0; kaget setengah mati 9.5; sok akrab 8.7; out of your hair→nggak akan mengganggumu lagi 9.0).
4. **Reconstruct, don't map:** if none exists, write the line as the character would say the *function* in Indonesian, dropping the source image entirely. Test: could this sentence exist if the English had never been written? If it still contains the source's nouns/verbs in source order (sekrup, kelonggaran), it is a calque — rewrite.
5. **Effect check:** humor/sarcasm/implication/voice preserved? Form-dependent humor (wordplay, labels like "ambitious idiot", bode pun) may legitimately lose the form; compensate in tone where the scene allows, never by explaining the joke.
6. **Confidence flag:** if the reconstruction is a guess between two plausible functions, mark UNCERTAIN/⏳ with both readings in the changelog instead of silently choosing.
7. **Pre-flagging (batch level):** before drafting a batch, scan for idiom-dense lines (slang, profanity, figurative verbs) and list them; these get steps 1–6 individually, not in flow. This attacks the retrieval-under-load root cause directly.

**Worked examples (design illustration only — not corrections to apply):**
- "Do you have a screw loose?" Function: incredulous "are you crazy?" → reconstruction drops screw: "Otakmu geser, ya?" (Stage 2's own suggestion).
- "You're dead meat, jerk." Function: threat. Existing tamat was right; failure was sentence frame. Procedure step 4 + read-aloud would catch "Kamu sudah jadi tamat kamu" as CRITICAL before delivery.
- "give me a break" / "joke's on you": function = exasperated dismissal / reversal gloat; reconstruction must carry dismissal/gloat, not permission ("kelonggaran") or sympathy ("sayang sekali").

**Owner decision:** none for the procedure itself; individual ⏳ flags still come to Aru as today.

## 4. Improvement Design — Module B: Profanity and Intensity Calibration
**Existing principle:** preserve emotional intensity and close-state distinctions; do not exaggerate/flatten; keep subtext implicit.
**Gap (Stage 3 §3.3):** no approved ceiling/ladder, so batches improvised: bitch→brengsek (strong, 8.5) vs little bitch→menyebalkan (weak, 6.3); FUCK→SIALAN; piss off→pergi sana (6.6); shit for free→apa pun secara gratis; darn dropped. The defect is *variance for the same source intensity in the same register*, not softness per se. Stronger is not automatically better.

**Proposed framework (clarification inside Module B + one project decision):**
Classify each profane/insulting expression on two axes before translating:
- **Source intensity tier:** (0) mild filler (darn, crap-as-stuff), (1) casual profanity among peers (shit, damn), (2) directed insult/contempt (bitch, jerk, piss off), (3) peak outburst/threat (FUCK caps, kill threats — note threat caps/kau already transfer well, Stage 1#6 9.0).
- **Context modifiers:** character personality (habitual swearer vs rare outburst — rarity is meaning), relationship (peer banter vs stranger/enemy), emotional situation (comic vs genuine menace), register of surrounding dialogue.
Rule: **same tier + same modifiers → same Indonesian strength band**, recorded in project glossary as a ladder (source tier → approved ID band with 2–3 example words), so consistency is checkable in QA instead of re-decided per batch. Intensity is preserved as *relative* position on the ladder, not word-for-word equivalence; a tier-1 English word need not become a tier-1 Indonesian word if Indonesian conversational convention places the natural equivalent elsewhere — but the mapping must be the recorded one.

**Options for the ceiling (Aru decides; not finalized here):**
- **Option 1 — Match strong level already present:** ladder anchored at brengsek-level for tier 2; weak renderings (menyebalkan, pergi sana) raised to band. Consequence: most faithful to source contempt; strongest language in final game; consistent with the best-scored existing sample.
- **Option 2 — Soften overall:** ladder anchored one band lower; brengsek-level lines softened to match. Consequence: milder game overall; some contempt/pettiness nuance knowingly traded away; must be applied uniformly or variance returns.
- **Option 3 — Character-differentiated ceiling:** habitual swearers keep strong band, others softened. Consequence: best voice fidelity; most QA effort; risk of perceived inconsistency if not documented per character.
Whichever option: record it as a project decision, build the ladder table from it, and sweep only profanity/intensity lines changelog-first. ⏳ **This is the one decision Stage 4 cannot make.**

## 5. Improvement Design — Module C: Casual Dialogue Naturalness
**Existing principle:** narration as polished Indonesian prose, no source syntax; Native Speaker Test (workflow I) for all dialogue.
**Gap (Stage 3 §3.2):** Module C explicitly covers narration; casual dialogue has no equally explicit checklist, and evidence shows formal written forms drifting into peer speech: melakukan apa yang kamu lakukan, titik di mana, menurutku pribadi, membuatmu melakukan, memastikan energiku tetap terjaga, kamu tidak BENAR-BENAR berpikir, Bagaimana... for "How...", tidak akan inside nggak-register dialogue.

**Proposed addition: casual-dialogue checklist (Module C clarification), applied only to casual/intimate dialogue — explicitly not to narration or formal dialogue, where tidak/saya/Anda and fuller syntax remain correct:**
Native Speaker Test, made checkable per line:
1. Read aloud: would an Indonesian voice actor say this to a friend, unscripted? If it sounds written, rewrite.
2. Negation consistency: nggak-register speaker stays nggak (tidak only for emphasis/formality shift the scene supports); no mixing within one speech turn without reason.
3. Verb check: bureaucratic verbs (melakukan, memastikan, bersikap, mengarahkan) in peer dialogue → conversational verb or drop the verb phrase.
4. Structure check: English frames flagged — "titik di mana", "menurutku pribadi", "apa yang kamu lakukan" mirroring source order, sentence-initial Bagaimana for exclamatory How.
5. Redundancy: cut words Indonesian speech drops (pronouns, "pribadi" after menurutku, doubled intensifiers) unless emphasis is intended.
6. Rhythm: short source line stays short; fragments/stutters/caps preserved (already a strength — do not "fix" them into full sentences).
7. Particles (kok, sih, dong, kan, banget) only where character/moment call for them — existing rule, restated as checklist item to prevent both absence-stiffness and sprinkling.
QA evidence: the calque sweep (existing) gains these seven as its casual-dialogue pass, so the check is named and auditable rather than silent.

## 6. Improvement Design — Module D: Temporal and Pragmatic Accuracy
**Existing principle:** diction by scene/register, not dictionary; dictionary-first is the named failure mode; degree ≠ manner.
**Gap (Stage 3 §3.4):** sharp pragmatic misses despite strong overall semantics: wasn't going to (past intention) → tidak akan (future refusal) 5.9; more lively → lebih hidup (alive ambiguity created) 5.7; desperate→putus asa adds despair; off→salah narrows; punya situs (own vs exist); bunny→dia personified.

**Proposed QA checklist (Module D clarification), run on flagged lines (negation, conditionals, intention verbs, ambiguous adjectives):**
1. **Temporal anchor:** is the source past intention (was going to / was about to), present state, or future plan? Indonesian must carry the same anchor (tadinya mau… vs tidak akan… are different claims).
2. **Negation scope:** what exactly is negated — action, intention, ability, or fact? Check the Indonesian negates the same element.
3. **Conditional reality:** hypothetical (could've, if he was) vs real condition vs counterfactual regret — preserve which world the sentence lives in (existing strength, Stage 1#29 9.5; checklist protects it).
4. **Implied intention:** what does the speaker want the listener to do/feel? Dictionary meaning that changes the want is wrong even if denotatively close.
5. **Ambiguity audit, both directions:** intentional source ambiguity preserved; *no new ambiguity created* (lebih hidup test: does the Indonesian admit a reading the source doesn't?).
6. **Dictionary-first trap list:** lively, desperate, off, personally, actually, just, even — context-dependent words requiring scene paraphrase before word choice (Module A step 2 reused).

## 7. Character Voice Consistency Procedure
**Existing principle:** voices develop chapter by chapter; register/pronoun shifts can signal intimacy/anger/respect and must be preserved when supported; project memory holds character/relationship records.
**Gap (Stage 3 §3.5):** macro register contrasts work (formal Artist saya; forum wkwk; menacing kau); micro drift (tidak/nggak mixing, bureaucratic verbs in peer lines, pengecut harsher than chicken out) because no per-character register sheet was enforced in QA.
**Proposed lightweight procedure (no new profiles):**
- One register line per recurring character in existing project memory: formality band, pronoun/address set, negation form (tidak/nggak), profanity tier ceiling (from §4 ladder), 2–3 signature habits (particles, teasing style, sentence length). Built from source evidence as chapters are translated — not upfront study.
- QA step: for each batch, spot-check each speaking character's lines against their register line; deviations must be scene-justified (anger/intimacy shift) or fixed. This is a check against an existing record, not new paperwork per line.
- Cross-batch: when a character reappears after many files, re-read their register line + last scene before drafting (attacks batch-boundary drift, the observed failure location).

## 8. Regression Test Design (not run)
**Existing procedure (skill QA):** frozen benchmarks, per-dimension judging against source, textual difference ≠ regression, no success declared until regression reported. This design instantiates it for Paper Lily; it does not replace Level 2–4 frozen materials.
**Sample set (frozen once approved; source + current ID + context recorded):**
- **Weak idioms (Module A):** screw loose, dead meat, give me a break, joke's on you, pretty metal, a shiny, hearing things, bad with words.
- **Profanity calibration (Module B):** bitch (strong control), little bitch, FUCK, piss off, shit for free, darn — spanning tiers 0–3.
- **Casual naturalness (Module C):** melakukan apa yang kamu lakukan, titik di mana, menurutku pribadi, kamu tidak BENAR-BENAR berpikir, Bagaimana... despair line.
- **Temporal/pragmatic (Module D):** wasn't going to, more lively, desperate, off, punya situs.
- **Positive controls (must not regress):** cold feet→ciut, kaget setengah mati, sok akrab, out of your hair, your toast→kamu tamat, hypothetical Sai line (9.5), threat caps line (9.0), stutter/fragment lines.
**Procedure (when authorized):** retranslate frozen sources blind to current ID where feasible; score per dimension (semantic, idiomatic, naturalness, emotional/pragmatic, voice/register, ambiguity, structural) against source; compare dimension scores to Stage 1/2 sample scores.
**Measurable acceptance criteria:**
- No positive control drops >0.5 on any dimension; none falls below 8.0 overall.
- Weak-sample mean improves ≥1.0 overall, with idiomatic dimension mean ≥8.0 (from ~7.0).
- Zero CRITICAL (broken grammar / meaning reversal) in the set.
- Profanity samples: all within the approved ladder band for their tier (binary pass/fail per sample once ceiling is decided).
- Any dimension drop on any sample is reported ⏳, not averaged away.
**Not in scope:** whole-game rescoring; runtime/width checks (separate phone check); editing the frozen set to match new output.

## 9. Compatibility with Existing Modules A–E
- **A:** procedure added under existing principle; calque sweep unchanged and strengthened. No contradiction.
- **B:** ladder operationalizes existing intensity-matching; ceiling decision externalized to owner, as precedence rules already require (Aru decisions > package).
- **C:** checklist extends existing fluency principle to the dialogue register it didn't explicitly cover; narration rules untouched; formal dialogue explicitly exempted to avoid over-casualizing.
- **D:** checklist items are instances of existing diction-trap check; trap list is examples, not mapping rules (consistent with Level 4 refinement).
- **E:** unchanged; not applicable to single-source Paper Lily, no evidence of harm.
- **Master Prompt / precedence / workflow A–J / QA severity / changelog-first:** untouched. All additions are clarifications at procedure/checklist level — the exact remedy class Stage 3 prescribed. Level 5 freeze noted: implementation of any of this requires Aru authorization; this report changes nothing.

## 10. Potential Risks and Trade-offs
- **Over-reconstruction:** Module A step 4 could license free rewriting. Mitigation: function+scene paraphrase must precede wording; meaning priority order unchanged; ⏳ flag for guesses.
- **Checklist fatigue:** seven-item + six-item lists under batch load could be skipped like the silent Native Speaker Test was. Mitigation: apply checklists to pre-flagged lines only (idiom-dense, casual, negation/temporal), not every line; QA sweep is the enforcement point.
- **Profanity ladder rigidity:** band consistency could flatten a deliberate one-off outburst. Mitigation: context modifiers + character ceiling; rarity preserved as meaning.
- **Over-casualizing:** Module C checklist misapplied to narration/formal speech would damage current strengths. Mitigation: explicit scope restriction in the checklist itself.
- **Regression gaming:** optimizing to the frozen set. Mitigation: positive controls + per-dimension reporting + set drawn from real failures; whole-game quality still judged by future audits, not this set alone.
- **Scope creep:** sweep temptation beyond idiom/profanity/register lines. Mitigation: changelog-first, approved scope only, full-scope verification before presenting counts (existing rule).

## 11. Required Project Owner Decisions
1. ⏳ **Profanity ceiling:** Option 1 (match strong), Option 2 (soften overall), or Option 3 (character-differentiated) — §4. Blocks ladder construction and profanity regression criteria.
2. ⏳ **Authorize clarifications:** whether Modules A–D procedure/checklist insertions (§3, §5, §6, §7) may be written into the skill, given the Level 5 freeze — or held as design until Level 5 completes.
3. ⏳ **Sweep scope:** whether/when to run the targeted idiom/profanity/register sweep on staged Paper Lily text (changelog-first, full EN/current/proposed/alternative format), before or after any v2.6 build decision.
4. ⏳ **Regression timing:** run §8 regression after clarifications are authorized/applied, as the acceptance gate — or defer.
No other decisions are required by this design; everything else follows existing principles.

## 12. Final Recommendations
1. Approve the design direction: clarifications inside Modules A–D + voice QA step; no Module F, no Master Prompt change, no system revision — consistent with Stage 3.
2. Decide the profanity ceiling first; it is the only blocker that procedure alone cannot close.
3. If clarifications are authorized, insert them as short procedure/checklist blocks, then run the §8 regression as the measurable gate before any sweep or build.
4. Keep the targeted sweep narrow (idiom/profanity/register lines only), changelog-first in full format, approval before apply.
5. Stop here. **Design complete; waiting for authorization.** Nothing has been edited, applied, or tested.
