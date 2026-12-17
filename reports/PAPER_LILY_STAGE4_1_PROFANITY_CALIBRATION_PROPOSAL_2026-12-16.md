# Paper Lily Stage 4.1 — Character-Differentiated Profanity Calibration Proposal

Date: 2026-12-16. Mode: evidence-based analysis and proposal only.
Approved decision: Option 3 — character-differentiated profanity ceiling.
No translated files, Modules A–E, or Master Prompt were modified. No sweep or implementation was performed.

## 1. Executive Summary

A scan of the 143 staged Indonesian `.po` files for English profanity/insult markers
(fuck, shit, bitch, damn, hell, asshole, piss, crap, jerk, idiot, stupid, brat, bastard)
found **64 matching entries**. Excluding literal uses (hell = neraka in verse/ritual,
bloody = berdarah, stupid as plain adjective in signage), the genuine profanity/insult
corpus is concentrated in a small number of voices:

- **Habitual strong voices:** the moth siblings at the lakeside tent, the prisoner under
  Red's house (Red B1F), and Saki in the Prologue occult club. These characters swear
  casually, insult directly, and reach caps-lock outbursts.
- **Mild/rare voices:** Lacie and Kat mostly use Level 0–1 exclamations
  (apa-apaan, sial, astaga, ya ampun); their rare stronger lines are emotional peaks,
  and rarity is part of their characterization.
- **Formal/controlled voices:** Kett and Sai show no profanity in the scanned corpus;
  their intensity is carried by formality, sarcasm, and restraint. Giving them casual
  profanity would be a voice error, not a fidelity gain.

Current Indonesian rendering is inconsistent for the same source intensity, exactly as
Stage 1–3 found: `bitch` → **brengsek** (strong) in one scene but **menyebalkan**
(weak) in two others; `FUCK` → **SIALAN**; `piss off` → **pergi sana**;
`shit for free` → profanity dropped entirely; while threat lines with caps + **kau**
transfer at full strength. The proposal below therefore calibrates **per character**,
not per word: same tier + same character band → same Indonesian strength band.

**Critical limitation:** most `.po` entries carry no speaker metadata (`msgctxt` exists
only on some entries). Speaker attribution below is from scene/file context and
neighbouring dialogue, and is flagged where uncertain. Characters without enough
attributable evidence are marked INSUFFICIENT EVIDENCE rather than assigned a ceiling.

## 2. Methodology

1. Extracted all EN→ID pairs matching profanity/insult markers from the staged `.po` files
   (64 hits), then manually excluded literal/non-profane uses.
2. Classified each remaining example by source intensity:
   - **Level 0** — non-profane / mild expressions (damn it as filler, crap, hell in
     "what the hell", geez, holy crap).
   - **Level 1** — casual profanity (shit, damn as intensifier, no shit).
   - **Level 2** — direct insults/contempt (bitch, asshole, jerk, piss off, little shit).
   - **Level 3** — strong emotional outbursts (FUCK caps, kill threats, BURN IN HELL).
3. Assessed Indonesian intensity on the same scale, noting softening, matching, or
   exaggeration.
4. Grouped evidence by character/scene cluster; where attribution is uncertain, the
   cluster is named by scene instead of inventing a speaker.
5. Distinguished confirmed observations (quoted pairs), reasonable interpretations
   (voice characterization), and proposed calibration decisions (Section 5).

## 3. Source Evidence

### 3.1 Habitual strong voice — moth siblings, lakeside tent

| EN | ID (current) | Location | Source level | ID assessment |
|---|---|---|---|---|
| IF YOU LET THAT SHIT FREE I'LL COME OUT AND KILL YOU BOTH MYSELF!!! | KALAU KAU LEPASKAN MAKHLUK SIALAN ITU, AKU AKAN KELUAR DAN MEMBUNUH KALIAN BERDUA SENDIRI!!! | events_Ch1_Forest_Lakeside_Tent_Exterior.po:25 | 3 threat | Matched. Caps + kau carries menace (Stage 1 scored 9.0). |
| Hurry the hell up already! | Cepatlah, sialan! | Tent_Interior.po:13 | 1 | Matched, natural. |
| Oh my god. The silence. It's so damn good. | Ya Tuhan. Keheningan ini. Enak sekali, sialan. | Tent_Interior.po:22 | 1 (positive intensifier) | Matched; sialan as intensifier works. |
| You shut the hell up. You're dead meat, jerk. | Kamu diam saja. Kamu sudah jadi tamat kamu, bajingan. | Tent_Interior.po:68 | 2–3 | Bajingan matched; sentence frame broken (known critical, Stage 1). |
| ...Damn. That was pretty metal. | ...Sial. Itu tadi cukup metal. | Tent_Interior.po:113 | 1 | Slightly softened; pretty = intensifier lost. |
| Get that shit away from me. / Hate that crap. | Jauhkan benda sialan itu dariku. / Benci benda menjijikkan itu. | Tent_Interior.po:173/176 | 1 | First matched, second softened to descriptive. |
| Just take the stupid doorknob and leave! | Ambil saja gagang pintu bodoh itu dan pergi! | Tent_Interior.po:182 | 0–1 | Matched contempt. |
| What. The. FUCK. | Apa. Apaan. SIALAN. | Tent_Interior.po:224 | 3 | Softened one band; format preserved. |
| Hey blondie, take this stupid piece of shit and throw it in the lake or something. | Hei pirang, ambil benda bodoh sialan ini dan lempar ke danau atau semacamnya. | events_Ch1_Global.po:2758 | 2 | Matched. |
| UGH WILL YOU AT LEAST SHUT THE HELL UP WHILE I'M TALKING!? | UGH BISA NGGAK KAU DIAM SETIDAKNYA SAAT AKU BICARA!? | events_Ch1_Global.po:2786 | 3 | Matched via caps + kau. |
| We won't be for long because this obnoxious brat is going to make me kill myself. | Kami nggak akan jadi ngengat lama-lama, soalnya bocah menyebalkan ini akan membuatku bunuh diri. | events_Ch1_Global.po:2783 | 2 (brat) | Softened; bocah menyebalkan is mild. |

Context: sibling bickering, caterpillar/moth-girl scenes, salt incident. Profanity is
habitual and comic-menacing, not rare. **Confirmed:** this cluster is the game's
strongest regular voice.

### 3.2 Habitual strong voice — prisoner under Red's house

| EN | ID | Location | Level | Assessment |
|---|---|---|---|---|
| Even that smug asshole hasn't been around. | Bahkan bajingan sombong itu juga nggak kelihatan. | events_Ch1_Red_B1F.po:67 | 2 | Matched. |
| Look girlie, I hate doing shit for free. | Dengar, cewek, aku benci melakukan apa pun secara gratis. | Red_B1F.po:209 | 1–2 | Profanity dropped; register turns bureaucratic. |
| Red's being a little bitch about it. | Red bersikap menyebalkan soal itu. | Red_B1F.po:473 | 2 | Softened two bands; petty contempt lost. |
| Why not follow Red? That little shit left through here last time. | Kenapa nggak ikuti Red? Bajingan kecil itu pergi lewat sini terakhir kali. | Red_B1F.po:531 | 2 | Matched. |

Context: caged prisoner bargaining with Lacie; contempt for Red is characterization.
The same speaker gets bajingan twice and menyebalkan once for equivalent contempt —
the clearest within-character inconsistency in the corpus.

### 3.3 Prologue occult club — Saki (and peers)

| EN | ID | Location | Level | Assessment |
|---|---|---|---|---|
| Don't mind Saki. She's not the bitch she pretends to be. | Jangan pedulikan Saki. Dia nggak semenyebalkan yang dia pura-purakan. | events_Prologue_Club_Occult.po:285 | 2 (about Saki, speaker likely Juli — uncertain) | Softened; also changes trait claim. |
| You're a real bitch Kat, you know that? | Kamu benar-benar brengsek, Kat, tahu nggak? | Club_Occult.po:674 | 2 | Matched, strong. Best-scored profanity sample (Stage 2, 8.5). |
| Now I feel like an idiot for worrying. Hope you enjoyed my key. | Sekarang aku merasa seperti orang bodoh karena khawatir. Semoga kamu puas pakai kunciku. | Club_Occult.po:680 | 0–1 self-insult | Matched. |
| Piss off, Kat. And give me that! | Pergi sana, Kat. Dan berikan itu padaku! | Club_Occult.po:780 | 2 | Softened; vulgar dismissal becomes neutral. |
| Geez... Stuff it. I don't want your stupid notebook. | Ya ampun... Diamlah. Aku nggak mau buku catatan bodohmu. | Club_Occult.po:820 | 0–1 | Matched mild. |
| GET THE HELL OUT!!! / WHAT THE HELL ARE YOU DOING TO HER!? | PERGI DARI SINI!!! / APA YANG KAMU LAKUKAN PADANYA!? | Club_Occult.po:877/917 | 3 panic | Intensity carried by caps/context; hell dropped acceptably. |

Context: school peers, key/notebook conflict, then ritual panic. Saki's normal ceiling
is Level 2 directed insult; panic lines are Level 3 by situation, not vocabulary.

### 3.4 Mild/rare voices — Lacie and Kat (attribution partly contextual)

Representative mild lines in Lacie/Kat scenes: "What the hell!?" → "Apa-apaan ini!?"
(Global.po:88, BlackPass_Classroom.po:54); "Damn it." → "Sialan." (Global.po:98);
"Crap, it woke up." → "Sial, dia bangun." (Global.po:457); "Oh crap, the doors are
gone!" → "Oh sial, pintunya hilang!" (MK_Livingroom.po:38); "Holy crap, this room is
worse..." → "Ya ampun, kamar ini lebih buruk..." (Global.po:3184);
"(What the hell was that!?)" → "(Apa-apaan itu tadi!?)" (Prologue_Global.po:328);
"What the hell am I reading?" → "Apa-apaan yang kubaca ini?" (Ending_K7_2.po:53).

**Confirmed pattern:** apa-apaan / sial / sialan / ya ampun / astaga is the established
Indonesian band for these protagonists, and it reads natural. No FUCK-tier line is
attributable to Lacie or Kat in the corpus. Their emotional peaks are carried by
fragmentation, repetition, and caps rather than vulgarity.

### 3.5 Other clusters

- **Facility/MK exploration (mostly Lacie/Sai scenes):** "Who comes up with this shit?"
  → "Siapa yang membuat omong kosong ini?" (ChartRoom.po:48, softened);
  "What is this? Some kind of curse casting shit?" → "Apa ini? Semacam omong kosong
  mantra kutukan?" (MK_Wisteria.po:357, softened); "Aw crap. The knives lady must have
  been in here." → "Ah, sial..." (MK_B2F_Cages.po:161, matched mild);
  "BURN IN HELL!!!" → "TERBAKARLAH DI NERAKA!!!" (MK_Wisteria.po:471, literal hell,
  matched as curse, not profanity).
- **Forum/chat voice:** "This is the funniest shit that happened all week." → "Ini hal
  terlucu yang terjadi sepanjang minggu." (Global.po:3119, profanity dropped; casual
  register otherwise preserved with wkwk-style lines elsewhere).
- **No-profanity voices:** Kett (formal saya/Anda register) and Sai (controlled,
  teasing) have zero hits in the scan. Miss Knives' menace is carried by politeness and
  threat content, not profanity. This absence is itself evidence.

## 4. Character Voice Profiles

### Moth siblings (tent cluster; individual attribution uncertain)
Casual, loud, sibling-bickering register; aku/kamu shifting to kau in anger; profanity
habitual at Level 1, directed Level 2 insults common, Level 3 caps threats in genuine
anger. Comic and menacing in the same scene. **Ceiling: normal 1–2, anger 3.**

### Prisoner under Red's house
Gruff bargaining voice; contemptuous about Red; casual profanity as punctuation.
**Ceiling: normal 1–2, anger 2 (no Level 3 evidence).** Avoid bureaucratic phrasing
(melakukan apa pun secara gratis) — it breaks voice more than softness does.

### Saki
School-peer voice; sarcastic, direct; Level 2 insults are her normal conflict register
(brengsek is established and works). Panic reaches Level 3 by volume/context.
**Ceiling: normal 1–2, anger/panic 3 (caps-driven).**

### Lacie
Polite-child register (Nona Lacie address from Rune, tidak with respected figures,
nggak with peers — established in audit). Profanity rare and mild: sial, apa-apaan,
astaga. **Ceiling: normal 0–1, exceptional 1 (sialan) only.** Avoid bajingan/brengsek
for Lacie entirely; rarity is characterization.

### Kat (Prologue)
Dry, teasing, self-deprecating ("ambitious idiot" wordplay); mild exclamations,
apa-apaan band. **Ceiling: normal 0–1, exceptional 1.** Avoid strong directed insults
in her own voice; she receives them from Saki, which is the contrast.

### Sai
Controlled, teasing, formal-leaning; zero profanity evidence. **Ceiling: 0.**
Intensity via sarcasm/restraint. Any future profanity for Sai would need source
evidence, not calibration.

### Kett
Formal saya/Anda; zero profanity evidence. **Ceiling: 0.**

### Miss Knives / Wisteria
Menace through politeness, ritual language, and threat content. BURN IN HELL is a
literal curse, not casual profanity. **Ceiling: 0–1, exceptional literal-curse only.**

### Rune
Playful trading-partner voice, Nona Lacie address; no strong profanity attributable in
scan (Red_B1F strong lines belong to the prisoner cluster; attribution between Rune
and prisoner in that file is partly uncertain and flagged). **Ceiling: normal 0–1,
exceptional 1.** INSUFFICIENT EVIDENCE for anything stronger.

### Hiro, Iris, Juli, Kaya, Alba (individual), Red (off-screen), Glen, Spider
INSUFFICIENT EVIDENCE for individual ceilings from attributable profanity samples.
Juli likely speaks the softened bitch-about-Saki line (uncertain); Red is spoken about,
not heard swearing. Do not assign ceilings until attributable lines are identified.

## 5. Proposed Profanity Calibration Table

| Character/cluster | Normal ceiling | Anger ceiling | Exceptional | ID band / strategy | Avoid |
|---|---|---|---|---|---|
| Moth siblings | 1–2 | 3 | 3 caps threat | sialan, bajingan, benda sialan, kau + caps | menyebalkan for directed contempt; neutral pergi sana |
| Prisoner (Red B1F) | 1–2 | 2 | — | bajingan (kecil/sombong), sialan; keep gruff syntax | bureaucratic verbs; menyebalkan for bitch |
| Saki | 1–2 | 3 panic | 3 caps | brengsek (established), dasar..., caps | softening directed insults below peer band |
| Lacie | 0–1 | 1 | 1 sialan | apa-apaan, sial, astaga, ya ampun | bajingan, brengsek, vulgar dismissal |
| Kat | 0–1 | 1 | 1 | apa-apaan, sialan (rare), dry sarcasm | strong directed insults in own voice |
| Rune | 0–1 | 1 | — | playful teasing, mild exclamation | strong profanity (no evidence) |
| Sai | 0 | 0 | — | sarcasm, restraint | any casual profanity |
| Kett | 0 | 0 | — | formal register | any casual profanity |
| Miss Knives/Wisteria | 0–1 | 1 | literal curse | polite menace, neraka literal | casual slang profanity |
| Hiro/Iris/Juli/Kaya/Alba/Red/Glen/Spider | INSUFFICIENT EVIDENCE | — | — | — | assigning ceilings without lines |

General ladder (relative bands, not word-for-word):
Level 0 → apa-apaan, astaga, ya ampun, sial (filler).
Level 1 → sial, sialan, omong kosong (only where contempt is low), benda sialan.
Level 2 → bajingan, brengsek, dasar + insult, kau-shift in anger.
Level 3 → caps + kau + threat content; sialan as peak exclamation for strong voices;
FUCK-tier has no established Indonesian equivalent in the current text — SIALAN caps is
the existing convention and is one band softer than source (owner decision, Section 9).

## 6. Consistency Problems (confirmed)

1. **Same word, different bands:** bitch → brengsek (Saki, strong) vs menyebalkan
   (prisoner about Red; Juli about Saki). Under character-differentiated calibration,
   the prisoner case should match his own bajingan band; the Juli case may legitimately
   be softer **if** Juli is confirmed as speaker and her ceiling is lower — currently
   uncertain, so it cannot be justified yet.
2. **Within-character variance:** prisoner gets bajingan twice, menyebalkan once, and
   dropped profanity once, for equivalent contempt.
3. **Dropped profanity in casual register:** shit for free, funniest shit — register
   flattens even where character ceiling would allow Level 1.
4. **Peak softening:** FUCK → SIALAN; piss off → pergi sana. The first may be an
   acceptable convention; the second is below Saki's established band.
5. **Threat lines are consistent** (caps + kau) — positive control; do not change.
6. **Mild protagonists are consistent** (apa-apaan band) — positive control.

## 7. Uncertain Cases

- Speaker attribution for most Global.po and tent lines (no msgctxt); cluster-level
  calibration is reliable, individual sibling ceilings are not separable yet.
- Juli vs other speaker for Club_Occult.po:285.
- Rune vs prisoner line ownership inside Red_B1F.po.
- Whether FUCK → SIALAN caps is an accepted ceiling convention or a softening to fix.
- Characters listed INSUFFICIENT EVIDENCE in Section 5.

## 8. Recommendations (proposal only)

1. Adopt the Section 5 table as the recorded per-character ladder in project memory,
   once approved; QA checks same-tier + same-character lines against the band.
2. Any future sweep is changelog-first, limited to lines below their character's band
   (prisoner menyebalkan, piss off, dropped shit lines) — not a global strengthening.
3. Protect positive controls: threat caps/kau, Lacie/Kat apa-apaan band, Saki brengsek.
4. Resolve uncertain attributions (Juli line, Red_B1F ownership) before touching those
   lines; if unresolved, flag ⏳ rather than guess.
5. Record the FUCK-tier convention explicitly whichever way the owner decides.

## 9. Decisions Requiring Project Owner Approval ⏳

1. Approve, amend, or reject the Section 5 per-character ceilings.
2. FUCK-tier convention: keep SIALAN caps (one band softer, current practice) or adopt
   a stronger peak equivalent for strong voices only.
3. Whether Saki's brengsek band is the Level 2 anchor for all strong voices, or
   prisoner/moth voices anchor on bajingan with brengsek reserved for Saki.
4. Authorization (separate) for any implementation sweep — **not** requested or assumed
   by this proposal.

Stop. Waiting for explicit approval. No implementation performed.
