# Paper Lily Stage 4.5.1 — Candidate Register Verification
Date: 2026-12-16 · Mode: EVIDENCE VERIFICATION ONLY · No translation edits, no file modifications, baseline/backup untouched

## Executive Summary
- All 45 candidates + 15 positive controls verified against staged baseline `.po` files: **60/60 EN exact, 60/60 ID exact, 60/60 file:line exact** (line = `msgid` line). No duplicates (0 duplicate locations, 0 duplicate EN), no candidate/control overlap.
- **Major correction — speaker attribution:** Stage 4.5 treated the nearest `msgctxt …dlg.<name>` as per-line speaker CONFIRMED. That is not supported: `msgctxt` appears at dialogue-block starts / some speaker changes, the token is sometimes the addressee or scene character, and lines inside a block alternate speakers with no metadata. Re-attributed from ±3-entry context + addressee/self-reference cues; most are now HIGH CONFIDENCE or UNCERTAIN, none claimed CONFIRMED from msgctxt alone (forum lines are CONFIRMED by in-text usernames).
- **Classification correction:** “Verified = Stage 1/2 score <8.0” overstates proof; a low score is a review signal. Reclassified on demonstrable-defect evidence: 20 Verified defects, 4 Suspected-but-ready, 12 Suspected/needs-context-or-owner-call, 9 Not-a-defect.
- **Priority correction:** P0 3 (unchanged), P1 13→4, P2 29 (of A+B). Nine P1s were awkward-but-understandable (P2 by Stage 4.4 criteria); S015 temporal twin likewise P2.
- **Profanity correction:** 9 candidates removed as not-a-defect, mostly `hell`-intensifier omissions where caps/punctuation/`kau` already preserve emotional intensity (E) and explicit profanity (P) is not required. Conversely S008/S009 show **Sai does use casual profanity** (`funniest shit`, `what the hell`) — Stage 4.1/4.2 “Sai zero profanity” must not be used as a ceiling.
- Final disposition: **A Ready for owner review 24 · B Needs more context/owner call 12 · C Not a defect — remove 9 · D Duplicate 0 · E Positive control protected 15.**

## Source and Target Verification
Method: parsed all referenced staged `.po` files (multiline msgid/msgstr aware), matched register EN/ID/location exactly, inspected ±3 neighbouring entries, checked duplicates/overlap, recomputed PC hashes.
- EN/ID/location: 60/60 exact. Register ±1 context neighbours are the true adjacent entries (truncated in register display only).
- Duplicates: none. V006+S014 are distinct twin lines of one pattern (`menurutku pribadi`, Bathroom:196/199) — keep both, review as one pattern. No other overlap.
- Speaker: see disposition table. Notable reversals: V002 antagonist→Kat (not Kat), V009 girl1/Saki→Kat (not Kat), V013 hooded figure→Kat (not Kat), V019 Lacie (not Sai), V027 moth (not Lacie), V028 Kat (not Annie), V029 prisoner (not Lacie), V030 Lacie (not Aoi), S008 Sai (not Lacie), S006 Lacie (not MK). V005/PC09 `dlg.unknown` = prisoner, HC. V007/V011/V016/V017/V020/V021 “non-dialogue/system” labels are wrong — they are dialogue/narration lines following a `.choice.` context; speakers corrected in table.

## Classification Corrections
- Verified (demonstrable defect): V001–V016, V018, V022, V027, V029 (20).
- Suspected but ready for owner review: S004, S008, S010, S014 (4) — evidence sufficient to present, correction still owner-approved per line.
- Suspected / needs context or owner call (B): S015, V019, V020, V021, V024, V025, V026, V028, V030, S001, S002, S009 (12). Includes FUCK-tier peak V026 (pending owner decision) and uncertain-speaker S001/S002.
- Not a defect (C): V017, V023, S003, S005, S006, S007, S011, S012, S013 (9). Remove from candidate list; do not “fix” by adding profanity.
- No suspected candidate was upgraded on score alone; upgrades above rest on grammar/semantic evidence in context (S010 grammar, S014 twin pattern, S008/S004 voice flattening).

## Priority Corrections
- P0 (3, unchanged): V001 broken grammar, V002 lively/alive meaning shift, V003 past-intention reversal.
- P1 (4): V005, V008, V009, V010 — significant idiom/profanity-voice problems.
- P2 (29 of A+B): all other ready/needs-context candidates. Downgraded from P1: V004, V006, V007, V011, V012, V013, V014, V015, S015 — awkward/minor, meaning recoverable.
- C candidates carry no priority.

## Profanity Review
E (emotional) and P (profanity) assessed separately per Stage 4.3/4.3.1.
- `hell` is usually a P1 intensifier, not explicit profanity: S003, S007, S011, S012, S013 preserve E via caps/punctuation/`apaan` — not defects. S001/S002/S009 remain B only because rough-voice context may justify a mild marker; speaker evidence gates any strengthening.
- Meaningful P-loss kept as candidates: V005 (bitch→menyebalkan, prisoner), V009 (piss off softened, Saki), V029 (shit dropped, prisoner), S008 (funniest shit dropped, Sai), S010 (bitch softened + grammar), V001 (hell dropped but bajingan compensates — defect is grammar/idiom, not P).
- V026 FUCK→SIALAN: contextual peak is an owner decision (Stage 4.3), disposition B, not an automatic defect.
- V017/V023 truncated/euphemistic profanity (`What the-!`, `darn`) correctly not restored.
- New evidence: Sai casual profanity S008/S009 — character calibration for Sai must be revised from “zero” to observed P1 casual use before any sweep; do not apply a Level-0 ceiling to Sai.

## Positive Control Verification
- 15/15 EN exact, ID exact, location exact. Hash formula verified: `SHA-256(EN + "\0" + ID)` matches all 15 recorded hashes.
- 0 overlap with candidate locations/EN. All 15 disposition **E — POSITIVE CONTROL, PROTECTED**; do not modify.
- Speaker-label corrections (protection unchanged): PC05 likely Lacie not narrator; PC07 prologue_girl1/Saki HC; PC09 prisoner HC; PC02/PC14 UNCERTAIN; PC15 forum CONFIRMED in-text. Others HC as registered.

## Final Candidate Disposition
A=READY FOR OWNER REVIEW · B=NEEDS MORE CONTEXT · C=NOT A DEFECT — REMOVE · D=DUPLICATE (none) · E=POSITIVE CONTROL — PROTECTED (PC01–PC15, see above)

| ID | Disp. | Revised priority/class | Speaker (corrected) | Verification rationale |
|---|---|---|---|---|
| PL45-V001 | A | P0 Verified | moth sibling (terrarium), HC | Broken grammar 'sudah jadi tamat kamu'; dead-meat idiom lost. Hell dropped but 'bajingan' compensates P. |
| PL45-V002 | A | P0 Verified | nightmare antagonist → Kat, HC; NOT Kat | 'lively'→'lebih hidup' reads alive-vs-dead, meaning shift in taunt context. |
| PL45-V003 | A | P0 Verified | Lacie, HC | Past intention 'wasn't going to'→future 'tidak akan'; temporal reversal. |
| PL45-V004 | A | P2 Verified (was P1) | Lacie internal, HC | 'Joke's on you' reversal lost; formal 'tidak' in casual internal voice. Meaning broadly recoverable → P2. |
| PL45-V005 | A | P1 Verified | prisoner, HC (dlg.unknown) | 'little bitch' contempt → neutral 'menyebalkan'; strong-voice softening. |
| PL45-V006 | A | P2 Verified (was P1) | Hiro, HC | 'menurutku pribadi' redundant calque; understandable → P2. Pair with S014. |
| PL45-V007 | A | P2 Verified (was P1) | Lacie narration/internal, HC; not forum/system | 'titik di mana' English frame; awkward, meaning intact → P2. |
| PL45-V008 | A | P1 Verified | UNCERTAIN (Rune/Lacie exchange) | 'Give me a break' exasperation → 'beri aku kelonggaran' (leniency) wrong sense. |
| PL45-V009 | A | P1 Verified | prologue_girl1/Saki → Kat, HC; NOT Kat | 'Piss off' vulgar dismissal softened + stiff 'berikan itu padaku'. |
| PL45-V010 | A | P1 Verified | Lacie, HC | 'screw loose' literal 'sekrup yang lepas' calque, not Indonesian idiom. |
| PL45-V011 | A | P2 Verified (was P1) | moth sibling, HC; not system | 'pretty' intensifier → 'cukup' (enough) weakens/reverses degree; 'metal' retained slang. |
| PL45-V012 | A | P2 Verified (was P1) | Lacie, HC | 'Bagaimana...' calque weakens despair; understandable → P2. |
| PL45-V013 | A | P2 Verified (was P1) | hooded figure → Kat, HC; NOT Kat | 'melakukan apa yang kamu lakukan' + formal 'tidak akan' drift. |
| PL45-V014 | A | P2 Verified (was P1) | Lacie, HC | 'memastikan energiku tetap terjaga' stiff/formal in casual monologue. |
| PL45-V015 | A | P2 Verified (was P1) | Sai, HC | 'apa yang membuatmu melakukan ritual mematikan' stiff frame. |
| PL45-S015 | B | P2 Suspected (was P1) | Lacie narration, HC | Past counterfactual flattened to future conditional; in context meaning largely preserved — owner judgment. |
| PL45-V016 | A | P2 Verified | UNCERTAIN (peer → Ponytail/Kat) | 'don't chicken out on me' → 'jangan pengecut' loses verb/teasing force. |
| PL45-V017 | C | — Not a defect | UNCERTAIN | 'What the-!'→'Apa—!' natural startle; truncated mild profanity need not be restored. |
| PL45-V018 | A | P2 Verified | Lacie, HC | 'hearing things' (hallucinated sounds) → 'mendengar sesuatu' (hearing something) semantic weakening. |
| PL45-V019 | B | P2 Suspected | Lacie, HC; NOT Sai | 'No shit' dropped, bode wordplay flattened; core meaning clear. Register call for owner. |
| PL45-V020 | B | P2 Suspected | Sai, HC; not system | 'a shiny' slang noun flattened to descriptive phrase; acceptable-or-not is style judgment. |
| PL45-V021 | B | P2 Suspected | Kat narration, HC; not system | Formal 'tingkat keputusasaan tertentu yang dibutuhkan' — awkward but register may suit narration. |
| PL45-V022 | A | P2 Verified | Tomas_B (in-text), CONFIRMED | 'happy to have this site' → 'senang punya situs ini' implies ownership; semantic shift. |
| PL45-V023 | C | — Not a defect | Kat internal, HC; not narrator | 'darn' is a euphemism; omission in casual 'nggak' line is acceptable, no intensity loss of substance. |
| PL45-V024 | B | P2 Suspected | xXOccultfanXx (in-text), CONFIRMED | Censor pattern a**→b*jingan mismatch + formal 'yang merasa berhak'; forum-register judgment. |
| PL45-V025 | B | P2 Suspected | Lacie internal, HC | 'put up with it'→'menahannya' slight object shift; understandable. |
| PL45-V026 | B | P2 Suspected | Lacie, HC | FUCK→SIALAN + 'Apa. Apaan.' redundancy; peak choice is pending owner decision, not auto-defect. |
| PL45-V027 | A | P2 Verified | moth sibling, HC; NOT Lacie | 'Hate that crap' → formal 'Benci benda menjijikkan itu' voice/register mismatch. |
| PL45-V028 | B | P2 Suspected | Kat, HC; NOT Annie | 'ambitious idiot' label → 'bodoh yang ambisius' humor/word-order weakening; style judgment. |
| PL45-V029 | A | P2 Verified | prisoner, HC; NOT Lacie | 'doing shit for free' profanity dropped for established strong voice; 'secara gratis' stiff. |
| PL45-V030 | B | P2 Suspected | Lacie internal, HC; NOT Aoi | 'bad with words' → 'seburuk ini dalam berkata-kata' awkward; meaning clear. |
| PL45-S001 | B | P2 Suspected | UNCERTAIN (rough owner figure) | 'The hell you got...' hell-intensifier dropped; speaker unconfirmed, no character strengthening without evidence. |
| PL45-S002 | B | P2 Suspected | UNCERTAIN (same figure) | 'the hell is this thing' → neutral question; 'Ugh' preserved. Pair with S001. |
| PL45-S003 | C | — Not a defect | Aoi, HC | Panic E3 preserved by context/punctuation; 'hell' (P1) need not become explicit profanity. |
| PL45-S004 | A | P2 Suspected→ready | Alba, HC | 'who the hell are you' hostility → neutral 'kamu sendiri siapa'; voice flattening. |
| PL45-S005 | C | — Not a defect | Milion, HC | 'this shit' = this mess; 'kekacauan ini' is semantically accurate, P-drop immaterial. |
| PL45-S006 | C | — Not a defect | Lacie (blessing memory), HC; not MK | 'going to hell' idiom meaning preserved by 'akan hancur'. |
| PL45-S007 | C | — Not a defect | moth sibling, HC | Caps + 'kau diam' preserves E3; hell-intensifier omission is not a defect. |
| PL45-S008 | A | P2 Suspected→ready | Sai, HC; NOT Lacie | 'funniest shit' casual profanity dropped; also new evidence Sai does use casual profanity. |
| PL45-S009 | B | P2 Suspected | Sai, HC | 'What the hell...' neutralized; E preserved by punctuation — owner register call. Second Sai hell-line. |
| PL45-S010 | A | P2 Suspected→ready | UNCERTAIN (peer about Saki) | 'semenyebalkan yang dia pura-purakan' ungrammatical/awkward + bitch softened. |
| PL45-S011 | C | — Not a defect | UNCERTAIN (girl3/Saki cluster) | Caps 'PERGI DARI SINI!!!' preserves E3; hell need not be explicit. |
| PL45-S012 | C | — Not a defect | UNCERTAIN (peer cluster) | Caps question preserves E3 panic/anger; hell omission not a defect. |
| PL45-S013 | C | — Not a defect | UNCERTAIN | 'Apa... apaan?' captures 'What... the hell?' naturally. |
| PL45-S014 | A | P2 Suspected→ready | Hiro, HC | Twin of V006 'menurutku pribadi' calque; treat as one pattern, two lines. |

## Revised Candidate Statistics
- Candidates: 45 → A 24, B 12, C 9, D 0. Actionable register (A+B): 36.
- Priority (A+B): P0 3, P1 4, P2 29.
- Classification: Verified defect 20, Suspected-ready 4, Suspected/needs-context 12, Not-a-defect 9.
- Positive controls: 15 protected, hashes verified.
- Corpus share: actionable 36/8,872 entries (0.41%); no whole-corpus claim.

## Unresolved Cases
- ⏳ V026 FUCK-tier peak (SIALAN vs stronger) — owner decision.
- ⏳ S001/S002 speaker identity (rough owner figure, ending 1-11) — scene-register only until confirmed.
- ⏳ V008 speaker (Rune vs Lacie) — idiom defect stands regardless; voice calibration gated.
- ⏳ Sai profanity profile revision (S008/S009 evidence vs earlier zero-profanity claim).
- ⏳ B-list style calls (V019–V021, V024, V025, V028, V030, S015): owner taste/register decisions, not proven errors.

## Owner Decisions Required
- ⏳ Approve A-list (24) for Phase 3 changelog in full EN/current/proposed/alternative format; decide whether B-list (12) is included or held.
- ⏳ Confirm C-list (9) removal with no profanity added.
- ⏳ FUCK-tier peak for V026; uncertain-speaker handling for S001/S002.
- ⏳ Accept corrected speaker attributions and Sai P1 evidence before any character-calibrated sweep.

---
Explicit statement: Stage 4.5.1 was verification only. No translation edits, file modifications, replacements, sweep, regression, module/config changes, or baseline/backup alteration. Stop and wait for explicit owner authorization.
