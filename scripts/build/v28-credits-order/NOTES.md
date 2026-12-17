# Paper Lily staged — Credits order: Godot -> Ported By GALAT143 -> Created By Leef standalone
# (source only, NO build; supersedes v27-credits-portedby placement)

Aru 2026-12-17 (v27 phone check: all passed except post-credit): change order so
GALAT143 logo is after Godot Engine logo, and "Created By" stands alone like the
original (YouTube walkthrough 05:23:50). v27 had Created By + Leef + Ported By +
GALAT all in the final frame.

## New order (all languages)
Made Using (localized label) -> Godot gear -> "Godot Engine" -> Ported By ->
GALAT143 logo -> [Separator10 100] -> Created By (localized) -> Leef 6010 logo
-> [Separator11 110]. Final scroll frame shows only Created By + Leef, at the
exact original framing (block at viewport y114..230 of 360).

## Method (only proven patch types: same-length rename + float32 + caption data)
1. Composite texture `credits_galat.png` 594x972 (same-length name as
   `credits_godot`, 13 chars), box 110x180 on-screen (scale 5.4; widened
   100->110 approved by Aru 2026-12-17 — "Godot Engine" at 86px measures
   551px, clipped in the old 540 canvas; now ~25px margin each side,
   verified no edge pixels):
   gear at original 80x80 size, "Godot Engine" baked (86px tex = 15.9 on-screen,
   matches default_large 16; English in 8/11 shipped languages already),
   gap 34, "Ported By" (43px tex = 8 on-screen, matches small labels),
   GALAT143 content 513x122 -> 95x22.6. SHA-256
   2dff9def7e1e6b7d6da4cf841162468f6b0d37a0dbb82a8091e50daeb2754d8d
2. CreditsScreen2 scene from v2.6 entry (leef_logo original restored, so v27's
   leef_port entries must be REMOVED in next build): credits_godot ->
   credits_galat rename + 17 float32 patches (TextureRect margins
   265/375, rect_min_size 110x180). Total height 2747 -> 2847 (+100:
   Ported block), Separator10/11 keep original 100/110, everything from
   Separator10 down shifts +100, so final Created By framing is unchanged and
   GALAT block ends 53px above the final viewport. Scene 33,041 bytes,
   36 bytes differ from v2.6, SHA-256
   4dcb8ae8ec26a71acdb6416a60cf7c219f5d23a7b09c2cff069899584b75af9a
3. Label2 "Godot Engine" caption blanked to a single space in every language
   (core.csv + 11 locale core.po, exactly 1 line each, verified; key used only
   in this scene; space keeps label min-height as a 23px spacer). Baked text in
   composite replaces it. Note: bg/ru/zh_CN lose their localized Godot Engine
   wording (baked English, same as other 8 languages + Ported By convention).
   Staged caption copies mirror APK paths under assets/definitions/; at build
   time also sync staged ID core.po source tree to avoid divergence.

## Staged files
- assets/resources/nodes/paper_lily_demo/CreditsScreen2.tscn.converted.res
- assets/assets/img/ui/credits_galat.png + .import (hash 65172c6d9977626638d5d174bc8ceb21)
- assets/definitions/captions/core.csv + assets/definitions/locale/*/core.po (12 files)
- godot-import/ skeleton for editor stex generation
- stage_credits_order.py (reproducible, asserts) + credits-order-preview.png
  (full tail unrolled + final standalone frame)

## Next build (1.1.6 v28) must also
- Generate `assets/.import/credits_galat.png-65172c6d9977626638d5d174bc8ceb21.stex`
  via real Godot 3.5.3 editor import (NOT hand-built); verify GDST + 594x972.
- Ship scene + png + .import + stex + 12 caption files; REMOVE v27 leef_port
  png/.import/stex entries. Net entry count vs v27: same (swap 3 for 3).
- Phone check: scroll reaches standalone Created By frame, no jump/cut,
  Ported block fully visible during scroll, blank Label2 shows nothing,
  scroll duration acceptable (+100 height).

## Risks / unverified
- No build made, on-device unproven. Container recompute from rect_min_size is
  proven (logo 124%/143%, v27 credits). Scroll script behaviour with +100
  total height assumed height-driven; if fixed-distance, final frame could
  stop 100px early — phone check decisive.
