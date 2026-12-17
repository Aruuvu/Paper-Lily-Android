import zipfile, pathlib, struct, io
from PIL import Image
pl=pathlib.Path.home()/"workspace/game-porting/paper-lily"
work=pl/"project3/build/gamepad-v14"
zin=zipfile.ZipFile(pl/"project3/build/PaperLilyBootTest-v1.3.apk")
man=bytearray(zin.read("AndroidManifest.xml"))
def patch_str(old,new):
    o=old.encode('utf-16-le'); nn=new.encode('utf-16-le'); idx=man.find(o); assert idx>=0
    man[idx:idx+len(o)]=nn; print(old,"->",new)
patch_str("1.3","1.4")
# versionCode 4->5 (same scan as v13)
sp_off=8; sp_type,sp_hsize,sp_size=struct.unpack_from("<HHI",man,sp_off)
count,styles,flags,strings_start,styles_start=struct.unpack_from("<IIIII",man,sp_off+8)
offsets=[struct.unpack_from("<I",man,sp_off+sp_hsize+4*i)[0] for i in range(count)]
def get_str(i):
    p=sp_off+strings_start+offsets[i]
    l=struct.unpack_from("<H",man,p)[0]; p+=2
    if l & 0x8000:
        l=((l&0x7fff)<<16)|struct.unpack_from("<H",man,p)[0]; p+=2
    return man[p:p+2*l].decode('utf-16-le')
vc=[i for i in range(count) if get_str(i)=="versionCode"]
done=False
for i in range(len(man)-20):
    name_idx,raw=struct.unpack_from("<II",man,i)
    if name_idx in vc:
        size,res0,typ,data=struct.unpack_from("<HBBI",man,i+8)
        if size==8 and typ==0x10 and data==4:
            struct.pack_into("<I",man,i+12,5); done=True; print("versionCode 4->5"); break
assert done
# black splash (remove Godot logo + white/grey startup)
buf=io.BytesIO(); Image.new("RGBA",(960,720),(0,0,0,255)).save(buf,"PNG"); black=buf.getvalue()
dex=(work/"dex/classes.dex").read_bytes()
dll=(work/"dll/Lacie Engine.dll").read_bytes()
out_path=pl/"project3/build/PaperLilyBootTest-v1.4-unsigned.apk"
out=zipfile.ZipFile(out_path,"w",zipfile.ZIP_DEFLATED,compresslevel=1)
for info in zin.infolist():
    n=info.filename
    if n.startswith("META-INF/"): continue
    if n=="AndroidManifest.xml": data=bytes(man)
    elif n=="classes.dex": data=dex
    elif n in ("assets/.mono/assemblies/Debug/Lacie Engine.dll","assets/.mono/assemblies/Release/Lacie Engine.dll"): data=dll
    elif n in ("res/drawable-nodpi-v4/splash.png","res/drawable-nodpi-v4/splash_bg_color.png"): data=black
    else: data=zin.read(n)
    if n=="resources.arsc":
        zi=zipfile.ZipInfo(n); zi.compress_type=zipfile.ZIP_STORED; zi.external_attr=info.external_attr
        out.writestr(zi,data)
    else:
        out.writestr(n,data)
out.close(); zin.close(); print("unsigned",out_path.stat().st_size)
