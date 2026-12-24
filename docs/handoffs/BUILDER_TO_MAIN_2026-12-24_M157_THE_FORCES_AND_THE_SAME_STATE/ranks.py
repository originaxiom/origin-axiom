"""the rank test alone, modulo a prime (a full rank there is a proof), and the problems it leaves, equal ones joined"""
import json,sys,numpy as np,solve; from collections import Counter
def rk(M,p=2147483629):
    M=np.array(M,dtype=object)%p; r=0; m,n=M.shape
    for c in range(n):
        k=next((i for i in range(r,m) if M[i,c]),None)
        if k is None: continue
        M[[r,k]]=M[[k,r]]; M[r]=M[r]*pow(int(M[r,c]),p-2,p)%p
        for i in range(r+1,m):
            if M[i,c]: M[i]=(M[i]-M[i,c]*M[r])%p
        r+=1
    return r
def go(p):
    H=solve.fold(p["fields"])
    if not H: return p["label"],p["turn"],p["rank"],0,"nothing",None
    d=len(H)-rk(solve.anomalies(np.array([h[0] for h in H]))); return p["label"],p["turn"],p["rank"],len(H),d,solve.key(H) if d else None
if __name__=="__main__":
    from multiprocessing import Pool
    for G in sys.argv[1:]:
        with Pool(4) as P: O=P.map(go,__import__("nothing_put_in").load(G),chunksize=2)
        print(G,"by turn: independent / left over / no field:",{t:(sum(o[4]==0 for o in O if o[1]==t),sum(o[4]!=0 and o[4]!="nothing" for o in O if o[1]==t),sum(o[4]=="nothing" for o in O if o[1]==t)) for t in sorted({o[1] for o in O})})
        L=[o for o in O if o[4] not in (0,"nothing")]; print("   left over: (turn, rank, fields, dimension of the kernel) x times:",sorted(Counter((o[1],o[2],o[3],o[4]) for o in L).items(),key=str)); json.dump(L,open("left_%s.json"%G,"w"))
