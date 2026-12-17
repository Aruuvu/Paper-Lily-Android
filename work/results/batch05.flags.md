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
