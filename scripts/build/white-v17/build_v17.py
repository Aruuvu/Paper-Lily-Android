import zipfile,pathlib,struct
pl=pathlib.Path.home()/"workspace/game-porting/paper-lily"
zin=zipfile.ZipFile(pl/"project3/build/PaperLilyBootTest-v1.6.apk")
man=bytearray(zin.read("AndroidManifest.xml"))
o="1.6".encode('utf-16-le'); i=man.find(o); assert i>=0; man[i:i+len(o)]="1.7".encode('utf-16-le')
# versionCode 7->8 (same method as v16)
sp=8; _,hs,_=struct.unpack_from("<HHI",man,sp); count=struct.unpack_from("<I",man,sp+8)[0]
strings_start=struct.unpack_from("<I",man,sp+8+12)[0]
offs=[struct.unpack_from("<I",man,sp+hs+4*k)[0] for k in range(count)]
def gs(k):
 p=sp+strings_start+offs[k]; l=struct.unpack_from("<H",man,p)[0]; p+=2
 if l&0x8000: l=((l&0x7fff)<<16)|struct.unpack_from("<H",man,p)[0]; p+=2
 return man[p:p+2*l].decode('utf-16-le')
vc=[k for k in range(count) if gs(k)=="versionCode"]; done=False
for k in range(len(man)-20):
 nidx,_=struct.unpack_from("<II",man,k)
 if nidx in vc:
  size,_,typ,data=struct.unpack_from("<HBBI",man,k+8)
  if size==8 and typ==0x10 and data==7: struct.pack_into("<I",man,k+12,8); done=True; break
assert done
# resources.arsc: theme parents -> Theme.Black.NoTitleBar.Fullscreen (0x0103000b)
# GodotAppMainTheme parent Theme.Black(09), SplashTheme parent Black.NoTitleBar(0a) x2 configs
# windowBackground value @drawable/splash_drawable(0x7f06000e) -> @android:color/black(0x0106000c)
arsc=bytearray(zin.read("resources.arsc"))
def patch(data,old,new,expect):
 pat=struct.pack("<I",old); idx=[]; i=0
 while True:
  i=data.find(pat,i)
  if i<0: break
  idx.append(i); i+=1
 assert len(idx)==expect,(hex(old),idx)
 for i in idx: struct.pack_into("<I",data,i,new)
 print(hex(old),"->",hex(new),"x",len(idx))
patch(arsc,0x01030009,0x0103000b,1)
patch(arsc,0x0103000a,0x0103000b,2)
patch(arsc,0x7f06000e,0x0106000c,2)
outp=pl/"project3/build/PaperLilyBootTest-v1.7-unsigned.apk"
out=zipfile.ZipFile(outp,"w",zipfile.ZIP_DEFLATED,compresslevel=1)
for info in zin.infolist():
 n=info.filename
 if n.startswith("META-INF/"): continue
 data=bytes(man) if n=="AndroidManifest.xml" else bytes(arsc) if n=="resources.arsc" else zin.read(n)
 if n=="resources.arsc":
  zi=zipfile.ZipInfo(n); zi.compress_type=zipfile.ZIP_STORED; zi.external_attr=info.external_attr; out.writestr(zi,data)
 else: out.writestr(n,data)
out.close(); zin.close(); print(outp.stat().st_size)
