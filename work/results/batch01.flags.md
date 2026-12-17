# Batch 01 flags (EN→ID)

Scope: core.po (153), characters.po (27), ch1.po (61), items_ch1.po (230),
objectives_ch1.po (125), events_Prologue_Classroom_1.po (52),
events_Prologue_Classroom_2.po (64), events_Prologue_Classroom_3.po (49),
events_Prologue_Closet.po (70). Total 831 entries.
All EXISTING_ID kept unchanged. Item names copied from EN exactly (120 names);
110 item descriptions translated.

## ⏳ Needs Aru's confirmation

- ⏳ core.po#121 — EN: "Attention!\n\nYou're about to view unofficial translations. These translations are\nnot developed by Leef 6010 and we take no responsibility for their accuracy.\n\nProceed?" (5 line breaks) / chosen ID (EXISTING_ID, kept): "Perhatian!\n\nKamu akan melihat terjemahan tidak resmi. Terjemahan ini tidak dibuat oleh Leef 6010 dan kami tidak bertanggung jawab atas keakuratannya.\n\nLanjutkan?" (4 line breaks). Issue: pre-existing translation reflows one break away; kept per guide, but it is the only newline-count mismatch in the batch. Confirm keep or restore the extra break.
- ⏳ core.po#19 — EN: "Website" / chosen ID: "Situs Web". Issue: no EXISTING_ID; other UI loanwords were kept as-is where standard in Indonesian UI (Keyboard, Status, Log, Menu, Renderer, Gamma, V-Sync/G-Sync, SLOT {0}, Kickstarter, Paper Lily Logo/OST, SFX, Godot Engine). Confirm "Situs Web" vs keeping "Website".
- ⏳ events_Prologue_Classroom_1.po#13 / #20 — EN: "Take Dusty Hairpin?" / "Take Scissors?" / chosen ID: "Ambil Dusty Hairpin?" / "Ambil Scissors?". Issue: item names kept in English inside choices to match the (English) item names in items_ch1.po, per the item-name rule. But #25 "Return scissors?" (lowercase in EN) was rendered generically as "Kembalikan guntingnya?", and generic mentions (kapur, gunting di sini, jepit rambut) are translated. Confirm this split, or translate the choice item names too.
- ⏳ items_ch1.po#39, objectives_ch1.po#39/#40 — "Daylight Gate" kept in English (sign text / place name). objectives_ch1.po#48/#49 and items_ch1.po#93/#95/#97/#99 — "Locked Site" kept in English as a proper place name. items_ch1.po#101 — "Red" (in "under Red's house") kept as a name. Issue: guide says translate descriptive place names in dialogue; these read as proper names, so kept — confirm.
- ⏳ items_ch1.po#69/#71 — EN: "It came off the sculptor." / chosen ID: "Lepas dari si pemahat." Issue: "the sculptor" could be a person or a statue/figure; #77 mentions "a statue at the sculptor's house", suggesting a person, hence "si pemahat". Confirm against scene context.
- ⏳ items_ch1.po#81 — EN: "A candle that the candle person gave to me." / chosen ID: "Lilin pemberian orang lilin itu." Issue: descriptive non-human name rendered literally; no established nameplate in this batch. Confirm.
- ⏳ events_Prologue_Closet.po#66/#68 — EN: "Come on Ponytail, don't chicken out on me now." / "You have a ponytail, don't you?" / chosen ID: "Ayolah Ponytail, jangan pengecut sekarang." / "Kamu punya ponytail, kan?" Issue: nickname + hairstyle kept as the loanword "ponytail" so the joke still connects; alternative would be a "kuncir kuda" based nickname. Confirm.
- ⏳ events_Prologue_Closet.po#13 — EN: "I heard about that from my dad." / chosen ID: "Aku dengar soal itu dari ayahku." Issue: "dad" rendered "ayahku", while the existing Father nameplate (ch1.po#47) is "Papa". Similarly "mother" in item descriptions/objectives is "Mama" (matching ch1.po#46), while the existing NPC Mother nameplate (ch1.po#42) is "Ibu" (both kept). Confirm ayahku vs Papaku.
- ⏳ items_ch1.po#108–#110 and #221–#223 — name/description split assumed from pairing where entries are unlabelled: "Goldfish" and "Dead Goldfish" both treated as item names (kept EN) with #110 as the shared description; "Flower", "Sewing Kit", "Cabbage" treated as names with no descriptions; Fuse (5)…(40) and "_____" likewise names only. Confirm no description was misclassified as a name.
- ⏳ events_Prologue_Classroom_2.po#16 — EN: "Totally. Nobody will even notice." / chosen ID: "Banget. Nggak akan ada yang sadar." and #55 — EN: "Yeah, it does." / chosen ID: "Ya, punya." Issue: context-dependent fragments translated from surrounding lines only; check against the actual scene/speaker.

## Notes (no decision needed unless Aru disagrees)

- Quoted brand/shade names kept in English inside translated descriptions:
  items_ch1.po#19 "Crimson Passion", #41/#43 "Harmless Snack". The descriptive
  product claim in #15 was translated.
- objectives_ch1.po#51 EN has a typo ("I'll' need"); rendered normally as
  "aku akan butuh". objectives_ch1.po#31 phone number "999281#0" preserved exactly.
- Source person shifts preserved: objectives mostly Lacie first-person (aku),
  but #0/#58/#77/#91/#92 second-person in EN kept as kamu; narrator "you" lines
  in events (e.g. events_Prologue_Classroom_2.po#26/#49,
  events_Prologue_Classroom_3.po#30, events_Prologue_Closet.po#6) kept as kamu.
- Non-human nameplates applied inside text: Spider → Laba-laba
  (items_ch1.po#218, objectives_ch1.po#97), Caterpillar → Ulat
  (objectives_ch1.po#71), matching characters.po.
- Validation: JSON parses; counts match batch per file (831 total); all
  placeholders ({0}, {1}, {2}) preserved; no empty strings; newline counts
  match EN everywhere except core.po#121 above; no EXISTING_ID altered;
  entries identical to EN are only item names (120), human/proper names and
  UI loanwords (core 27, characters 17, ch1 2) and "..." (Closet#10).
