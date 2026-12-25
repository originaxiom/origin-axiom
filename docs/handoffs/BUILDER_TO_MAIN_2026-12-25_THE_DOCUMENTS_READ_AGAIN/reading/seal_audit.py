import subprocess,glob,re,hashlib,collections,os
g=lambda *a:subprocess.run(["git",*a],capture_output=True,text=True).stdout
files=sorted(set(glob.glob("frontier/B*/**/CARD.md",recursive=True)+glob.glob("frontier/B*/**/EXPECTATIONS*",recursive=True)+[f for f in glob.glob("frontier/B*/verification/sealed/*") if os.path.isfile(f)]))
files=[f for f in files if int(re.match(r"frontier/B(\d+)",f).group(1))>=1842]
log=collections.defaultdict(list); c=None
for l in g("log","--first-parent","--no-renames","-m","--name-status","--format=@%h %ad","--date=format:%m-%d %H:%M","origin/main","--","frontier").split("\n"):
    if l.startswith("@"): c=l[1:]
    elif "\t" in l:
        s,p=l.split("\t",1)
        log[p].append((c,s))
text="".join(open(p,errors="replace").read() for p in ("docs/POINT_REGISTER.md","docs/SEAL_LEDGER.md","docs/HARVEST_LEDGER.md","docs/progress/REVIEWS.md"))
kinds=collections.Counter(); changed=[]; nomatch=[]
for f in files:
    k="card" if f.endswith("CARD.md") else "sealed" if "/sealed/" in f else "expectations"; kinds[k]+=1
    h=log.get(f,[])
    mods=[x for x in h if x[1]!="A"]
    if mods: changed.append((k,f,[(x[0],x[1]) for x in h[::-1]]))
    if k=="sealed":
        sha=hashlib.sha256(open(f,"rb").read()).hexdigest(); page=open(glob.glob(f.split("/verification")[0]+"/FINDINGS.md")[0],errors="replace").read()
        if sha[:16] not in text and sha[:16] not in page and not any(sha[:16] in open(t,errors="replace").read() for t in glob.glob(f.split("/verification")[0]+"/verification/test_*.py")): nomatch.append(f)
print(dict(kinds)); print("changed after their first commit:",len(changed))
for k,f,h in changed: print(" ",k,re.sub(r"(B\d+)_[^/]*",r"\1",f),h)
print("sealed texts whose SHA-256 stands nowhere in the register, ledgers, page or lock:",len(nomatch)); [print("  ",re.sub(r"(B\d+)_[^/]*",r"\1",f)) for f in nomatch]
