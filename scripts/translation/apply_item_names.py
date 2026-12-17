#!/usr/bin/env python3
"""Translate Paper Lily item names EN->ID in staged .po + batch results.
Aru decision 2026-12-16: item names translated like all 10 shipped languages
(supersedes earlier keep-original rule). '_____' kept (all shipped packs keep).
Also syncs hardcoded item-name mentions outside items_*.po.
${item:...} placeholders render the name automatically, untouched.
No APK build.
"""
import pathlib, json, ast, re, collections

BASE = pathlib.Path.home() / "workspace/game-porting/paper-lily/translation-full-id"
STAGED = BASE / "staged/definitions/locale/id"

NAMES = {
    "Cellphone": "Ponsel",
    "To-Do List": "Daftar Keinginan",
    "Red Ribbon": "Pita Merah",
    "Red Thread": "Benang Merah",
    "Red Shoelaces": "Tali Sepatu Merah",
    "Red Paint": "Cat Merah",
    "Bird Food": "Makanan Burung",
    "Red Marker": "Spidol Merah",
    "Lipstick": "Lipstik",
    "Ritual Letter": "Surat Ritual",
    "Table Salt": "Garam Meja",
    "Notebook": "Buku Catatan",
    "Rune": "Batu Rune",
    "Blue Sign": "Papan Biru",
    "Pack of Chips": "Sebungkus Keripik",
    "Chocolate Bar": "Sebatang Cokelat",
    "Bug Net": "Jaring Serangga",
    "Empty Lamp": "Lampu Kosong",
    "Lamp with Fireflies": "Lampu Berisi Kunang-Kunang",
    "Empty Jar": "Toples Kosong",
    "Jar of Fireflies": "Toples Kunang-Kunang",
    "Bolt Cutter": "Pemotong Baut",
    "Fish": "Ikan",
    "Jar of Slugs": "Toples Siput",
    "Stone Curse Notes": "Catatan Kutukan Batu",
    "Artistic Pot": "Pot Artistik",
    "Stone Curse Cure": "Obat Kutukan Batu",
    "Weird Sculpture": "Patung Aneh",
    "Teapot-Shaped Head": "Kepala Berbentuk Teko",
    "Artist's Flower": "Bunga Seniman",
    "Cursed Tree Bark": "Kulit Pohon Terkutuk",
    "Ink Mushrooms": "Jamur Tinta",
    "Lit Candle": "Lilin Menyala",
    "Unlit Candle": "Lilin Mati",
    "Blue Candle": "Lilin Biru",
    "AC Adapter": "Adaptor AC",
    "Scissors": "Gunting",
    "Padlock Key": "Kunci Gembok",
    "Caterpillar": "Ulat",
    "Treasure Hunter's Letter": "Surat Pemburu Harta Karun",
    "Treasure Hunter's Note 1": "Catatan Pemburu Harta Karun 1",
    "Treasure Hunter's Note 2": "Catatan Pemburu Harta Karun 2",
    "Treasure Hunter's Note 3": "Catatan Pemburu Harta Karun 3",
    "Treasure Hunter's Note 4": "Catatan Pemburu Harta Karun 4",
    "Secret Passage Code": "Kode Jalan Rahasia",
    "Boat Paddle": "Dayung Perahu",
    "Injured Bunny": "Kelinci Terluka",
    "Lavender Flower": "Bunga Lavender",
    "Goldfish": "Ikan Mas",
    "Dead Goldfish": "Ikan Mas Mati",
    "Black Algae": "Alga Hitam",
    "Blue Algae": "Alga Biru",
    "Green Algae": "Alga Hijau",
    "Pink Petals": "Kelopak Merah Muda",
    "Purple Petals": "Kelopak Ungu",
    "White Petals": "Kelopak Putih",
    "Handle (Square)": "Pegangan (Persegi)",
    "Handle (Pentagon)": "Pegangan (Segi Lima)",
    "Handle (Star)": "Pegangan (Bintang)",
    "Handle (Diamond)": "Pegangan (Belah Ketupat)",
    "Fuse (5)": "Sekering (5)",
    "Fuse (10)": "Sekering (10)",
    "Fuse (15)": "Sekering (15)",
    "Fuse (20)": "Sekering (20)",
    "Fuse (25)": "Sekering (25)",
    "Fuse (40)": "Sekering (40)",
    "Iron Key": "Kunci Besi",
    "Copper Key": "Kunci Tembaga",
    "Bucket": "Ember",
    "Bucket of Water": "Ember Berisi Air",
    "Bucket of Special Water": "Ember Air Khusus",
    "Flat Screwdriver": "Obeng Minus",
    "Coin": "Koin",
    "Return Doorknob": "Gagang Pintu Pulang",
    "Doorknob With Flower": "Gagang Pintu Berbunga",
    "Doorknob Fragment": "Pecahan Gagang Pintu",
    "Gray Doorknob": "Gagang Pintu Abu-Abu",
    "White Doorknob": "Gagang Pintu Putih",
    "Doorknob With Eye": "Gagang Pintu Bermata",
    "Paper Lily Folding Steps": "Cara Melipat Lili Kertas",
    "Facility Map": "Peta Fasilitas",
    "Black Knife": "Pisau Hitam",
    "Knife": "Pisau",
    "Human Foot": "Kaki Manusia",
    "Sketchbook": "Buku Sketsa",
    "Black Object": "Benda Hitam",
    "Hand Mirror": "Cermin Tangan",
    "Cold Compress": "Kompres Dingin",
    "Eyeball": "Bola Mata",
    "Small Key": "Kunci Kecil",
    "Key": "Kunci",
    "Glass Jar": "Toples Kaca",
    "Jar of Water": "Toples Air",
    "Jar of Red Pigment": "Toples Pigmen Merah",
    "Jar of Yellow Pigment": "Toples Pigmen Kuning",
    "Jar of Blue Pigment": "Toples Pigmen Biru",
    "Jar of Red Paint": "Toples Cat Merah",
    "Jar of Yellow Paint": "Toples Cat Kuning",
    "Jar of Blue Paint": "Toples Cat Biru",
    "Lighter": "Korek Api",
    "Lock Pick": "Alat Pembuka Kunci",
    "Rainbow Potion": "Ramuan Pelangi",
    "Temp. Rainbow Potion": "Ramuan Pelangi Sementara",
    "Lily": "Bunga Lili",
    "Flower": "Bunga",
    "Sewing Kit": "Perlengkapan Jahit",
    "Cabbage": "Kubis",
    "Red Item I": "Benda Merah I",
    "Red Item II": "Benda Merah II",
    "Red Item III": "Benda Merah III",
    "White Flower": "Bunga Putih",
    "Wet White Flower": "Bunga Putih Basah",
    "Ritual Notes": "Catatan Ritual",
    "Ritual Notes (Drawing)": "Catatan Ritual (Gambar)",
    "Candles": "Lilin",
    "Chalk": "Kapur",
    "Curtains": "Gorden",
    "Old Lighter": "Korek Api Tua",
    "Girl's Hair": "Rambut Gadis",
    "My Hair": "Rambutku",
    "Protective Rune": "Rune Pelindung",
    "Student's Notebook": "Buku Catatan Murid",
    "Theater Club Key": "Kunci Klub Teater",
    "Dusty Hairpin": "Jepit Rambut Berdebu",
    "Fairly Normal-Looking Key": "Kunci yang Kelihatan Cukup Normal",
    "Lettuce": "Selada",
    "Strange Blueprints": "Cetak Biru Aneh",
}

# Hardcoded mentions outside items_*.po: exact msgstr -> replacement
SYNC = {
    "Gray Doorknob": NAMES["Gray Doorknob"],
    "White Doorknob": NAMES["White Doorknob"],
    "Return Doorknob": NAMES["Return Doorknob"],
    "Doorknob With Eye": NAMES["Doorknob With Eye"],
    "Doorknob With Flower": NAMES["Doorknob With Flower"],
    "Cellphone": NAMES["Cellphone"],
    "Ambil Dusty Hairpin?": "Ambil Jepit Rambut Berdebu?",
    "Ambil Scissors?": "Ambil Gunting?",
    "Chalk": NAMES["Chalk"],
    "Candles": NAMES["Candles"],
}


def parse(path):
    entries, cur, field = [], {"comments": []}, None
    def flush():
        nonlocal cur
        if "msgid" in cur:
            entries.append(cur)
        cur = {"comments": []}
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s:
            flush(); field = None; continue
        if s.startswith("#"):
            cur["comments"].append(s); continue
        m = re.match(r'(msgctxt|msgid_plural|msgid|msgstr(?:\[\d+\])?)\s+(".*")$', s)
        if m:
            field = m.group(1); cur[field] = ast.literal_eval(m.group(2)); continue
        if s.startswith('"') and field:
            cur[field] = cur.get(field, "") + ast.literal_eval(s)
    flush()
    return entries


def esc(s):
    return json.dumps(s, ensure_ascii=False)


def rewrite(path, decide):
    """decide(msgid, msgstr) -> new msgstr or None. Returns change count."""
    entries = parse(path)
    out, changed = [], 0
    for e in entries:
        for c in e["comments"]:
            out.append(c)
        if e.get("msgctxt"):
            out.append(f"msgctxt {esc(e['msgctxt'])}")
        out.append(f"msgid {esc(e['msgid'])}")
        s = e.get("msgstr", "")
        new = decide(e["msgid"], s) if e["msgid"] else None
        if new is not None and new != s:
            changed += 1
            s = new
        out.append(f"msgstr {esc(s)}")
        out.append("")
    if changed:
        path.write_text("\n".join(out), encoding="utf-8")
    return changed


def main():
    total = 0
    for fn in ["items_ch1.po", "items_prologue.po"]:
        n = rewrite(STAGED / fn,
                    lambda mid, ms: NAMES.get(mid) if ms == mid else None)
        print(fn, "item-name entries translated:", n)
        total += n
    sync_total = 0
    for p in sorted(STAGED.glob("*.po")):
        if p.name.startswith("items_"):
            continue
        n = rewrite(p, lambda mid, ms: SYNC.get(ms))
        if n:
            print(p.name, "hardcoded mentions synced:", n)
            sync_total += n
    # Keep batch results in sync so wire_qa.py regeneration does not revert.
    # Results are index-aligned per file; map via staged order (msgid order
    # is unchanged), only where current result equals the EN name / sync key.
    staged_by_file = {}
    for p in STAGED.glob("*.po"):
        staged_by_file[p.name] = [e for e in parse(p) if e.get("msgid")]
    res_changed = 0
    for jf in sorted((BASE / "results").glob("batch*.json")):
        data = json.loads(jf.read_text(encoding="utf-8"))
        dirty = False
        for fn, val in data.items():
            entries = staged_by_file.get(fn, [])
            items = val.items() if isinstance(val, dict) else enumerate(val)
            for k, s in list(items):
                i = int(k)
                if i >= len(entries):
                    continue
                mid = entries[i]["msgid"]
                new = None
                if fn.startswith("items_") and s == mid and mid in NAMES:
                    new = NAMES[mid]
                elif s in SYNC:
                    new = SYNC[s]
                if new is not None and new != s:
                    val[k] = new
                    dirty = True
                    res_changed += 1
        if dirty:
            jf.write_text(json.dumps(data, ensure_ascii=False, indent=1),
                          encoding="utf-8")
    print("total item entries:", total, "sync:", sync_total,
          "batch-result entries updated:", res_changed)
    print("unique names:", len(NAMES))


if __name__ == "__main__":
    main()
