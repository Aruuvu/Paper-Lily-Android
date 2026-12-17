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
