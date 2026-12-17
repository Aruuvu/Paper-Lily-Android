import zipfile, struct, hashlib, pathlib
from PIL import Image, ImageDraw, ImageFont
pl = pathlib.Path.home()/"workspace/game-porting/paper-lily"
out = pl/"project3/build/v27-credits-portedby"

# --- composite texture leef_port.png (540x1080 = 100x200 on-screen box, scale 5.4) ---
# Gap increase 2026-12-17 (Aru: too close): +90px texture before 'Ported By'
# (~16.7px on-screen) and +72px between label and GALAT logo (~13.3px),
# funded by trailing separator 40 -> 10 on-screen; total height unchanged.
leef = Image.open(pl/"recovered/_ch100/assets/img/ui/leef_logo.png").convert("RGBA")
galat = Image.open(pl/"project3/build/v25/godot-import/assets/img/ui/galat_143.png").convert("RGB")
assert leef.size==(540,540) and galat.size==(540,540)
comp = Image.new("RGB",(540,1080),(0,0,0))
comp.paste(leef,(0,0),leef)                      # top 540px = original Created By logo, unchanged size
d = ImageDraw.Draw(comp)
font = ImageFont.truetype(str(pl/"recovered/_ch100/assets/font/NotoSans-Regular.ttf"),43)  # ~8px on-screen, matches default_small
txt="Ported By"; bb=d.textbbox((0,0),txt,font=font)
d.text(((540-(bb[2]-bb[0]))/2-bb[0], 673-bb[1]), txt, font=font, fill=(255,255,255))
crop = galat.crop((13,209,526,331))              # GALAT content 513x122 -> 95x22.6 on-screen
comp.paste(crop,(13,842))
comp.save(out/"assets/assets/img/ui/leef_port.png")
comp.save(out/"godot-import/assets/img/ui/leef_port.png")
print("composite", comp.size)

# --- .import (hash = md5 of res:// path, same scheme as galat_143) ---
h = hashlib.md5(b"res://assets/img/ui/leef_port.png").hexdigest()
imp = (pl/"project3/build/v25/godot-import/assets/img/ui/galat_143.png.import").read_text().replace("galat_143",f"leef_port").replace("90e788cbf2155d38e2f6d91404f414b2",h)
(out/"assets/assets/img/ui/leef_port.png.import").write_text(imp)
(out/"godot-import/assets/img/ui/leef_port.png.import").write_text(imp)
print("import hash",h)

# --- patched CreditsScreen2 scene from v2.6 APK entry ---
z = zipfile.ZipFile(pl/"project3/build/PaperLily-v2.6.apk")
orig = z.read("assets/resources/nodes/paper_lily_demo/CreditsScreen2.tscn.converted.res")
assert orig.count(b"leef_logo")==1
data = bytearray(orig.replace(b"leef_logo",b"leef_port"))   # same-length, credits scene only; boot LogoScreen untouched
# float32 patches: TextureRect box 100x100 -> 100x200 (+100), trailing separator 110 -> 10 (-100)
# total Sections height unchanged (2747) so scroll distance/timing unchanged either way script computes it
patches = {19934:(100.0,200.0),  # TextureRect margin_bottom
           19946:(100.0,200.0),  # TextureRect rect_min_size.y
           19910:(116.0,216.0),  # CenterContainer margin_bottom
           19820:(2617.0,2717.0),# VBoxContainer8 (Created By) margin_bottom
           19974:(2637.0,2737.0),# Separator11 margin_top
           20002:(110.0,10.0)}   # Separator11 rect_min_size.y
for off,(old,new) in patches.items():
    assert struct.unpack_from('<f',orig,off)[0]==old, (off,old)
    struct.pack_into('<f',data,off,new)
assert len(data)==len(orig)
diff=[i for i in range(len(orig)) if orig[i]!=data[i]]
print("scene",len(data),"diff bytes",len(diff),diff)
print("scene sha256",hashlib.sha256(bytes(data)).hexdigest())
print("orig  sha256",hashlib.sha256(orig).hexdigest())
(out/"assets/resources/nodes/paper_lily_demo/CreditsScreen2.tscn.converted.res").write_bytes(bytes(data))

# --- preview: previous staged (tight) vs new larger-gap, full credits tail ---
# rebuild previous composite in-memory for comparison
prev_comp = Image.new("RGB",(540,918),(0,0,0)); prev_comp.paste(leef,(0,0),leef)
dp = ImageDraw.Draw(prev_comp); bb=dp.textbbox((0,0),txt,font=font)
dp.text(((540-(bb[2]-bb[0]))/2-bb[0], 583-bb[1]), txt, font=font, fill=(255,255,255))
prev_comp.paste(crop,(13,680))
def panel(title, tex, h):
    p=Image.new("RGB",(640,420),(0,0,0)); dr=ImageDraw.Draw(p)
    f8=ImageFont.truetype(str(pl/"recovered/_ch100/assets/font/NotoSans-Regular.ttf"),8)
    f=ImageFont.truetype(str(pl/"recovered/_ch100/assets/font/NotoSans-Regular.ttf"),14)
    dr.text((16,12),title,font=f,fill=(255,210,0))
    for t,y in [("Made Using",44),("Godot Engine",60),("Created By",96)]:
        bb=dr.textbbox((0,0),t,font=f8); dr.text(((640-(bb[2]-bb[0]))/2,y),t,font=f8,fill=(255,255,255))
    p.paste(tex.resize((100,h),Image.LANCZOS),(270,112))
    return p
prev=Image.new("RGB",(1280,420),(0,0,0))
prev.paste(panel("PREVIOUS (too close)",prev_comp,170),(0,0))
prev.paste(panel("NEW - LARGER GAP",comp,200),(640,0))
prev=prev.resize((2560,840),Image.NEAREST)  # uniform 2x, no aspect distortion
prev.save(out/"credits-portedby-preview.png")
print("preview done")
