#!/usr/bin/env python3
"""Stage Paper Lily v2.5 version-line fix. SOURCE ONLY -- builds no APK.

Target title version line:  v1.1.6 © Leef 6010 (2024)

How the line is composed (Lacie Engine.dll, IL at file offset 0x7246):
    String.Concat(new string[] {
        "v",                                   // ldstr 0x7000204a
        <game_version>,                        // project.binary "1.1.6"
        IsDebugBuild() ? " Debug" : "",        // ldstr 0x7000204e / 0x70000fa1
        " © ",                                 // ldstr 0x7000205c
        <game_copyright> })                    // project.binary "Leef 6010 2024"

The Android shell is a Godot debug template, so IsDebugBuild() is true and
the " Debug" branch is taken. v1.9 blanked that #US entry to six spaces
(same length), which removed the word but left the gap Aru sees. v2.0 tried
ldstr 0x70000000 -- offset 0 of the #US heap is its leading zero byte, not a
valid string entry -- and was reverted in v2.1.

Safe fix: retarget the debug-branch ldstr token to 0x70000fa1, the existing
empty-string entry already used by the else branch of the same conditional.
IL/stack unchanged (still loads a string), 2 bytes differ, no heap edit.
Assembly is IL-only, not strong-name signed (CLI flags 0x1), PE checksum 0;
prior in-place patches (menu IL, suffix blanking) already run on device.

Parentheses: project.binary game_copyright "Leef 6010 2024" (14 chars,
padded to 16) -> "Leef 6010 (2024)" (16 chars, no padding). ECFG vallen
stays 24 and file size is unchanged; only the string length field 14 -> 16
and the 16 payload bytes change.
"""
import hashlib
import pathlib
import struct
import zipfile

pl = pathlib.Path.home() / "workspace/game-porting/paper-lily"
v25 = pl / "project3/build/v25"
z = zipfile.ZipFile(pl / "project3/build/PaperLily-v2.4.apk")

# --- 1. DLL: debug-branch ldstr " Debug"(blanked) -> ldstr "" ---------------
dll = bytearray(z.read("assets/.mono/assemblies/Debug/Lacie Engine.dll"))
assert bytes(dll) == z.read("assets/.mono/assemblies/Release/Lacie Engine.dll")
assert len(dll) == 726528
assert hashlib.sha256(bytes(dll)).hexdigest() == \
    "18dac15b8cdfadf35c39ba620029bc2c657ff1ac80993f0573a4ff17797963c6"

# menu-clean IL patch (Debug Room off) must still be present
for off in (0x3394, 0x4132):
    assert dll[off:off + 6] == bytes([0x16, 0, 0, 0, 0, 0x2c]), hex(off)

# #US heap: verify the three version-line entries + the empty-string entry
heap = 0x92A70  # #US stream file offset (metadata root, verified)


def us_string(off):
    p = heap + off
    b = dll[p]
    if b < 0x80:
        ln, hdr = b, 1
    elif b < 0xC0:
        ln, hdr = ((b & 0x3F) << 8) | dll[p + 1], 2
    else:
        ln = ((b & 0x1F) << 24) | (dll[p + 1] << 16) | (dll[p + 2] << 8) | dll[p + 3]
        hdr = 4
    return bytes(dll[p + hdr:p + hdr + ln - 1]).decode("utf-16-le")


assert us_string(0x204A) == "v"
assert us_string(0x204E) == "      "        # " Debug" blanked in v1.9
assert us_string(0x205C) == " © "
assert us_string(0x0FA1) == ""              # existing empty string (else branch)

old = bytes([0x72]) + struct.pack("<I", 0x7000204E)   # ldstr " Debug"
new = bytes([0x72]) + struct.pack("<I", 0x70000FA1)   # ldstr ""
assert dll.count(old) == 1
assert dll.count(new) == 31                 # ldstr "" used all over the DLL
assert dll[0x7262:0x7267] == new            # incl. this conditional's else branch
i = dll.find(old)
assert i == 0x7269, hex(i)
# surrounding conditional: brtrue.s -> ldstr "" -> br.s -> [ldstr " Debug"]
assert dll[i - 9:i] == bytes.fromhex("2d0772a10f00702b05")
dll[i:i + 5] = new
assert dll.count(old) == 0
assert dll.count(new) == 32                 # both branches now load ""
dll_sha = hashlib.sha256(bytes(dll)).hexdigest()
print("DLL ldstr retargeted at", hex(i), "0x7000204e -> 0x70000fa1, sha", dll_sha)

# --- 2. project.binary: game_copyright "Leef 6010 2024" -> "(2024)" --------


def parse_ecfg(d):
    assert d[:4] == b"ECFG"
    n = struct.unpack_from("<I", d, 4)[0]
    p = 8
    out = {}
    for _ in range(n):
        kl = struct.unpack_from("<I", d, p)[0]
        p += 4
        k = d[p:p + kl].decode()
        p += kl
        vl = struct.unpack_from("<I", d, p)[0]
        p += 4
        out[k] = d[p:p + vl]
        p += vl
    assert p == len(d), (p, len(d))
    return out


proj = z.read("assets/project.binary")
before = parse_ecfg(proj)
assert before["lacie_engine/core/game_version"] == \
    struct.pack("<II", 4, 5) + b"1.1.6\x00\x00\x00"
assert before["lacie_engine/core/game_copyright"] == \
    struct.pack("<II", 4, 14) + b"Leef 6010 2024\x00\x00"
assert before["lacie_engine/core/translation_selected"] == \
    struct.pack("<II", 4, 2) + b"en\x00\x00"
assert before["lacie_engine/core/website_enabled"] == struct.pack("<II", 1, 0)

key = b"lacie_engine/core/game_copyright"
anchored = struct.pack("<I", len(key)) + key
assert proj.count(anchored) == 1
vp = proj.find(anchored) + 4 + len(key)     # u32 vallen, u32 type, u32 len, data
assert struct.unpack_from("<III", proj, vp) == (24, 4, 14)
assert proj[vp + 12:vp + 28] == b"Leef 6010 2024\x00\x00"
# 16 chars fill the same padded 16-byte slot: vallen and file size unchanged
proj_new = (proj[:vp] + struct.pack("<III", 24, 4, 16)
            + b"Leef 6010 (2024)" + proj[vp + 28:])
assert len(proj_new) == len(proj) == 8217
after = parse_ecfg(proj_new)
assert after["lacie_engine/core/game_copyright"] == \
    struct.pack("<II", 4, 16) + b"Leef 6010 (2024)"
for k, v in before.items():
    if k != "lacie_engine/core/game_copyright":
        assert after[k] == v, k
proj_sha = hashlib.sha256(proj_new).hexdigest()
print("project.binary game_copyright -> 'Leef 6010 (2024)', sha", proj_sha,
      "| other", len(before) - 1, "entries identical, size unchanged")

# --- 3. Simulated title line -------------------------------------------------
line = "v" + "1.1.6" + us_string(0x0FA1) + " © " + "Leef 6010 (2024)"
assert line == "v1.1.6 © Leef 6010 (2024)", line
print("title version line:", line)

# --- 4. Stage files mirroring APK paths (next approved build swaps these) ---
for cfg in ("Debug", "Release"):
    out = v25 / f"assets/.mono/assemblies/{cfg}/Lacie Engine.dll"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(bytes(dll))
    print("staged", out.relative_to(pl), len(dll))
out = v25 / "assets/project.binary"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_bytes(proj_new)
print("staged", out.relative_to(pl), len(proj_new))
print("NO APK built.")
