# Paper Lily staged — game icon change (source only, no APK built)

Aru 2026-12-17: for the next batch, change the game icon to supplied
`workspace/user/files/20261217_210819_0000_2_i0dj.png`
(844x844, actually JPEG data despite .png name; square, no crop needed).

Staged in `res/` mirroring v2.6 APK paths, exact v2.6 dimensions:
- Legacy: mipmap-mdpi 48, hdpi 72, xhdpi 96, xxhdpi 144, xxxhdpi 192,
  mipmap/icon.png 192.
- Adaptive (icon_background + icon_foreground, same full-image pattern
  as v2.6 Godot template): mdpi 96, hdpi 144, xhdpi 192, xxhdpi 288,
  xxxhdpi 384; mipmap/icon_background 108, icon_foreground 432.
- 18 PNGs total, LANCZOS downscale, RGBA. Master: icon-master-512.png.
- Preview: icon-preview.png (current vs new under circle/squircle/rounded
  masks + actual sizes 192/144/96/72/48). Circle mask crops bow edges and
  hair sides slightly; face and red scarf stay centred and readable even
  at 48px.

Build-time: swap these 18 res entries in the next approved build
(resources.arsc unchanged — same resource IDs/paths, only PNG bytes
differ; keep it STORED+aligned as before). Bundle candidates already
staged/approved: logo 143% (v27-logo143/), Credit "Translated by
GALAT143" (v27-credit-translatedby/), Ported By credits block
(v27-credits-portedby/). Note 1-3 proposed approved by Aru 2026-12-17
evening. No APK built; on-device launcher look not proven.
