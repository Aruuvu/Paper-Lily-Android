# Paper Lily EN→ID Translation Guide (shared, all batches)

Rules (Aru): natural native Indonesian, Native Speaker Test, context/voice/emotion
before wording, preserve meaning/punctuation/pauses, EYD V sapaan capitalisation
(Nona/Nyonya/Tuan/Nak vocative capitalised), changelog-first, no APK build.
Item names TRANSLATED to natural Indonesian (Aru decision 2026-12-16,
like all 10 shipped languages; see ITEM_NAMES_ID.md), descriptions translated. Human character
names stay original (Lacie, Hiro, Kat, Kett, Saki, Aoi, Annie, Alba, Juli,
Kaya, Rune, Sai, Kozmo, Milion). Non-human/descriptive nameplates may be
translated as in existing sample (Bunny→Kelinci, Cashier→Kasir, Spider→Laba-laba,
Caterpillar→Ulat, Shadow Girl→Gadis Bayangan, Mother?→Mama?). "Miss Knives"
stays. Preserve ALL placeholders exactly: {0} {item:...} {var:...} {img:...}
{br:n} {sp:n} [u]...[/u] etc, and literal \n line breaks (keep same count/position
unless Indonesian flow clearly needs same breaks — keep count).
Keep EXISTING_ID where provided unless clearly wrong (note in flags).
Pronouns: aku/kamu house style for peers/youth; saya/Anda only formal/adult/
service contexts where source is formal; elders/respected → tidak/terima kasih
register, peers/close → nggak/makasih where voice fits. Do not sprinkle slang.
Narration (Lacie inner voice): quiet, observant, slightly dry; not overly formal.
Choices/UI: short, clear. Objectives: imperative/infinitive natural Indonesian.
Place names in dialogue: translate descriptive ones naturally, keep proper
names. Book/painting titles: translate unless Latin/foreign proper title.
Uncertain/borderline: choose least-assumptive natural rendering + flag ⏳ in
your flags file with file#index, EN, chosen ID, issue.
Output: JSON object {"file.po": ["msgstr0", ...], ...} aligned by index,
every entry in your batch, no omissions. For split batch08a/08b, output only
your indices as {"events_Ch1_Global.po": {"675": "...", ...}} style if partial,
otherwise list. Validate JSON parses and counts match before finishing.
