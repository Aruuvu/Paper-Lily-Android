# Paper Lily ID — Terminology / Consistency Audit (mechanical)

Date: 2026-12-16. Scope: staged `.po` in this directory only.
Method: parsed all 143 files / 8,872 entries (msgid=EN, msgstr=ID; header
excluded), counted exact terms, duplicate-EN variant renderings, and
cross-checked `../../ITEM_NAMES_ID.md`, `../../GUIDE.md`, `../../CHANGELOG.md`.
No files edited, no APK built. Entry references are `file#index`
(index within parsed file, header = 0).

Baseline: 7,209 unique EN strings; 448 EN strings repeat; 80 repeated EN
strings have >1 ID rendering (mostly legitimate context/register variants,
§9). 516 entries identical EN=ID (names, placeholders, UI loanwords,
interjections, 1 fragmented-lore line). 0 empty msgstr.

## Verdict summary

Consistent core: human names, descriptive nameplates, Dead End / Daylight
Gate, fairy ring, lighthouse, ritual, curse family, notebook/sketchbook,
item-name entries vs the table. Concrete inconsistencies to decide on are
ranked in §1; everything else is either clean or a deliberate register split.

## 1. Concrete inconsistencies (ranked)

| # | Issue | Evidence | Severity |
|---|---|---|---|
| 1 | **To-Do List item name never used in dialogue.** Item = `Daftar Keinginan` (items_ch1.po#3,#5) but all 5 dialogue mentions = `daftar tugas` (Forest_Center#415, Global#1029/#1048/#1128, Home_2F_Bedroom_A#88). Player sees two names for one object. | 2 vs 5 | HIGH |
| 2 | **demon = iblis vs setan split, all setan in one file.** EN `demon(s)` 30 entries: `iblis` 25, `setan` 5 — all 5 in events_Ch1_Global.po#810/#857/#861/#999/#1000. Same file also has iblis for `devil` (#309, #1078). CHANGELOG says setan kept in salt/ward-off contexts, but #857/#861/#999 are not salt contexts, and salt lines elsewhere use iblis (Home_2F_Bedroom_A#33, FairyRing_B2F_Puzzle_1#7). Reads as batch residue, not a rule. | 25 vs 5 | HIGH |
| 3 | **blessing = berkah vs berkat split across the same lore sequence.** `berkah` 10 (all Global: #584/#589/#594/#596/#598/#600/#602/#643/#646/#690), `Berkat` 4 (all MK_Wisteria: #85/#104/#269/#304, first–fourth blessing). CHANGELOG claims "Berkat -> Berkah unified in Wisteria" — the opposite is staged: Wisteria still Berkat, Global Berkah. The numbered blessings are the same list in both files. | 10 vs 4 | HIGH |
| 4 | **Locked Site: one `lokasi terkunci`.** 15 EN entries: `Situs Terkunci` (capitalised, signs/objectives/items) 8, `situs terkunci` (lowercase dialogue) 6, `lokasi terkunci itu` 1 (Red_B1F#154). Capitalisation split mirrors EN (Locked Site vs locked site) and is defensible; the single `lokasi` is not. | 14 vs 1 | MED |
| 5 | **True End kept vs translated.** ch1.po#17 `True End 1-1 - Melawan Segala Rintangan` vs prologue.po#9 `Akhir Sejati K1 - Rasa Penasaran Membunuh Kat`. Dead End is translated 19/19 titles, so True End is the odd one out either way. | 1 vs 1 | MED |
| 6 | **Chapter kept once.** `Bab` 12 (save.po ×11, prologue.po#8) vs `Chapter 2` 1 (ch1.po#12 "Sampai jumpa di Chapter 2!"). | 12 vs 1 | MED |
| 7 | **Table Salt item vs dialogue.** Item `Garam Meja` (items_ch1.po#25, only occurrence) vs `garam dapur` ×2 in dialogue (Global#809/#1000); generic salt = `garam` everywhere else (25 EN salt entries). | 1 vs 2 | MED |
| 8 | **Algae: item `Alga` vs in-world list `ganggang`.** Items Alga Hitam/Biru/Hijau + descs `Alga…` (items_ch1.po#112–#117, 6) vs temple recipe list `ganggang hitam/hijau/biru` (Forest_Lakeside_Temple#13–#15, 3). Same collectibles, two words. | 6 vs 3 | MED |
| 9 | **Jar: `toples` vs `stoples`, slugs `siput` vs `siput telanjang`.** `toples` 26 entries (all items + 3 events/objectives) vs `stoples` 2, both Red_B1F#91/#173, both also `siput telanjang`; item is `Toples Siput` / desc `Toples berisi siput` (items_ch1.po#59/#60), and Red_B1F#127/#181 use plain `siput-siputnya`. | 26 vs 2 | MED |
| 10 | **Rune item naming pattern.** Item `Rune -> Batu Rune` (×5, items_ch1.po#29–#38) but `Protective Rune -> Rune Pelindung` (×3, items_prologue.po#29/#31/#33, no Batu), and every generic mention is bare lowercase `rune` (~14: Global#422/#1322/#1333, Prologue_Club_Occult#160/#173/#185/#332, prologue.po#16 `Sebuah rune`). Character Rune unchanged (see §6) — so `Rune` (person) / `rune` (object) / `Batu Rune` (item) / `Rune Pelindung` (item) is a 4-way pattern to confirm as intended. | — | MED |
| 11 | **Lavender spelling.** Item `Bunga Lavender` (items_ch1.po#107) + save `Area Lavender` (save.po#12) vs dialogue `lavendel` ×2 (Forest_Lakeside_North#17/#20). | 2 vs 2 | LOW |
| 12 | **Cage: sangkar / kandang / kurungan.** EN cage 26: `sangkar` 19, `kandang` 5 (Facility_B2F_Lab#55, Global#265, MK_Bedroom#29, MK_Library#56, MK_Wisteria#178), `kurungan` 2 (Red_B1F#88/#171). Partly contextual (bird cage vs cell), but the same MK cages are sangkar in MK_B1F/B2F_Cages and kandang in MK_Bedroom/Library/Wisteria. | 19/5/2 | LOW |
| 13 | **Parents: Mama/Papa nameplates vs Ibu/Ayah dialogue.** Nameplates `Mother -> Mama` (ch1.po#47), `Father -> Papa` (ch1.po#48), `Mother? -> Mama?` (characters.po#4); dialogue mostly `Ibu` (21 occ) / `Ayah`, `Mama` only 8 occ, `Papa` 1 occ total. `mom` -> Mama ×2 (ch1.po#24, objectives_ch1.po#124), Ibu/Bu ×7. Generic NPC `Mother -> Ibu` (ch1.po#43) is a different character — fine. Decide if Lacie's parents are Mama/Papa or Ibu/Ayah and sync. | — | LOW |
| 14 | **Minor item-mention variants.** `Cursed Tree Bark -> Kulit Pohon Terkutuk` (item) vs `kulit kayu pohon terkutuk` (Global#1309). `Sewing Kit -> Perlengkapan Jahit` (item + desc items_ch1.po#10) vs `Perlengkapan menjahit` (Home_2F_Bedroom_C#19). `Special Thanks` -> `Terima Kasih Khusus` (core.po#146) vs `Ucapan Terima Kasih Khusus` (prologue.po#2). | 1 each | LOW |
| 15 | **devil and demon both -> iblis.** EN `devil` 3/3 iblis (Global#309 "Seven for the devil", #1078 "Devil's Eye Forums" -> Forum Mata Iblis, Prologue_Global#26). If setan is kept for demon (issue 2), devil/demon distinction is currently inverted in Global. | 3 | LOW |

## 2. Mr / Mrs / Miss -> Tn / Ny / Nn

- Abbreviated forms `Tn.` / `Ny.` / `Nn.` : **0 occurrences.** Full forms used instead.
- EN `Mr.` 3 (all Facility_Main_Hall#28/#99/#102, Mr. Sai) -> `Tuan Sai` 3/3. Clean.
- EN `Mrs.` / `Ms.` : 0 in source. `Nyonya` 0 in ID. Nothing to check.
- EN `Miss` as title: `Miss Lacie` 10 -> `Nona Lacie` 10/10 (Facility_Main_Hall ×4 incl. `Miss L- -> Nona L-`, Forest_Red ×6). Clean.
- `Miss Knives` 14 entries kept untranslated 14/14 (characters.po#20, ch1.po ×3, Facility_B3F_East ×3, MK_B1F_Hallway ×2, MK_Wisteria ×3, objectives_ch1.po#97, save.po#14) — per GUIDE house rule. Note the asymmetry a player sees: Nona Lacie but Miss Knives. Deliberate, flagged only for confirmation.
- No `Mr.`/`Miss` (other than Miss Knives) left in ID.

## 3. Pronouns: aku/kamu/saya/anda/gue/lo

Occurrences in ID (entries in brackets): aku 1,453 [1,313], kamu 1,011
[914], saya 39 [32], Anda 30 [27], **gue 0, lo 0, lu 0**, kau 6 [6],
kalian 40 [37], dia 235, mereka 137, kami 88, kita 152. Clitics: -ku
2,134, -mu 1,511, -nya 2,169 (substring counts, incl. non-pronoun endings).

- saya/Anda is confined to 4 files: Artist_1F (28 entries, Kett = saya,
  Lacie addresses Kett as Anda while self-referring aku), Facility_Main_Hall
  (25 entries, Rune = saya/Anda/Nona Lacie), Global ×3 (written label
  #197 Anda; café order #1152/#1158 "Boleh saya pesan-"), Forest_Secret_2#2
  (donation sign, Anda). Written/service contexts are consistent.
- No entry mixes saya+aku or Anda+kamu. Asymmetry is per-speaker, not random.
- **Register switch to confirm:** Rune uses saya/Anda in Facility_Main_Hall
  but kamu + tidak (nggak 0, tidak 40 in file) in Forest_Red, still
  `Nona Lacie`. Either Rune relaxes after first meeting (plausible arc) or
  batch drift — needs a human call, mechanics can't decide.
- Kett: saya for self but kamu to Lacie (Artist_1F#48/#60/#83) while Lacie
  uses Anda to Kett — asymmetric elder register, internally consistent.
- kau 6, all shouted/ritual (Global#676/#843/#890/#898/#900,
  Lakeside_Tent_Exterior#8) — deliberate harsh register, no leakage into
  normal dialogue.

## 4. nggak/tidak, makasih/terima kasih

- nggak 893 occ [836 entries], tidak 797 [771]. Near-even split overall;
  distribution is register-driven, not random: core.po tidak 8/nggak 0,
  tutorials.po tidak 2/nggak 0 (UI/formal), objectives nggak 8/tidak 0
  (Lacie inner voice), items nggak 16/tidak 2 (descriptions in Lacie voice).
- By chapter: Prologue nggak 175 / tidak 209; Chapter 1 nggak 718 / tidak
  576. Prologue is measurably more formal (school/ritual text + earlier
  sample). Forest_Red is the extreme: nggak 0 / tidak 40 (Rune, §3).
- Only 5 entries contain both nggak and tidak (Facility_B1F_ControlRoom#34,
  Global#942/#1016/#1287, items_prologue.po#48) — all read as natural
  "Tidak... nggak..." pivots, not errors.
- Variants: gak 6 occ, all in fake forum comments (Global#1085–#1098,
  matching EN typos/slang — deliberate); enggak 1 (Home_Exterior_Back#43,
  stutter "E-enggak"); tak 15, all fixed phrases (tak berguna, tak lama,
  tak dikenal…). No ga/ndak.
- makasih 36 entries, terima kasih 36 entries (+berterima kasih 1).
  Split is clean by context: makasih = peers/close/casual thanks (incl.
  EN "Thanks!"), terima kasih = formal, written, credits, quoted
  `"Thank you."` (MK rooms ×9), Rune (Forest_Red ×5), dev notes.
  Cross-overs to eyeball: `Nggak, terima kasih.` ×2 (FairyRing_B1F_Entrance#77,
  Red_B1F#80) and `Tidak, makasih, aku tidak tertarik…` ×1
  (Lakeside_Tent_Interior#60) mix registers inside one line; EN "Thank you."
  renders both Makasih. (Forest_Center#62) and Terima kasih. (Forest_Red#3,
  Shop_Back#7) depending on speaker — consistent with the register rule.
- EN thank* 79 entries all accounted for (makasih/terima kasih/syukurlah/
  berkat/untungnya); no leftover "thanks" in ID.

## 5. Places / lore terms

| EN | n | ID | Verdict |
|---|---|---|---|
| Dead End (titles) | 19 | Jalan Buntu 19/19 | clean |
| dead end (generic) | 8 | jalan buntu 8/8 | clean |
| Daylight Gate | 14 | Gerbang Siang Hari 14/14 (signs, objectives, item desc) | clean |
| Locked Site / locked site | 15 | Situs Terkunci 8, situs terkunci 6, lokasi terkunci 1 | issue 4 |
| fairy ring | 18 | lingkaran peri 18/18 | clean |
| primal (demon) | 9 | primal 9/9 (loanword kept) | clean, confirm loanword |
| lighthouse | 26 | mercusuar 26/26 | clean |
| ritual | 121 | ritual 121/121 | clean |
| curse family | 67 | kutukan/mengutuk/terkutuk/dikutuk, no gaps | clean |
| occult (club) | 8 | okultisme 8/8, Klub Okultisme | clean |
| witch / witchcraft | 16 | penyihir 13, sihir 3 (witchcraft) | clean |
| soul | 9 | jiwa 7, 1 idiom, 1 fragmented-lore verbatim | clean |
| shadow (girl) | 11 | bayangan 10, bayang-bayang 1 (idiom) | clean |
| monster | 17 | monster 17/17 | clean |
| ghost | 7 | hantu 6, ghostly -> pucat 1 | clean |
| angel | 2 | malaikat 2/2 | clean |
| blessing | 14 | berkah 10 / berkat 4 | issue 3 |
| facility | 9 | fasilitas 6, 3 are `${item:…}` placeholders | clean |
| seal/unseal | 9+ | segel/menyegel; sealed off/shut -> tertutup ×2, fate sealed -> ditentukan | contextual, clean |
| possession/possessed | 8 | kerasukan 6, merasuki 1, genggaman 1 | clean |
| Paper Lily (title) | 12 | Paper Lily 7 (title/logo/OST/ritual name), lili kertas 5 (folded flower) | clean split |
| garden | 6 | taman 2 (place), kebun sayur/berkebun 4 | clean split |
| cage | 26 | sangkar 19 / kandang 5 / kurungan 2 | issue 12 |

Other repeated terms checked clean: notebook -> buku catatan 25/25,
sketchbook -> buku sketsa 14/14, note -> catatan 35/35, letter -> surat
19/21 (2 = huruf, alphabet sense), sign -> papan 30/tanda 5, painting ->
lukisan, doll -> boneka 7/7, flower -> bunga 77/77, door -> pintu 114/114,
key -> kunci 71 + tombol 2 (core.po keyboard sense), phone -> telepon 17 /
ponsel 6 (cellphone sense), school -> sekolah 38/38, classroom -> ruang
kelas/kelas, station -> stasiun 8/8, bus -> bus 61/61, forest -> hutan
(placeholders excluded), lake -> danau, temple/shrine -> kuil, village ->
desa, Red (person) kept, Iris/Kaiyo kept, Tamaghost/TamaGhost™ kept
(capitalisation follows EN), Wiji kept, brand names Harmless Snack /
Crimson Passion kept per ITEM_NAMES_ID.md note.

## 6. Character names & descriptive nameplates

- Human names unchanged, occurrence counts EN=ID exactly: Lacie 41/41,
  Hiro 32/32, Kat 30/30, Aoi 21/21, Sai 24/24, Kozmo 20/20, Saki 11/11,
  Alba 8/8, Kaya 8/8, Kett 6/6, Milion 6/6, Juli 5/5, Annie 1/1.
  Rune 31 EN / 38 ID — excess is the rune-object loanword (§1 issue 10),
  not name changes. No respellings found.
- characters.po (27): human names + Miss Knives + ??? kept; descriptive
  translated: Mother? -> Mama?, Bunny -> Kelinci, Cashier -> Kasir,
  Yellow/White Moth -> Ngengat Kuning/Putih, Girl A/B -> Gadis A/B,
  Spider -> Laba-laba, Caterpillar -> Ulat, Shadow Girl -> Gadis Bayangan.
- Dialogue mentions match nameplates: Spider -> Laba-laba (capitalised as
  name, lowercase as animal), Shadow Girl -> gadis bayangan, Bunny ->
  kelinci, Cashier -> kasir, Caterpillar -> ulat. Ponytail -> Kuncir /
  kuncir kuda / Gadis Berkuncir Kuda / Buku Catatan Kuncir, 5/5, no
  Ponytail left in ID.
- Extra nameplates in ch1.po/prologue.po all translated consistently:
  Man -> Pria, Lady -> Wanita, Child -> Anak, Student -> Murid, Bully ->
  Pembully, Everyone -> Semua Orang, Neighbor -> Tetangga, Long-Faced /
  One-Eyed Monster -> Monster Berwajah Panjang / Bermata Satu, Doctor? ->
  Dokter?, Voice 1–3 -> Suara 1–3, Prisoner -> Tahanan, Boy 1–3 -> Anak
  Laki-laki 1–3, Pretty/Quiet Girl -> Gadis Cantik/Pendiam, Me -> Aku.
  Girl A/B identical in ch1.po and characters.po.
- save.po location titles translated uniformly (Prolog:/Bab 1: + Sekolah,
  Klub Okultisme, Lorong Pintu-Pintu, Rumah, Halte Bus, Hutan, Rumah Pohon
  Red, Tepi Danau, Area Lavender, Fasilitas, Rumah Miss Knives).

## 7. Item names vs ITEM_NAMES_ID.md

- Item-name entries in items_ch1.po + items_prologue.po match the table
  **exactly, 0 mismatches** (127 unique names). `_____` kept.
- Hardcoded mentions outside items files: the 13 synced mentions in
  CHANGELOG verified present (doorknob choices Gagang Pintu
  Pulang/Abu-Abu/Putih/Berbunga/Bermata, Ponsel choice, Ambil Jepit Rambut
  Berdebu?, Kapur/Lilin objectives). No EN item name left untranslated in
  any mention checked.
- Lowercase in-dialogue mentions mostly match the item word: pita merah,
  benang merah, tali sepatu merah, cat merah, makanan burung, spidol
  merah, surat ritual, papan biru, sebungkus keripik, sebatang cokelat,
  jaring serangga, lampu kosong, pot artistik, jamur tinta, lilin biru,
  adaptor AC, dayung perahu, ikan mas, kelopak …, gagang pintu (34),
  kompres dingin (5), kunci kecil, bunga putih, catatan ritual, ponsel,
  kapur (27), gunting (16), jepit rambut, korek api — all consistent.
- Mismatches are issues 1, 7, 8, 9, 10, 11, 14 above (Daftar
  Keinginan/tugas, Garam Meja/dapur, Alga/ganggang, Toples/stoples +
  siput telanjang, Batu Rune/Rune Pelindung/rune, Lavender/lavendel,
  Kulit Pohon/kulit kayu, Perlengkapan Jahit/menjahit).

## 8. Duplicate-EN variant renderings (80)

Top variants are register/context splits, expected under GUIDE rules:
Yes. -> Iya. 7 / Ya. 6; Yeah. -> Iya. 7 / Ya. 3; No. -> Nggak. 6 / Tidak.
4; I see. -> Begitu. 6 / Begitu ya. 4; I don't know. -> Aku nggak tahu. 5 /
Aku tidak tahu. 2 / Saya tidak tahu. 1; Never mind -> Tidak jadi 4 /
Nggak usah 2 / Nggak jadi 2; Thank you. -> Terima kasih. 2 / Makasih. 1.
Choice/UI variants worth unifying mechanically: Do nothing -> Jangan
lakukan apa-apa 8 / Tidak melakukan apa-apa 2 / Nggak melakukan apa-apa 1;
The key fits! -> Kuncinya pas! 9 / Kuncinya cocok! 3; Read a passage? ->
Baca satu bagian? 6 / Baca sebuah bagian? 4; Retry -> Ulangi 4 / Coba
Lagi 2 (core.po#152 Coba Lagi vs events Ulangi); Mother -> Ibu 1 / Mama 1
(different characters, §1 issue 13); Special Thanks (issue 14); Key ->
Kunci 2 / Tombol 1 (different senses, fine); Rune -> Batu Rune 5 / Rune 1
(characters.po nameplate, fine).

## 9. What is NOT inconsistent (checked, clean)

gue/lo absent entirely; Tn/Ny/Nn absent (full forms used uniformly);
human-name spelling; Dead End/Daylight Gate titles; fairy ring,
lighthouse, ritual, curse, occult, witch, monster, notebook/sketchbook/
note/letter/sign/painting/doll/flower/door/key/phone/school/station/bus;
item-name entries vs table; descriptive nameplates and their dialogue
mentions; Ponytail fully localised; no EN function words (the/and/you/…)
left in ID outside names/brands/placeholders.
