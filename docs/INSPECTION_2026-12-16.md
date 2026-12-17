# Paper Lily Chapter 1 — Restart Inspection
Date: 2026-12-16. Personal/research only. No APK built, nothing distributed.

## Source / provenance
- Official: https://leef6010.itch.io/paper-lily-chapter-1 — free/pay-what-you-want, v1.1.6 Windows 356MB / Linux 361MB / macOS 374MB (verified live page/search 2026-12-16, still current version).
- Fresh download attempt today: itch POST download_url blocked by VM proxy (RemoteDisconnected x3). Instead restored the identical legitimately-downloaded Dec 7 copy from recoverable trash (active, expiry 2027-01-05): paper-lily-linux-v1.1.6.zip, SHA-256 ef136062e28ef140d702b5b339846ecb0d2486d2964ecf05a02ee1a3b444d710 (matches Dec 7 record). No unofficial source used.

## Engine / structure
- Godot 3.5.3.stable.mono (C#), custom "Lacie Engine" 1.5.4. NOT RPG Maker, NOT Godot 4 (devs porting, hundreds of maps incompatible).
- extracted/ 459MB: PaperLilyCh1.x86_64 84MB (code inside exe, no .gd/.cs/.dll in packs), pack/_ch100.pck 263MB (6,788 files), _core00.pck 2.7MB, 10 translation_*.pck (bg/ja/pl/pt_BR/pt_PT/ru/uk/vi/zh_CN/zh_TW). PCK v1, unencrypted, GDRETools extracts cleanly.
- Gamepad built-in (D-pad/stick, A/B/X/Y/Start), keyboard arrows/Z/X/Shift/C. Input profiles JSON data-driven.

## Text / localization — SOLVED path
- Gettext .po per language, 143 files in full packs (vi/ja/bg/uk/zh_TW), msgid=English source, msgctxt disambiguation. Scope: 8,872 entries / ~50,187 EN words / 267k chars (counted 2026-12-16 from vi pack msgids; 9,015 raw msgid lines incl. empties/duplicates).
- No Indonesian pack shipped. Dec 7 test already proved: translation_id.pck loads; registration = definitions/translations/id.json manifest (data-driven, no code table); Indonesian appears/selectable, title renders Indonesian; engine.cfg translation_selected="id" boots straight to Indonesian (base_locale must stay en).
- Already translated sample: 273 msgids (core 153, ch1 61, characters 27, 1 event file 32) in translation-id-test/, placeholders verified. Remaining ~8,600 entries.
- Picture text: a few translated images per pack (facility maps/instructions .stex) — check/redraw decision needed later. Font Latin, no fallback font needed.

## Android feasibility — HARD, main risk
- No source project: recovered packs have scenes/resources but zero scripts/entry point; C# logic embedded in exe. Cannot clean-export with Godot editor.
- Possible routes, unproven: (1) Godot 3.5.3 mono Android export template + packs as main-pack + extracted Lacie dll — needs dll extraction/repack research, mono Android runtime, GLES3; (2) ask Leef6010 for source/permission (devs said no phone version planned, not accepting new fan translations at last devlog — personal use only); (3) PC-first Indonesian pack, Android later.
- Touch controls: cannot add via packs alone; needs code-level overlay or external gamepad-mapping layer. Physical gamepad would work if runtime runs.
- Performance: 2D pixel art, GLES3, ~460MB data — phone-capable in principle; heat/FPS untested.

## Recommendation
GO for Indonesian translation (proven registration, 50k words, ~273 done) + PC test pack first. Android port = research spike first (dll/main-pack route), do NOT promise APK. No build without Aru approval. Next step if approved: translate full .po set in batches with changelog-first review, build translation_id_full.pck, PC-verify; parallel Android feasibility spike.
