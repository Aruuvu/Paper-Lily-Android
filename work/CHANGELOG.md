# Paper Lily EN→ID Full Translation — Changelog / Report

Date: 2026-12-16. Scope: 143 .po files, 8,872 entries, ~50,119 EN words.
Source: translation-id-test/full_pack_src/definitions/locale/id (msgid=EN).
Existing sample: 273 entries (225 differing from EN + names/identical),
kept unless clearly wrong. Item names stay original English (Aru decision
2026-12-16), descriptions translated. Human names original; descriptive
nameplates translated per existing sample. No APK build (approval gate).
Staged output: staged/definitions/locale/id/*.po + staged/definitions/
translations/id.json (Name "Bahasa Indonesia - by GALAT143", Credit GALAT143).
QA: counts, JSON/PO parse, placeholder parity, \n parity, empty msgstr,
identical-to-EN audit (item names/names/UI loanwords expected), duplicate
consistency, flags ⏳ list. Results appended below after batches complete.

## Result 2026-12-16
- 12 batches, 8,872/8,872 entries translated/staged, 143 .po files.
- QA: missing 0, empty 0, placeholder mismatches 0, reparse 8,872.
- Identical-to-EN 671: item names (original per Aru), human/proper names,
  UI loanwords, punctuation/interjections, fragmented lore text kept verbatim.
- Newline mismatch 1: core.po#121 pre-existing sample reflow (4 vs 5 breaks) ⏳.
- Cross-batch unification applied: Daylight Gate→Gerbang Siang Hari,
  Locked Site→Situs Terkunci, Dead End→Jalan Buntu (ending titles).
- Demon term majority "iblis"; "setan" kept in salt/ward-off contexts ⏳.
- Full ⏳ flags: FLAGS_ALL.md (profanity strength, Ponytail nickname,
  written-text translation, primal/fairy-ring terms, register choices).
- No APK built. Next: Aru review flags → approval → build with logo124+credit.

## Self-decision pass 2026-12-16 (10-language analysis, LANG_CONVENTIONS.md)
- Ponytail nickname -> Kuncir / kuncir kuda (6/6 shipped languages descriptive)
- Dead End -> Jalan Buntu verified 19/19; Daylight Gate/Locked Site translated verified
- Written text translated (PENCURI, documents, signs); DIE kept (visual spelling)
- Profanity mixed softening kept (matches shipped norm); puns meaning-first
- Item names English kept (Aru house rule, against 10/10 shipped - conscious)
- Miss Knives kept (house guide, minority 1/10)
- Berkat -> Berkah unified in Wisteria blessings
- Fragmented lore kept verbatim (visual fragment positions)

## Item names translated 2026-12-16 (Aru decision)
- All 10 shipped languages translate item names ~99%; Aru approved
  translating ID item names too, superseding keep-original rule.
- 127 unique names / 143 entries (items_ch1 119, items_prologue 24),
  natural Indonesian, terminology synced with descriptions.
  Full table: ITEM_NAMES_ID.md. Script: apply_item_names.py.
- '_____' kept (every shipped pack keeps it).
- 13 hardcoded mentions synced: doorknob choices (Facility_B3F_Exit,
  Forest_Lakeside_North), Cellphone choice (Forest_Center),
  'Ambil ...?' hairpin/scissors (Prologue_Classroom_1),
  Chalk/Candles objectives (objectives_prologue).
  ${item:...} placeholders auto-render translated names.
- Batch results updated too, so wire_qa.py regeneration keeps names.
- QA: 143 files, 8,872 entries reparse, empty 0, placeholder_bad 0,
  identical-to-EN 671 -> 517, newline_bad 1 (pre-existing core.po).
  Only intended 156 entries changed vs pre-item staged copy.
- Staged zip rebuilt clean (definitions/ only, 148 entries, testzip OK),
  SHA-256 f36a07840000ec3a804592251730b141374ef1e34fc11c7079cefe7e6d89a753.
- No APK built.

## Ponytail fix verified 2026-12-16
- Staged still had Ponytail loanword despite self-decision note; fixed
  4 entries: Kuncir nickname, kuncir kuda hairstyle, Buku Catatan Kuncir,
  gadis berkuncir kuda description. Gadis Berkuncir Kuda already correct.
- Batch results updated; wire_qa regeneration: 8,872 reparsed, missing/
  empty/placeholder 0, identical 516, newline_bad 1 pre-existing core.po.
- No Ponytail remains in any msgstr. No APK built.

## Double-check audit + self-fix 2026-12-16 (Aru delegated self-decision)
- Full audit: AUDIT_STRUCTURAL.md, AUDIT_LINGUISTIC.md, AUDIT_TERMINOLOGY.md.
  Structural: placeholders/BBCode exact, empty 0, identical 515 classified,
  sole newline mismatch pre-existing core.po#121 reflow (kept, reads fine).
  Width: ID/EN median 1.05, p95 1.34, max 1.75; wrap unproven until phone test.
- Self-fixed 183 entries (apply_audit_fixes.py, idempotent rerun=0):
  all 10 CRITICAL meaning fixes; terminology sweeps berkah/iblis/garam meja/
  gorden/sekering/toples/situs terkunci/papan tombol/lakban/kuil/
  Daftar Keinginan/Akhir Sejati/Bab/system labels (Coba Lagi, Jangan lakukan
  apa-apa, Baca satu bagian, Ucapan Terima Kasih Khusus); Rune unified
  aku/kamu+tidak+Nona Lacie; Lacie->Kett formal saya/Anda/tidak;
  Lacie family Ibu/Ayah; dirukiah removed; tent/Kat/Wisteria calques.
- QA after: 8,872 reparsed, missing/empty/placeholder 0, identical 515,
  newline_bad 1 (core#121). Zip rebuilt SHA-256
  36adb28fbf2978b03b1abd1b81573a82ed072cc6d3b9e056a320e33a093b021a.
- Remainder (not clear-cut, phone/taste): profanity strength policy,
  Miss Knives kept vs Nona Lacie, primal/peri terms, sibling kakak ages,
  batch tidak/nggak drift in narration, MINOR polish list in
  AUDIT_LINGUISTIC.md, width/wrap phone check. No APK built.

## Audit side-effect fixes 2026-12-16 (4 groups, 6 entries)
- Found while reconstructing before/after; fixed in staged + batch results
  (apply_side_effect_fixes.py, idempotent rerun=0). No APK built.
- #39 Forest_Center#36 "Berkah idemu" -> "Berkat idemu" (thanks-to sense).
- #40 Forest_Center#76 "berkaha-kata" -> "berkata-kata";
  #45 Global#567 "berkaha jujur" -> "berkata jujur".
- #145 Global#833 "Nggaknggaknggaktidaktidak" -> Nggak x5.
- Global#1028/#1047 capital-D "Daftar tugas..." -> "Daftar Keinginan..."
  (consistent with item name; was missed by lowercase-only sweep).
- apply_audit_fixes.py hardened: berkah sweep now word-boundary regex with
  "Berkat idemu" protected; capital-D Daftar tugas + Tidak x5 rules added.
  Re-running it after the fix changes 0 entries.
- QA: 8,872 reparsed, missing/empty/placeholder_bad 0, identical 515,
  newline_bad 1 (pre-existing core.po#121). No remnants; 14 legit berkah
  entries intact. Before/after INDEX/PART02/PART07 updated with Final lines.
- Zip rebuilt clean (148 entries, testzip OK), 330,669 B, SHA-256
  a9ad7f575fcda2a7e2f3aa75f32cc85886ca9df662887725bb3b84571631987c.
