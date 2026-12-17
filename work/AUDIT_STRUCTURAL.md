# Paper Lily ID — Structural Audit

Date: 2026-12-16. Scope: `staged/definitions/locale/id/*.po` — 143 files,
8,872 non-header entries (index = 0-based non-header entry index per file,
as in `qa_identical.txt`). Audit only: no `.po` edited, no APK built.
Method: full parse of every file; exact multiset comparison of placeholder/
BBCode tokens; newline/whitespace parity; duplicate-msgid grouping (with and
without `msgctxt`); identical-to-EN classification; length-ratio and
per-`\n`-segment width statistics; punctuation/capitalisation/quote checks
(placeholders and BBCode stripped first, so `${item:...}` colons and
`[color=...]` do not pollute counts); curated English-word sweep.

## Verdict

Structurally clean. **No placeholder, BBCode, empty-string, or whitespace
breakage.** The only parity deviations are 1 pre-existing newline reflow,
5 terminal-punctuation changes (all defensible), and duplicate-msgid wording
drift (63 groups) that is mostly register variation. Remaining items are
consistency/style decisions for Aru, listed with concrete entries below.

## 1. Placeholders / BBCode / markup — PASS

171 entries carry placeholders or BBCode. Token counts EN = ID exactly,
same multiset **and same order** in every entry:

| Token type | EN | ID |
|---|---:|---:|
| `${item:...}` | 66 | 66 |
| `${var:...}` | 5 | 5 |
| `${img:...}` | 2 | 2 |
| `${br:n}` / `${sp:n}` | 2 / 2 | 2 / 2 |
| `{0}`/`{1}`/`{2}` (39 tokens, 27 entries) | 39 | 39 |
| `[color=...]` … `[/color]` | 79 / 79 | 79 / 79 |
| `[u]` … `[/u]` | 8 / 8 | 8 / 8 |
| `%s`/`%d`-style | 0 | 0 |

BBCode nesting balanced in ID (0 unbalanced), braces/brackets/parentheses
counts all match EN. Only 2 apparent "mismatches", both display text, not
markup, and both correct:

- `core.po#26` `<EMPTY>` → `<KOSONG>` (all 10 shipped packs translate this
  the same way, e.g. ja `<データ無し>`, vi `<TRỐNG>`).
- `events_Ch1_Home_2F_Bedroom_A.po#9`
  `[User marked this thread as solved]` →
  `[Pengguna menandai utas ini sebagai selesai]` (forum system line).

## 2. Empty / missing / malformed — PASS

Empty or whitespace-only msgstr: **0**. `msgid_plural`: 0. Fuzzy/obsolete
(`#~`) entries: 0. Duplicate `(file, msgid, msgctxt)` within a file: 0.
Leading/trailing space introduced or dropped: 0. Double spaces: 0.
Space before/after `\n`: 0. Tabs, CR, non-breaking/unicode spaces: 0.

## 3. Newline parity — 1 known deviation

61 entries contain `\n` in EN and the same 61 in ID; total breaks EN 85 vs
ID 84. Sole mismatch (pre-existing sample reflow, already flagged ⏳ in
CHANGELOG):

- `core.po#121` EN 5 breaks → ID 4 breaks:
  `Attention!\n\nYou're about to view unofficial translations. These
  translations are\nnot developed by Leef 6010…` →
  `Perhatian!\n\nKamu akan melihat terjemahan tidak resmi. Terjemahan ini
  tidak dibuat oleh Leef 6010 dan kami tidak bertanggung jawab atas
  keakuratannya.\n\nLanjutkan?`
  The dropped break is the mid-sentence wrap; harmless if the box wraps
  (see §7), a GUIDE-rule deviation ("keep count") either way.

## 4. Identical to EN — 516 entries (5.8%), 172 unique strings

All classified; no untranslated sentence found. The only identical entries
with ≥3 alphabetic words are `OpenGL ES 2.x/3.x`, `Paper Lily Logo/OST`,
placeholder-only lines (`${item:ch1.scissors}.`, `${var:...}...`),
`Ding ding diiiing!`, `Artist's Inspiration`, and the fragmented lore
document (below).

| Category | Entries | Examples |
|---|---:|---|
| No letters (punctuation/numbers/symbols) | 320 | `...` ×216, `...?` ×25, `.....` ×18, `...!` ×18, `???` ×5, counting strings, `_____`, `{0}: {1}` |
| Interjections/sounds | 60 | `Oh.` ×11, `Um...` ×8, `Hm?` ×6, `Hmm...` ×5 |
| Capitalised name/title-like | 57 | `Hmmm...` ×7, `Aoi.` ×3, screams/laughter, `Lacie!!!`, `Miss Knives...`, `Flan`, `Iris`, `Wendy.`, `Primal?`, `Artist's Inspiration` |
| Single token | 33 | `B1F`–`B4F`, `zzzzz`, `(Um...)`, placeholder+punctuation |
| Core UI/tech/proper (`core.po`) | 26 | `OK`, `Keyboard`, `Status`, `Log`, `Menu`, `V-Sync`, `Gamma`, `Renderer`, `WASD`, `Xbox`, `DualShock 4`, `SFX`, `Godot Engine`, `Kickstarter`, `SLOT {0}` |
| Character nameplates (`characters.po`) | 15 | Alba, Annie, Aoi, Hiro, Kat, Kett, Kozmo, Lacie, Milion, Miss Knives, Saki, Juli, Kaya, Rune, Sai |
| Multiword other | 5 | `Ahh... AHH!`, `- Marzie`, `...! H-Hiro...?!`, `Ding ding diiiing!`, fragmented document |

Decisions embedded here (already known, restated for the record):
`Miss Knives` kept (GUIDE), UI loanwords kept, and the fragmented document
kept verbatim — `events_Prologue_Nightmare_Office.po#16`
`______val of souls from_____avel below the_____ot follow
instructions____velope______.` (the only identical entry containing English
function words). `Artist's Inspiration`
(`events_Ch1_Forest_Red.po#216`, also quoted in
`events_Ch1_Red_1F.po#3` `Aku kekurangan "Artist's Inspiration"...`) is the
one title kept in English against GUIDE's "book/painting titles: translate"
— ⏳ confirm it is a proper title, not an oversight.

## 5. Duplicate msgid consistency — drift, mostly register

- Same `(msgid, msgctxt)`: 254 duplicate groups / 769 entries;
  **63 groups (195 entries) have >1 distinct ID rendering.**
- Same `msgid` ignoring context: 448 groups / 2,111 entries;
  80 inconsistent groups / 309 entries (the extra 17 groups differ by
  `msgctxt`/speaker, where different renderings can be legitimate, e.g.
  `What is your name?` → `Siapa nama Anda?` vs `Siapa namamu?`).
- 10 of the 63 same-context groups become identical after normalising
  register only (`nggak`→`tidak`, `makasih`→`terima kasih`); the rest are
  genuine wording variants. Most are harmless synonyms
  (`Kuncinya cocok!`/`Kuncinya pas!`, `Sudah selesai.`/`Sudah beres.`).

Clearest cases worth unifying/fixing (EN → variants):

1. `A cleaning cart.` → `Troli kebersihan.` (`events_Prologue_Closet.po#46`)
   vs **`Kereta pembersih.`** (`events_Prologue_Ending_K7_1.po#11`) —
   *kereta* reads as train/carriage; this one looks wrong, not just variant.
2. `Please work...` → `Semoga berhasil...` (`events_Ch1_Global.po#100`)
   vs `Tolong berhasil...` (`events_Prologue_Ending_K3.po#1`) — second is
   unnatural (pleading with an object).
3. `Nothing.` → `Nggak ada.` (`events_Ch1_Facility_Main_Hall.po#161`),
   `Nggak sama sekali.` (`events_Ch1_Global.po#807`),
   `Tidak dapat apa-apa.` (`events_Prologue_Nightmare_1.po#9`) — third adds
   "got nothing" meaning; check its scene.
4. `What to do?` → `Apa yang harus dilakukan?` ×2 vs `Mau apa?`
   (`events_Ch1_MK_Livingroom.po#81`) — different speech act.
5. `Got it.` → `Paham.` / `Mengerti.` / `Oke.` / `Siap.` (4 variants);
   `Understood.` → `Dimengerti.` (`events_Ch1_Global.po#285`, passive, odd
   as a reply) vs `Mengerti.`
6. `I don't know.` → `Aku nggak tahu.` ×5 / `Aku tidak tahu.` ×2 /
   `Saya tidak tahu.` (`events_Ch1_Facility_Main_Hall.po#61`) — register
   spread; fine if speaker-driven, drift if same speaker.
7. Long-line drift (same narration, two batches):
   `Anyways, you know how fairy rings gradually expand…?` and
   `I hear once they eat enough, they kinda open up and swallow the
   surface!` differ between `events_Ch1_FairyRing_B1F_Bus.po#2/#3` and
   `events_Ch1_Global.po#487/#488` (`membesar`/`meluas`,
   `menelan permukaan`/`menelan permukaannya`).
8. `Thank you.` → `Makasih.` (`events_Ch1_Forest_Center.po#61`) vs
   `Terima kasih.` ×2; `Yes.` → `Ya.` ×5 vs `Iya.`
   (`events_Ch1_Forest_Center.po#299`); `(Hmmm...)` → `(Hmmm...)` vs
   `(Hmm...)` — trivial, listed for completeness.

## 6. Punctuation, capitalisation, quotes, EYD — near-clean

- Terminal punctuation differs from EN in only **5 entries**, all
  defensible: `You seemed very um...crazy...a while ago.` →
  `Anda tadi kelihatan sangat, um... gila...`
  (`events_Ch1_Artist_1F.po#32`, `.`→`...`);
  `You wouldn't want to fail the year."` → `Kamu pasti nggak mau tinggal
  kelas, kan?"` (`events_Ch1_BlackPass_Hallway.po#15`, `.`→`?`, tag
  question); `(I wonder if I could ask Hiro.)` → `(Apa aku bisa bertanya ke
  Hiro?)` (`events_Ch1_Facility_B2F_Bathroom.po#14`);
  `Mee-meet!` → `Se-sen-sen-` (`events_Ch1_Forest_Center.po#80`, cut-off
  stutter, `!` dropped); `"...is still not participating in our..."` →
  `"...masih tidak ikut serta dalam ... kami"`
  (`events_Prologue_Ending_K7_2.po#11` — also the only `word + space +
  ...` before a following word; EN trails off, ID completes the phrase).
- Ellipsis: `...` occurrences EN 2,294 vs ID 2,291; count differs in 5
  entries (3 dropped hesitations, 1 merged, 1 added:
  `Bummer.` → `Yah... sayang sekali.`, `events_Ch1_MK_Kitchen.po#38`).
  No `…` character anywhere (EN or ID) — consistent straight-dot style.
  `..` (two dots) in 42 ID entries, always mirroring EN hesitation style.
  `!?`/`?!`/`??`/`!!!` clusters: 180 entries, mirroring EN.
- Spacing around punctuation: space-before-`,;:!?` 3 entries, missing space
  after `,;` 2 (emoticons `O,O`/`o,o`), lowercase after `.`/`!`/`?` 2+2
  (forum-post voice) — **every one also present in the EN source**; zero
  ID-introduced spacing errors. No double commas, no `,?`/`?!`-comma mixes.
- Quotes: straight `"` only (no curly `“”‘’` in EN or ID); 198 entries,
  364 quote chars, count matches EN in every entry. 38 entries have an odd
  quote count because the quote opens/closes across consecutive dialogue
  entries — identical in EN, not a defect. Apostrophes in ID: only the 2
  `Artist's Inspiration` mentions.
- Capitalisation: EN-upper → ID-lower in 4 entries, 2 of them placeholder-
  initial (`${item:...}-ku...`, `${item:...} itu...`, fine) and 2 real:
  `...I'll help you.` → `...aku akan membantumu.`
  (`events_Ch1_MK_B1F_Hallway.po#25`) and `I'll just watch you rot away.` →
  `aku akan menontonmu membusuk.` (`events_Prologue_Nightmare_8.po#1`) —
  sentence-initial lowercase, ⏳ fix or confirm as voice. EN-lower →
  ID-upper: 1 (fragmented `_____'s regulations…` → `Peraturan _____…`,
  fine). ALL-CAPS emphasis dropped in 3 entries (`YOUR seat` → `kursimu`,
  `W-what brings YOU…`, `what ARE you doing here?`) — emphasis carried by
  wording (`sebenarnya`) in the last; minor.
- EYD sapaan: lowercase `nona/nyonya/tuan/nak/anda` as address: **0**
  (`Nona` ×12, `Tuan` ×3, `Nak` ×3, `Anda` ×27, all capitalised;
  `Ibu` ×20 capitalised, 1 lowercase generic `ayah dan ibu Kaiyo` in
  credits `ch1.po#7`, correct; `adik kecil` lowercase vocative once,
  `events_Ch1_Forest_Lakeside_Tent_Interior.po#22`, generic descriptor).
  No `Tn./Ny./Nn.` abbreviations used.
- Numbers: digit sequences match except 9 entries where numerals become
  Indonesian collectives (`all 3 keys` → `ketiga kuncinya`, `all 4 valve
  handles` → `keempat gagang katup`, `all 5 items` → `kelima benda`) —
  correct localisation, not loss. One forum `how 2 get letter??` →
  `gimana cara dapet surat??` (leetspeak numeral dropped, voice kept).

## 7. Length / line width — expansion normal; wrapping unproven

GUIDE.md says only: preserve placeholders and literal `\n` breaks, keep the
same count. It says **nothing about dialogue-box width or auto-wrap**, so
width safety cannot be proven from the guide; the numbers below are the
risk surface for a phone check, not defects. (EN itself ships segments up
to 190 chars with no `\n`, which strongly implies the engine wraps
dialogue/document text — a fixed-width box could not display the English
either — but that is inference, not verified in-engine.)

Length ratio ID/EN (characters):

| Subset | n | Median | p95 | >1.3× | >1.5× | >1.8× | <0.6× |
|---|---:|---:|---:|---:|---:|---:|---:|
| All entries | 8,872 | 1.044 | 1.667 | 1,456 | 626 | 368 | 53 |
| EN ≥20 chars | 5,460 | 1.061 | 1.417 | 651 | 130 | 18 | 20 |
| EN ≥40 chars | 2,491 | 1.053 | 1.340 | 186 | 14 | 0 | 2 |
| EN ≥80 chars | 255 | 1.046 | 1.250 | 6 | 1 | 0 | 0 |

Short-entry ratios are inflated by fixed Indonesian function words and are
not a width risk. For sentence-length text expansion is ~5% median, p95
+34% — normal EN→ID. Largest EN≥40 ratio: 1.75×
(`events_Ch1_Global.po#652`, 60→105 chars). No EN≥40 entry exceeds 1.8×;
shortest EN≥40 ratio 0.56× (no truncation smell; bottom outliers read as
natural compression, e.g. `There's some paint and brushes in the drawer.`
→ `Ada cat dan kuas di laci.`).

Per-segment width (split on `\n`): EN 8,957 segments, max 190, mean 29.7;
ID 8,956 segments, max 220, mean 31.9. Segments >80 chars: EN 225 → ID 368;
>100: 86 → 134; >120: 33 → 48. No-newline entries >100 chars: EN 68 → ID
115. Longest ID segments are documents/forum posts, already long in EN:
`events_Prologue_Global.po#248` 190→220,
`events_Ch1_Home_2F_Bedroom_A.po#5` 183→202,
`events_Ch1_Global.po#1094` 173→192. Only 15 entries have a longest segment
growing >1.5× (EN segment ≥40); worst is
`events_Ch1_Facility_Main_Hall.po#106` `(They kind of are, though...)` →
`(Sebenarnya benda-benda itu memang tergeletak begitu saja, sih...)`
(28→64 chars, ratio 2.28) — check this one and the 14 other >1.8× short
lines on device if any box is fixed-height; if dialogue wraps, none of
these matter.

## 8. Stray English — none untranslated

Function-word sweep (`the/you/your/and/with/from/this/that/what/…`): exactly
1 hit, the fragmented document in §4. Curated content-word sweep hits are
all explained: `Red` ×33 (character name), `cat` ×24 (Indonesian *cat* =
paint), BBCode colour names inside tags, placeholder IDs
(`${item:ch1.forest_...}`), `Paper Lily`, and naturalised loanwords/
code-switching: `game` ×14, `menu` ×8, `item` ×4, `online` ×3, `debug`
×2, `OK` ×2, `save point` ×1
(`events_Ch1_Facility_Main_Hall.po#185`), `bad mood` ×1
(`events_Ch1_FairyRing_B1F_Hallway.po#9`), forum slang kept in voice
(`yolo`, `tbh`, `bro` ×1 each), `DIE` ×1 (spelled-out board text,
`events_Prologue_Global.po#223`, known decision), `supporter pack`/`dev`
in dev notes, brand names `Crimson Passion`/`Harmless Snack` in item
descriptions. Repeated adjacent words (18 entries) all mirror EN
(`Bla bla bla`, `Mati mati mati!`, …) except
`events_Ch1_Forest_Center.po#392` `…jadi saat ini ini cuma perkemahan.`
(*ini ini* = "right now this is", grammatical).

## Action list (for Aru, in priority order)

1. ⏳ `events_Prologue_Ending_K7_1.po#11` `Kereta pembersih.` — likely
   wrong word; align with `Troli kebersihan.`
2. ⏳ `events_Prologue_Ending_K3.po#1` `Tolong berhasil...` → align with
   `Semoga berhasil...`
3. ⏳ Sentence-initial lowercase ×2 (§6) — fix or confirm as voice.
4. ⏳ `Artist's Inspiration` kept English (§4) — confirm proper title.
5. Duplicate-drift unification pass over the 63 same-context groups if
   desired (10 register-only, rest synonyms; §5 items 3–8 first).
6. `core.po#121` newline reflow — accept (wraps) or restore 5th break.
7. Phone-check longest segments / >1.8× short lines only if a fixed-height
   box is found; GUIDE gives no width limit to check against.
