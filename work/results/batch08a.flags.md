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
