import zipfile, pathlib, struct, hashlib, io, re, json
from PIL import Image
pl = pathlib.Path.home() / "workspace/game-porting/paper-lily"
v25 = pl / "project3/build/v25"
z = zipfile.ZipFile(pl / "project3/build/PaperLily-v2.4.apk")
names = set(z.namelist())

# --- Manifest: 2.4 -> 2.5, versionCode 15 -> 16 (same method as v24) ---
man = bytearray(z.read("AndroidManifest.xml"))
o = "2.4".encode('utf-16-le'); assert man.count(o) == 1
i = man.find(o); man[i:i+len(o)] = "2.5".encode('utf-16-le')
sp = 8; _, hs, _ = struct.unpack_from("<HHI", man, sp)
count = struct.unpack_from("<I", man, sp+8)[0]
strings_start = struct.unpack_from("<I", man, sp+8+12)[0]
offs = [struct.unpack_from("<I", man, sp+hs+4*k)[0] for k in range(count)]
def gs(k):
    p = sp+strings_start+offs[k]; l = struct.unpack_from("<H", man, p)[0]; p += 2
    if l & 0x8000: l = ((l & 0x7fff) << 16) | struct.unpack_from("<H", man, p)[0]; p += 2
    return man[p:p+2*l].decode('utf-16-le')
strings = [gs(k) for k in range(count)]
assert "id.galatpro.paperlily" in strings and "2.5" in strings
vc = [k for k in range(count) if strings[k] == "versionCode"]; done = False
for k in range(len(man)-20):
    nidx, _ = struct.unpack_from("<II", man, k)
    if nidx in vc:
        size, _, typ, data = struct.unpack_from("<HBBI", man, k+8)
        if size == 8 and typ == 0x10 and data == 15:
            struct.pack_into("<I", man, k+12, 16); done = True; break
assert done, "versionCode 15 not found"
print("manifest v2.5/16, package id.galatpro.paperlily")

# --- (1)+(5) dex: dpad no-dim + pad-after-logo timing ---
dex = (v25 / "dexout/classes.dex").read_bytes()
assert b"lb_button" not in dex and b"rb_button" not in dex
assert b"gamepad_red" in dex and b"uptimeMillis" in dex
print("dex", len(dex), hashlib.sha256(dex).hexdigest())

# --- (2) GALAT logo 95% canvas width, real Godot editor stex ---
galat_png = (v25 / "godot-import/assets/img/ui/galat_143.png").read_bytes()
im = Image.open(io.BytesIO(galat_png)); assert im.size == (540, 540)
bbox = im.convert('L').point(lambda p: 255 if p > 30 else 0).getbbox()
w = bbox[2]-bbox[0]
print("galat png", len(galat_png), "content bbox", bbox, "width%", round(100*w/540,1))
assert 510 <= w <= 516
stex = (v25 / "godot-import/.import/galat_143.png-90e788cbf2155d38e2f6d91404f414b2.stex").read_bytes()
old_stex = z.read("assets/.import/galat_143.png-90e788cbf2155d38e2f6d91404f414b2.stex")
assert struct.unpack_from('<4sIIIII', stex, 0) == struct.unpack_from('<4sIIIII', old_stex, 0)
assert struct.unpack_from('<I', stex, 24)[0] == len(stex) - 28
assert stex[28:36] == b'WEBPRIFF'
webp_im = Image.open(io.BytesIO(stex[32:])); webp_im.load()
assert webp_im.size == (540, 540)
print("galat stex", len(stex), "header matches proven, WEBP payload decodes 540x540")

# --- (3) credit removal: id.json Credit "" , Name kept ---
id_new = (v25 / "definitions/translations/id.json").read_bytes()
id_old = z.read("assets/definitions/translations/id.json")
jn, jo = json.loads(id_new), json.loads(id_old)
assert jo["Credit"] == "GALAT143" and jn["Credit"] == ""
assert jn["Name"] == jo["Name"] == "Bahasa Indonesia - by GALAT143"
assert {k: v for k, v in jn.items() if k != "Credit"} == {k: v for k, v in jo.items() if k != "Credit"}
print("id.json Credit removed, Name kept")

# --- (4) version line: DLL ldstr retarget + project.binary copyright ---
dll = (v25 / "assets/.mono/assemblies/Debug/Lacie Engine.dll").read_bytes()
dll_rel = (v25 / "assets/.mono/assemblies/Release/Lacie Engine.dll").read_bytes()
assert dll == dll_rel
for path in ["assets/.mono/assemblies/Debug/Lacie Engine.dll",
             "assets/.mono/assemblies/Release/Lacie Engine.dll"]:
    old = z.read(path)
    diff = [k for k in range(len(old)) if old[k] != dll[k]]
    assert len(old) == len(dll) == 726528
    print(path, "diff bytes vs v2.4:", diff)
    assert len(diff) == 2
proj_new = (v25 / "assets/project.binary").read_bytes()
proj_old = z.read("assets/project.binary")
assert len(proj_new) == len(proj_old) == 8217
pdiff = [k for k in range(len(proj_old)) if proj_old[k] != proj_new[k]]
print("project.binary diff bytes vs v2.4:", len(pdiff))
assert b"Leef 6010 (2024)" in proj_new and b"translation_selected" in proj_new

# --- Boot order + Bahasa no-op retained ---
logo = z.read("assets/resources/nodes/paper_lily_demo/LogoScreen.tscn.converted.res")
galat = z.read("assets/resources/nodes/paper_lily_demo/GalatScreen.tscn.converted.res")
assert b"GalatScreen" in logo and b"leef_logo" in logo
assert b"TitleScreen" in galat and b"galat_143" in galat
id_po = [n for n in names if n.startswith("assets/definitions/locale/id/") and n.endswith(".po")]
assert len(id_po) == 143
nonempty = sum(1 for n in id_po for m in re.finditer(r'msgstr "(.+)"', z.read(n).decode('utf-8','replace')) if m.group(1).strip())
print("boot Logo->Galat->Title OK; Bahasa 143 .po non-empty msgstr:", nonempty)

repl = {
    "AndroidManifest.xml": bytes(man),
    "classes.dex": dex,
    "assets/assets/img/ui/galat_143.png": galat_png,
    "assets/.import/galat_143.png-90e788cbf2155d38e2f6d91404f414b2.stex": stex,
    "assets/definitions/translations/id.json": id_new,
    "assets/.mono/assemblies/Debug/Lacie Engine.dll": dll,
    "assets/.mono/assemblies/Release/Lacie Engine.dll": dll,
    "assets/project.binary": proj_new,
}
outp = pl / "project3/build/PaperLily-v2.5-unsigned.apk"
out = zipfile.ZipFile(outp, "w", zipfile.ZIP_DEFLATED, compresslevel=1)
changed = []
for info in z.infolist():
    n = info.filename
    if n.startswith("META-INF/"): continue
    data = repl.get(n)
    if data is None: data = z.read(n)
    else: changed.append(n)
    if n == "resources.arsc":
        zi = zipfile.ZipInfo(n); zi.compress_type = zipfile.ZIP_STORED
        zi.external_attr = info.external_attr; out.writestr(zi, data)
    else: out.writestr(n, data)
out.close(); z.close()
assert set(changed) == set(repl), (changed, repl.keys())
print("changed entries:", changed)
print("unsigned", outp, outp.stat().st_size)
