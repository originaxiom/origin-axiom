"""the control sample: python3 control16.py LOW HIGH JOBS : those of rank in (LOW, HIGH], not yet done, appended to control.jsonl"""
import json,os,multiprocessing as mp; import fastlow as X; from big import *; import zero_modes as Z
dense=Z._lowest
def low(h,count,vectors):
    if len(h)<1500: return dense(h,count,vectors)
    r=X.lowest(h.T,count,vectors=vectors); return (r[0]**2,r[1].conj()) if vectors else r**2
Z._lowest=low; Q=[]
def init(): Q.append(Big(16,"q16.pkl")); Z._FAMILIES.update(B.families()); Z._IRREPS={}
def job(b):
    f,i=b; t=time.time(); Z._IRREPS={i:Q[0].irrep(i)}; t1=time.time(); row=Z._count((f,i)); row["seconds"]=[round(t1-t,1),round(time.time()-t1,1)]
    if row["waves"]: row["close"]=Z._wave((f,i,row["waves"]))
    return row
if __name__=="__main__":
    lo,hi,n=map(int,sys.argv[1:4]); t=time.time(); q=Big(16,"q16.pkl"); fam=B.families(); P=json.load(open("plan16.json")); rk=lambda b:int(len(fam[b[0]]["a"])*q.dims[b[1]])
    done={(r["family"],r["number"]) for r in map(json.loads,open("control.jsonl"))} if os.path.exists("control.jsonl") else set()
    todo=[tuple(b) for b in P["sample"] if lo<rk(b)<=hi and tuple(b) not in done]; print(len(todo),"to do",flush=True); del q
    with mp.get_context("spawn").Pool(n,init) as p, open("control.jsonl","a") as out:
        for k,r in enumerate(p.imap_unordered(job,todo),1):
            out.write(json.dumps(r)+"\n"); out.flush()
            if r["waves"] or k%25==0: print("%4.0fs %d | %s %d rank %d waves %d %.1e %.2f %s"%(time.time()-t,k,r["family"],r["number"],r["rank"],r["waves"],*r["singular values"][:2],{x:"%.1e"%v[0] for x,v in r["close"]["turned"].items()} if r["waves"] else ""),r.get("close",{}).get("flows",""),flush=True)
    print("finished %.0fs"%(time.time()-t))
