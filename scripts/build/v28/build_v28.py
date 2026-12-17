import zipfile, pathlib, struct, hashlib
pl = pathlib.Path.home() / "workspace/game-porting/paper-lily"
bt = pl / "project3/build"
stage = bt / "v28-credits-order/assets"

# Sync staged ID sources (pre-build trap fixes): blanked core.po line + credit
staged = pl / "translation-full-id/staged"
core_src = staged / "definitions/locale/id/core.po"
core_new = (stage / "definitions/locale/id/core.po").read_bytes()
old = core_src.read_bytes()
if old != core_new:
    assert old.count(b'msgstr "Godot Engine"') == 1
    assert core_new.count(b'msgstr " "') >= 1
    core_src.write_bytes(core_new); print("synced staged id core.po")
idj = staged / "definitions/translations/id.json"
t = idj.read_text()
if '"Credit": "GALAT143"' in t:
    idj.write_text(t.replace('"Credit": "GALAT143"', '"Credit": "Translated by GALAT143"'))
    print("synced staged id.json credit")

z = zipfile.ZipFile(bt / "PaperLily-1.1.6-v27.apk")
names = set(z.namelist()); assert len(names) == 9482

# Manifest: 1.1.6 v27 -> v28 (same length, UTF-16 in-place), code 18 -> 19
man = bytearray(z.read("AndroidManifest.xml"))
old_s = "1.1.6 v27".encode("utf-16-le"); new_s = "1.1.6 v28".encode("utf-16-le")
assert man.count(old_s) == 1
man = bytearray(bytes(man).replace(old_s, new_s))
# versionCode attr: find via string pool index like build_v27
sp = 8; typ, hs, chunk = struct.unpack_from("<HHI", man, sp); assert typ == 1
count, styles, flags, ss, sts = struct.unpack_from("<IIIII", man, sp + 8)
offs = [struct.unpack_from("<I", man, sp + hs + 4 * k)[0] for k in range(count)]
def gs(k):
    p = sp + ss + offs[k]; l = struct.unpack_from("<H", man, p)[0]; p += 2
    if l & 0x8000: l = ((l & 0x7fff) << 16) | struct.unpack_from("<H", man, p)[0]; p += 2
    return man[p:p + 2 * l].decode("utf-16-le")
strings = [gs(k) for k in range(count)]
assert "1.1.6 v28" in strings and "id.galatpro.paperlily" in strings
vc = [k for k in range(count) if strings[k] == "versionCode"]; done = False
for k in range(len(man) - 20):
    nidx, _ = struct.unpack_from("<II", man, k)
    if nidx in vc:
        size, _, ty, d = struct.unpack_from("<HBBI", man, k + 8)
        if size == 8 and ty == 0x10 and d == 18:
            struct.pack_into("<I", man, k + 12, 19); done = True; break
assert done; print("manifest 1.1.6 v28/19")

repl = {"AndroidManifest.xml": bytes(man),
        "assets/resources/nodes/paper_lily_demo/CreditsScreen2.tscn.converted.res":
            (stage / "resources/nodes/paper_lily_demo/CreditsScreen2.tscn.converted.res").read_bytes(),
        "assets/definitions/captions/core.csv":
            (stage / "definitions/captions/core.csv").read_bytes()}
for f in sorted((stage / "definitions/locale").glob("*/core.po")):
    repl[f"assets/definitions/locale/{f.parent.name}/core.po"] = f.read_bytes()
assert len(repl) == 14, repl.keys()  # manifest + scene + 12 captions (csv + 11 locale)
print("repl", len(repl))

remove = {"assets/assets/img/ui/leef_port.png",
          "assets/assets/img/ui/leef_port.png.import",
          "assets/.import/leef_port.png-1c4873b47e993d149359bc6d9bc3c895.stex"}
stex = pathlib.Path("/tmp/v28-import/.import/credits_galat.png-65172c6d9977626638d5d174bc8ceb21.stex").read_bytes()
assert stex[:4] == b"GDST" and struct.unpack_from("<II", stex, 4) == (594, 972)
new = {"assets/assets/img/ui/credits_galat.png": (stage / "assets/img/ui/credits_galat.png").read_bytes(),
       "assets/assets/img/ui/credits_galat.png.import": (stage / "assets/img/ui/credits_galat.png.import").read_bytes(),
       "assets/.import/credits_galat.png-65172c6d9977626638d5d174bc8ceb21.stex": stex}
assert set(repl) <= names and remove <= names and not set(new) & names
# staged hashes
assert hashlib.sha256(new["assets/assets/img/ui/credits_galat.png"]).hexdigest() == \
    "2dff9def7e1e6b7d6da4cf841162468f6b0d37a0dbb82a8091e50daeb2754d8d"
assert hashlib.sha256(repl["assets/resources/nodes/paper_lily_demo/CreditsScreen2.tscn.converted.res"]).hexdigest() == \
    "4dcb8ae8ec26a71acdb6416a60cf7c219f5d23a7b09c2cff069899584b75af9a"

outp = bt / "PaperLily-1.1.6-v28-unsigned.apk"
out = zipfile.ZipFile(outp, "w", zipfile.ZIP_DEFLATED, compresslevel=1); changed = []
for info in z.infolist():
    n = info.filename
    if n.startswith("META-INF/") or n in remove: continue
    data = repl.get(n)
    if data is None: data = z.read(n)
    else: changed.append(n)
    if n == "resources.arsc":
        zi = zipfile.ZipInfo(n); zi.compress_type = zipfile.ZIP_STORED
        zi.external_attr = info.external_attr; out.writestr(zi, data)
    else: out.writestr(n, data)
for n, data in new.items(): out.writestr(n, data)
out.close(); z.close()
assert set(changed) == set(repl)
print("replaced", len(changed), "removed", len(remove), "new", len(new), "unsigned", outp.stat().st_size)
