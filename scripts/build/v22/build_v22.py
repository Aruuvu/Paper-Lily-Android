import zipfile, pathlib, struct, hashlib
pl = pathlib.Path.home() / "workspace/game-porting/paper-lily"
z = zipfile.ZipFile(pl / "project3/build/PaperLily-v2.1.apk")

# Manifest: versionName 2.1 -> 2.2 (same length), versionCode 12 -> 13.
# Package id.galatpro.paperlily retained. Nothing else changes.
man = bytearray(z.read("AndroidManifest.xml"))
o = "2.1".encode('utf-16-le')
assert man.count(o) == 1
i = man.find(o); man[i:i+len(o)] = "2.2".encode('utf-16-le')
sp = 8; _, hs, _ = struct.unpack_from("<HHI", man, sp)
count = struct.unpack_from("<I", man, sp+8)[0]
strings_start = struct.unpack_from("<I", man, sp+8+12)[0]
offs = [struct.unpack_from("<I", man, sp+hs+4*k)[0] for k in range(count)]
def gs(k):
    p = sp+strings_start+offs[k]; l = struct.unpack_from("<H", man, p)[0]; p += 2
    if l & 0x8000: l = ((l & 0x7fff) << 16) | struct.unpack_from("<H", man, p)[0]; p += 2
    return man[p:p+2*l].decode('utf-16-le')
strings = [gs(k) for k in range(count)]
assert "id.galatpro.paperlily" in strings and "2.2" in strings
vc = [k for k in range(count) if strings[k] == "versionCode"]; done = False
for k in range(len(man)-20):
    nidx, _ = struct.unpack_from("<II", man, k)
    if nidx in vc:
        size, _, typ, data = struct.unpack_from("<HBBI", man, k+8)
        if size == 8 and typ == 0x10 and data == 12:
            struct.pack_into("<I", man, k+12, 13); done = True; break
assert done, "versionCode 12 not found"
print("manifest v2.2/13, package id.galatpro.paperlily")

# New dex: VND_ONSControls exact layout overlay (see src/.../OverlayAct.java)
dex = (pl / "project3/build/v22/dexout/classes.dex").read_bytes()
assert b"lb_button" not in dex and b"rb_button" not in dex
assert b"gamepad_red" in dex
print("dex", len(dex), hashlib.sha256(dex).hexdigest())

outp = pl / "project3/build/PaperLily-v2.2-unsigned.apk"
out = zipfile.ZipFile(outp, "w", zipfile.ZIP_DEFLATED, compresslevel=1)
changed = []
for info in z.infolist():
    n = info.filename
    if n.startswith("META-INF/"): continue
    if n == "AndroidManifest.xml": data = bytes(man); changed.append(n)
    elif n == "classes.dex": data = dex; changed.append(n)
    else: data = z.read(n)
    if n == "resources.arsc":
        zi = zipfile.ZipInfo(n); zi.compress_type = zipfile.ZIP_STORED
        zi.external_attr = info.external_attr; out.writestr(zi, data)
    else: out.writestr(n, data)
out.close(); z.close()
print("changed entries:", changed)
print("unsigned", outp, outp.stat().st_size)
