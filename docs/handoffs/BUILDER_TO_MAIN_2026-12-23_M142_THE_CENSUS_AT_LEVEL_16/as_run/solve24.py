import json,multiprocessing as mp; from big import *; import zero_modes as Z
def job(b):
    f,i=b; row=Z._count((f,i)); row["close"]=Z._wave((f,i,row["waves"])) if row["waves"] else {"turned":{str(x):[float(v) for v in Z.singular(B.turned(Z._bundle(f,i),x),2)] for x in (-.04,-.02,.02,.04)}}; return row
def init(r): Z._IRREPS=r; Z._FAMILIES.update(B.families())
if __name__=="__main__":
    t=time.time(); reps={}
    for k in range(3): reps.update({i:v[0] for i,v in pickle.load(open("signs_%d.pkl"%k,"rb"))[1].items()})
    P=json.load(open("plan16.json")); hit=[tuple(b) for b in P["hit"]]; reps={i:reps[i] for _,i in hit}; rows=[]
    with mp.get_context("spawn").Pool(4,init,(reps,)) as p:
        for r in p.imap(job,hit):
            c=r["close"]; w=c.get("at the walls",{}); rows.append(r)
            print("%-3s %4d rank %2d waves %d | %.1e next %.2f | second %s | turned max %.1e | flow %s | inside %s outside %s"%(r["family"],r["number"],r["rank"],r["waves"],*r["singular values"][:2],"%.1e"%c["second setting"][0] if "second setting" in c else "-",max(v[0] for v in c["turned"].values()),["%.1e"%x for x in c.get("flows",[])] or c.get("flows refused"),["%.1e"%s["inside"] for s in w.values()],["%.2f"%s["outside"] for s in w.values()]),flush=True)
    json.dump(rows,open("hit16.json","w"),indent=1); print("held",sum(r["waves"]%2==1 and all(v[0]<Z.FLOOR for v in r["close"]["turned"].values()) for r in rows),"of",len(rows),"%.0fs"%(time.time()-t))
