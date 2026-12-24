"""the left-over problems, exactly: (1) every assignment of hands S that the anomalies allow (a finite list, from the kernel), (2) for each, whether a position x gives it, by a linear programme over the faces, exact at the end"""
import json,sys,itertools,numpy as np,solve; from fractions import Fraction as Fr; from collections import Counter
def problems():
    U={}
    for G in ("F4","E7","E8"):
        for o in json.load(open("left_%s.json"%G)): U.setdefault((G,o[2],o[3],o[4]),[]).append((o[0],o[5]))
    return U
def load(k): return [(tuple(l),[(Fr(a),Fr(b),s) for a,b,s in st]) for l,st in json.loads(k)]
def allowed(H):
    L=np.array([h[0] for h in H]); n=len(H); dim,piv,rows=solve.exact_null(solve.anomalies(L)); free=[i for i in range(n) if i not in piv]; val=[sorted({S for *_,S in st}) for _,st in H]
    # choose the free coordinates one by one; a row is tested as soon as all its free coordinates are set
    last={r:max([free.index(c) for c in free if rows[r][c]],default=-1) for r in range(len(rows))}; out=[]
    def rec(i,v):
        for r in range(len(rows)):
            if last[r]==i-1:
                q=-sum(rows[r][c]*v[k] for k,c in enumerate(free[:i]) if rows[r][c])
                if q not in val[piv[r]]: return
        if i==len(free):
            S=[0]*n
            for k,c in enumerate(free): S[c]=v[k]
            for r in range(len(rows)): S[piv[r]]=int(-sum(rows[r][c]*S[c] for c in free if rows[r][c]))
            if any(S): out.append(S)
            return
        for a in val[free[i]]: rec(i+1,v+[a])
    rec(0,[]); return out,free
if __name__=="__main__":
    for (G,r,n,d),L in problems().items():
        for lab,k in (L if len(sys.argv)>1 else L[:1]):
            H=load(k); A,free=allowed(H); print(G,"rank",r,"fields",n,"kernel",d,"SU(2)s",len(L),lab,"| values of S:",dict(Counter(tuple(sorted({S for *_,S in st})) for _,st in H)),"| assignments the anomalies allow:",len(A),flush=True); json.dump([L[0][1],A],open("allowed_%s_%d_%d.json"%(G,r,n),"w"))
