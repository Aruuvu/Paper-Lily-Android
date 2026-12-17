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
