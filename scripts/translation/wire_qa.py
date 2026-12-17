#!/usr/bin/env python3
import pathlib, json, re, ast, collections, shutil, sys
BASE=pathlib.Path.home()/"workspace/game-porting/paper-lily/translation-full-id"
SRC=pathlib.Path.home()/"workspace/game-porting/paper-lily/translation-id-test/full_pack_src/definitions/locale/id"
def parse(path):
    entries=[];cur={'comments':[]};field=None
    def flush():
        nonlocal cur
        if 'msgid' in cur: entries.append(cur)
        cur={'comments':[]}
    for line in path.read_text(encoding='utf-8').splitlines():
        s=line.strip()
        if not s: flush();field=None;continue
        if s.startswith('#'): cur['comments'].append(s);continue
        m=re.match(r'(msgctxt|msgid_plural|msgid|msgstr(?:\[\d+\])?)\s+(".*")$',s)
        if m: field=m.group(1);cur[field]=ast.literal_eval(m.group(2));continue
        if s.startswith('"') and field: cur[field]=cur.get(field,'')+ast.literal_eval(s)
    flush();return entries
def esc(s): return json.dumps(s,ensure_ascii=False)
def main():
    trans={}  # file -> {index:str}
    for jf in sorted((BASE/'results').glob('batch*.json')):
        data=json.loads(jf.read_text(encoding='utf-8'))
        for fn,val in data.items():
            d=trans.setdefault(fn,{})
            if isinstance(val,list):
                for i,s in enumerate(val):
                    if i in d and d[i]!=s: print(f"CONFLICT {fn}#{i}")
                    d[i]=s
            else:
                for k,s in val.items():
                    i=int(k)
                    if i in d and d[i]!=s: print(f"CONFLICT {fn}#{i}")
                    d[i]=s
    staged=BASE/'staged/definitions/locale/id'; staged.mkdir(parents=True,exist_ok=True)
    (BASE/'staged/definitions/translations').mkdir(parents=True,exist_ok=True)
    shutil.copy(pathlib.Path.home()/"workspace/game-porting/paper-lily/project3/build/v25/definitions/translations/id.json", BASE/'staged/definitions/translations/id.json')
    total=missing=empty=identical=ph_bad=nl_bad=0; ident=[]; problems=[]
    PH=re.compile(r'\{[^{}]*\}|\[[a-z]+\]|</?[a-z]+>')
    for f in sorted(SRC.glob('*.po')):
        es=parse(f); out=[]; idx=-1
        for e in es:
            for c in e['comments']: out.append(c)
            if e.get('msgctxt'): out.append(f"msgctxt {esc(e['msgctxt'])}")
            out.append(f"msgid {esc(e['msgid'])}")
            if not e['msgid']:
                out.append(f"msgstr {esc(e.get('msgstr',''))}"); out.append(""); continue
            idx+=1; total+=1
            s=trans.get(f.name,{}).get(idx)
            if s is None: missing+=1; problems.append(f"MISSING {f.name}#{idx} {e['msgid'][:60]!r}"); s=e.get('msgstr','')
            if not str(s).strip(): empty+=1; problems.append(f"EMPTY {f.name}#{idx}")
            if s==e['msgid']: identical+=1; ident.append((f.name,idx,e['msgid']))
            if sorted(PH.findall(e['msgid']))!=sorted(PH.findall(str(s))):
                ph_bad+=1; problems.append(f"PLACEHOLDER {f.name}#{idx} EN={e['msgid']!r} ID={s!r}")
            if e['msgid'].count('\n')!=str(s).count('\n'):
                nl_bad+=1; problems.append(f"NEWLINE {f.name}#{idx} EN={e['msgid']!r} ID={s!r}")
            out.append(f"msgstr {esc(str(s))}"); out.append("")
        (staged/f.name).write_text("\n".join(out),encoding='utf-8')
    # reparse staged
    rt=sum(1 for f in staged.glob('*.po') for e in parse(f) if e.get('msgid'))
    print(f"total={total} reparsed={rt} missing={missing} empty={empty} identical={identical} placeholder_bad={ph_bad} newline_bad={nl_bad}")
    (BASE/'qa_problems.txt').write_text("\n".join(problems),encoding='utf-8')
    (BASE/'qa_identical.txt').write_text("\n".join(f"{a}#{b} {c!r}" for a,b,c in ident),encoding='utf-8')
    print("\n".join(problems[:50]))
if __name__=='__main__': main()
