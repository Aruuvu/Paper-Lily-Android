# Paper Lily v2.6 staged — GALAT logo width 124% (source only, no APK built)

Aru 2026-12-16: main-menu problems solved in v2.5; make GALAT logo width 124%.

## Why not just enlarge the image
- Current image: 540×540 canvas, content 513×122 = 95% of canvas width.
- 124% of the 540 canvas = 670px content — wider than the canvas, so scaling
  the image alone would crop the outer letters.
- The scene displays the texture in a 135×135 TextureRect box
  (GalatScreen = LogoScreen copy, CenterContainer, expand=true), so on-screen
  content width is 135 × 513/540 = 128.25px at 640×360 game resolution.
  Enlarging only the image canvas cannot exceed that box.

## Staged fix (equivalent on-screen result, uncropped)
- Image asset unchanged (95% content fraction, proven Godot-editor stex).
- Display box enlarged 135 → 176.21px (= 135 × 124/95), so on-screen content
  width = 167.4px = exactly 124% of the original 135 logo box
  (content height ≈ 39.8px). Still well inside the 640×360 screen.
- Patched file mirrors its APK path:
  `assets/resources/nodes/paper_lily_demo/GalatScreen.tscn.converted.res`
  (1,717 bytes, same size; 18 bytes differ from v2.5, six float32 fields:
  margin_left 252→231.895, margin_top 112→91.895, margin_right 387→408.105,
  margin_bottom 247→268.105, rect_min_size 135×135→176.211×176.211;
  box stays centred in 640×360).
  SHA-256 fe229ee6d70ab41be131087422d92443c05fd15e26c1c8e98963e6c2af33c275.
- Preview: `logo-124-preview.png` (current 95% top vs proposed 124% bottom,
  640×360 game resolution shown 2×, green = content extent).

## Next approved build must also include
- v25 staged id.json with Credit restored to "GALAT143"
  (Aru correction 2026-12-16; v2.5 APK still has empty Credit).

On-device not proven. No APK built for this change yet.
