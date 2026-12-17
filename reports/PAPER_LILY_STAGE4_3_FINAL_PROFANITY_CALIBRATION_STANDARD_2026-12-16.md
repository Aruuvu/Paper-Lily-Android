# Paper Lily Stage 4.3 — Final Profanity Calibration Standard

Date: 2026-12-16. Mode: final standard consolidation — **proposal only**.
References: Stage 4 Targeted Improvement Design; Stage 4.1 Profanity Calibration Proposal; Stage 4.2 Profanity Calibration Verification (accepted revised framework).
No Modules A–E, Master Prompt, or translated files modified. No sweep, correction, or implementation performed. This standard takes effect only after explicit project-owner authorization.

## 1. Executive Summary

Paper Lily profanity is concentrated, not uniform: habitual strong voices (moth siblings cluster, prisoner under Red's house, Saki), a mild protagonist band (Lacie, Kat), and controlled/formal voices with no observed profanity (Sai, Kett) whose intensity is carried by sarcasm, formality, and restraint. The defect found in Stages 1–3 is **variance for equivalent source intensity within the same voice** — `bitch` → brengsek once, menyebalkan twice; dropped casual profanity; FUCK → SIALAN — not softness or strength as such.

This standard consolidates the approved Option 3 (character-differentiated calibration) with Stage 4.2's refinements: two independent intensity axes (emotional E0–E3, profanity P0–P3), **observed ranges instead of absolute ceilings**, attribution-confidence gating, contextual insult selection (brengsek/bajingan are not universal equivalents), contextual FUCK-tier handling (SIALAN acceptable, stronger peak only where voice + source support it), and a hard rule in both directions: never add profanity to raise emotion; never remove or unnecessarily soften meaningful source profanity.

## 2. Approved Owner Decisions

1. **Character-specific calibration (Option 3):** profanity intensity reflects each character's established speaking habits, personality, relationships, emotional state, and narrative context. Characters must not be made equally vulgar, nor unnecessarily softened.
2. **Contextual FUCK-tier:** no single fixed Indonesian equivalent. "SIALAN" remains acceptable when contextually appropriate; stronger Indonesian equivalents may be used when the character's established voice and source intensity support them.
3. **Context-based insult selection:** brengsek and bajingan are selected by context, pragmatic function, character voice, relationship, and intensity. Neither is a universal translation of any English insult.
4. **Unknown speakers:** use scene context and available evidence; never invent speaker identities or apply unsupported character-specific rules.
5. **Separate dimensions:** emotional intensity and profanity intensity are evaluated independently. High emotion does not automatically justify strong profanity.
6. **No unsupported profanity:** profanity must never be added solely to increase emotional intensity; meaningful source profanity must not be removed or unnecessarily softened.

## 3. Final Calibration Framework

For every profane, insulting, or emotionally charged line, in order:

1. **Attribute.** Identify speaker and attribution confidence (CONFIRMED / HIGH CONFIDENCE / UNCERTAIN / UNATTRIBUTABLE) from msgctxt, scene/file context, and neighbouring dialogue. Character-specific calibration applies only at CONFIRMED/HIGH; UNCERTAIN lines are judged by scene register only and flagged ⏳; UNATTRIBUTABLE lines are excluded from ceiling evidence.
2. **Score the source on two axes** (Section 4): emotional intensity E and profanity intensity P, independently. Caps, threats, panic, and fragmentation raise E, not automatically P. Literal uses (hell = neraka in ritual/verse, bloody = berdarah) are not profanity.
3. **Check the character's observed range** (Section 5) and relationship context: habitual swearer vs rare outburst (rarity is meaning), peer banter vs stranger/enemy, comic vs genuine menace, intimacy/respect shifts (pronoun and negation-form changes are part of voice).
4. **Match relative position, not words.** Same P level + same character band + same relationship context → same Indonesian strength band. A source word need not map to the same-numbered Indonesian band if Indonesian conversational convention places the natural equivalent elsewhere — but the mapping used must be the recorded band for that voice, so QA can check it.
5. **Select wording by function** (Section 6): what the expression does — intensifies, dismisses, insults directly, expresses contempt about a third party, panics — before choosing the Indonesian word.
6. **Run both-direction guards:** (a) addition guard — if the source is P0–P1, the translation stays P0–P1 however high E is; (b) softening guard — if the source is P2–P3 from a voice whose observed range includes P2–P3, rendering it P0–P1 (menyebalkan, pergi sana, dropped) is a defect unless a documented owner decision says otherwise.
7. **Flag, don't guess.** Uncertain attribution, uncertain function, or a line outside every observed range is marked ⏳/UNCERTAIN in the changelog with the competing readings, per existing QA severity practice.

## 4. Emotional and Profanity Intensity System

### Emotional intensity (E) — how strongly the character feels/sounds
- **E0 Calm:** neutral statement, dry remark.
- **E1 Annoyed/amused:** irritation, teasing, casual contempt.
- **E2 Angry/frightened:** direct confrontation, fear, grief breaking through.
- **E3 Panic/desperate/threatening:** caps, threats, fragmentation, repetition, loss of control.

### Profanity intensity (P) — how vulgar/insulting the language itself is
- **P0 Non-profane/mild:** apa-apaan, astaga, ya ampun, sial as filler, descriptive contempt. Surprise/annoyance without vulgarity.
- **P1 Casual profanity:** sial, sialan, benda sialan; omong kosong only where contempt is genuinely low. Punctuation/intensifier, not a directed personal attack.
- **P2 Direct insult/contempt:** brengsek, bajingan, dasar + insult, kau-shift where the relationship supports it. Directed at a person or expressing real contempt about one.
- **P3 Strong profanity/extreme verbal intensity:** source FUCK-tier or equivalent vulgar peak in context. Defined by linguistic function and vulgarity, not by capitalization alone.

### Interaction (axes move independently)
- "GET THE HELL OUT!!!" = E3/P1 — panic volume, mild vocabulary. Indonesian caps + context carry it; no vulgarity needed.
- "You're a real bitch Kat, you know that?" = E2/P2 — controlled delivery, real insult. Softening to menyebalkan would lose the P2 contempt.
- "What. The. FUCK." = E3/P3 — both peak. Current "Apa. Apaan. SIALAN." is E3 presentation with P1–P2 wording: acceptable only as a deliberate convention (owner decision 2 permits SIALAN contextually; a stronger peak is permitted for already-strong voices).
- "Red's being a little bitch about it" = E1–E2/P2 — low emotion, real contempt. This is the case softening guards exist for: calm delivery does not license P0 wording.
- Lacie/Kat panic = E3/P0–P1 — fragmentation, repetition, caps. Adding P2–P3 vocabulary to "match" the emotion would be a voice error and violates owner decision 6.

No Indonesian word always equals one P level: sialan can be P1 filler or, in caps at a peak, the chosen P3-position rendering; bajingan ranges P2 contempt to near-P3 with kau + caps + threat content. Judge by function, voice, relationship, and naturalness together.

## 5. Character Calibration Profiles

Observed ranges from Stage 4.1 evidence as corrected by Stage 4.2. **Ranges are observations, not absolute restrictions**; absence of profanity is never proof of a Level 0 ceiling.

| Character/cluster | Attribution | Speaking style | Observed P range (normal → outburst) | Exceptional | ID strategy | Limitations |
|---|---|---|---|---|---|---|
| Moth siblings (tent cluster) | Cluster CONFIRMED; individual UNCERTAIN | Loud sibling bickering, comic-menacing; aku/kamu → kau in anger | P1–P2 → P2–P3 | FUCK line P3; caps kill-threat | sialan, bajingan, benda sialan, kau+caps threats (positive control, do not change) | Do not split siblings; calibrate at cluster level |
| Prisoner under Red's house | HIGH | Gruff bargaining; contempt for Red is characterization | P1–P2 → P2 observed | Unknown | bajingan band (kecil/sombong), gruff syntax; avoid bureaucratic verbs | No P3 evidence; unknown ≠ impossible |
| Saki | HIGH (key/notebook chain) | School-peer, sarcastic, direct | P1–P2 → P2; panic E3/P1 | Caps panic | brengsek anchor for her peer insult; dasar + insult | Exact speaker metadata absent on key lines |
| Lacie | HIGH representative | Polite-child; tidak with respected figures, nggak with peers | P0–P1 → P0–P1 observed | Unknown | apa-apaan, sial, astaga, ya ampun; emotion via fragmentation/repetition | No strict ceiling proven; rarity is characterization |
| Kat | HIGH representative | Dry, teasing, self-deprecating | P0–P1 → P0–P1 observed | Unknown | Mild exclamation, dry sarcasm; she receives stronger insults than she uses | No strict ceiling proven |
| Rune | INSUFFICIENT EVIDENCE (profanity) | Playful trading partner, "Nona Lacie" | None observed strong | Unknown | No calibration beyond source; do not assign Red B1F strong lines to Rune | Strong lines in that file are prisoner's (HIGH) |
| Sai | INSUFFICIENT EVIDENCE (ceiling) | Controlled, teasing, formal-leaning | None observed | Unknown | Preserve restraint; intensity via sarcasm | Absence ≠ Level 0 absolute |
| Kett | INSUFFICIENT EVIDENCE (ceiling) | Formal saya/Anda | None observed | Unknown | Preserve formality | Absence ≠ Level 0 absolute |
| Miss Knives / Wisteria | Insufficient/mixed | Polite menace, ritual language | P0–P1 literal curse; E high, P low | "BURN IN HELL" literal neraka | Polite menace; literal curse stays literal | Do not treat curse vocabulary as casual profanity |
| Hiro, Iris, Juli, Kaya, Alba (individual), Red, Glen, Spider | INSUFFICIENT EVIDENCE / UNCERTAIN | — | — | — | Scene-register judgment only; flag ⏳ | Juli attribution for Club_Occult:285 unresolved; Red spoken about, not heard swearing |

## 6. Indonesian Expression Guidelines

Selection criteria, applied together: semantic meaning, pragmatic force (what it does to the listener), naturalness in spoken Indonesian, character voice, relationship dynamics (peer/stranger/enemy, intimacy, power), and emotional context. No one-to-one English→Indonesian mapping.

- **Sial / sialan:** the workhorse P1 intensifier/filler (damn, shit-as-punctuation, benda sialan). In caps at a peak ("SIALAN") it is the existing FUCK-tier convention — contextually acceptable per owner decision 2, and honestly one band softer in vulgarity; where a stronger peak is chosen, it is reserved for P3 lines from voices already observed at P2–P3 (moth cluster; by extension prisoner/Saki only if a P3 source line is attributable to them), never introduced for Lacie/Kat/Sai/Kett.
- **Brengsek:** established P2 anchor for Saki-style peer direct insult ("Kamu benar-benar brengsek, Kat" — best-scored profanity sample, Stage 2: 8.5). Suits peer conflict where the insult is personal and confrontational. Not a universal bitch/asshole equivalent.
- **Bajingan:** established P2 anchor for prisoner/moth contempt ("bajingan sombong", "bajingan kecil", tent directed insults), including contempt about an absent third party. Gruffer, more adult register than brengsek in this corpus. Not a universal equivalent either; choice between the two follows voice + relationship, per owner decision 3.
- **Mild band (P0):** apa-apaan, astaga, ya ampun, sial (filler) — the protagonists' established register and a positive control; protect it from both strengthening and flattening.
- **Descriptive softeners (menyebalkan, pergi sana, omong kosong, benda menjijikkan):** legitimate only where source P is genuinely low or the speaker's observed range is mild. Used for P2 contempt from a P2 voice, they are the confirmed softening defect. Omong kosong in particular reads dismissive-of-content, not profane; it fits "bullshit"-as-nonsense, not shit-as-intensifier.
- **Kau-shift and caps:** relationship/intensity markers, not profanity themselves. Kau in anger from moth/prisoner voices is established and transfers threat lines at full strength (positive control); introducing kau for mild/formal voices to raise intensity is an addition-guard violation.
- **Dasar + insult, bocah + adjective:** contempt constructions; check band — "bocah menyebalkan" rendered brat below its P2 position in the moth cluster. Construction choice must still land in the voice's band.
- **Literal curse/ritual vocabulary** (neraka, terkutuk in ritual sense) stays literal; it is story content, not register.

## 7. Translation QA Checklist

Per profane/insulting/emotionally charged line (apply to pre-flagged lines, not every line — checklist-fatigue mitigation from Stage 4):

1. Speaker identified? Attribution confidence recorded? If UNCERTAIN/UNATTRIBUTABLE, is the line flagged ⏳ and judged by scene register only?
2. Source scored E and P independently? Literal uses excluded from P?
3. Indonesian scored E and P independently? P position matches source P within the character's observed range?
4. Addition check: any profanity, kau-shift, or insult in ID with no source P support? (Fail → remove or owner-flag.)
5. Softening check: source P2–P3 from a P2–P3 voice rendered P0–P1, descriptive, or dropped? (Fail → raise to band or owner-flag.)
6. Voice check: wording inside this character's observed range and signature habits (pronouns, negation form, particles)? Deviation scene-justified (anger/intimacy shift) or drift?
7. Relationship check: insult strength fits peer/stranger/enemy and power dynamic of this scene, not just the dictionary?
8. Emotion/profanity separation: is E carried by caps/fragmentation/repetition where P is low, instead of by added vulgarity? Is low-E contempt (E1/P2) preserved rather than softened?
9. Naturalness: read aloud — would this character say this insult in Indonesian, unscripted? Awkward calque insults fail even if band-correct.
10. Consistency: same P + same voice elsewhere rendered in the same band? Positive controls (threat caps/kau, apa-apaan band, Saki brengsek) untouched?
11. Frequency: after any approved sweep, per-character profanity frequency compared before/after; increases must trace to source P, not to calibration enthusiasm.

Severity follows existing QA practice: meaning/voice reversal CRITICAL; band softening/strengthening in a characterizing line MAJOR; within-band word choice MINOR; attribution/function doubt UNCERTAIN/⏳.

## 8. Module Integration Plan

Proposal only — exact insertion points for when implementation is authorized; nothing edited now.

- **Module B (primary home):** insert this standard as the profanity/intensity calibration clarification under Module B's existing intensity-matching principle: two-axis E/P scoring, observed-range table (project-specific instance recorded in project memory, framework in Module B), both-direction guards, FUCK-tier contextual rule. Rationale: Module B already owns emotional intensity; Stage 3 found the gap was a missing decision + ladder, not a missing principle.
- **Module A:** cross-reference only — insult/idiom lines with no retrieved equivalent use Module A's fallback procedure (function first, reconstruct don't map) with P-band as an effect-check criterion. No text change needed beyond a pointer.
- **Module C:** casual-dialogue checklist gains one item: profanity band fits casual register of this speaker (bureaucratic softening — "melakukan apa pun secara gratis" — is a naturalness fail, not only a profanity fail). Narration/formal dialogue remain exempt.
- **Module D:** diction-trap list gains profanity false friends: omong kosong ≠ shit-intensifier; menyebalkan ≠ bitch-contempt; pergi sana ≠ piss off. Instances of existing dictionary-first rule, not new mappings.
- **Module E:** unchanged; not applicable to single-source Paper Lily.
- **Project memory / QA:** per-character observed-range table recorded as project decision (precedence: owner decisions > package); QA calque sweep gains the Section 7 checklist for pre-flagged profanity lines; regression set (Stage 4 design) includes profanity samples spanning P0–P3 with positive controls, judged per-dimension.
- **Master Prompt:** untouched. No Module F. Level 5 freeze respected: writing any of this into the skill requires separate owner authorization.

## 9. Known Limitations

- Most `.po` entries lack speaker metadata; attribution is scene-context based. Cluster-level calibration (moth siblings, prisoner, Saki, protagonist band) is reliable; individual sibling lines, Juli at Club_Occult:285, and some Global.po lines remain UNCERTAIN/UNATTRIBUTABLE and must not drive character rules.
- Corpus is 64 marker hits across 143 files; characters marked INSUFFICIENT EVIDENCE may swear in unattributable or unmarked lines. Observed ranges will need revision if attributable evidence appears.
- P-band boundaries are relative and context-sensitive; Indonesian insult strength varies by region, age group, and medium. Bands are calibrated to this game's established renderings and positive controls, not to Indonesian in general.
- FUCK-tier has no established stronger Indonesian equivalent in the current text; any stronger peak chosen later is a new convention requiring its own consistency pass.
- This standard governs profanity/insult calibration only; it does not resolve Stage 1–3's other weaknesses (novel idioms, casual-dialogue formality drift, temporal traps), which have their own Stage 4 designs.

## 10. Implementation Recommendations

When and only when authorized, in this order:

1. Record this standard + Section 5 table as a project decision in project memory; changelog-first.
2. Targeted sweep limited to lines below/above their voice's band (known candidates: prisoner menyebalkan + dropped shit-for-free, Saki piss off, forum funniest shit, moth brat line, omong kosong intensifier cases) — full EN/current/proposed/alternative format with context, owner approval before applying. Uncertain-attribution lines excluded or separately flagged ⏳.
3. Protect positive controls explicitly in the sweep scope statement.
4. Decide FUCK-tier peak wording only if a P3 line is in sweep scope; otherwise retain SIALAN convention and record it.
5. Run Stage 4 regression design (profanity subset + positive controls) after any sweep; per-dimension reporting, no averaging away drops.
6. Frequency audit per character before/after (checklist item 11) as the overuse guard.
7. Skill-level integration (Section 8) only under separate authorization respecting the Level 5 freeze.

## 11. Final Approval Requirements

Implementation requires explicit project-owner authorization covering, separately as applicable:

1. ⏳ Approve this standard as the governing profanity calibration framework for Paper Lily (or amend).
2. ⏳ Authorize the targeted sweep scope in Section 10.2 (changelog review still required per line/batch before applying).
3. ⏳ FUCK-tier: retain SIALAN convention, or authorize a stronger peak for P3 lines from already-strong voices, with wording approved in changelog.
4. ⏳ Uncertain-attribution lines: exclude from sweep, or review scene-by-scene with ⏳ flags.
5. ⏳ Skill/module integration (Section 8) — separate from project sweep authorization.

Until then: no edits, no sweep, no implementation. Stop, waiting explicit authorization.
