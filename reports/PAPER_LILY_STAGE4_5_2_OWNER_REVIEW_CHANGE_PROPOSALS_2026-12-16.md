# Paper Lily Stage 4.5.2 — Owner Review Translation Change Proposals
Date: 2026-12-16 · Mode: PROPOSAL GENERATION ONLY · No translation edits

## Owner Decisions Applied
- 24 A candidates approved for proposal generation only; proposals are NOT approved translations.
- 12 B candidates held — no proposals (including PL45-V026 FUCK-tier: contextual alternatives only if owner requests; no automatic decision made here).
- 9 C candidates removed, not defects, must not be corrected.
- 15 positive controls protected, no modifications.
- Corrected speaker attributions/confidence from Stage 4.5.1 used; msgctxt alone never treated as confirmed speaker.
- Sai P1 casual-profanity evidence recorded (S008); character configuration NOT modified.
- E (emotional) and P (profanity) assessed separately; no unsupported profanity added, no meaningful profanity erased.

## Summary
P0: 3 (V001–V003) · P1: 4 (V005, V008, V009, V010) · P2: 17. Owner may reply per candidate: proposed / alternative / keep current / own wording.

## PL45-V001
- **EN:** You shut the hell up. You're dead meat, jerk.
- **Current ID:** Kamu diam saja. Kamu sudah jadi tamat kamu, bajingan.
- **Location:** `events_Ch1_Forest_Lakeside_Tent_Interior.po:68`
- **Context:** Before: “THANK THE HEAVENS.” / “...” · After: “Farewell, little brother. It has been a displeasure.”
- **Speaker:** moth sibling (terrarium) — HIGH CONFIDENCE
- **Category:** A Idiom / C Profanity
- **Defect:** “sudah jadi tamat kamu” is broken grammar and loses the dead-meat death-threat idiom.
- **Proposed ID:** Diam kau. Kau tamat, bajingan.
- **Alternative ID:** Tutup mulutmu. Kau sudah mati, bajingan.
- **Semantic preservation:** Preserves command, certain-death threat, and insult without literal meat image.
- **Voice/register:** Rough moth-sibling voice; kau shift matches threat register.
- **Emotional/profanity intensity:** E3/P2: hell is intensifier, jerk carried by bajingan; no added stronger profanity.
- **Priority:** P0 — meaning/broken grammar

## PL45-V002
- **EN:** You really should make an effort to be more lively.
- **Current ID:** Kamu benar-benar harus berusaha lebih hidup.
- **Location:** `events_Prologue_Nightmare_Office.po:93`
- **Context:** Before: “So? What do you think? I can see everything that's in your head.” · After: “You only have until I decide I'm done playing around with you, you know?”
- **Speaker:** nightmare antagonist → Kat — HIGH CONFIDENCE
- **Category:** D Semantic / ambiguity
- **Defect:** lively means animated/cheerful; lebih hidup reads more alive, implying alive-vs-dead.
- **Proposed ID:** Kamu benar-benar harus berusaha lebih ceria.
- **Alternative ID:** Kamu benar-benar harus berusaha lebih bersemangat.
- **Semantic preservation:** Restores taunting demand for liveliness, not survival.
- **Voice/register:** Polite-menacing antagonist surface retained.
- **Emotional/profanity intensity:** E2/P0; no profanity in source, none added.
- **Priority:** P0 — meaning shift

## PL45-V003
- **EN:** Yeah, well, I wasn't going to do this ritual without a plan.
- **Current ID:** Iya, yah, aku tidak akan melakukan ritual ini tanpa rencana.
- **Location:** `events_Ch1_Home_Exterior_Back.po:58`
- **Context:** Before: “Really?!” · After: “Thank goodness.” / “All of my pestering worked.”
- **Speaker:** Lacie — HIGH CONFIDENCE
- **Category:** D Temporal / pragmatic
- **Defect:** wasn't going to is past intention/plan already held; tidak akan reverses to future refusal.
- **Proposed ID:** Iya, soalnya aku nggak bakal melakukan ritual ini tanpa rencana.
- **Alternative ID:** Iya, aku memang nggak berniat melakukan ritual ini tanpa rencana.
- **Semantic preservation:** Past intention and reassurance preserved.
- **Voice/register:** Casual Lacie nggak/bakal fits peer dialogue.
- **Emotional/profanity intensity:** E1/P0.
- **Priority:** P0 — temporal reversal

## PL45-V004
- **EN:** (Joke's on you... I don't make friends.)
- **Current ID:** (Sayang sekali buatmu... aku tidak mencari teman.)
- **Location:** `events_Ch1_MK_B2F_Cages.po:95`
- **Context:** Before: “Is this how you make friends?” · After: “That's not gonna cut through this cage.”
- **Speaker:** Lacie internal — HIGH CONFIDENCE
- **Category:** A Idiom / F Humor
- **Defect:** Joke's on you reversal lost; formal tidak drifts from internal casual voice.
- **Proposed ID:** (Kena kau... aku nggak cari teman.)
- **Alternative ID:** (Rasain... aku nggak cari teman.)
- **Semantic preservation:** The other person is the butt of the joke; Lacie's refusal remains.
- **Voice/register:** Dry internal teasing, nggak consistent.
- **Emotional/profanity intensity:** E1/P0; kau is mild internal jab, not profanity.
- **Priority:** P2 — humor/voice weakening, meaning recoverable

## PL45-V005
- **EN:** Red's being a little bitch about it.
- **Current ID:** Red bersikap menyebalkan soal itu.
- **Location:** `events_Ch1_Red_B1F.po:473`
- **Context:** Before: “Why do you think I'm locked up?” · After: “...” / “You're obviously a human with a weird aura.”
- **Speaker:** prisoner under Red's house — HIGH CONFIDENCE
- **Category:** C Profanity calibration
- **Defect:** little bitch petty contempt flattened to neutral menyebalkan for established strong voice.
- **Proposed ID:** Red bersikap kayak bajingan soal itu.
- **Alternative ID:** Red lagi ngeselin banget soal itu.
- **Semantic preservation:** Petty, contemptuous obstruction preserved; not literal gendered insult.
- **Voice/register:** Prisoner elsewhere uses bajingan; contextual anchor, not universal mapping.
- **Emotional/profanity intensity:** E2/P2 matched; no escalation beyond source.
- **Priority:** P1 — significant voice/profanity softening

## PL45-V006
- **EN:** Well, I personally think you could go back and apologize.
- **Current ID:** Yah, menurutku pribadi kamu bisa kembali dan minta maaf.
- **Location:** `events_Ch1_Facility_B2F_Bathroom.po:199`
- **Context:** Before twin S014 · After: “Nothing wrong with making a friend, right? Still, it's up to you.”
- **Speaker:** Hiro — HIGH CONFIDENCE
- **Category:** B Naturalness
- **Defect:** menurutku pribadi redundant English calque (I personally think).
- **Proposed ID:** Yah, kalau menurutku, kamu bisa balik dan minta maaf.
- **Alternative ID:** Menurutku sih, kamu bisa kembali dan minta maaf.
- **Semantic preservation:** Opinion + suggestion unchanged.
- **Voice/register:** Warm sibling advice, casual balik.
- **Emotional/profanity intensity:** E1/P0.
- **Priority:** P2 — awkward calque; pair with S014 as one pattern

## PL45-V007
- **EN:** Until you reach a point where doing nothing does more damage than doing anything.
- **Current ID:** Sampai kamu mencapai titik di mana nggak melakukan apa-apa lebih merusak daripada melakukan apa pun.
- **Location:** `events_Ch1_Global.po:3517`
- **Context:** Before: “Change is uncomfortable...” · After: “When this happens, change is no longer a choice. It's a consequence.”
- **Speaker:** Lacie narration/internal — HIGH CONFIDENCE
- **Category:** B Naturalness
- **Defect:** titik di mana carries English relative frame; mencapai titik stiff.
- **Proposed ID:** Sampai tiba titik ketika nggak melakukan apa-apa lebih merusak daripada melakukan apa pun.
- **Alternative ID:** Sampai diam saja justru lebih merusak daripada bertindak.
- **Semantic preservation:** Threshold and comparison preserved.
- **Voice/register:** Reflective narration can stay slightly formal; nggak retained.
- **Emotional/profanity intensity:** E1/P0.
- **Priority:** P2 — source-shaped phrasing

## PL45-V008
- **EN:** Give me a break man, it's not like those things are just lying around.
- **Current ID:** Beri aku kelonggaran, kawan, benda-benda itu nggak tergeletak begitu saja di mana-mana.
- **Location:** `events_Ch1_Facility_Main_Hall.po:325`
- **Context:** Before: “Oh.” · After: “(I guess that's true...)”
- **Speaker:** UNCERTAIN (Rune/Lacie exchange) — UNCERTAIN
- **Category:** A Idiom / B Naturalness
- **Defect:** Give me a break = exasperated disbelief, not request for leniency (kelonggaran).
- **Proposed ID:** Ayolah, benda-benda itu nggak tergeletak begitu saja di mana-mana.
- **Alternative ID:** Yang benar saja, benda-benda itu nggak tergeletak begitu saja di mana-mana.
- **Semantic preservation:** Exasperation and scarcity claim preserved; man omitted as unmarked address.
- **Voice/register:** Neutral casual wording because speaker uncertain; no character-specific strengthening.
- **Emotional/profanity intensity:** E2/P0.
- **Priority:** P1 — wrong idiom sense

## PL45-V009
- **EN:** Piss off, Kat. And give me that!
- **Current ID:** Pergi sana, Kat. Dan berikan itu padaku!
- **Location:** `events_Prologue_Club_Occult.po:780`
- **Context:** Before: “...Yes?” · After: “You don't even care? Whatever. Give me that!”
- **Speaker:** prologue_girl1/Saki → Kat — HIGH CONFIDENCE
- **Category:** C Profanity / voice
- **Defect:** Vulgar dismissal softened; berikan itu padaku stiff for angry peer demand.
- **Proposed ID:** Enyah, Kat. Siniin itu!
- **Alternative ID:** Minggir, Kat. Sini, berikan itu!
- **Semantic preservation:** Dismissal + demand for object preserved.
- **Voice/register:** Saki peer anger; enyah/siniin natural spoken force.
- **Emotional/profanity intensity:** E3/P2 pragmatic force without adding a stronger swear noun.
- **Priority:** P1 — significant softening/register

## PL45-V010
- **EN:** Do you have a screw loose?
- **Current ID:** Apa ada sekrup yang lepas di kepalamu?
- **Location:** `events_Ch1_Facility_Main_Hall.po:612`
- **Context:** Before: “...” · After: “Look, I know it sounds crazy!”
- **Speaker:** Lacie — HIGH CONFIDENCE
- **Category:** A Idiom
- **Defect:** Literal screw calque; not an Indonesian idiom for acting crazy.
- **Proposed ID:** Otakmu geser, ya?
- **Alternative ID:** Kamu sudah gila, ya?
- **Semantic preservation:** Questions other's sanity as source does.
- **Voice/register:** Blunt casual Lacie.
- **Emotional/profanity intensity:** E2/P0.
- **Priority:** P1 — literal idiom

## PL45-V011
- **EN:** ...Damn. That was pretty metal.
- **Current ID:** ...Sial. Itu tadi cukup metal.
- **Location:** `events_Ch1_Forest_Lakeside_Tent_Interior.po:113`
- **Context:** Before: “What's taking so long?!” · After: “It stinks though.”
- **Speaker:** moth sibling — HIGH CONFIDENCE
- **Category:** A Slang / degree
- **Defect:** pretty is intensifier; cukup means enough/fairly and weakens degree.
- **Proposed ID:** ...Sial. Itu tadi metal banget.
- **Alternative ID:** ...Sial. Itu tadi keren banget.
- **Semantic preservation:** Impressed reaction preserved; metal slang retained in proposal.
- **Voice/register:** Casual moth voice.
- **Emotional/profanity intensity:** E2/P1 (sial retained).
- **Priority:** P2 — degree weakening

## PL45-V012
- **EN:** How... Why can't you just go away...
- **Current ID:** Bagaimana... Kenapa kamu nggak bisa pergi saja...
- **Location:** `events_Ch1_Global.po:2609`
- **Context:** Before: “GET OUT.” · After: “Every time I try to be at peace...”
- **Speaker:** Lacie — HIGH CONFIDENCE
- **Category:** B Naturalness / E Emotion
- **Defect:** Bagaimana calques How and weakens despairing rhetorical question.
- **Proposed ID:** Kenapa... Kenapa kamu nggak pergi saja...
- **Alternative ID:** Kenapa sih... Pergi saja...
- **Semantic preservation:** Plea for departure and helplessness preserved.
- **Voice/register:** Fragmented emotional Lacie, nggak retained.
- **Emotional/profanity intensity:** E3/P0; intensity via repetition/ellipsis, no profanity added.
- **Priority:** P2 — emotional calque

## PL45-V013
- **EN:** Kat, if you keep doing what you're doing, things won't end well.
- **Current ID:** Kat, kalau kamu terus melakukan apa yang kamu lakukan, hasilnya tidak akan baik.
- **Location:** `events_Prologue_Ending_K7_3.po:47`
- **Context:** Before: “Excuse me...?” · After: “Do you know this person, Kat?”
- **Speaker:** hooded figure → Kat — HIGH CONFIDENCE
- **Category:** B Naturalness
- **Defect:** melakukan apa yang kamu lakukan redundant source frame.
- **Proposed ID:** Kat, kalau kamu terus begini, akhirnya tidak akan baik.
- **Alternative ID:** Kat, kalau kamu terus melakukan ini, akhirnya tidak akan berakhir baik.
- **Semantic preservation:** Warning and conditional preserved.
- **Voice/register:** Mysterious figure can keep tidak formal distance.
- **Emotional/profanity intensity:** E2/P0.
- **Priority:** P2 — awkward frame

## PL45-V014
- **EN:** So I'm not that hungry, but... maybe I should make sure to keep my energy up.
- **Current ID:** Jadi aku nggak terlalu lapar, tapi... mungkin aku harus memastikan energiku tetap terjaga.
- **Location:** `events_Ch1_Global.po:600`
- **Context:** Before: “And mom's leftovers were kind of stale...” · After: “Okay.”
- **Speaker:** Lacie — HIGH CONFIDENCE
- **Category:** B Naturalness
- **Defect:** memastikan energiku tetap terjaga bureaucratic in casual food monologue.
- **Proposed ID:** Jadi aku nggak terlalu lapar, tapi... mungkin sebaiknya aku makan supaya tetap punya tenaga.
- **Alternative ID:** Jadi aku nggak terlalu lapar, tapi... mungkin aku harus jaga tenaga.
- **Semantic preservation:** Eating to maintain energy preserved.
- **Voice/register:** Everyday internal Lacie.
- **Emotional/profanity intensity:** E1/P0.
- **Priority:** P2 — formal drift

## PL45-V015
- **EN:** So, what's got you doing deadly rituals?
- **Current ID:** Jadi, apa yang membuatmu melakukan ritual mematikan?
- **Location:** `events_Ch1_Global.po:2283`
- **Context:** Before: “You're fine.” · After: “Huh?”
- **Speaker:** Sai — HIGH CONFIDENCE
- **Category:** B Naturalness
- **Defect:** apa yang membuatmu melakukan stiff English-shaped frame.
- **Proposed ID:** Jadi, kenapa kamu sampai melakukan ritual mematikan?
- **Alternative ID:** Jadi, apa yang bikin kamu melakukan ritual mematikan?
- **Semantic preservation:** Asks motive/circumstance as source.
- **Voice/register:** Direct casual Sai.
- **Emotional/profanity intensity:** E1/P0.
- **Priority:** P2 — stiff frame

## PL45-V016
- **EN:** Come on Ponytail, don't chicken out on me now.
- **Current ID:** Ayolah Kuncir, jangan pengecut sekarang.
- **Location:** `events_Prologue_Closet.po:210`
- **Context:** Before: “It's... so dark.” · After: “Don't call me that.”
- **Speaker:** peer → Ponytail/Kat — UNCERTAIN
- **Category:** A Idiom / E Voice
- **Defect:** don't chicken out is verb/teasing dare; jangan pengecut labels trait and loses on me pressure.
- **Proposed ID:** Ayolah, Kuncir, jangan ciut sekarang.
- **Alternative ID:** Ayolah, Kuncir, jangan mundur sekarang.
- **Semantic preservation:** Urges not to lose nerve; Kuncir naming retained.
- **Voice/register:** Peer teasing; neutral because speaker uncertain.
- **Emotional/profanity intensity:** E2/P0.
- **Priority:** P2 — idiom force weakening

## PL45-V018
- **EN:** I feel like I'm hearing things...
- **Current ID:** Aku merasa seperti mendengar sesuatu...
- **Location:** `events_Ch1_Global.po:338`
- **Context:** Before: “...!?” · After: “...! H-Hiro...?!”
- **Speaker:** Lacie — HIGH CONFIDENCE
- **Category:** D Semantic / F Ambiguity
- **Defect:** hearing things = possibly hallucinated sounds; mendengar sesuatu = hearing something real.
- **Proposed ID:** Rasanya aku mulai mendengar suara-suara...
- **Alternative ID:** Rasanya aku seperti berhalusinasi mendengar suara...
- **Semantic preservation:** Uncertainty about perceived voices preserved without over-explaining.
- **Voice/register:** Frightened internal Lacie.
- **Emotional/profanity intensity:** E2/P0.
- **Priority:** P2 — semantic weakening

## PL45-V022
- **EN:** [color=green]Tomas_B, 11 months ago[/color]\n[u][color=teal]@helpfulM0D[/color][/u] ok sorry if my question was out of place. im happy to have this site even if its funded by Big Doorknob haha >_>
- **Current ID:** [color=green]Tomas_B, 11 bulan lalu[/color]\n[u][color=teal]@helpfulM0D[/color][/u] oke maaf kalau pertanyaanku nggak pada tempatnya. aku senang punya situs ini meskipun didanai Gagang Pintu Besar haha >_>
- **Location:** `events_Ch1_Global.po:3469`
- **Context:** Before: Shaaaaawn forum post · After: “That's where I ordered my ${item:ch1.doorknob_return}.”
- **Speaker:** Tomas_B (in-text) — CONFIRMED
- **Category:** D Semantic
- **Defect:** happy to have this site = glad it exists; senang punya implies ownership. Markup must stay exact.
- **Proposed ID:** [color=green]Tomas_B, 11 bulan lalu[/color]\n[u][color=teal]@helpfulM0D[/color][/u] oke maaf kalau pertanyaanku nggak pada tempatnya. aku senang situs ini ada meskipun didanai Gagang Pintu Besar haha >_>
- **Alternative ID:** [color=green]Tomas_B, 11 bulan lalu[/color]\n[u][color=teal]@helpfulM0D[/color][/u] oke maaf kalau pertanyaanku nggak pada tempatnya. aku bersyukur ada situs ini meskipun didanai Gagang Pintu Besar haha >_>
- **Semantic preservation:** Existence, apology, joke, markup preserved.
- **Voice/register:** Casual forum register retained.
- **Emotional/profanity intensity:** E1/P0.
- **Priority:** P2 — semantic shift

## PL45-V027
- **EN:** Hate that crap.
- **Current ID:** Benci benda menjijikkan itu.
- **Location:** `events_Ch1_Forest_Lakeside_Tent_Interior.po:176`
- **Context:** Before: “Get that shit away from me.” · After: “Alright alright geez!”
- **Speaker:** moth sibling — HIGH CONFIDENCE
- **Category:** C Profanity / register
- **Defect:** Formal benda menjijikkan mismatches rough moth voice and crap contempt.
- **Proposed ID:** Benci banget sama benda sialan itu.
- **Alternative ID:** Benci aku sama sampah itu.
- **Semantic preservation:** Disgust/contempt for object preserved.
- **Voice/register:** Rough casual moth; sialan aligns prior line without escalation.
- **Emotional/profanity intensity:** E2/P1.
- **Priority:** P2 — voice/register mismatch

## PL45-V029
- **EN:** Look girlie, I hate doing shit for free.
- **Current ID:** Dengar, cewek, aku benci melakukan apa pun secara gratis.
- **Location:** `events_Ch1_Red_B1F.po:209`
- **Context:** Before: “...?” · After: “Yep. It's a shortcut.”
- **Speaker:** prisoner under Red's house — HIGH CONFIDENCE
- **Category:** C Profanity / naturalness
- **Defect:** shit dropped for strong voice; melakukan apa pun secara gratis stiff.
- **Proposed ID:** Dengar, cewek, aku benci kerja gratisan.
- **Alternative ID:** Dengar, cewek, aku nggak mau ngerjain beginian gratisan.
- **Semantic preservation:** Refusal to work unpaid preserved; shit as stuff/work rendered pragmatically.
- **Voice/register:** Prisoner blunt transactional voice.
- **Emotional/profanity intensity:** E2/P1 pragmatic roughness; no unsupported noun insult added.
- **Priority:** P2 — softening/stiffness

## PL45-S004
- **EN:** And who the hell are you anyway?
- **Current ID:** Dan kamu sendiri siapa?
- **Location:** `events_Ch1_Global.po:1722`
- **Context:** Before: “I'm fine.” · After: “You smell like a human.”
- **Speaker:** Alba — HIGH CONFIDENCE
- **Category:** C Profanity / voice
- **Defect:** hell hostility/suspicion flattened to neutral identity question.
- **Proposed ID:** Lagian, kamu siapa sih sebenarnya?
- **Alternative ID:** Dan kamu ini siapa, hah?
- **Semantic preservation:** Challenging identity question preserved.
- **Voice/register:** Alba suspicious directness via sih/sebenarnya.
- **Emotional/profanity intensity:** E2/P1 pragmatic; hell not forced into explicit swear.
- **Priority:** P2 — voice flattening (suspected→ready)

## PL45-S008
- **EN:** This is the funniest shit that happened all week.
- **Current ID:** Ini hal terlucu yang terjadi sepanjang minggu.
- **Location:** `events_Ch1_Global.po:3119`
- **Context:** Before: “I read it somewhere...” · After: “Sorry, sorry!”
- **Speaker:** Sai — HIGH CONFIDENCE
- **Category:** C Profanity calibration
- **Defect:** Casual profanity dropped; also evidence Sai uses P1 casual profanity, so zero ceiling invalid.
- **Proposed ID:** Ini kejadian paling kocak minggu ini, sialan.
- **Alternative ID:** Ini hal terlucu yang terjadi sepanjang minggu, parah.
- **Semantic preservation:** Amusement superlative preserved.
- **Voice/register:** Sai casual teasing; sialan as trailing exclamation matches observed P1.
- **Emotional/profanity intensity:** E2/P1.
- **Priority:** P2 — casual profanity loss (suspected→ready)

## PL45-S010
- **EN:** Don't mind Saki. She's not the bitch she pretends to be.
- **Current ID:** Jangan pedulikan Saki. Dia nggak semenyebalkan yang dia pura-purakan.
- **Location:** `events_Prologue_Club_Occult.po:285`
- **Context:** Before: “Got it.” · After: “We will probably go home soon.”
- **Speaker:** peer about Saki — UNCERTAIN
- **Category:** C Profanity / grammar
- **Defect:** semenyebalkan yang dia pura-purakan awkward/ungrammatical and softens bitch.
- **Proposed ID:** Jangan pedulikan Saki. Dia nggak benar-benar brengsek seperti yang dia tunjukkan.
- **Alternative ID:** Jangan pedulikan Saki. Dia nggak sejahat yang dia pura-purakan.
- **Semantic preservation:** Reassurance that persona exceeds reality preserved.
- **Voice/register:** Peer casual; brengsek matches Saki-cluster peer insult evidence, speaker uncertain so owner may choose softer alternative.
- **Emotional/profanity intensity:** E1/P2 in proposal; alternative P1.
- **Priority:** P2 — grammar + softening (suspected→ready)

## PL45-S014
- **EN:** Well, I personally think you should have a bit of faith in him! But it's up to you.
- **Current ID:** Yah, menurutku pribadi kamu harus sedikit percaya padanya! Tapi terserah kamu.
- **Location:** `events_Ch1_Facility_B2F_Bathroom.po:196`
- **Context:** Before: “Huh... it's not like you to suggest something like that.” · After twin V006.
- **Speaker:** Hiro — HIGH CONFIDENCE
- **Category:** B Naturalness
- **Defect:** menurutku pribadi redundant calque, twin of V006.
- **Proposed ID:** Yah, kalau menurutku, kamu harus sedikit percaya padanya! Tapi terserah kamu.
- **Alternative ID:** Menurutku sih, kamu harus sedikit percaya padanya! Tapi terserah kamu.
- **Semantic preservation:** Advice + autonomy preserved.
- **Voice/register:** Warm Hiro sibling voice.
- **Emotional/profanity intensity:** E1/P0.
- **Priority:** P2 — twin pattern with V006

## Held / Removed / Protected
- B held (12): PL45-S015, V019, V020, V021, V024, V025, V026, V028, V030, S001, S002, S009 — no proposals generated.
- C removed (9): V017, V023, S003, S005, S006, S007, S011, S012, S013 — not defects.
- Positive controls PC01–PC15 protected — untouched.

---
Explicit statement: Stage 4.5.2 was proposal generation only. No translation edits, .po modifications, replacements, implementation, regression, Master Prompt/Module/config changes, or positive-control changes. Stop and wait for explicit owner approval per candidate.
