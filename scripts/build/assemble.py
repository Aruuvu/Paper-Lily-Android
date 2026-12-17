import zipfile, pathlib, os
pl = pathlib.Path.home()/"workspace/game-porting/paper-lily"
out_path = pl/"project3/build/PaperLilyBootTest-unsigned.apk"
src = zipfile.ZipFile(pl/"hello-world-android/build/HelloWorldAndroid.apk")
out = zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED, compresslevel=1)
added=set()
def add(name, data):
    if name in added: return
    added.add(name); out.writestr(name, data)
def add_file(name, path):
    if name in added: return
    added.add(name); out.write(path, name)
# shell (non-assets, non-META-INF), patched manifest/arsc
for i in src.infolist():
    n=i.filename
    if n.startswith("META-INF/") or n.startswith("assets/"): continue
    if n=="AndroidManifest.xml": add(n,(pl/"project3/build/build/AndroidManifest.xml").read_bytes())
    elif n=="resources.arsc": add(n,(pl/"project3/build/build/resources.arsc").read_bytes())
    else: add(n, src.read(n))
# _cl_ from hello
add("assets/_cl_", src.read("assets/_cl_"))
# Android BCL assemblies from hello (Debug folder = debug template runtime)
for i in src.infolist():
    n=i.filename
    if n.startswith("assets/.mono/assemblies/Debug/") and "HelloWorldAndroid" not in n:
        add(n, src.read(n))
exe = pl/"translation-id-test/exe_extract"
rel = exe/".mono/assemblies/Release"
for dll in ["Lacie Engine.dll","Karambolo.PO.dll","Newtonsoft.Json.dll"]:
    add_file(f"assets/.mono/assemblies/Debug/{dll}", rel/dll)
    add_file(f"assets/.mono/assemblies/Release/{dll}", rel/dll)
meta=(exe/".mono/metadata/scripts_metadata.release").read_bytes()
add("assets/.mono/metadata/scripts_metadata.debug", meta)
add("assets/.mono/metadata/scripts_metadata.release", meta)
# boot project files
for name in ["project.binary","Initializer.tscn.remap","Initializer.tscn.converted.res",
             "default_env.tres.remap","default_env.tres.converted.res",
             "icon.png","icon.png.import","splash.png","splash.png.import"]:
    add_file(f"assets/{name}", exe/name)
for root,dirs,files in os.walk(exe/".import"):
    for f in files: add_file(f"assets/.import/{f}", pathlib.Path(root)/f)
for root,dirs,files in os.walk(exe/"script"):
    for f in files:
        p=pathlib.Path(root)/f
        add_file("assets/"+str(p.relative_to(exe)), p)
# loose core + chapter (skip packer project.binary / logs)
for base in [pl/"project3/build/loose_core", pl/"extracted_ch100"]:
    for root,dirs,files in os.walk(base):
        for f in files:
            p=pathlib.Path(root)/f; relp=str(p.relative_to(base))
            if relp in ("project.binary","gdre_export.log"): continue
            add_file("assets/"+relp, p)
out.close()
print("entries",len(added),"size",out_path.stat().st_size)
