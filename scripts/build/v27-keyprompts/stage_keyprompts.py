#!/usr/bin/env python3
"""Stage Paper Lily gamepad key prompts (source only, no build).

Surgically remaps 12 keyboard caption icons to Xbox-style gamepad
icons in _captions_keyboard.json, so every prompt resolving through
the caption system shows the on-screen pad button, not the PC key.
Overlay mapping (v25 OverlayAct.java): A=Z, B=X, X=Shift, Y=C,
D-pad=arrow keys. Xbox positions match the overlay diamond
(A bottom, B right, X left, Y top); Switch icons would not.
All xbone_* textures + .stex already ship in the v2.6 APK, so the
next build swaps exactly one JSON entry, no texture import needed.
"""
import hashlib, json, pathlib, zipfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "recovered/_ch100/definitions/inputprofile/_captions_keyboard.json"
OUT = pathlib.Path(__file__).parent / "assets/definitions/inputprofile/_captions_keyboard.json"
APK = ROOT / "project3/build/PaperLily-v2.6.apk"

REMAP = {  # Classic profile keys = keys the overlay sends
    "img:keyboard_letter_z": "img:xbone_a",    # Z -> A action/confirm
    "img:keyboard_space": "img:xbone_a",       # Space alt action
    "img:keyboard_enter": "img:xbone_a",       # Enter alt action
    "img:keyboard_kpenter": "img:xbone_a",     # KP Enter alt action
    "img:keyboard_letter_x": "img:xbone_b",    # X -> B cancel/menu
    "img:keyboard_esc": "img:xbone_b",         # Esc alt cancel/menu
    "img:keyboard_shift": "img:xbone_x",       # Shift -> X run
    "img:keyboard_letter_c": "img:xbone_y",    # C -> Y special/sneak
    "img:keyboard_arrow_up": "img:xbone_dpad_up",
    "img:keyboard_arrow_down": "img:xbone_dpad_down",
    "img:keyboard_arrow_left": "img:xbone_dpad_left",
    "img:keyboard_arrow_right": "img:xbone_dpad_right",
}

text = SRC.read_text()
for old, new in REMAP.items():
    assert text.count(f'"Caption": "{old}"') == 1, old
    text = text.replace(f'"Caption": "{old}"', f'"Caption": "{new}"')
json.loads(text)  # must stay valid JSON
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(text)

names = set(zipfile.ZipFile(APK).namelist())
for cap in sorted(set(REMAP.values())):
    name = cap.removeprefix("img:")
    assert any(f"/{name}.png-" in n and n.endswith(".stex") for n in names), name
    assert f"assets/assets/img/ui/input/{name}.png.import" in names, name

src_lines, out_lines = SRC.read_text().splitlines(), text.splitlines()
diff = [(a.strip(), b.strip()) for a, b in zip(src_lines, out_lines) if a != b]
assert len(src_lines) == len(out_lines) and len(diff) == len(REMAP)
for a, b in diff:
    print(a, "->", b)
print("lines changed:", len(diff), "of", len(src_lines))
print("staged sha256:", hashlib.sha256(OUT.read_bytes()).hexdigest())
print("source sha256:", hashlib.sha256(SRC.read_bytes()).hexdigest())
