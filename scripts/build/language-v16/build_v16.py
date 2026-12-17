import zipfile, pathlib, struct, hashlib, os
pl=pathlib.Path.home()/"workspace/game-porting/paper-lily"
zin=zipfile.ZipFile(pl/"project3/build/PaperLilyBootTest-v1.5.apk")
man=bytearray(zin.read("AndroidManifest.xml"))
o="1.5".encode('utf-16-le'); idx=man.find(o); assert idx>=0
man[idx:idx+len(o)]="1.6".encode('utf-16-le')
sp_off=8; sp_type,sp_hsize,sp_size=struct.unpack_from("<HHI",man,sp_off)
count,styles,flags,strings_start,styles_start=struct.unpack_from("<IIIII",man,sp_off+8)
offsets=[struct.unpack_from("<I",man,sp_off+sp_hsize+4*i)[0] for i in range(count)]
def get_str(i):
    p=sp_off+strings_start+offsets[i]; l=struct.unpack_from("<H",man,p)[0]; p+=2
    if l & 0x8000: l=((l&0x7fff)<<16)|struct.unpack_from("<H",man,p)[0]; p+=2
    return man[p:p+2*l].decode('utf-16-le')
vc=[i for i in range(count) if get_str(i)=="versionCode"]; done=False
for i in range(len(man)-20):
    name_idx,raw=struct.unpack_from("<II",man,i)
    if name_idx in vc:
        size,res0,typ,data=struct.unpack_from("<HBBI",man,i+8)
        if size==8 and typ==0x10 and data==6:
            struct.pack_into("<I",man,i+12,7); done=True; break
assert done
out_path=pl/"project3/build/PaperLilyBootTest-v1.6-unsigned.apk"
out=zipfile.ZipFile(out_path,"w",zipfile.ZIP_DEFLATED,compresslevel=1)
for info in zin.infolist():
    n=info.filename
    if n.startswith("META-INF/"): continue
    data=bytes(man) if n=="AndroidManifest.xml" else zin.read(n)
    if n=="resources.arsc":
        zi=zipfile.ZipInfo(n); zi.compress_type=zipfile.ZIP_STORED; zi.external_attr=info.external_attr
        out.writestr(zi,data)
    else: out.writestr(n,data)
# Indonesian loose: id.json + 143 po (273 translated, rest EN fallback msgstr)
src=pl/"translation-id-test/full_pack_src"
added=0
for root,dirs,files in os.walk(src/"definitions"):
    for f in files:
        p=pathlib.Path(root)/f; rel=p.relative_to(src)
        out.write(p,"assets/"+str(rel)); added+=1
out.close(); zin.close(); print("added",added,"unsigned",out_path.stat().st_size)
