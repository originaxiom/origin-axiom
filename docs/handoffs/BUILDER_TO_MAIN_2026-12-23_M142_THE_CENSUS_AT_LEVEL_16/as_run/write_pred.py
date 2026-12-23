import json,sys; from big import *
q=Big(16,"q16.pkl"); P=json.load(open("plan16.json")); fam=B.families(); words=[w for w in json.load(open("words16.json")) if w]; K=np.concatenate([q.dims[:,None],q.character(slice(None),words)],1); assert len(np.unique(np.round(K,3)+0.,axis=0))==1040
def row(b):
    return dict(family=b[0],number=b[1],rank=int(len(fam[b[0]]["a"])*q.dims[b[1]]))
o=sum((pickle.load(open("signs_%d.pkl"%k,"rb"))[0] for k in range(3)),[]); names=list(fam); o.sort(key=lambda r:(r["rank"],names.index(r["family"]),r["number"]))
hit=[dict(row(b),walls=[round(x,6) for x in w]) for b,w in zip(P["hit"],P["walls"])]
d=dict(level=16,order=int(q.order),representations=len(q.dims),**{"characters are at the words":words,"characters":{str(i):[[round(float(z.real),6)+0.,round(float(z.imag),6)+0.] for z in K[i,1:]] for i in sorted({b[1] for b in P["hit"]+P["sample"]})},"kept by the mirror":[dict(family=r["family"],number=r["number"],rank=r["rank"],new=r["new"],signs=int(r["signs"]),lines=r["lines"],**{"at a wall":r["wall"]}) for r in o],"new with a sum of 2":hit,"control sample, in the order drawn":[row(b) for b in P["sample"]],"circles, turns in 48ths":P["circles"]})
import re; s=json.dumps(d,indent=1); s=re.sub(r"\[\s+(-?[\d.e-]+),\s+(-?[\d.e-]+)\s+\]",r"[\1, \2]",s); open(sys.argv[1],"w").write(s+"\n"); print(len(s))
