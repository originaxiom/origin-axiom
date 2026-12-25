import subprocess,glob,re,hashlib,os,concurrent.futures as cf
g=lambda *a:subprocess.run(["git",*a],capture_output=True,text=True)
short=lambda f:re.sub(r"frontier/(B\d+)_[^/]*",r"\1",f)
texts=sorted(f for f in glob.glob("frontier/B*/verification/sealed/*") if os.path.isfile(f))
def one(f):
    h=hashlib.sha256(open(f,"rb").read()).hexdigest()
    c=g("log","--first-parent","--diff-filter=A","-m","--format=%H %ad","--date=format:%m-%d %H:%M","origin/main","--",f).stdout.split("\n")[-2]
    sha,day=c.split(" ",1)
    before=g("grep","-lF",h[:16],sha+"^","--","docs/POINT_REGISTER.md","docs/seats","docs/CAMPAIGN_STATUS.md","CHANGELOG.md","docs/HARVEST_LEDGER.md").stdout.split()
    same=[]
    return f,day,[b.split(":",1)[1] for b in before][:2],len(same)
with cf.ThreadPoolExecutor(4) as p: R=list(p.map(one,texts))
ok=[r for r in R if r[2]]; no=[r for r in R if not r[2]]
print(len(texts),"sealed texts; hash on main BEFORE the text:",len(ok),"| not:",len(no))
for f,d,b,s in no: print("  not before:",short(f),d,"| hash in the same commit elsewhere:",s)
# tables
bad=[];n=0
for t in glob.glob("frontier/B*/**/EXPECTATIONS_HASHED.md",recursive=True):
    a=re.match(r"frontier/[^/]+",t).group(0); T=open(t).read(); have={hashlib.sha256(open(x,"rb").read()).hexdigest():x for x in glob.glob(a+"/**/*",recursive=True) if os.path.isfile(x)}
    for h in set(re.findall(r"\b[0-9a-f]{64}\b",T)):
        n+=1
        if h not in have:
            line=[l for l in T.split("\n") if h in l][0]; bad.append((short(t),line[:150]))
print("hashes in the tables:",n,"| matching no file of the arc:",len(bad)); [print("  ",b) for b in bad]
