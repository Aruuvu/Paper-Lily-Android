import zipfile, pathlib, struct, hashlib, json, io
from PIL import Image
pl = pathlib.Path.home() / "workspace/game-porting/paper-lily"
z = zipfile.ZipFile(pl / "project3/build/PaperLilyBootTest-v1.9.apk")
names = set(z.namelist())

# --- AndroidManifest: rebuild string pool (package rename + version) ---
man = z.read("AndroidManifest.xml")
assert struct.unpack_from("<HHI", man, 0)[:2] == (0x0003, 8)
total = struct.unpack_from("<I", man, 4)[0]; assert total == len(man)
sp = 8; typ, hs, chunk = struct.unpack_from("<HHI", man, sp); assert typ == 0x0001
count, styles, flags, strings_start, styles_start = struct.unpack_from("<IIIII", man, sp+8)
assert styles == 0 and not (flags & 0x100), (styles, flags)  # UTF-16 pool
offs = [struct.unpack_from("<I", man, sp+hs+4*k)[0] for k in range(count)]
def gs(k):
    p = sp+strings_start+offs[k]; l = struct.unpack_from("<H", man, p)[0]; p += 2
    if l & 0x8000: l = ((l & 0x7fff) << 16) | struct.unpack_from("<H", man, p)[0]; p += 2
    return man[p:p+2*l].decode('utf-16-le')
strings = [gs(k) for k in range(count)]
repl = {"com.kiki.paperlilyboottest": "id.galatpro.paperlily",
        "com.kiki.paperlilyboottest.fileprovider": "id.galatpro.paperlily.fileprovider",
        "1.9": "2.0"}
for old, new in repl.items():
    assert strings.count(old) == 1, (old, strings.count(old))
    strings[strings.index(old)] = new
# rebuild pool data
data = bytearray(); new_offs = []
for s in strings:
    new_offs.append(len(data)); l = len(s)
    if l >= 0x8000: data += struct.pack("<HH", 0x8000 | (l >> 16), l & 0xffff)
    else: data += struct.pack("<H", l)
    data += s.encode('utf-16-le') + b'\x00\x00'
while len(data) % 4: data += b'\x00'
new_hs = hs
new_chunk = new_hs + 4*count + len(data)
pool = bytearray()
pool += struct.pack("<HHI", 0x0001, new_hs, new_chunk)
pool += struct.pack("<IIIII", count, 0, flags, new_hs + 4*count, 0)
for o in new_offs: pool += struct.pack("<I", o)
assert len(pool) == new_hs + 4*count
pool += data; assert len(pool) == new_chunk
rest = bytearray(man[sp+chunk:])
# versionCode 10 -> 11 in rest
vc = [k for k in range(count) if strings[k] == "versionCode"]; done = False
for k in range(len(rest)-20):
    nidx, _ = struct.unpack_from("<II", rest, k)
    if nidx in vc:
        size, _, t, d = struct.unpack_from("<HBBI", rest, k+8)
        if size == 8 and t == 0x10 and d == 10:
            struct.pack_into("<I", rest, k+12, 11); done = True; break
assert done
man_new = man[:8] + bytes(pool) + bytes(rest)
man_new = man_new[:4] + struct.pack("<I", len(man_new)) + man_new[8:]
print("manifest", len(man), "->", len(man_new), "package id.galatpro.paperlily v2.0/11")

# --- DLL: version gap fix, ldstr " Debug"(blanked) -> ldstr "" ---
dll = bytearray(z.read("assets/.mono/assemblies/Debug/Lacie Engine.dll"))
pat = bytes([0x72]) + struct.pack("<I", 0x7000204e)
assert dll.count(pat) == 1
i = dll.find(pat); dll[i:i+5] = bytes([0x72]) + struct.pack("<I", 0x70000000)
for off in (0x3394, 0x4132):
    assert dll[off:off+6] == bytes([0x16,0,0,0,0,0x2c])
print("dll ldstr empty at", hex(i), "sha", hashlib.sha256(bytes(dll)).hexdigest())

# --- GALAT logo bigger: supplied adjusted logo, tight crop, fit 520 wide in 540 canvas ---
src = Image.open(pathlib.Path.home() / "workspace/user/files/1000474779_6_jdpc.png").convert("RGB")
bbox = src.convert("L").point(lambda p: 255 if p > 30 else 0).getbbox()
crop = src.crop(bbox); print("logo bbox", bbox, crop.size)
canvas = Image.new("RGB", (540, 540), (0, 0, 0))
w = 520; h = round(crop.height * w / crop.width)
canvas.paste(crop.resize((w, h), Image.LANCZOS), ((540-w)//2, (540-h)//2))
png_buf = io.BytesIO(); canvas.save(png_buf, "PNG"); galat_png = png_buf.getvalue()
webp_buf = io.BytesIO(); canvas.save(webp_buf, "WEBP", lossless=True); webp = webp_buf.getvalue()
stex = struct.pack("<4sIIIIII", b"GDST", 540, 540, 4, 0x07200000, 1, len(webp)) + webp
print("galat png", len(galat_png), "stex", len(stex), "logo display", w, "x", h)

# --- Bahasa Indonesia credit ---
idj = json.loads(z.read("assets/definitions/translations/id.json"))
idj["Name"] = "Bahasa Indonesia - by GALAT143"; idj["Credit"] = "GALAT143"
id_json = json.dumps(idj, ensure_ascii=False, indent="\t").encode()

dex = (pl / "project3/build/v20/dexout/classes.dex").read_bytes()
assert b"lb_button" not in dex and b"rb_button" not in dex
outp = pl / "project3/build/PaperLily-v2.0-unsigned.apk"
out = zipfile.ZipFile(outp, "w", zipfile.ZIP_DEFLATED, compresslevel=1)
for info in z.infolist():
    n = info.filename
    if n.startswith("META-INF/"): continue
    if n == "AndroidManifest.xml": data = man_new
    elif n == "classes.dex": data = dex
    elif n in ("assets/.mono/assemblies/Debug/Lacie Engine.dll",
               "assets/.mono/assemblies/Release/Lacie Engine.dll"): data = bytes(dll)
    elif n == "assets/assets/img/ui/galat_143.png": data = galat_png
    elif n == "assets/.import/galat_143.png-90e788cbf2155d38e2f6d91404f414b2.stex": data = stex
    elif n == "assets/definitions/translations/id.json": data = id_json
    else: data = z.read(n)
    if n == "resources.arsc":
        zi = zipfile.ZipInfo(n); zi.compress_type = zipfile.ZIP_STORED
        zi.external_attr = info.external_attr; out.writestr(zi, data)
    else: out.writestr(n, data)
out.close(); z.close()
print("unsigned", outp, outp.stat().st_size)
