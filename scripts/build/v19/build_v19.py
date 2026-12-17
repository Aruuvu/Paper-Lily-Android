import zipfile, pathlib, struct, hashlib, json
pl = pathlib.Path.home() / "workspace/game-porting/paper-lily"
z18 = zipfile.ZipFile(pl / "project3/build/PaperLilyBootTest-v1.8.apk")
z17 = zipfile.ZipFile(pl / "project3/build/PaperLilyBootTest-v1.7.apk")

# --- manifest 1.8 -> 1.9, versionCode 9 -> 10 (same method as v17/v18) ---
man = bytearray(z18.read("AndroidManifest.xml"))
o = "1.8".encode('utf-16-le'); i = man.find(o); assert i >= 0
man[i:i+len(o)] = "1.9".encode('utf-16-le')
sp = 8; _, hs, _ = struct.unpack_from("<HHI", man, sp)
count = struct.unpack_from("<I", man, sp+8)[0]
strings_start = struct.unpack_from("<I", man, sp+8+12)[0]
offs = [struct.unpack_from("<I", man, sp+hs+4*k)[0] for k in range(count)]
def gs(k):
    p = sp+strings_start+offs[k]; l = struct.unpack_from("<H", man, p)[0]; p += 2
    if l & 0x8000: l = ((l & 0x7fff) << 16) | struct.unpack_from("<H", man, p)[0]; p += 2
    return man[p:p+2*l].decode('utf-16-le')
vc = [k for k in range(count) if gs(k) == "versionCode"]; done = False
for k in range(len(man)-20):
    nidx, _ = struct.unpack_from("<II", man, k)
    if nidx in vc:
        size, _, typ, data = struct.unpack_from("<HBBI", man, k+8)
        if size == 8 and typ == 0x10 and data == 9:
            struct.pack_into("<I", man, k+12, 10); done = True; break
assert done, "versionCode 9 not found"

# --- GALAT143 logo after dev logo, validated chain (no arsc patch, no tap view) ---
# LogoScreen (v1.8) NextScreen TitleScreen -> GalatScreen: same-length, 5 bytes differ.
logo18 = z18.read("assets/resources/nodes/paper_lily_demo/LogoScreen.tscn.converted.res")
logo_new = z17.read("assets/resources/nodes/paper_lily_demo/LogoScreen.tscn.converted.res")
assert len(logo_new) == len(logo18)
assert logo_new == logo18.replace(b"TitleScreen", b"GalatScreen")
assert logo18.count(b"TitleScreen") == 1 and logo_new.count(b"GalatScreen") == 1
# GalatScreen = LogoScreen copy, texture leef_logo -> galat_143 (same length),
# NextScreen stays TitleScreen. TitleScreen scene+remap exist in v1.8 base.
galat_scene = z17.read("assets/resources/nodes/paper_lily_demo/GalatScreen.tscn.converted.res")
assert galat_scene == logo18.replace(b"leef_logo", b"galat_143")
assert b"TitleScreen" in galat_scene and b"res://assets/img/ui/galat_143.png" in galat_scene
assert b"res://script/UI/SimpleScreen.cs" in galat_scene  # 4s WaitTime, skippable
names18 = set(z18.namelist())
for req in ("assets/resources/nodes/paper_lily_demo/TitleScreen.tscn.converted.res",
            "assets/resources/nodes/paper_lily_demo/TitleScreen.tscn.remap",
            "assets/script/UI/SimpleScreen.cs"):
    assert req in names18, req
galat_extra = {}
for n in ("assets/resources/nodes/paper_lily_demo/GalatScreen.tscn.converted.res",
          "assets/resources/nodes/paper_lily_demo/GalatScreen.tscn.remap",
          "assets/assets/img/ui/galat_143.png",
          "assets/assets/img/ui/galat_143.png.import",
          "assets/.import/galat_143.png-90e788cbf2155d38e2f6d91404f414b2.stex"):
    assert n not in names18
    galat_extra[n] = z17.read(n)
# texture import chain: .import points at the stex we ship; stex is 540x540 like leef_logo
assert b"galat_143.png-90e788cbf2155d38e2f6d91404f414b2.stex" in galat_extra[
    "assets/assets/img/ui/galat_143.png.import"]
stex = galat_extra["assets/.import/galat_143.png-90e788cbf2155d38e2f6d91404f414b2.stex"]
assert stex[:4] == b"GDST" and struct.unpack_from("<II", stex, 4) == (540, 540)
assert galat_extra["assets/resources/nodes/paper_lily_demo/GalatScreen.tscn.remap"] == \
    b'[remap]\n\npath="res://resources/nodes/paper_lily_demo/GalatScreen.tscn.converted.res"\n'
print("GALAT chain validated: LogoScreen->GalatScreen->TitleScreen, texture+import+stex present")

# --- Remove ONLY the " Debug" version suffix (bottom-right) ---
dll = bytearray(z18.read("assets/.mono/assemblies/Debug/Lacie Engine.dll"))
assert len(dll) == 726528
# menu-clean IL patch from v1.7/v1.8 must still be present (Debug Room off)
for off in (0x3394, 0x4132):
    assert dll[off:off+6] == bytes([0x16, 0, 0, 0, 0, 0x2c]), hex(off)
suffix = " Debug".encode('utf-16-le')
assert dll.count(suffix) == 1, dll.count(suffix)
i = dll.find(suffix)
dll[i:i+len(suffix)] = (" " * 6).encode('utf-16-le')  # same length, blank suffix
assert bytes(dll).count(suffix) == 0
# other Debug strings untouched
assert "system.menu.debugroom".encode('utf-16-le') in bytes(dll)
print("Debug suffix blanked at", hex(i), "dll sha", hashlib.sha256(bytes(dll)).hexdigest())
proj = z18.read("assets/project.binary")
assert proj[3688] == 0, "website_enabled must stay 0 (Itch.io menu entry off)"

# --- Bahasa Indonesia visible no-op retained from v1.8 ---
assert "assets/definitions/translations/id.json" in names18
id_po = [n for n in names18 if n.startswith("assets/definitions/locale/id/") and n.endswith(".po")]
assert len(id_po) == 143, len(id_po)
print("Bahasa Indonesia: id.json +", len(id_po), "no-op .po retained")

# --- All available original languages (loose-extracted translation packs) ---
lang_root = pl / "project3/build/v19/lang-extract"
lang_files = {}   # arcname -> path
manifests = []
for pack in sorted(lang_root.iterdir()):
    if not pack.is_dir():
        continue
    for p in sorted(pack.rglob("*")):
        if not p.is_file():
            continue
        rel = str(p.relative_to(pack))
        if rel in ("project.binary", "gdre_export.log"):
            continue
        arc = "assets/" + rel
        assert arc not in names18, ("collides with v1.8", arc)
        assert arc not in lang_files, ("collides between packs", arc)
        lang_files[arc] = p
        if "/definitions/translations/" in arc and arc.endswith(".json"):
            j = json.loads(p.read_text())
            manifests.append((j["Locale"], j["Name"]))
print("original language files:", len(lang_files))
for loc, name in manifests:
    print("  ", loc, name)
assert {m[0] for m in manifests} == {"bg", "ja", "pl", "pt_BR", "pt_PT", "ru",
                                     "uk", "vi", "zh_CN", "zh_TW"}

dex = (pl / "project3/build/v19/dexout/classes.dex").read_bytes()
assert b"lb_button" not in dex and b"rb_button" not in dex  # LB/RB removed
assert not any("lb_button" in n or "rb_button" in n for n in names18)

outp = pl / "project3/build/PaperLilyBootTest-v1.9-unsigned.apk"
out = zipfile.ZipFile(outp, "w", zipfile.ZIP_DEFLATED, compresslevel=1)
for info in z18.infolist():
    n = info.filename
    if n.startswith("META-INF/"):
        continue
    if n == "AndroidManifest.xml":
        data = bytes(man)
    elif n == "classes.dex":
        data = dex
    elif n in ("assets/.mono/assemblies/Debug/Lacie Engine.dll",
               "assets/.mono/assemblies/Release/Lacie Engine.dll"):
        data = bytes(dll)
    elif n == "assets/resources/nodes/paper_lily_demo/LogoScreen.tscn.converted.res":
        data = logo_new
    else:
        data = z18.read(n)   # resources.arsc byte-identical to v1.8 (NO theme patch)
    if n == "resources.arsc":
        zi = zipfile.ZipInfo(n); zi.compress_type = zipfile.ZIP_STORED
        zi.external_attr = info.external_attr; out.writestr(zi, data)
    else:
        out.writestr(n, data)
for n, data in galat_extra.items():
    out.writestr(n, data)
for arc, p in sorted(lang_files.items()):
    out.write(p, arc)
out.close(); z18.close(); z17.close()
print("unsigned", outp, outp.stat().st_size)
