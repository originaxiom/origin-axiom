import json; from tiles import *
q=Big(16,"q16.pkl"); fam=B.families(); P=json.load(open("plan16.json")); rk=lambda b:int(len(fam[b[0]]["a"])*q.dims[b[1]]); done={(r["family"],r["number"]) for r in map(json.loads,open("control.jsonl"))}
def low(r,s=Z.FIRST): return [float(v) for v in lowest_tiled(Z.Problem(r,*Z.setting(len(r["a"]),s)))]
for f,i in sorted((tuple(b) for b in P["sample"] if rk(b)>160 and tuple(b) not in done),key=rk):
    t=time.time(); r=B.tensor(fam[f],q.irrep(i)); t1=time.time(); v=low(r); n=sum(x<Z.FLOOR for x in v)
    row={"family":f,"number":i,"rank":len(r["a"]),"singular values":v,"waves":n,"seconds":[round(t1-t,1),round(time.time()-t1,1)]}
    print(f,i,len(r["a"]),n,v[:2],row["seconds"],flush=True)
    if n: row["close"]={"turned":{str(x):low(B.turned(r,x)) for x in (-.04,-.02,.02,.04)}}; print(row["close"],flush=True)
    open("control.jsonl","a").write(json.dumps(row)+"\n")
print("finished")
