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
