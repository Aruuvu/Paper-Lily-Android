import zipfile, struct, hashlib, pathlib, re
from PIL import Image, ImageDraw, ImageFont
pl = pathlib.Path.home()/"workspace/game-porting/paper-lily"
out = pl/"project3/build/v28-credits-order"
fontp = str(pl/"recovered/_ch100/assets/font/NotoSans-Regular.ttf")

# --- composite credits_galat.png 594x972 (=110x180 on-screen, scale 5.4) ---
# Widened 100->110 (Aru approved 2026-12-17): "Godot Engine" at 86px measures
# 551px wide, clipped in 540 canvas; 594 canvas gives ~21px margin each side.
# Order: Godot gear (80) + gap4 + "Godot Engine" (23, baked, 16px) + gap34
#        + "Ported By" (12, 8px) + gap4 + GALAT143 logo (23)
gear = Image.open(pl/"recovered/_ch100/assets/img/ui/credits_godot.png").convert("RGBA")
galat = Image.open(pl/"project3/build/v25/godot-import/assets/img/ui/galat_143.png").convert("RGB")
assert gear.size==(400,400) and galat.size==(540,540)
comp = Image.new("RGB",(594,972),(0,0,0))
comp.paste(gear.resize((432,432),Image.LANCZOS),(81,0),gear.resize((432,432),Image.LANCZOS))
d = ImageDraw.Draw(comp)
def centered(txt, y_top, size):
    f = ImageFont.truetype(fontp,size); bb=d.textbbox((0,0),txt,font=f)
    d.text(((594-(bb[2]-bb[0]))/2-bb[0], y_top-bb[1]), txt, font=f, fill=(255,255,255))
centered("Godot Engine", 454, 86)   # 15.9px on-screen, matches default_large 16
centered("Ported By", 761, 43)      # 8px on-screen, matches Made Using/Created By labels
comp.paste(galat.crop((13,209,526,331)),(40,848))  # GALAT content 513x122 -> 95x22.6
comp.save(out/"assets/assets/img/ui/credits_galat.png")
comp.save(out/"godot-import/assets/img/ui/credits_galat.png")
print("composite",comp.size,hashlib.sha256((out/"assets/assets/img/ui/credits_galat.png").read_bytes()).hexdigest())

# --- .import (hash = md5 of res:// path, same scheme as credits_godot) ---
h = hashlib.md5(b"res://assets/img/ui/credits_galat.png").hexdigest()
imp = (pl/"recovered/_ch100/assets/img/ui/credits_godot.png.import").read_text() \
        .replace("credits_godot","credits_galat") \
        .replace("be48eade8bd54c005b6cdb4c1a990e89",h)
(out/"assets/assets/img/ui/credits_galat.png.import").write_text(imp)
(out/"godot-import/assets/img/ui/credits_galat.png.import").write_text(imp)
print("import hash",h)

# --- patched CreditsScreen2 scene from v2.6 APK entry (leef_logo original restored) ---
z = zipfile.ZipFile(pl/"project3/build/PaperLily-v2.6.apk")
orig = z.read("assets/resources/nodes/paper_lily_demo/CreditsScreen2.tscn.converted.res")
assert orig.count(b"credits_godot")==1 and orig.count(b"leef_logo")==1
data = bytearray(orig.replace(b"credits_godot",b"credits_galat"))  # same length 13
# +100 total height: Ported block inserted in Godot section, separators 10/11
# keep original 100/110 so Created By final standalone framing is identical.
patches = {
 13790:(2747.0,2847.0), # Bg margin_bottom
 13838:(2747.0,2847.0), # Sections margin_bottom
 19470:(2361.0,2461.0), # VBoxContainer9 (Made Using) margin_bottom
 19562:(96.0,196.0),    # CenterContainer margin_bottom (16+180)
 19570:(280.0,265.0),   # TextureRect margin_left (box 80->110 wide, centred)
 19578:(360.0,375.0),   # TextureRect margin_right
 19586:(80.0,180.0),    # TextureRect margin_bottom
 19594:(80.0,110.0),    # TextureRect rect_min_size.x
 19598:(80.0,180.0),    # TextureRect rect_min_size.y
 19669:(100.0,200.0),   # Label2 (blanked) margin_top
 19685:(123.0,223.0),   # Label2 margin_bottom
 19748:(2381.0,2481.0), # Separator10 margin_top
 19764:(2481.0,2581.0), # Separator10 margin_bottom (min 100 unchanged)
 19804:(2501.0,2601.0), # VBoxContainer8 (Created By) margin_top
 19820:(2617.0,2717.0), # VBoxContainer8 margin_bottom
 19974:(2637.0,2737.0), # Separator11 margin_top
 19990:(2747.0,2847.0), # Separator11 margin_bottom (min 110 unchanged)
}
for off,(old,new) in patches.items():
    assert struct.unpack_from('<f',orig,off)[0]==old,(off,old)
    struct.pack_into('<f',data,off,new)
assert len(data)==len(orig)
diff=[i for i in range(len(orig)) if orig[i]!=data[i]]
print("scene",len(data),"diff bytes",len(diff))
print("scene sha256",hashlib.sha256(bytes(data)).hexdigest())
print("orig  sha256",hashlib.sha256(orig).hexdigest())
(out/"assets/resources/nodes/paper_lily_demo/CreditsScreen2.tscn.converted.res").write_bytes(bytes(data))

# --- blank Label2 caption in every language (baked "Godot Engine" replaces it;
#     single space keeps label min-height; key used only in this scene) ---
z27 = zipfile.ZipFile(pl/"project3/build/PaperLily-1.1.6-v27.apk")
def stage_caption(name, transform):
    raw = z27.read(name); txt = raw.decode('utf-8')
    new = transform(txt); assert new!=txt, name
    # verify only the godotengine line changed
    a,b = txt.splitlines(), new.splitlines(); assert len(a)==len(b), name
    changed=[i for i in range(len(a)) if a[i]!=b[i]]; assert len(changed)==1,(name,changed)
    dest = out/"assets"/pathlib.Path(name).relative_to("assets")
    dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_bytes(new.encode('utf-8'))
    print("caption",name,"line",changed[0]+1)
stage_caption("assets/definitions/captions/core.csv",
    lambda t: t.replace("system.credits.godotengine,Godot Engine","system.credits.godotengine, "))
for n in sorted(z27.namelist()):
    if n.endswith("/core.po"):
        stage_caption(n, lambda t: re.sub(
            r'(msgid "Godot Engine"\r?\nmsgstr )"(?:[^"\\]|\\.)*"', r'\1" "', t, count=1))

# --- preview: full tail unrolled + final standalone frame, vs v27 order ---
leef = Image.open(pl/"recovered/_ch100/assets/img/ui/leef_logo.png").convert("RGBA")
def label(dr,txt,y,size=8):
    f=ImageFont.truetype(fontp,size); bb=dr.textbbox((0,0),txt,font=f)
    dr.text(((640-(bb[2]-bb[0]))/2,y),txt,font=f,fill=(255,255,255))
def tail_new():
    # y in scene coords from VBox9 top 2238; render 2238..2847 (609 high)
    p=Image.new("RGB",(640,609),(0,0,0)); dr=ImageDraw.Draw(p)
    label(dr,"Dibuat Dengan",0)                       # Made Using, localized
    p.paste(comp.resize((110,180),Image.LANCZOS),(265,16))
    # blank Label2 200..223, Separator10 243..343 (relative), Created 363..
    label(dr,"Dibuat Oleh",363)                       # Created By, localized
    p.paste(leef.resize((100,100),Image.LANCZOS),(270,379),leef.resize((100,100),Image.LANCZOS))
    return p
def final_frame():
    # final scroll offset 2847-360=2487; Created block at viewport y114..230
    p=Image.new("RGB",(640,360),(0,0,0)); dr=ImageDraw.Draw(p)
    label(dr,"Dibuat Oleh",114)
    p.paste(leef.resize((100,100),Image.LANCZOS),(270,130),leef.resize((100,100),Image.LANCZOS))
    return p
prev=Image.new("RGB",(1280,660),(0,0,0)); dr=ImageDraw.Draw(prev)
f=ImageFont.truetype(fontp,14)
dr.text((16,8),"NEW ORDER - FULL TAIL (unrolled)",font=f,fill=(255,210,0))
dr.text((656,8),"FINAL FRAME - CREATED BY STANDALONE",font=f,fill=(255,210,0))
prev.paste(tail_new(),(0,36)); prev.paste(final_frame(),(640,36))
# annotate separator zones on tail
for y,txt in [(36+243,"Separator10 100"),(36+499,"Separator11 110")]:
    dr.line([(180,y),(460,y)],fill=(80,80,80)); dr.text((466,y-6),txt,font=ImageFont.truetype(fontp,10),fill=(150,150,150))
prev=prev.resize((2560,1320),Image.NEAREST)
prev.save(out/"credits-order-preview.png")
print("preview done")
