import zipfile, pathlib, struct, hashlib
pl=pathlib.Path.home()/"workspace/game-porting/paper-lily"
z17=zipfile.ZipFile(pl/"project3/build/PaperLilyBootTest-v1.7.apk")
z16=zipfile.ZipFile(pl/"project3/build/PaperLilyBootTest-v1.6.apk")
man=bytearray(z17.read("AndroidManifest.xml"))
o="1.7".encode('utf-16-le'); i=man.find(o); assert i>=0
man[i:i+len(o)]="1.8".encode('utf-16-le')
sp=8; _,hs,_=struct.unpack_from("<HHI",man,sp)
count=struct.unpack_from("<I",man,sp+8)[0]; ss=struct.unpack_from("<I",man,sp+20)[0]
offs=[struct.unpack_from("<I",man,sp+hs+4*k)[0] for k in range(count)]
def gs(k):
 p=sp+ss+offs[k]; l=struct.unpack_from("<H",man,p)[0]; p+=2
 if l&0x8000: l=((l&0x7fff)<<16)|struct.unpack_from("<H",man,p)[0]; p+=2
 return man[p:p+2*l].decode('utf-16-le')
vc=[k for k in range(count) if gs(k)=="versionCode"]; done=False
for k in range(len(man)-20):
 nidx,_=struct.unpack_from("<II",man,k)
 if nidx in vc:
  size,_,typ,data=struct.unpack_from("<HBBI",man,k+8)
  if size==8 and typ==0x10 and data==8:
   struct.pack_into("<I",man,k+12,9); done=True; break
assert done
arsc16=z16.read("resources.arsc")          # revert blind theme patch
logo16=z16.read("assets/resources/nodes/paper_lily_demo/LogoScreen.tscn.converted.res")  # revert Galat chain
assert b"TitleScreen" in logo16 and b"GalatScreen" not in logo16
dex=(pl/"project3/build/v18/dexout/classes.dex").read_bytes()
skip={"assets/resources/nodes/paper_lily_demo/GalatScreen.tscn.converted.res",
"assets/resources/nodes/paper_lily_demo/GalatScreen.tscn.remap",
"assets/assets/img/ui/galat_143.png","assets/assets/img/ui/galat_143.png.import",
"assets/.import/galat_143.png-90e788cbf2155d38e2f6d91404f414b2.stex"}
outp=pl/"project3/build/PaperLilyBootTest-v1.8-unsigned.apk"
out=zipfile.ZipFile(outp,"w",zipfile.ZIP_DEFLATED,compresslevel=1)
for info in z17.infolist():
 n=info.filename
 if n.startswith("META-INF/") or n in skip: continue
 if n=="AndroidManifest.xml": data=bytes(man)
 elif n=="resources.arsc": data=arsc16
 elif n=="classes.dex": data=dex
 elif n=="assets/resources/nodes/paper_lily_demo/LogoScreen.tscn.converted.res": data=logo16
 else: data=z17.read(n)
 if n=="resources.arsc":
  zi=zipfile.ZipInfo(n); zi.compress_type=zipfile.ZIP_STORED; zi.external_attr=info.external_attr
  out.writestr(zi,data)
 else: out.writestr(n,data)
out.close(); print("unsigned",outp.stat().st_size)
