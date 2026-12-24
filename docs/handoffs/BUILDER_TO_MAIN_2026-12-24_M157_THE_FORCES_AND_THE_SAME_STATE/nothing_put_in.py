"""the turn alone, c = 1 (and c = the sign of the doublet's lift): what stands on every SU(2) and every turn, and do the anomalies vanish"""
import json,solve,numpy as np,os,gzip; from collections import Counter
def load(G): return json.load(open("fields_%s.json"%G)) if os.path.exists("fields_%s.json"%G) else json.load(gzip.open("fields_%s.json.gz"%G,"rt"))
tot=Counter()
for G in ("G2","F4","E6","E7","E8"):
    for p in load(G):
        F={tuple(l):ph for l,ph in p["fields"] if any(l)}; S={l:sum(solve.sg(solve.Fr(q,24)) for q in ph) for l,ph in F.items()}; st={l:s for l,s in S.items() if s}; wall={l for l,ph in F.items() if any(q in (0,12) for q in ph)}
        tot[(G,p["turn"],"stands" if st else "nothing")]+=1
        if st:
            L=np.array([l for l in st]); s=np.array([st[l] for l in st]); print(G,p["label"],p["turn"],"gauged dim",p["dim"],"rank",p["rank"],"S",Counter(s.tolist()),"charged walls",len(wall),"anomalies vanish",bool(np.all(solve.anomalies(L)@s==0)))
    print({k:v for k,v in tot.items() if k[0]==G})
