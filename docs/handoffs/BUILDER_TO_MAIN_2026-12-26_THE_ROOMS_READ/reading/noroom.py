import sys,re,subprocess,glob
sys.path.insert(0,"scripts/review"); sys.dont_write_bytecode=True
import documents as D
P=D.in_no_room(); rd=lambda f:open(f,errors="replace").read()
code={f:rd(f) for f in glob.glob("scripts/**/*.py",recursive=True)}; tests={f:rd(f) for f in glob.glob("tests/*.py")}
live={f:rd(f) for f in ["README.md","WORKING_RULES.md","GOVERNANCE.md","METHOD.md","GENESIS.md","docs/PRACTICES.md","docs/BANKING_PROTOCOL.md","docs/THE_PATH.md","docs/MAIN_GOAL.md","docs/THE_ARGUMENT.md","docs/TOTAL_INPUTS_SCOREBOARD.md","docs/seats/README.md","docs/progress/REVIEW_TEMPLATE.md","docs/THE_ROADMAP_2026-12-01.md","docs/INDEX.md"]}
for f in P:
    b=f.split("/")[-1]; t=rd(f); n=lambda d:sum(b in x for k,x in d.items() if not k.endswith(f))
    last=subprocess.run(["git","log","-1","--format=%as","--",f],capture_output=True,text=True).stdout.strip()
    title=next((l for l in t.split("\n") if l.startswith("#")),t.split("\n")[0]).lstrip("# ")[:88]
    print(last,"| s%d t%d l%d |"%(n(code),n(tests),n(live)),b,"|",title)
