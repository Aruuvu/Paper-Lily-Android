import zipfile, pathlib, struct, os
from PIL import Image
pl=pathlib.Path.home()/"workspace/game-porting/paper-lily"
work=pl/"project3/build/gamepad-v13"
# red assets
src_dir=pathlib.Path.home()/"workspace/game-porting/pocket-mirror/extracted/assets/www/img/system/controls"
out_assets=work/"assets/gamepad_red"; out_assets.mkdir(parents=True,exist_ok=True)
names=["dpad.png","dpad_up.png","dpad_down.png","dpad_left.png","dpad_right.png","a_button.png","b_button.png","x_button.png","y_button.png","lb_button.png","rb_button.png","show_button.png"]
for n in names:
    im=Image.open(src_dir/n).convert("RGBA"); px=im.load()
    for y in range(im.height):
        for x in range(im.width):
            r,g,b,a=px[x,y]
            if a and r>120 and g>80 and b<120 and r>=g:
                px[x,y]=(220,30,40,a)
    im.save(out_assets/n)
print("assets",names)
# manifest patch
zin=zipfile.ZipFile(pl/"project3/build/PaperLilyBootTest-v1.2.apk")
man=bytearray(zin.read("AndroidManifest.xml"))
def patch_str(old,new):
    assert len(old)==len(new), (old,new)
    o=old.encode('utf-16-le'); nn=new.encode('utf-16-le')
    idx=man.find(o); assert idx>=0, old
    man[idx:idx+len(o)]=nn; print("patched",old,"->",new,"at",idx)
patch_str("com.godot.game.GodotApp","com.kiki.pad.OverlayAct")
patch_str("1.2","1.3")
# versionCode: parse string pool to find index, scan attributes
# string pool at offset 8: header type 0x0001
sp_off=8
sp_type,sp_hsize,sp_size=struct.unpack_from("<HHI",man,sp_off)
count,styles,flags,strings_start,styles_start=struct.unpack_from("<IIIII",man,sp_off+8)
print("pool",count,flags,strings_start)
offsets=[struct.unpack_from("<I",man,sp_off+sp_hsize+4*i)[0] for i in range(count)]
def get_str(i):
    p=sp_off+strings_start+offsets[i]
    if flags & 0x100: # utf8
        # skip lengths
        for _ in range(2):
            l=man[p]; p+=1
            if l & 0x80: p+=1
        end=man.find(b'\x00',p); return man[p:end].decode()
    else:
        l=struct.unpack_from("<H",man,p)[0]; p+=2
        if l & 0x8000:
            l=((l&0x7fff)<<16)|struct.unpack_from("<H",man,p)[0]; p+=2
        return man[p:p+2*l].decode('utf-16-le')
vc_idx=[i for i in range(count) if get_str(i)=="versionCode"]
print("versionCode idx",vc_idx)
# scan for attribute: name idx (u32) followed by rawValue, typed value size8 type...
patched=False
for i in range(len(man)-20):
    name_idx,raw=struct.unpack_from("<II",man,i)
    if name_idx in vc_idx:
        size,res0,typ,data=struct.unpack_from("<HBBI",man,i+8)
        if size==8 and typ==0x10 and data==3:
            struct.pack_into("<I",man,i+12,4); print("versionCode 3->4 at",i); patched=True; break
assert patched
# rebuild apk
dex=(work/"dex/classes.dex").read_bytes()
out_path=pl/"project3/build/PaperLilyBootTest-v1.3-unsigned.apk"
out=zipfile.ZipFile(out_path,"w",zipfile.ZIP_DEFLATED,compresslevel=1)
for info in zin.infolist():
    n=info.filename
    if n.startswith("META-INF/"): continue
    if n=="AndroidManifest.xml": data=bytes(man)
    elif n=="classes.dex": data=dex
    else: data=zin.read(n)
    if n=="resources.arsc":
        zi=zipfile.ZipInfo(n); zi.compress_type=zipfile.ZIP_STORED; zi.external_attr=info.external_attr
        out.writestr(zi,data)
    else:
        out.writestr(n,data)
for n in names:
    out.write(out_assets/n,f"assets/gamepad_red/{n}")
out.close(); zin.close()
print("unsigned",out_path.stat().st_size)
