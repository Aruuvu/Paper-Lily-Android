# Paper Lily staged — Credits "Ported By — [GALAT143 logo]" after Created By (source only, no APK built)

Aru 2026-12-17: add Ported By — [GALAT143 logo] after Created By, applied to each language.

## Where Created By lives
- CreditsScreen2 (scrolling, 640x360, Sections VBox height 2747):
  last block VBoxContainer8 = Label `system.credits.madeby` (localized per language,
  EN "Created By" / ID "Dibuat Oleh") + CenterContainer/TextureRect leef_logo 100x100,
  then trailing Separator11 (110px). CreditsScreen3 (Special Thanks) follows.

## Method (only proven patch types, no binary-scene node insertion)
Adding real Label/TextureRect nodes to the binary `.converted.res` scene is NOT used:
past safe scene edits were same-length string renames and float32 patches only.
Instead a composite texture reuses the existing TextureRect:
1. New texture `leef_port.png` 540x1080 (same-length name as `leef_logo`, 9 chars):
   top 540x540 = original Leef logo unchanged; below it "Ported By" in
   NotoSans-Regular (credits default_small font, ~8px on-screen, matching
   Created By label) + GALAT143 logo content (513x122 -> 95x22.6 on-screen).
   Gap increased 2026-12-17 (Aru: too close): +90px texture (~16.7px on-screen)
   before "Ported By" and +72px (~13.3px) between label and GALAT logo vs first staging.
   SHA-256 bca5bfc6b04b25e1d9c9a07ff259d0d5612be483cfb456439887d81dcef27a5a
2. CreditsScreen2 scene: `leef_logo` -> `leef_port` same-length rename
   (exactly 1 occurrence in this scene; boot LogoScreen still uses leef_logo,
   untouched) + float32 patches enlarging TextureRect box 100x100 -> 100x200
   (margin_bottom @19934, rect_min_size.y @19946, CenterContainer margin_bottom
   116->216 @19910, VBoxContainer8 margin_bottom 2617->2717 @19820) and
   shrinking trailing Separator11 110 -> 10 (margin_top 2637->2737 @19974,
   rect_min_size.y @20002). Total Sections height stays 2747, so credit scroll
   distance/timing is unchanged regardless of how the script computes it.
   Scene 33,041 bytes (same size), 15 bytes differ from v2.6 entry,
   SHA-256 e4ceec59d503596abaa68babaf74fe4029027fbb9441835aeab4871562920b28
   (v2.6 orig 540983897b635d84cea70cb947f601deaff6871d894e99e5ffd087ed247d318e).
3. Language-independent: baked into texture, shows in every language;
   "Created By" label above it still localizes normally. "Ported By" stays
   English in all languages (same convention as "Translated by X" credits).

## Staged files (mirror APK paths)
- assets/resources/nodes/paper_lily_demo/CreditsScreen2.tscn.converted.res (patched)
- assets/assets/img/ui/leef_port.png + leef_port.png.import
  (import hash 1c4873b47e993d149359bc6d9bc3c895 = md5 of res:// path, same scheme as galat_143)
- godot-import/ skeleton (project.godot + png + .import) for editor stex generation
- stage_credits_portedby.py — reproducible staging with asserts, from v2.6 APK entry
- credits-portedby-preview.png — previous tight vs new larger-gap full credits tail

## Next build must also (build-time, not done here)
- Generate `assets/.import/leef_port.png-1c4873b47e993d149359bc6d9bc3c895.stex`
  with real Godot 3.5.3 editor import from godot-import/ (NOT hand-built;
  v2.0 hand-built stex caused black screen). Verify GDST header + WEBPRIFF payload
  decodes 540x1080, same checks as v24 build script.
- Ship png + .import + stex + patched scene (4 entries; scene replaces, 3 are new).
- Bundle with other approved next-build items: GALAT logo 143% (v27-logo143,
  Aru: "Great"), Credit "Translated by GALAT143"
  (v27-credit-translatedby/). This Ported By block was approved by Aru
  2026-12-17 ("Approved", all languages confirmed).
- Note 1-3 proposed wording WAS approved by Aru 2026-12-17; bundle in v27.
  The other 29 remainder items (17 A + 12 B) are still undecided.

## Risks / unverified
- On-device not proven; no APK built. Container layout should recompute from
  rect_min_size (proven by logo 124% float patch, phone-passed in v2.6), and
  total height is unchanged, but credits scroll end behaviour needs phone check:
  Ported By block fully visible before CreditsScreen3, no jump/cut.
- GALAT logo subtext ("a GALAT PRODUCTIONS division") is tiny at 95px wide —
  inherent to the logo at credits scale; main GALAT143 wordmark readable.
