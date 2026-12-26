import glob,re,subprocess,sys,collections
sys.path.insert(0,"scripts/review"); sys.dont_write_bytecode=True
import documents as D
rooms={d:r for r,ds in D.ROOMS.items() for d in ds}
files=[f for f in subprocess.run(["git","ls-files","*.md","docs/*.md"],capture_output=True,text=True).stdout.split() if f.count("/")==0 or re.fullmatch(r"docs/[^/]+\.md",f)]
import os; files=sorted(f for f in set(files)|set(rooms) if os.path.isfile(f)); kind={}
for f in files:
    head="\n".join(open(f,errors="replace").read().split("\n")[:14]); 
    if re.search(r"(?i)generated (by|view|from)|do not (hand-)?edit|never hand-edit",head): k="GENERATED"
    elif re.search(r"(?i)superseded|retired|frozen|historical|archived|snapshot|closed on|completed? on",head): k="RECORD, says so"
    elif f in rooms: k="LIVING (in a room)"
    else: k="?"
    last=subprocess.run(["git","log","-1","--format=%as","--",f],capture_output=True,text=True).stdout.strip()
    cited=0; kind[f]=(k,last)
C=collections.Counter(k for k,_ in kind.values()); print(len(files),dict(C))
q=[(l,f) for f,(k,l) in kind.items() if k=="?"]
print("unsorted by month of last change:",dict(sorted(collections.Counter(l[:7] for l,_ in q).items())))
print("dated name (YYYY-MM):",sum(bool(re.search(r"20\d\d-\d\d",f)) for _,f in q))
for l,f in sorted(q,reverse=True): print(l,f)
