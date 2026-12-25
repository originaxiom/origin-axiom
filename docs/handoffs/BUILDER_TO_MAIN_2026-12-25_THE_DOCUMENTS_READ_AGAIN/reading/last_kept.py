import re,glob,json,os,subprocess
g=lambda *a:subprocess.run(["git",*a],capture_output=True,text=True).stdout
num=lambda d:int(re.match(r"frontier/B(\d+)",d).group(1))
A=sorted((d for d in glob.glob("frontier/B*") if re.match(r"frontier/B\d+_",d)),key=num); rd=lambda p:open(p,errors="replace").read() if os.path.isfile(p) else ""
F={num(d):rd(d+"/FINDINGS.md") for d in A if num(d)>=1400}; V={}
for d in A:
    if num(d)>=1400:
        try: V[num(d)]=json.loads(rd(d+"/arc_verdict.json"))
        except Exception: V[num(d)]={}
last=lambda f:max([n for n in F if f(n)] or [0]); recent=[n for n in F if n>=2000]
def show(name,f,since=2000):
    pop=[n for n in F if n>=since]; k=[n for n in pop if f(n)]
    print(f"{name}: last B{last(f)}; since B{since}: {len(k)} of {len(pop)}")
neg=[n for n in F if n>=1919 and str(V[n].get('verdict','')).startswith("NEGATIVE")]
print("NEGATIVE arcs since the rule of 11-13:",len(neg),"| with a contemplation section:",[n for n in neg if re.search(r"(?im)^#+.*(contemplat|after the wall|what the wall)",F[n])],"| without:",[n for n in neg if not re.search(r"(?i)contemplat",F[n])][-12:])
print("NEGATIVE with a second computation named:",len([n for n in neg if re.search(r"(?i)second computation|independent",F[n])]),"of",len(neg))
show("FORCED/ADMITTED/CHOSEN label in the verdict file",lambda n:bool(re.search(r"\b(FORCED|ADMITTED)\b",json.dumps(V[n]))))
show("cited results named: which the claim rests on",lambda n:bool(re.search(r"(?i)rests on|leaned on|does not rest",F[n])))
show("a figure in the arc or a plate named",lambda n:bool(re.search(r"(?i)\bplate\b|\.png|\.svg|docs/figures",F[n])),2030)
show("closed-history arcs: a frame card named",lambda n:bool(re.search(r"(?i)frame card",F[n])),2053)
show("lifecycle field",lambda n:"lifecycle" in F[n].lower())
print("plates by date:",g("log","-6","--format=%ad","--date=short","origin/main","--","docs/figures/*/*.png","docs/figures/**/*.svg").split())
for name,pat in (("listening log",["docs/LISTENING_LOG.md","docs/LISTENING*.md"]),("look ledger",["docs/LOOK_LEDGER.md"]),("walls ledger",["docs/*WALL*"]),("framing ledger",["docs/FRAMING_LEDGER.md"]),("novelty ledger",["docs/NOVELTY*"]),("knowledge layer",["knowledge"]),("terminology",["TERMINOLOGY.md"]),("terms in short",["docs/THE_TERMS_IN_SHORT.md"]),("dossiers",["docs/dossiers"]),("identification ledger",["docs/IDENTIFICATION_LEDGER.md"]),("early record / archive",["docs/ARCHIVE.md"]),("hints/speculations",["docs/archive/speculations"]),("heard ledger",["docs/*HEARD*"]),("claims of the seats register",["docs/*CLAIMS_REGISTER*"]),("error ledger",["docs/ERROR_LEDGER.md"]),("falsifiers/what would count",["docs/WHAT_WOULD_COUNT.md"]),("review waiver",["docs/progress/REVIEW_WAIVER.md"]),("the programme in short",["docs/THE_PROGRAMME_IN_SHORT.md"]),("papers",["papers"]),("reproduce belt",["REPRODUCIBILITY.md"])):
    print(name.ljust(32),g("log","-1","--format=%ad %h %s","--date=short","origin/main","--",*pat).strip()[:110])
T=rd("TERMINOLOGY.md")+rd("docs/THE_TERMS_IN_SHORT.md")
print("terms used now, glossed?",{w:bool(re.search(w,T,re.I)) for w in ("closed history","half-turn","forms with a direction","strand","axis","own level","empty space","board")})
R=rd("docs/progress/REVIEWS.md"); b=re.split(r"(?m)^(?=#{1,2} Review \d+ )",R)
for k,p in (("codeberg / mirror","codeberg|mirror"),("slow lane","slow lane|OA_SLOW"),("law harvest","law[- ]harvest"),("leads read","leads"),("look ledger","look ledger|LOOK_LEDGER"),("retraction sweep","retraction"),("orphan/representation","representation"),("fresh clone","fresh[- ]clone"),("knowledge/glossary","TERMINOLOGY|glossed"),("GENESIS checked","GENESIS"),("seats' branches inventory","unmerged|branch inventory")):
    h=[int(re.match(r"#+ Review (\d+)",x).group(1)) for x in b[1:] if re.search(p,x,re.I)]; print("review:",k.ljust(28),"last in",max(h or [0]),"| of 88-100:",len({x for x in h if x>=88}))
