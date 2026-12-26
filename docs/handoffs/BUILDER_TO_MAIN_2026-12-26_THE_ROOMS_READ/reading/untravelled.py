"""Corrections that stand beside an arc (an ADDENDUM file, or a dated correction in its FINDINGS) and that no row naming the arc has a later date than. A screen, by dates: it finds rows to look at, not faults."""
import re,glob,collections
D=re.compile(r"20\d\d-\d\d-\d\d"); W=re.compile(r"(?i)re-?scop|correct|retract|withdraw|narrow|false|refut|re-?grad|overstat|over-?reach|does not reproduce")
fix=collections.defaultdict(list)
for f in glob.glob("frontier/B*/*.md"):
    a=re.match(r"frontier/(B\d+)_",f)
    if not a or f.endswith(("CARD.md","EXPECTATIONS_HASHED.md")): continue
    t=open(f,errors="replace").read(); name=f.rsplit("/",1)[1]
    if "ADDENDUM" in name.upper():
        d=D.search(name) or D.search(t)
        if d and W.search(t[:1500]): fix[a.group(1)].append((d.group(0),name))
    elif name=="FINDINGS.md":
        for m in re.finditer(r"\[[^\]]{0,40}?(20\d\d-\d\d-\d\d)[^\]]{0,400}\]",t):
            if W.search(m.group(0)): fix[a.group(1)].append((m.group(1),"FINDINGS"))
for p in ("docs/LAW_MAP.md","docs/THEOREM_REGISTRY.md"):
    n=0; out=[]
    for i,l in enumerate(open(p).read().split("\n"),1):
        if not l.startswith("|"): continue
        head=re.findall(r"\b(B\d{2,4})\b",l)
        if not head: continue
        a=head[0]; n+=1
        late=max((d for d,_ in fix.get(a,[])),default=None)
        if late and max(D.findall(l),default="0")<late: out.append((i,a,late,[x for d,x in fix[a] if d==late][0]))
    add=[o for o in out if o[3]!="FINDINGS"]
    print(p,"rows with an arc:",n,"| to look at:",len(out),"| of these, a separate ADDENDUM:",len(add)); print("  ",[(i,a,d,x) for i,a,d,x in out])
