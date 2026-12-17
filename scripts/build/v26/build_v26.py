import zipfile,pathlib,struct,hashlib,re,ast,json
pl=pathlib.Path.home()/"workspace/game-porting/paper-lily"
staged=pl/"translation-full-id/staged"
# QA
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
po=sorted((staged/"definitions/locale/id").glob("*.po")); assert len(po)==143,len(po)
total=empty=ph=0; PH=re.compile(r'\{[^{}]*\}|\[[a-z]+\]|</?[a-z]+>|\$\{[^}]+\}')
for f in po:
 for e in parse(f):
  if not e.get('msgid'): continue
  total+=1; s=e.get('msgstr','')
  if not s.strip(): empty+=1
  if sorted(PH.findall(e['msgid']))!=sorted(PH.findall(s)): ph+=1
print(f"QA po=143 entries={total} empty={empty} placeholder_bad={ph}")
assert total==8872 and empty==0 and ph==0
seven=["Diam kau. Habis kau, bajingan.","(Kena kau... aku memang nggak berteman.)","Minggat, Kat. Siniin itu!","...Sial. Itu tadi lumayan metal.","Kok... Kenapa kamu nggak pergi saja...","Gila, ini kejadian paling kocak minggu ini.","Jangan pedulikan Saki. Aslinya dia nggak sebrengsek itu, cuma pura-pura."]
txt="".join(f.read_text() for f in po)
for s in seven: assert txt.count(s)==1,s
idj=json.loads((staged/"definitions/translations/id.json").read_text())
assert idj["Credit"]=="GALAT143" and idj["Name"]=="Bahasa Indonesia - by GALAT143"
# baseline diff: only 4 files differ (controls protected)
base=zipfile.ZipFile(pl/"stage4_5-baseline/paper-lily-id-baseline-2026-12-16.zip")
diff=[]
for n in base.namelist():
 p=staged/n
 if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest()!=hashlib.sha256(base.read(n)).hexdigest(): diff.append(n)
print("baseline diff files:",diff); assert len(diff)==4
galat=(pl/"project3/build/v26/assets/resources/nodes/paper_lily_demo/GalatScreen.tscn.converted.res").read_bytes()
print("galat124",len(galat),hashlib.sha256(galat).hexdigest())
assert hashlib.sha256(galat).hexdigest()=="fe229ee6d70ab41be131087422d92443c05fd15e26c1c8e98963e6c2af33c275"
z=zipfile.ZipFile(pl/"project3/build/PaperLily-v2.5.apk")
man=bytearray(z.read("AndroidManifest.xml"))
o="2.5".encode('utf-16-le'); assert man.count(o)==1
i=man.find(o); man[i:i+len(o)]="2.6".encode('utf-16-le')
sp=8;_,hs,_=struct.unpack_from("<HHI",man,sp);count=struct.unpack_from("<I",man,sp+8)[0];ss=struct.unpack_from("<I",man,sp+20)[0]
offs=[struct.unpack_from("<I",man,sp+hs+4*k)[0] for k in range(count)]
def gs(k):
 p=sp+ss+offs[k];l=struct.unpack_from("<H",man,p)[0];p+=2
 if l&0x8000: l=((l&0x7fff)<<16)|struct.unpack_from("<H",man,p)[0];p+=2
 return man[p:p+2*l].decode('utf-16-le')
strings=[gs(k) for k in range(count)]; assert "id.galatpro.paperlily" in strings and "2.6" in strings
vc=[k for k in range(count) if strings[k]=="versionCode"];done=False
for k in range(len(man)-20):
 nidx,_=struct.unpack_from("<II",man,k)
 if nidx in vc:
  size,_,typ,data=struct.unpack_from("<HBBI",man,k+8)
  if size==8 and typ==0x10 and data==16: struct.pack_into("<I",man,k+12,17);done=True;break
assert done; print("manifest 2.6/17")
repl={"AndroidManifest.xml":bytes(man),"assets/definitions/translations/id.json":(staged/"definitions/translations/id.json").read_bytes(),"assets/resources/nodes/paper_lily_demo/GalatScreen.tscn.converted.res":galat}
for f in po: repl[f"assets/definitions/locale/id/{f.name}"]=f.read_bytes()
outp=pl/"project3/build/PaperLily-v2.6-unsigned.apk"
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
out.close();z.close()
assert set(changed)==set(repl), (len(changed),len(repl))
print("changed entries",len(changed),"unsigned",outp.stat().st_size)
