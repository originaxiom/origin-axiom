import json,random,math; from big import *; from collections import Counter
q=Big(16,"q16.pkl"); fam=B.families(); old=set(q.old(8)); o=sum((pickle.load(open("signs_%d.pkl"%k,"rb"))[0] for k in range(3)),[]); reps={}
for k in range(3): reps.update(pickle.load(open("signs_%d.pkl"%k,"rb"))[1])
sg={(r["family"],r["number"]):r for r in o}; hit=[b for b,r in sg.items() if r["signs"]==2 and r["new"]]; names=list(fam); rk=lambda b:int(len(fam[b[0]]["a"])*q.dims[b[1]])
key=lambda b:(rk(b),names.index(b[0]),b[1]); hit.sort(key=key)
print("walls of the 24 (nearest below, above):")
W={b:B.walls(B.tensor(fam[b[0]],reps[b[1]][0])) for b in hit}
print(Counter(tuple(round(v,6) for v in w) if w else None for w in W.values()))
C=B.circles(q,fam,hit+[b for b,r in sg.items() if r["signs"]==2 and not r["new"]]); print("circles",len(C))
for c in C: print(" rank",rk(next(iter(c))),"members",len(c),"| 2s: new",sum(b in hit for b in c),"old",sum(b in sg and sg[b]["signs"]==2 and not sg[b]["new"] for b in c),"| not kept",sum(b not in sg for b in c),"| turns/48:",sorted({t for v in c.values() for t in v}))
allnew=sorted(((f,i) for f in names for i in range(len(q.dims)) if i not in old),key=key); rest=[b for b in allnew if b not in set(hit)]
n=math.ceil(len(rest)/20); sample=random.Random(20261223).sample(rest,n); print("new",len(allnew),"others",len(rest),"sample",n,"ranks",sorted(Counter(rk(b) for b in sample).items()))
print("ranks of all new",sorted(Counter(rk(b) for b in allnew).items())); json.dump(dict(hit=hit,sample=sample,walls=[W[b] for b in hit],circles=[[[b[0],int(b[1]),t] for b,t in c.items()] for c in C]),open("plan16.json","w"),default=int)
