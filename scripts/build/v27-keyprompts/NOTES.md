# Paper Lily staged — gamepad key prompts (source only, no APK built)

Aru 2026-12-17: prompts still show PC keys (screenshot: ↑↓ Select
[Z] Confirm in language settings); implement gamepad equivalents,
scan every possibility.

## How prompts work (verified from game data)

- Prompts are data-driven: `definitions/inputprofile/_captions_*.json`
  map each key/button code to an `img:<name>` caption icon in
  `assets/img/ui/input/` (133 PNGs: keyboard 75, DS4 24, Switch 18,
  Xbox 16). Action bindings come from the active input profile
  (`classic.json` default: arrows move, Z/Space/Enter action,
  C special, Shift run, X/Esc cancel+menu).
- Overlay sends exactly the Classic keys (v25 OverlayAct.java):
  A=Z, B=X, X=Shift, Y=C, D-pad=arrows. So the game thinks a
  keyboard is in use and shows keyboard icons everywhere.
- Clean fix: remap the 12 Classic key captions in
  `_captions_keyboard.json` to the already-shipped Xbox icons.
  Xbox positions match the overlay diamond (A bottom, B right,
  X left, Y top); Switch icons (A right, B bottom) would mislead.
  All 8 xbone textures + .stex already in v2.6 APK — next build
  swaps exactly ONE JSON entry, no texture import, no DLL patch.

## Remap (12 caption lines, surgical diff)

| PC key | Action | Prompt becomes |
|---|---|---|
| Z, Space, Enter, KP Enter | action/confirm | A |
| X, Esc | cancel/menu | B |
| Shift | run | X |
| C | special/sneak | Y |
| ↑ ↓ ← → | move/select | D-pad ↑ ↓ ← → |

Staged: `assets/definitions/inputprofile/_captions_keyboard.json`
(mirrors APK path), SHA-256
6e5a3980216b59502c653008d5d33c21920ff603025ecfad8c79faab7db69197
(source 68adc426…d5fa9, byte-identical to v2.6 APK entry).
Reproduce/verify: `stage_keyprompts.py` (asserts uniqueness,
valid JSON, textures present in v2.6, exactly 12 lines differ).
Preview: `keyprompts-preview.png` (current vs proposed).

## Every prompt surface scanned — all covered by this one file

- Startup/language footer `{0}{1} Select {2} Confirm` (Aru's shot)
- Menu footer `{0} Select {1} Back`
- Tutorials (11 Chapter 1 .tres): interact/menu/run/sneak/move/hide
  placeholders `{0}`–`{3}` resolve through the same captions
- Tutorial footer `{0} Next` / `{0} Okay`
- Minigame footers `{0} Give Up {1} Reset`, `{0} Slow`
  (box puzzle / point-and-click)
- Control Settings binding list + "Press a key to assign…"
  (rebinding with pad shows A/B/X/Y — truthful)
- No dialogue/system text hardcodes key names (searched .po/csv;
  only profile names like "Azerty WASD" remain, as labels)

## Caveats / not covered

- Other keyboard profiles (WASD/Azerty/Dvorak) keep their letter
  icons and the overlay does not send those keys — they were
  already unusable with the pad; Classic must stay selected.
  Remapping them is impossible cleanly (same letter = different
  action per profile, e.g. Q = special/cancel/left).
- Controller profiles (Xbox/DS4/Switch) untouched — a real
  physical controller still gets its own correct icons.
- Settings will show A three times for Action (Z/Space/Enter
  alts) and B twice for Cancel/Menu (X/Esc) — accurate for pad,
  slightly repetitive; owner may prefer trimming alt bindings
  from classic.json later (not staged, separate decision).
- Icon size in footer: xbone 82×82 / dpad 92×92 vs keyboard
  76×72 — caption renderer scaling unproven on device; phone
  check needed that footer box does not clip/overflow.
- Bundle candidate for next approved build (1.1.6 v27) with
  logo 143%, "Translated by GALAT143", Ported By credits,
  new icon, Note 1–3. No APK built.
