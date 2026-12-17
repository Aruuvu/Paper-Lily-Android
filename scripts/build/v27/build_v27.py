import zipfile,pathlib,struct,hashlib,re,ast,json
pl=pathlib.Path.home()/"workspace/game-porting/paper-lily"
staged=pl/"translation-full-id/staged"
# Note 1-3 approved wording into staged ch1.po (exactly 3 msgstr)
ch1=staged/"definitions/locale/id/ch1.po"; t=ch1.read_text()
notes=[("- Makan masakan yang Ibu tinggalkan","- Makan masakan Ibu"),
("- Mengisi tempat makan burung","- Isi tempat makan burung"),
("- Memberi makan Tamaghostku","- Beri makan Tamaghostku")]
for old,new in notes:
    assert t.count(old)==1 and new not in t,old
    t=t.replace(old,new)
ch1.write_text(t); print("note1-3 applied")
# QA payload
def parse(p):
 entries=[];cur={};field=None
 def flush():
  nonlocal cur
  if 'msgid' in cur: entries.append(cur)
  cur={}
 for line in p.read_text(encoding='utf-8').splitlines():
  s=line.strip()
  if not s: flush();field=None;continue
  if s.startswith('#'): continue
  m=re.match(r'(msgctxt|msgid|msgstr)\s+(".*")$',s)
  if m: field=m.group(1);cur[field]=ast.literal_eval(m.group(2));continue
  if s.startswith('"') and field: cur[field]=cur.get(field,'')+ast.literal_eval(s)
 flush();return entries
po=sorted((staged/"definitions/locale/id").glob("*.po")); assert len(po)==143
total=empty=ph=0; PH=re.compile(r'\{[^{}]*\}|\[[a-z]+\]|</?[a-z]+>|\$\{[^}]+\}')
for f in po:
 for e in parse(f):
  if not e.get('msgid'): continue
  total+=1; s=e.get('msgstr','')
  if not s.strip(): empty+=1
  if sorted(PH.findall(e['msgid']))!=sorted(PH.findall(s)): ph+=1
print(f"QA entries={total} empty={empty} placeholder_bad={ph}")
assert total==8872 and empty==0 and ph==0
z=zipfile.ZipFile(pl/"project3/build/PaperLily-v2.6.apk")
# manifest string-pool rebuild: 2.6 -> 1.1.6 v27, code 17->18 (v20 method)
man=z.read("AndroidManifest.xml")
sp=8; typ,hs,chunk=struct.unpack_from("<HHI",man,sp); assert typ==1
count,styles,flags,ss,sts=struct.unpack_from("<IIIII",man,sp+8)
assert styles==0 and not flags&0x100
offs=[struct.unpack_from("<I",man,sp+hs+4*k)[0] for k in range(count)]
def gs(k):
 p=sp+ss+offs[k];l=struct.unpack_from("<H",man,p)[0];p+=2
 if l&0x8000: l=((l&0x7fff)<<16)|struct.unpack_from("<H",man,p)[0];p+=2
 return man[p:p+2*l].decode('utf-16-le')
strings=[gs(k) for k in range(count)]
assert strings.count("2.6")==1 and "id.galatpro.paperlily" in strings
strings[strings.index("2.6")]="1.1.6 v27"
data=bytearray();no=[]
for s in strings:
 no.append(len(data));l=len(s)
 data+=struct.pack("<H",l) if l<0x8000 else struct.pack("<HH",0x8000|(l>>16),l&0xffff)
 data+=s.encode('utf-16-le')+b'\0\0'
while len(data)%4: data+=b'\0'
nc=hs+4*count+len(data);pool=bytearray(struct.pack("<HHI",1,hs,nc)+struct.pack("<IIIII",count,0,flags,hs+4*count,0))
for o in no: pool+=struct.pack("<I",o)
pool+=data; assert len(pool)==nc
rest=bytearray(man[sp+chunk:]);vc=[k for k in range(count) if strings[k]=="versionCode"];done=False
for k in range(len(rest)-20):
 nidx,_=struct.unpack_from("<II",rest,k)
 if nidx in vc:
  size,_,ty,d=struct.unpack_from("<HBBI",rest,k+8)
  if size==8 and ty==0x10 and d==17: struct.pack_into("<I",rest,k+12,18);done=True;break
assert done
man_new=bytearray(man[:8]+bytes(pool)+bytes(rest))
struct.pack_into("<I",man_new,4,len(man_new))
print("manifest",len(man),"->",len(man_new),"1.1.6 v27/18")
bt=pl/"project3/build"
repl={"AndroidManifest.xml":bytes(man_new),
 "classes.dex":(bt/"v27/dexout/classes.dex").read_bytes(),
 "assets/definitions/locale/id/ch1.po":ch1.read_bytes(),
 "assets/definitions/translations/id.json":(bt/"v27-credit-translatedby/definitions/translations/id.json").read_bytes(),
 "assets/resources/nodes/paper_lily_demo/GalatScreen.tscn.converted.res":(bt/"v27-logo143/assets/resources/nodes/paper_lily_demo/GalatScreen.tscn.converted.res").read_bytes(),
 "assets/resources/nodes/paper_lily_demo/CreditsScreen2.tscn.converted.res":(bt/"v27-credits-portedby/assets/resources/nodes/paper_lily_demo/CreditsScreen2.tscn.converted.res").read_bytes(),
 "assets/definitions/inputprofile/_captions_keyboard.json":(bt/"v27-keyprompts/assets/definitions/inputprofile/_captions_keyboard.json").read_bytes()}
for f in sorted((bt/"v27-icon/res").rglob("*.png")):
 repl["res/"+str(f.relative_to(bt/"v27-icon/res"))]=f.read_bytes()
assert len([k for k in repl if k.startswith("res/")])==18
new={"assets/assets/img/ui/leef_port.png":(bt/"v27-credits-portedby/assets/assets/img/ui/leef_port.png").read_bytes(),
 "assets/assets/img/ui/leef_port.png.import":(bt/"v27-credits-portedby/assets/assets/img/ui/leef_port.png.import").read_bytes(),
 "assets/.import/leef_port.png-1c4873b47e993d149359bc6d9bc3c895.stex":pathlib.Path("/tmp/v27-import/.import/leef_port.png-1c4873b47e993d149359bc6d9bc3c895.stex").read_bytes()}
names=set(z.namelist())
assert set(repl)<=names, set(repl)-names
assert not set(new)&names
outp=bt/"PaperLily-1.1.6-v27-unsigned.apk"
out=zipfile.ZipFile(outp,"w",zipfile.ZIP_DEFLATED,compresslevel=1);changed=[]
for info in z.infolist():
 n=info.filename
 if n.startswith("META-INF/"): continue
 data=repl.get(n)
 if data is None: data=z.read(n)
 else: changed.append(n)
 if n=="resources.arsc":
  zi=zipfile.ZipInfo(n);zi.compress_type=zipfile.ZIP_STORED;zi.external_attr=info.external_attr;out.writestr(zi,data)
 else: out.writestr(n,data)
for n,data in new.items(): out.writestr(n,data)
out.close();z.close()
assert set(changed)==set(repl)
print("replaced",len(changed),"new",len(new),"unsigned",outp.stat().st_size)
