# Paper Lily staged — GALAT logo width 143% (source only, no APK built)

Aru 2026-12-17: make logo width 143 instead of 124 (v2.6 shipped 124%, phone-passed).

Same method as v26 NOTES: image unchanged (540x540, content 513x122 = 95%),
display box enlarged so on-screen content = 143% of original 135 box.
- Box: 176.211 (124%) -> 203.211px (= 135 x 143/95), centred in 640x360.
- On-screen content: 167.4 -> 193.05px wide, ~45.9px high. Inside 640x360, uncropped.
- Patched: assets/resources/nodes/paper_lily_demo/GalatScreen.tscn.converted.res
  1,717 bytes, 9 bytes differ from v2.6 124% file, six float32 fields:
  margin_left 218.395, margin_top 78.395, margin_right 421.605,
  margin_bottom 281.605, rect_min_size 203.211x203.211.
  SHA-256 ef6770c0687e677e7298a149d9376122ff3cd4d29b6e88b82526839debc2ead9
- Preview: logo-143-preview.png (current 124% top vs proposed 143% bottom,
  640x360 shown 2x).

Next build also staged/approved 2026-12-17: Credit "Translated by GALAT143"
(project3/build/v27-credit-translatedby/), Ported By credits block
(project3/build/v27-credits-portedby/, approved, all languages).
Note 1-3 proposed wording WAS approved by Aru 2026-12-17 ("Note1-3 proposed approved"); bundle in v27. The other 29 remainder items (17 A + 12 B) are still undecided. No APK built; on-device not proven.
