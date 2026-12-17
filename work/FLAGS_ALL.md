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
# Batch 02 flags (EN→ID)

Scope: events_Prologue_Club_Occult.po (404), events_Prologue_Club_Theater.po (78),
events_Prologue_Ending_K3.po (2), events_Prologue_Ending_K5.po (13),
events_Prologue_Ending_K7_1.po (27), events_Prologue_Ending_K7_2.po (58),
events_Prologue_Ending_K7_3.po (80). Total 662 entries. No EXISTING_ID in batch.
Validation: JSON parses; counts match EN per file (662/662); placeholder
`${img:stamp_council}` (K7_2#9) preserved exactly; all `\n` line-break counts
match EN (Occult #171/#172/#174/#179, Theater #6/#7/#8); no empty entries.
Entries identical to EN are only interjections/names ("...", "Uuugh...", "Kat.",
"Tada!", "(Oh.)", plus the flagged item name below).

## ⏳ Needs Aru's confirmation

- ⏳ events_Prologue_Club_Occult.po#130 — EN: "Ponytail's Notebook" / chosen ID:
  "Ponytail's Notebook" (copied exactly), with #131 description translated.
  Issue: this name+description pair inside an event file looks like an item
  definition, so the item-name rule (names stay English) was applied; but it is
  not in an items_*.po file, so it could instead be translated descriptively
  (e.g. "Buku Catatan Si Kuncir"). Note cross-batch inconsistency to harmonise:
  batch01 kept the nickname "Ponytail"/"ponytail" as a loanword, batch11
  rendered "Ponytail Girl" as "Gadis Berkuncir Kuda", and here #131 uses
  "gadis berkuncir". Related: #354 "Take Chalk?" → "Ambil Kapur?" (generic
  mention translated, not kept as an English item name).
- ⏳ events_Prologue_Club_Theater.po#50 — EN: "A chalkboard. The word \"THIEF\"
  is written on it." / chosen ID: "Papan tulis. Kata \"PENCURI\" tertulis di
  sana." Issue: in-world written text translated so the player understands it;
  if picture/written text should stay original English (as in past projects),
  revert to "THIEF". Same question, weaker, for Occult #317 board title
  "Wiji Game Board" (kept, rest of the box text translated) and book titles
  #323–#325 (translated per guide).
- ⏳ Profanity strength (Occult): #91 "She's not the bitch she pretends to be"
  → "Dia nggak semenyebalkan yang dia pura-purakan" (softened); #217 "You're a
  real bitch Kat" → "Kamu benar-benar brengsek, Kat" (kept strong); #250 "Piss
  off, Kat" → "Pergi sana, Kat" (softened); #262 "get the teacher to beat your
  ass" → "kuminta guru menghajarmu". Issue: mixed softening to keep peer
  dialogue natural without heavier Indonesian swearwords; confirm preferred
  register (keep / soften all / strengthen all).
- ⏳ events_Prologue_Club_Occult.po#312 — EN: "I'll be out of your hair now!"
  / chosen ID: "Aku nggak akan mengganggumu lagi sekarang!" Issue: hair pun
  (right after the hair-cutting scenes) is lost; no natural Indonesian pun
  found that keeps the meaning. Alternative punnier wording welcome.
- ⏳ events_Prologue_Club_Theater.po#6–#10 — stalker poem: "Roses are red /
  Violets are probably violet" → "Mawar itu merah / Violet mungkin ungu".
  Issue: flower/colour wordplay (violet = flower and colour) only partly
  survives; rhyme not preserved, creepiness escalation kept literal.
- ⏳ events_Prologue_Ending_K7_2.po#9–#13 — council document fragments
  translated literally ("CATATAN PERTEMUAN 176", "...tugas kedua para
  penjaga...", "...pengumpulan batu dari setiap..."). Issue: "guardians" →
  "para penjaga" is a guess at the lore term; confirm if another batch
  establishes a different term (e.g. "wali"/"penjaga" distinction).

## Notes (no decision needed unless Aru disagrees)

- Voice: Kat and the three girls use aku/kamu with nggak/makasih peer register;
  ritual instructions (#169–#190) use clear formal imperative kamu-form;
  the hooded figure in K7_3 uses calmer, more formal kamu-form with
  "tidak" register and "Terima kasih" at #68.
- "rune" kept as "rune" throughout (matches item name "Rune" in batch01);
  "Wiji" kept as the board's product name (not changed to Ouija).
- Narrator lines keep source person shifts (second-person "membuatmu
  terpesona" #379, "Kamu belum sampai tingkat itu" #391; first-person Kat
  narration elsewhere).
- *gasp* (#244) rendered as stage direction "*terkesiap*"; "Sigh..." (K7_3#23)
  and "Haa..." (Occult#243) used for sighs, consistent within batch.
# Batch 03 flags

Validation: 15 files, 724 entries, counts match source per file; JSON parses;
placeholder/newline scan found no mismatches (no `{...}`/`[...]` placeholders in
this batch; the one multi-line entry, Nightmare_1#2, keeps 2 line breaks).

⏳ Borderline / needs Aru confirmation:

- events_Prologue_Global.po#117, #136, #141, #149, #153, #182, #187
  EN: "Dead End K2 - Cold Kat Feet" / "K3 - Academic Spiral" / "K4 - Nevermind Forever" /
  "K5 - Party Wipe" / "K6 - Snip snip" / "K7 - Girls' Night Out" / "K8 - My Way"
  ID: kept "Dead End Kx -" as system label, translated subtitle
  ("Kat Ciut", "Spiral Akademik", "Lupakan Saja Selamanya", "Satu Kelompok Habis",
  "Gunting-gunting", "Malam Bareng Para Gadis", "Caraku Sendiri").
  Issue: "Cold Kat Feet" pun on cold feet and "Party Wipe" gaming term lose wordplay;
  confirm whether "Dead End" itself should become e.g. "Jalan Buntu".

- events_Prologue_Global.po#223
  EN: "It spelled \"DIE\"!!-"  ID: "Itu mengeja \"DIE\"!!-"
  Issue: kept English DIE because the ouija board spells English letters on screen;
  translating to "MATI" would mismatch the visual.

- events_Prologue_Global.po#25
  EN: "...condemning your soul to an eternity in the netherworld?"
  ID: "...membuat jiwamu terkutuk selamanya di dunia bawah?"
  Issue: "netherworld" rendered "dunia bawah"; alternative "alam baka/neraka".

- events_Prologue_Global.po#262
  EN: "The thought of its burning beauty charms you."
  ID: "Pikiran tentang keindahan apinya yang membara memesonamu."
  Issue: second-person narrator line (curtain/burning); least-assumptive rendering.

- events_Prologue_Nightmare_Office.po#16
  EN/ID (kept exact): "______val of souls from_____avel below the_____ot follow instructions____velope______."
  Issue: deliberately fragmented/illegible English; kept verbatim so fragment
  positions/lore clues are not invented in Indonesian. Confirm if a fragmented
  Indonesian version is wanted.

- events_Prologue_Nightmare_Office.po#32
  EN: "...snap."  ID: "...krek."
  Issue: onomatopoeia for finger/neck snap threat; alternative keep "...snap."

- events_Prologue_Garden.po#47 / events_Prologue_HOD.po#19
  EN: "Take Flower?" / "Take Key?"  ID: "Ambil Bunga?" / "Ambil Kunci?"
  Issue: capitalised generic object in choice prompt translated (not an items_*.po
  name entry); confirm if these prompts should keep English item names.

- events_Prologue_Global.po#280
  EN: "Sigh..."  ID: "Hah..."
  Issue: rendered as audible sigh rather than narration "Helaan napas...".
# Batch 04 flags ⏳

Validated: 27 files, 900/900 entries, JSON parses, aligned counts match batch04.txt, all `${item:...}` / `${img:...}` placeholders preserved exactly, literal `\n` count preserved (Ending_8_Lakeside #7). No APK built.
EXISTING_ID in BlackPass_Hallway kept verbatim (only #7 "..." had none).

- ⏳ events_Ch1_Artist_1F.po (whole Kett scene) — EN: Kett formal/theatrical adult, Lacie child | ID: Kett = saya/kamu, Lacie→Kett = aku/Anda, "Begone, child." → "Pergilah, Nak." | Issue: register choice; if house style prefers aku/kamu even to adult demons, sweep Anda→kamu. "commission" → "pesanan" throughout; "drape" → "kain" (not "kain penutup/tirai"); "Awaken." → "Terbangun." (fragment, could be "Terjaga.").
- ⏳ events_Ch1_Artist_1F.po#103 — EN: "Show drawing here" | ID: "Tampilkan gambar di sini" | Issue: looks like a dev/debug placeholder string; translated literally, may never display.
- ⏳ events_Ch1_BlackPass_Hub.po#0 — EN: "Dead End 1-3 - A Walk in the Dark" | ID: "Dead End 1-3 - Jalan-jalan dalam Gelap" | Issue: "Dead End" kept as series/title term, subtitle translated; confirm if full title should stay English.
- ⏳ events_Ch1_BlackPass_Kitchen.po#5,#7 — EN: Mom "I called you... / I need you to go get me a _____." | ID: Mom self-refers as "Ibu" ("Ibu memanggilmu...") | Issue: natural Indonesian mother register, but adds explicit "Ibu" not in EN; revert to "aku" if strict.
- ⏳ events_Ch1_Ending_12.po#2 — EN: "Tip top shape." | ID: "Sehat walafiat." | Issue: idiom rendered for injured-but-cheerful Sai; alternative "Bugar banget."
- ⏳ events_Ch1_Ending_4_ParkingLot.po#6 — EN: "A keypad." | ID: "Keypad." | Issue: loanword kept (common in ID tech/UI); alternative "Papan tombol."
- ⏳ events_Ch1_Facility_B1F_ControlRoom.po#13 — EN: "...You're breaking my immersion." | ID: "...Kamu merusak penghayatanku." | Issue: "immersion" has no snappy native equivalent; alternative keep "imersi".
- ⏳ events_Ch1_Facility_B2F_Archives.po#36-37 — EN: "I spot a shiny" / "A... \"shiny\"?" | ID: "sesuatu yang berkilau" | Issue: Sai's gamer slang flattened to descriptive; no established ID slang equivalent.
- ⏳ events_Ch1_Facility_B2F_Bathroom.po#21,#68 — EN: "Lace!" (Hiro's nickname for Lacie) | ID: kept "Lace" | Issue: nickname kept original like human names; confirm.
- ⏳ events_Ch1_Facility_B2F_Bathroom.po#86 — EN: "One Eternity Later..." | ID: "Satu Keabadian Kemudian..." | Issue: SpongeBob-style time-card joke kept literal-capitalised.
- ⏳ events_Ch1_Facility_B2F_Bathroom.po#108 — EN: "Fish it out?" | ID: "Ambil dengan tangan?" | Issue: toilet-coin context; literal "pancing" would mislead.
- ⏳ events_Ch1_Facility_B2F_ChartRoom.po#14 — EN: "Who comes up with this shit?" | ID: "Siapa yang membuat omong kosong ini?" | Issue: profanity softened one notch for house register; restore stronger wording if Aru wants parity.
- ⏳ events_Ch1_Facility_B2F_CouncilRoom.po#18 — EN: "${img:stamp_council} MEETING 221 NOTES" | ID: "${img:stamp_council} CATATAN RAPAT 221" | Issue: document heading translated, placeholder preserved.
# Batch 05 flags ⏳

Validation: 13 files, 729/729 entries aligned by index; JSON parses; placeholders
(`${item:...}`, `[color=#90EE90]...[/color]`) preserved exactly; no literal `\n`
in source batch. No EXISTING_ID entries were present in this batch.

## Terminology / borderline choices needing confirmation

- ⏳ `events_Ch1_Facility_B2F_Lab.po#6,#9` + Main_Hall #2,#11 — EN "primal demon(s) / primals"
  → chosen ID "iblis primal / para primal". Issue: "demon" rendered "iblis" and
  "primal" kept as loanword to preserve the in-world term; confirm against other
  batches' demon terminology (could also be "demon primal").
- ⏳ `events_Ch1_Facility_Main_Hall.po#26,#27,#57,#68,#85,#98,#101` — EN "Miss Lacie / Mr. Sai"
  → chosen ID "Nona Lacie / Tuan Sai" (Rune speaking, formal saya/Anda register).
  Issue: guide capitalises sapaan but does not fix Miss/Mr. mapping; alternative
  is Tn./Nn. abbreviation style. "Miss Knives" kept original per guide.
- ⏳ `events_Ch1_FairyRing_B1F_Bus.po#2` (and throughout Bus/Entrance) — EN "fairy ring"
  → chosen ID "lingkaran peri". Issue: descriptive place/concept name translated;
  confirm it should not stay "fairy ring" as a proper in-world term.
- ⏳ `events_Ch1_Facility_B3F_Exit.po#10-#12` — EN "Gray Doorknob / White Doorknob /
  Return Doorknob" → kept original English exactly. Issue: treated as item names
  per guide (item names stay original); confirm these choice labels match the
  items_*.po names. Elsewhere generic "doorknob" → "gagang pintu".
- ⏳ `events_Ch1_Facility_B3F_East.po#61,#64` — EN "Denomination: G8/G11..."
  → chosen ID "Klasifikasi: G8/G11...". Issue: "denomination" is odd in source;
  "Klasifikasi" is least-assumptive. Alternative literal: "Denominasi:".
- ⏳ `events_Ch1_Facility_B2F_Hallway_East.po#2` — EN "(Did I adopt a stray?)"
  → chosen ID "(Apa aku baru memungut orang liar?)". Issue: stray-animal joke
  applied to Sai; wording is interpretive.
- ⏳ `events_Ch1_Facility_Main_Hall.po#185` — EN "save points" → kept "save point"
  (Lacie's meta joke). Issue: gaming loanword kept for the joke; alternative
  "titik simpan" loses the meta flavour.
- ⏳ `events_Ch1_Facility_B3F_East.po#20,#53,#56` — EN "Spider" (name/address/narration)
  → chosen ID "Laba-laba", per guide's non-human nameplate example (Spider→Laba-laba).
  Confirm dialogue address should also be translated, not kept as a proper name.
- ⏳ `events_Ch1_Facility_Main_Hall.po#172-#175` — speaker/register uncertain from
  batch context alone (Rune returning an item vs. someone refusing a cursed
  artifact); #172-#173 rendered in Rune's formal saya/Anda voice, #175 in
  aku/nggak voice. Confirm speakers if register matters.
- ⏳ `events_Ch1_FairyRing_B1F_Entrance.po#34,#36` — EN "Cut it off." → chosen ID
  "Potong saja." Issue: deadpan joke (implied body part unspecified in EN);
  kept equally unspecified in ID.
# Batch06 flags ⏳

- ⏳ Terminology (batch-wide): fairy/faeries → "peri/para peri"; fairy ring → "lingkaran peri"; fairy head → "kepala peri"; fairy demons → "iblis peri". Confirm this is the project-wide term (vs. keeping "fairy").
- ⏳ Choices (batch-wide): Yes/No → "Ya"/"Tidak"; Never mind → "Nggak jadi". Confirm against other batches for UI consistency.
- ⏳ events_Ch1_FairyRing_B1F_Hallway.po#48 — EN "Cut it off." (Lacie stopping Aoi's panic) → "Hentikan." Source wording is odd (expected "cut it out"); rendered by intent, not literally.
- ⏳ events_Ch1_FairyRing_B3F_Bath.po#60/#61 — demon/spirit variant lines kept distinct: "iblis" vs "roh". Confirm Aoi's nature term used elsewhere so the variant matches the player's earlier choice wording.
- ⏳ events_Ch1_Forest_Center.po#57/#454 — locked site/Locked Site → "situs terkunci"/"Situs Terkunci". Confirm project term (alternative: "area terkunci").
- ⏳ events_Ch1_Forest_Center.po#163 — EN "A pleasure." (Milion greeting) → "Senang bertemu denganmu." Expanded for natural Indonesian; confirm speaker/context.
- ⏳ events_Ch1_Forest_Center.po#186 — EN "lady" (Kozmo to Lacie) → "Nona" (EYD V vocative capital). Confirm sapaan choice.
- ⏳ events_Ch1_Forest_Center.po#231 — "letters" → "surat" kept literal; lore term may need project glossary check.
- ⏳ events_Ch1_Forest_Center.po#257/#258 — "Cellphone" kept in original English as an item name per GUIDE (description translated). Confirm this entry is indeed the item name, not dialogue/UI.
- ⏳ events_Ch1_Forest_Center.po#352/#353 — "rune" kept as "rune". Confirm glossary (vs. "batu rune" etc.).
- ⏳ events_Ch1_Forest_Center.po#391–#393 — campfire/camp wordplay → "Api unggun" / "perkemahan"; the pun (fire-less campfire = camp) is only partially preserved in Indonesian.
- ⏳ events_Ch1_Forest_Center.po#451–#455 — sign text translated, incl. directions and "Toko Alba" for "Alba's Shop"; "Rumah Pemahat", "Rumah Pohon Red", "Stasiun Kereta", "Situs Terkunci". Confirm place-name policy for signs/maps.
- ⏳ events_Ch1_Forest_Entrance.po#11/#15 — Daylight Gate → "Gerbang Siang Hari" (descriptive proper name translated). Confirm vs. keeping "Daylight Gate".
- Note: Kozmo's stutter was re-anchored to the Indonesian initial letters (e.g. "M-m-mungkin", "S-s-sebenarnya", "b-b-b-banyak") rather than copying English stutter letters.
- Note: Alba/Milion kept gruff/formal register; Aoi cheerful peer register (nggak/makasih); Lacie dry aku/kamu. No EXISTING_ID entries were present in this batch.
# Batch 07 flags ⏳

Validated: 25 files, 872/872 entries, JSON parses, aligned counts match batch07.txt per file, all `${item:...}` and `[color=...]...[/color]` placeholders preserved exactly, `\n` count preserved (events_Ch1_Forest_Lakeside.po#68, 2 breaks). 33 entries identical to EN, all justified (names, item-name choices, "..."/interjections). No EXISTING_ID in this batch. No APK built.

- ⏳ events_Ch1_Forest_Path_1.po#1-2, Path_2.po#4-53, Station_Platform.po#9-10, Station_Tracks_2.po#0 — EN: sign names "Daylight Gate" / "Secret" / "Train Station Access" | ID: "Gerbang Siang Hari" / "Rahasia" / "Akses Stasiun Kereta" | Issue: descriptive sign/place names translated, matching batch06 ("Gerbang Siang Hari", "Stasiun Kereta"); note batch01 kept "Daylight Gate" in English — cross-batch inconsistency for Aru/parent to settle, sweep one way.
- ⏳ events_Ch1_Forest_Grave.po#16, Forest_Red.po#92-108, LockedSite files — EN: "locked site" | ID: "situs terkunci" | Issue: matches batch06 term; confirm vs "area terkunci" (already flagged in batch06).
- ⏳ events_Ch1_Forest_Lakeside_2.po#15, Lakeside_Temple.po#15 — EN: "little keeper" | ID: "penjaga kecil" | Issue: descriptive title translated; confirm if it is a proper title that should stay English/capitalised.
- ⏳ events_Ch1_Forest_Red.po#36,75-77,122,203,226 — EN: "Miss Lacie" | ID: "Nona Lacie" | Issue: vocative title translated per EYD sapaan rule (guide only says "Miss Knives" stays); confirm Rune's address form.
- ⏳ events_Ch1_Forest_Lakeside_North.po#51-55 — EN: "Gray Doorknob / Doorknob With Eye / White Doorknob / Doorknob With Flower / Return Doorknob" | ID: kept English verbatim | Issue: choice labels read as item names, kept per item-name rule; confirm they should not be translated like other choices.
- ⏳ events_Ch1_Forest_Red.po#213,216 — EN: "An artist's inspiration!" / "Artist's Inspiration" | ID: "Inspirasi seorang seniman!" / kept "Artist's Inspiration" | Issue: #216 kept as flower/item name (matches batch11 keeping it); #213 translated as exclamation — confirm the split.
- ⏳ events_Ch1_Forest_Lakeside_Tent_Interior.po#0 — EN: "my sister will kill us both" | ID: "kakakku akan membunuh kita berdua" | Issue: Indonesian forces older/younger; chose "kakak" (dominant sister), age not stated in EN. Alternative neutral "saudara perempuanku" (stiff).
- ⏳ events_Ch1_Forest_Lakeside_Tent_Exterior.po#7, Tent_Interior.po#53,70 — EN: "THAT SHIT" / "that shit" / "What. The. FUCK." | ID: "MAKHLUK SIALAN ITU" / "benda sialan itu" / "Apa. Apaan. SIALAN." | Issue: profanity kept in register but softened one notch (no direct equivalent at same strength); restore stronger wording if Aru wants parity. Other swearing ("bajingan", "sialan") preserved.
- ⏳ events_Ch1_Forest_LockedSite_Entrance.po#13 — EN: "the recent primal incident" | ID: "insiden primal baru-baru ini" | Issue: "primal" kept as loanword, reads like a named incident type; confirm vs translating ("insiden purba/primitif" would change meaning).
- ⏳ events_Ch1_Forest_Red.po#33,98,110 — EN: "demons" | ID: "iblis" | Issue: matches majority usage in batches 04/06/10/11 (batch08b uses "setan" in places — cross-batch term to settle).
- ⏳ events_Ch1_Forest_Red.po#34 (voice, whole Rune scene) — EN: Rune cheerful/formal-childlike, Lacie polite | ID: aku/kamu both ways, Lacie uses "terima kasih" (not "makasih") to Rune | Issue: register choice; Rune is a demon/stranger, so Lacie stays polite rather than peer-casual.
- ⏳ events_Ch1_Forest_Station_Platform.po#23 — EN: "Potato chips (1 coin)" | ID: "Keripik kentang (1 koin)" | Issue: vending choice translated descriptively, though the snack item name itself stays English elsewhere; confirm.
- ⏳ events_Ch1_Forest_Lakeside.po#42 — EN: "The 5-coin fish" | ID: "Ikan 5 koin" | Issue: descriptive reference translated; if "5-coin fish" is a fixed item name, keep English.
# Batch 08a flags ⏳

Scope: `events_Ch1_Garden_ExitRitual.po` #0–18 (list) +
`events_Ch1_Global.po` #0–674 (index dict, partial; #675+ is batch08b).
Total 694 entries. No APK built.

- ⏳ Global#27,76,77,97,105,181,226,227,233,234,241 — EN: "Dead End 1-x - …"
  → ID: "Jalan Buntu 1-x - …" (subtitle translated). Issue: ending-title
  convention; confirm "Jalan Buntu" vs keeping "Dead End" game-wide,
  incl. freer subtitles e.g. #76 "Deep Sea Misadventure" →
  "Petualangan Sial di Laut Dalam", #233 "Mortal Immortalized" →
  "Fana yang Diabadikan".
- ⏳ Garden#4–6,12 — "lily / paper lily" → "lili / lili kertas"
  (Indonesian spelling). Issue: confirm vs keeping "lily" as in game title.
- ⏳ Global#91 — EN: "Good girl!" → ID: "Anak pintar!" Issue: speaker/
  addressee (pet-like vs girl) not labelled in batch; chosen rendering
  works for both, but confirm tone.
- ⏳ Global#131–133 — EN: "I'm going / ${br:1}${sp:8}to go /
  ${br:2}${sp:16}insane anyways" → ID: "Aku toh / …akan / …jadi gila"
  (placeholders exact). Issue: staircase word order reworked for
  Indonesian; check on-screen layout/width.
- ⏳ Global#230 — EN: "So avant-garde." → ID: "Begitu avant-garde."
  Issue: loanword kept for art-gallery voice; confirm.
- ⏳ Global#305–313 — magpie counting rhyme translated for meaning
  ("Satu untuk duka, / Dua untuk gembira …"), "magpies" → "burung
  magpie". Issue: rhyme/rhythm of original not preserved; confirm
  meaning-first vs rhymed adaptation, and "magpie" loanword vs a
  local bird name.
- ⏳ Global#347,364 — nickname "Lace" kept original. Confirm.
- ⏳ Global#463 — EN: "A dead primal." → ID: "Primal yang mati."
  Issue: "primal" kept as creature-type term; confirm game-wide term.
- ⏳ Global#483–535 (passim) — "fairy ring" → "lingkaran peri".
  Issue: confirm term game-wide (vs keeping "fairy ring").
- ⏳ Global#497 — EN: "My ${item:ch1.forest_harmless_snack_2}..." →
  ID: "${item:ch1.forest_harmless_snack_2}-ku..." Issue: possessive
  suffix attached to (English) item name; check expanded in-game text.
- ⏳ Global#535 — signpost quoted text translated: "\"JANGAN MASUK\"".
  Issue: confirm in-world sign text should be translated (vs original).
- ⏳ Global#583,593–602,642,645 — "blessing(s)" → "berkah",
  "SIXTH BLESSING" → "BERKAH KEENAM", colour tags preserved exact.
  Issue: confirm "berkah" as the game-wide term (vs "berkat").
- ⏳ Global#592 — "GETOUT"×25 → "KELUAR"×25 (same total length).
  Confirm shout wording.

Validation: JSON parses; 19 + 675 = 694 entries, indices exactly match
batch08a.txt (no missing/extra/empty); placeholder parity
(`${item:…}`, `${br:…}`, `${sp:…}`, `[color=…]…[/color]`) 0 mismatches;
`\n` count parity 0 mismatches; duplicate EN lines translated
consistently (0 inconsistencies); 57 identical-to-EN entries, all
punctuation/interjections/names/"Flan." only.
# Batch 08b flags ⏳

Scope: `events_Ch1_Global.po#675–#1349` (675 entries), output as partial index dict in `batch08b.json`. No APK built. Placeholders/tags/newlines validated against EN (0 mismatches).

- ⏳ `events_Ch1_Global.po#680` — EN: "I could care for mother." / ID: "Aku bisa merawat Ibu." — "Ibu" capitalised as address/reference to own mother; check house style vs "ibu" elsewhere.
- ⏳ `events_Ch1_Global.po#802` — EN: "you came here to get exorcised?" / ID: "kamu datang ke sini untuk dirukiah?" — "dirukiah" is natural Indonesian but carries Islamic connotation; alternative neutral "diusir setannya" / loan "dieksorsis". Needs Aru's call.
- ⏳ `events_Ch1_Global.po#843–#844, #1254` — narration kept second-person "Kamu memeriksa…" / "Catatan itu berbunyi:"; confirm narrator person matches other batches (aku vs kamu).
- ⏳ `events_Ch1_Global.po#888` — EN: "Hey blondie, take this stupid piece of shit…" / ID: "Hei pirang, ambil benda bodoh sialan ini…" — profanity softened one notch for moth voice; flag if Aru wants full-strength swearing preserved.
- ⏳ `events_Ch1_Global.po#896` — EN/ID keep literal "membuatku bunuh diri" (moth hyperbole); preserved as source, not softened.
- ⏳ `events_Ch1_Global.po#927, #933` — "Hello mom." → "Halo, Bu." and mother reply adds subject "Ibu akan meneleponmu lain kali." — respectful register for mother; confirm Bu vs Mama/Ibu as vocative.
- ⏳ `events_Ch1_Global.po#953` — "Rainbow potions" → "Ramuan pelangi" in a tutorial sentence; if this is a formal item name it may need to stay English per item-name rule.
- ⏳ `events_Ch1_Global.po#972` — "intentionally spirited away" → "sengaja dibawa pergi ke dunia lain" (kamikakushi nuance flattened); alternative "sengaja diculik ke dunia lain".
- ⏳ `events_Ch1_Global.po#1053` — "once you get fixed" → "setelah kamu sembuh"; "fixed" (curse lifted) rendered as healed — check if "setelah kutukanmu hilang" is preferred, though Sai is being deliberately vague/kind.
- ⏳ `events_Ch1_Global.po#1077` — Forum proper name "Devil's Eye Forums" translated "Forum Mata Iblis"; revert to English if treated as proper title.
- ⏳ `events_Ch1_Global.po#1091–#1093` — EN grammar joke ("your wrong" → correction "you're") adapted to Indonesian typo joke: "kamu sala." → "Lagian itu 'salah', kamu umur lima tahun?" Meaning/joke preserved, wording changed.
- ⏳ `events_Ch1_Global.po#1094` — censored "a**" → "b*jingan" (same censor level, Indonesian swear).
- ⏳ `events_Ch1_Global.po#1118` — "Big Doorknob" pun → "Gagang Pintu Besar"; capitalisation keeps the fake-corporation joke.
- ⏳ `events_Ch1_Global.po#1119–#1120` — `${item:ch1.doorknob_return}-ku` / `… ${item:ch1.doorknob_return} yang kutinggalkan…`; suffix grammar depends on the English item name inserted at runtime — check in-game rendering.
- ⏳ `events_Ch1_Global.po#1139–#1145` — café choices translated (Kopi / Teh Hijau / Milkshake Stroberi / Flan / Makaron / Eclair Cokelat); these likely feed `${var:ch1.temp_cafe_order_string}`, so they must stay consistent with any other batch referencing the order string.
- ⏳ `events_Ch1_Global.po#1151, #1157` — Lacie uses formal "Boleh saya pesan-" to the cashier while inner voice/cashier use aku/kamu; deliberate service-register contrast, confirm.
- ⏳ `events_Ch1_Global.po#1258` — "primal attacks" → "serangan primal"; "primal" kept as creature/world term — confirm glossary vs other batches.
- ⏳ `events_Ch1_Global.po#1293–#1294` — "Cut myself / Ask Sai to cut himself" → "Melukai diriku sendiri / Minta Sai melukai dirinya sendiri" (bloodletting context, not literal "memotong").
- ⏳ `events_Ch1_Global.po#1307` — Book title "Stone Curse - Lifting ritual" → "Kutukan Batu - Ritual Mengangkat Kutukan"; check title style.
- ⏳ `events_Ch1_Global.po#1321` — "A rune" kept as "Sebuah rune" (world item term, not translated to "runa").
- Note `events_Ch1_Global.po#948` and `#1330`: ritual phrase kept identical in both places — "Busku terlambat." — so the spoken line matches the written instruction.
- Note forum posts (#1084–#1118): usernames, `[color]`/`[u]` tags, emoticons (O,O, >_>) and timestamps preserved; informal forum register (gak, wkwk, tbh/yolo kept) used deliberately vs main dialogue.
# Batch 09 flags ⏳

Scope: 15 files, 778 entries. Output `batch09.json` (aligned lists by index).
Validation: JSON parses; per-file counts match batch headers (7/24/62/68/21/96/29/24/98/55/27/16/100/5/146 = 778); `${item:...}` placeholders, `[color=green]...[/color]` tags, underscore-blank runs, and `\n` counts all preserved exactly. The one bracket-string difference is intentional: `events_Ch1_Home_2F_Bedroom_A.po#9` `[User marked this thread as solved]` is a translatable forum system message, rendered `[Pengguna menandai utas ini sebagai selesai]`, not a placeholder. Identical-to-EN entries are only punctuation/interjections (`...`, `Oh...`, `Psst...`, `Um...`, `Hm?`, `...Mhm.`) and `Miss Knives...` (name kept per guide). No EXISTING_ID entries in this batch. No APK built.

## Decisions to sync across batches
- Yes/No choices → `Ya` / `Tidak` (matches existing sample in batch01).
- `Take ${item:...}?` → `Ambil ${item:...}?` throughout; item names inside placeholders untouched.
- Red string (ritual, tied to phone) → `tali merah`; thread → `benang merah`; ribbon → `pita merah`; shoelaces → `tali sepatu`. Kept distinct so the four red-string candidates stay distinguishable.
- "It's already done." (ritual step repeated) → `Sudah selesai.` everywhere (Garage#4, Livingroom#5/#7, Exterior_Front#14/#18).
- Spider (name) → `Laba-laba` per guide/existing sample (MK_B1F_Hallway#36, #91); generic spider stays lowercase `laba-laba` (MK_B2F_Cages#89–94). `Miss Knives` kept; descriptive epithets translated: "knives lady" → `wanita pisau itu`, "monster lady" → `wanita monster itu`, "demon lady" → `wanita iblis itu` — please sync if other batches chose a different epithet.
- Parents as specific reference capitalised `Ibu`/`Ayah`; possessive/generic forms lowercase (`ibumu`, `orang tuaku`). Mom's note signed `- Ibu`.
- Narrator second person → `kamu/-mu`; Lacie/Hiro/Sai dialogue → `aku/kamu` house style, peers `nggak/makasih` only where voice fits (Sai's thanks, forum post), otherwise `tidak/terima kasih`.
- Loanwords kept where natural in Indonesian youth/UI speech: `remote`, `microwave`, `makeup`, `wallpaper`, `spreadsheet`, `snooze`, `online`, `PDF`, `TV`, `anime`, `manga`, `flan/makaron/eclair`, `TamaGhost™` (trademark sign preserved).

## ⏳ Uncertain / borderline — needs Aru's confirmation
- ⏳ `events_Ch1_Home_1F_Garage.po#6` EN "Some boxes containing holiday decorations." → ID "Beberapa kotak berisi dekorasi liburan." Issue: "holiday" could mean Christmas/seasonal decorations specifically; chose least-assumptive `dekorasi liburan` rather than `dekorasi Natal/hari raya`.
- ⏳ `events_Ch1_Home_1F_Kitchen.po#9` EN "Is a bunny rabbit knot fine...?" → ID "Apa simpul kupu-kupu nggak apa-apa...?" Issue: "bunny rabbit knot" (shoelace bow) has no common Indonesian name; `simpul kupu-kupu` is descriptive. Alternative: `simpul telinga kelinci` (closer to source image, less natural).
- ⏳ `events_Ch1_Home_1F_Kitchen.po#45` EN "Didyousee?Didyouseeit?Yousawit.Youpretendedyoudidnt..." → ID "Apakaulihat?Apakaulihatitu?Kaumelihatnya.Kaupurapuratidakmelihat..." Issue: run-on no-space style and sentence-initial capitals preserved; pronoun `kau` chosen for the creepy note voice (vs house `kamu`). Confirm `kau` is wanted for this entity's notes.
- ⏳ `events_Ch1_Home_1F_Kitchen.po#46` EN "Butyouforgotsomething...Don'tworry.Itookcareofit.Shetookcareofit.Shetakescareofiteverytime." → ID "Tapikaumelupakansesuatu...Jangankhawatir.Sudahkuurusi.Diasudahmengurusnya.Diaselalumengurusnya." Issue: same run-on/`kau` decision as #45.
- ⏳ `events_Ch1_Home_1F_Kitchen.po#48` EN "\"_____ Ritual. What you'll need: Candles, a knife, a chunk of meat, a hiding place, an accomplice, a victim..." → ID "\"_____ Ritual. Yang kamu butuhkan: Lilin, pisau, sepotong daging, tempat persembunyian, kaki tangan, korban..." Issue: "accomplice" → `kaki tangan` (criminal accomplice nuance); alternative neutral `rekan`/`teman seperjalanan` if the ritual partner is not meant to sound criminal.
- ⏳ `events_Ch1_Home_Exterior_Back.po#72` EN "They have to be red, and worn by a dummy." → ID "Harus berwarna merah, dan dipakai oleh orang bodoh." Issue: Lacie is teasing Hiro — "dummy" read as insult (Hiro wore them), not a mannequin. If a literal dummy/mannequin is meant, change to `dipakai boneka peraga`. Pun cannot carry both readings in Indonesian.
- ⏳ `events_Ch1_Library_Doorknob.po#12` EN "Average rate of adherence to the ritual rules: 98.31%" → ID "Rata-rata tingkat kepatuhan terhadap aturan ritual: 98,31%" Issue: decimal point localised to Indonesian decimal comma. Revert to `98.31%` if the project keeps EN number format in documents.
- ⏳ `events_Ch1_Library_Doorknob.po#23` EN "_____'s regulations don't allow free consumption of souls ________ must be reported." → ID "Peraturan _____ tidak mengizinkan konsumsi jiwa secara bebas ________ harus dilaporkan." Issue: English possessive `'s` after the blank dropped (Indonesian word order); blank length preserved. Confirm no other batch keeps a trailing `'s`.
- ⏳ `events_Ch1_MK_B1F_Hallway.po#11` (and Spider's lines #0–52 generally) EN "I do not have a name." → ID "Aku tidak punya nama." Issue: Spider given house `aku/kamu` with formal diction (`tidak`, complete sentences) rather than `saya/Anda`, since he becomes an ally addressed casually later. Confirm register for Spider across batches.
- ⏳ `events_Ch1_MK_B1F_Hallway.po#88` EN "It should be easy to scrap off and collect more..." → ID "Seharusnya mudah dikerok dan dikumpulkan lebih banyak..." Issue: source "scrap" read as typo for "scrape" (blue powder off painting). Flagging in case "scrap" was intentional.
- ⏳ `events_Ch1_MK_B2F_Cages.po#29` EN "(Joke's on you... I don't make friends.)" → ID "(Sayang sekali buatmu... aku tidak mencari teman.)" Issue: idiom rendered by sense; alternative more literal/playful: `(Kena kau... aku tidak mencari teman.)`.
- ⏳ `events_Ch1_MK_B2F_Cages.po#128` EN "...Sigh." → ID "...Huft." Issue: Lacie audibly sighs the word; `Huft` is the natural Indonesian sigh spelling. Alternative: keep `...Hah.` or translate literally `...Desahan.` (unnatural spoken).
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
# Batch 11 flags ⏳

- ⏳ events_Ch1_Red_1F.po#3 — EN: `I'm missing "Artist's Inspiration"...` — ID: `Aku kekurangan "Artist's Inspiration"...` — Kept original English as it reads as an ingredient/item name (item names stay original). Confirm it is not a descriptive phrase to translate.
- ⏳ events_Ch1_Red_B1F.po#16/#21/#28/#40/#59/#67/#107/#113 — EN: "girlie" (prisoner's condescending address to Lacie) — ID: "cewek" throughout for consistency. Alternative "nona kecil" is softer/more sarcastic; "cewek" keeps the crude, teasing voice. Confirm house preference. Related: "kid" (#88) → "bocah", "little girl" (#78) → "gadis kecil".
- ⏳ events_Ch1_Red_B1F.po#19/#59/#143/#162 — Profanity kept at source strength in natural Indonesian: "smug asshole" → "bajingan sombong itu", "I hate doing shit for free" → "aku benci melakukan apa pun secara gratis" (softened, no direct noun equivalent), "Red's being a little bitch about it" → "Red bersikap menyebalkan soal itu" (softened), "that little shit" → "bajingan kecil itu". Confirm acceptable register; can harden #59/#143 if Aru wants full strength.
- ⏳ events_Ch1_Red_B1F.po#90–#96/#126/#132/#172 — EN: "slugs" — ID: "siput telanjang" (correct Indonesian term for shell-less slugs). Reads slightly unusual; alternative is keeping "slug". Confirm.
- ⏳ objectives_prologue.po#6/#8 — EN: "Chalk" / "Candles" (objective checklist sub-labels) — ID: kept original English to match item names in inventory. Other checklist labels (#10 "Sejumput rambut", #12 "Sebuah rune") were translated because they are descriptive, not exact item names. Confirm this split, or translate all checklist labels.
- ⏳ prologue.po#8 — EN: "True End K1 - Curiosity Killed the Kat" — ID: "Akhir Sejati K1 - Rasa Penasaran Membunuh Kat". The Kat/cat pun is lost in Indonesian; name Kat kept. Confirm, or keep ending titles in English.
- ⏳ save.po#0–#14 — Save-location names translated descriptively ("Prolog: Sekolah", "Bab 1: Rumah Pohon Red", "Bab 1: Rumah Miss Knives", etc.); proper names (Red, Miss Knives, Paper Lily) kept. Confirm save labels should be translated rather than kept English, and "Chapter" → "Bab" consistency with other batches.
- ⏳ prologue.po#33–#35 — Descriptive nameplates translated: "Ponytail Girl" → "Gadis Berkuncir Kuda", "Pretty Girl" → "Gadis Cantik", "Quiet Girl" → "Gadis Pendiam", per guide's non-human/descriptive nameplate rule. Confirm these three count as descriptive (they are human schoolgirls, but unnamed).
- Note: items_prologue.po all 24 item names copied exactly from EN; only descriptions translated. No EXISTING_ID entries were present in this batch.
