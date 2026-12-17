# Batch 10 flags ⏳

All 705 entries translated (39+16+32+10+51+64+123+8+9+353). No EXISTING_ID was provided in batch10.txt, so nothing to keep/override. Placeholders preserved exactly (`${item:...}`, `[color=#90EE90]...[/color]`); no `\n` literals occurred. Yes/No choices rendered Ya/Tidak throughout; dialogue "Yes."/"Thanks." rendered "Ya."/"Makasih." (peer register).

⏳ Borderline / needs Aru confirmation:

- `events_Ch1_MK_B2F_Hallway.po#18` EN "knifes" (source typo for knives) → "pisau-pisau"; `#30/#37` EN "scrap off" (for scrape) → "dikerok". Translated intended meaning, typos not reproduced.
- `events_Ch1_MK_Chase_Painting.po#5` EN "*huff* *puff*" → "*hah* *hah*" (natural Indonesian panting). Revert to original SFX if house style keeps English SFX.
- `events_Ch1_MK_Kitchen.po#6/#8` "stew" → "rebusan" (not "sup"/"stew"); `#43` "the knives lady" → "wanita pisau itu" (descriptive, not "Miss Knives" nameplate, which stays elsewhere).
- `events_Ch1_MK_Livingroom.po#41-56` burn-choice items: "The foot" → "Kakinya" (foot/leg both "kaki"; item name itself stays English per item rule, this is a choice label). Confirm vs "Telapak kakinya". Other choices: Pisaunya / Buku sketsanya / Cerminnya / Kompres dinginnya.
- `events_Ch1_MK_Livingroom.po#75-79` fireplace pun ("no fire, so it's just... a place" / "A place.") → "Nggak ada api, jadi cuma... tempat." / "Sebuah tempat." Wordplay (fire+place) cannot be kept literally in Indonesian; joke kept as deadpan repetition. Flag for possible freer adaptation.
- `events_Ch1_MK_Livingroom.po#99-120` plant tags split across entries (opening quote in one entry, closing quote in next) — quote placement preserved per entry exactly, including entries ending without closing quote.
- `events_Ch1_MK_Wisteria.po#43` "Kind of a tall order, pal." → "Itu permintaan yang berat, kawan."; `#57` sarcastic "Convenient." → "Praktis sekali."; `#126` "Blind freak." → "Orang buta aneh." (kept insulting but not stronger).
- `events_Ch1_MK_Wisteria.po#84/#103/#268/#303` blessings: "[color=#90EE90]Berkat ketiga/keempat/pertama/kedua[/color]" — capitalised Berkat inside colour tag (sentence-initial or title-like); confirm if house style wants lowercase "berkat".
- `events_Ch1_MK_Wisteria.po` backstory narration (Miss Knives/Iris, historical village) uses aku/kamu + nggak register to match Lacie inner-voice house style, including quoted villagers/authorities; "Ibu/Ayah" capitalised when used as address/name-like, lowercase "ibuku/ayahku" in reference. Confirm if historical scenes should shift to more formal tidak/saya register.
- `events_Ch1_MK_Wisteria.po#142/#149` screams kept near-verbatim ("AAAA...!!!!", "SAKIT!!!!" for "IT HURTS!!!!").

Validation: JSON parses; per-file counts match batch headers; placeholder sequences (`${...}`, `{...}`, `[color...]`, `\n`) identical EN vs ID for all 705 entries; no empty msgstr.
