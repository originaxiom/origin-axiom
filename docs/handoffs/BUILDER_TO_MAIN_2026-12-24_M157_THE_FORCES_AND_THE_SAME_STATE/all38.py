import json,exact4,reach; from multiprocessing import Pool; from collections import Counter
J=[(key,lab,k) for key,L in exact4.problems().items() for lab,k in L]
def go(j):
    (G,r,n,d),lab,k=j; H=exact4.load(k); A,_=exact4.allowed(H); seen=set(); rooms=[]
    for S in A:
        m=tuple(-s for s in S)
        if m in seen: continue
        seen.add(tuple(S)); st,x,e=reach.reach(H,S,r); rooms.append((st,None if e is None else round(e,4)))
    ok=[z for z in rooms if z[1] and z[1]>1e-6]; return G,r,lab,len(A),len(ok),all(z[0]==0 for z in rooms),Counter(z[1] for z in rooms),sorted(Counter(map(abs,A[0])).items()) if ok else None
if __name__=="__main__":
    with Pool(4) as P:
        for o in P.imap_unordered(go,J): print(o,flush=True)
