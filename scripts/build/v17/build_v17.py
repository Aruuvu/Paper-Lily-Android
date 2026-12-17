import zipfile, pathlib, struct, re, hashlib
pl = pathlib.Path.home() / "workspace/game-porting/paper-lily"
work = pl / "project3/build/v17"
zin = zipfile.ZipFile(pl / "project3/build/PaperLilyBootTest-v1.6.apk")

# manifest 1.6->1.7, versionCode 7->8
man = bytearray(zin.read("AndroidManifest.xml"))
o = "1.6".encode('utf-16-le'); i = man.find(o); assert i >= 0
man[i:i+len(o)] = "1.7".encode('utf-16-le')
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
        if size == 8 and typ == 0x10 and data == 7:
            struct.pack_into("<I", man, k+12, 8); done = True; break
assert done

# white startup: theme parents -> Black.NoTitleBar.Fullscreen, windowBackground -> black
arsc = bytearray(zin.read("resources.arsc"))
def patch(data, old, new, expect):
    pat = struct.pack("<I", old); idx = []; i = 0
    while True:
        i = data.find(pat, i)
        if i < 0: break
        idx.append(i); i += 1
    assert len(idx) == expect, (hex(old), idx)
    for i in idx: struct.pack_into("<I", data, i, new)
    print(hex(old), "->", hex(new), "x", len(idx))
patch(arsc, 0x01030009, 0x0103000b, 1)
patch(arsc, 0x0103000a, 0x0103000b, 2)
patch(arsc, 0x7f06000e, 0x0106000c, 2)

# Itch.io off: project.binary website_enabled byte @3688
proj = bytearray(zin.read("assets/project.binary"))
assert proj[3688] == 1, proj[3688]
proj[3688] = 0
print("website_enabled 1->0 @3688")

# Debug Room off: in-place IL patch, 6 bytes, same size
dll = bytearray(zin.read("assets/.mono/assemblies/Debug/Lacie Engine.dll"))
assert len(dll) == 726528
for off in (0x3394, 0x4132):
    assert dll[off:off+5] == bytes([0x28, 0x7d, 0x00, 0x00, 0x0a]), (hex(off), dll[off:off+8].hex())
    assert dll[off+5] == 0x2c, hex(dll[off+5])  # brfalse.s
    dll[off:off+5] = bytes([0x16, 0, 0, 0, 0])  # ldc.i4.0; nop x4
print("dll patched sha", hashlib.sha256(bytes(dll)).hexdigest())

# GALAT logo after dev logo: LogoScreen NextScreen Title->Galat (same length)
logo = zin.read("assets/resources/nodes/paper_lily_demo/LogoScreen.tscn.converted.res")
assert logo.count(b"TitleScreen") == 1 and logo.count(b"leef_logo") == 1
logo_new = logo.replace(b"TitleScreen", b"GalatScreen")
galat_scene = logo.replace(b"leef_logo", b"galat_143")  # NextScreen stays TitleScreen
assert len(logo_new) == len(logo) == len(galat_scene)

def empty_msgstr(text):
    # keep header (first msgstr block), empty all later msgstr -> gettext fallback = English
    parts = re.split(r'(?m)^(msgstr(?:\[\d+\])? )', text)
    # simpler: process line blocks
    lines = text.split('\n'); out = []; i = 0; seen_header = False
    while i < len(lines):
        line = lines[i]
        if line.startswith('msgstr'):
            # collect block: this line + following quoted lines
            j = i + 1
            while j < len(lines) and lines[j].startswith('"'):
                j += 1
            if not seen_header:
                out.extend(lines[i:j]); seen_header = True
            else:
                prefix = line.split(' ')[0]
                out.append(prefix + ' ""')
            i = j
        else:
            out.append(line); i += 1
    return '\n'.join(out)

dex = (work / "dexout/classes.dex").read_bytes()
outp = pl / "project3/build/PaperLilyBootTest-v1.7-unsigned.apk"
out = zipfile.ZipFile(outp, "w", zipfile.ZIP_DEFLATED, compresslevel=1)
po_count = 0
for info in zin.infolist():
    n = info.filename
    if n.startswith("META-INF/"): continue
    if n in ("assets/gamepad_red/lb_button.png", "assets/gamepad_red/rb_button.png"): continue
    if n == "AndroidManifest.xml": data = bytes(man)
    elif n == "resources.arsc": data = bytes(arsc)
    elif n == "classes.dex": data = dex
    elif n == "assets/project.binary": data = bytes(proj)
    elif n in ("assets/.mono/assemblies/Debug/Lacie Engine.dll",
               "assets/.mono/assemblies/Release/Lacie Engine.dll"): data = bytes(dll)
    elif n == "assets/resources/nodes/paper_lily_demo/LogoScreen.tscn.converted.res": data = logo_new
    elif n.startswith("assets/definitions/locale/id/") and n.endswith(".po"):
        data = empty_msgstr(zin.read(n).decode('utf-8', 'replace')).encode('utf-8'); po_count += 1
    else: data = zin.read(n)
    if n == "resources.arsc":
        zi = zipfile.ZipInfo(n); zi.compress_type = zipfile.ZIP_STORED
        zi.external_attr = info.external_attr; out.writestr(zi, data)
    else:
        out.writestr(n, data)
# GALAT scene + texture
out.writestr("assets/resources/nodes/paper_lily_demo/GalatScreen.tscn.converted.res", galat_scene)
out.writestr("assets/resources/nodes/paper_lily_demo/GalatScreen.tscn.remap",
             b'[remap]\n\npath="res://resources/nodes/paper_lily_demo/GalatScreen.tscn.converted.res"\n')
gp = pathlib.Path("/tmp/galatproj")
out.write(gp / "assets/img/ui/galat_143.png", "assets/assets/img/ui/galat_143.png")
out.write(gp / "assets/img/ui/galat_143.png.import", "assets/assets/img/ui/galat_143.png.import")
out.write(gp / ".import/galat_143.png-90e788cbf2155d38e2f6d91404f414b2.stex",
          "assets/.import/galat_143.png-90e788cbf2155d38e2f6d91404f414b2.stex")
out.close(); zin.close()
print("po emptied", po_count, "unsigned", outp.stat().st_size)
