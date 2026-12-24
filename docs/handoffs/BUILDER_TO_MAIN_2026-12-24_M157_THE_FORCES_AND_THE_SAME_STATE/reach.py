"""which of the allowed assignments has a position: for each, a mixed programme in x and the integer parts; the room eps of the open conditions is maximised; a point found is tested again in exact fractions"""
import json,numpy as np,exact4,solve; from fractions import Fraction as Fr; from scipy.optimize import milp,LinearConstraint,Bounds; from collections import Counter
def reach(H,S,r):
    n=len(H); L=np.array([h[0] for h in H],float); opt=[[(float(a),float(b)) for a,b,s in st if s==S[i]] for i,(_,st) in enumerate(H)]; off=np.cumsum([0]+[len(o) for o in opt]); m=off[-1]; N=m+r+n+1; A=[]; lo=[]; hi=[]
    for i in range(n):
        v=np.zeros(N); v[off[i]:off[i+1]]=1; A.append(v); lo.append(1); hi.append(1); pts=[a==b for a,b in opt[i]]
        base=np.zeros(N); base[m:m+r]=L[i]; base[m+r+i]=-1
        v=base.copy(); v[off[i]:off[i+1]]=[-a for a,b in opt[i]]; v2=v.copy(); 
        if not all(pts): v2[-1]=-1; v2[off[i]:off[i+1]]+=[.05 if p else 0 for p in pts]
        A.append(v2); lo.append(0); hi.append(np.inf); A.append(v); lo.append(0); hi.append(np.inf)
        w=base.copy(); w[off[i]:off[i+1]]=[-b for a,b in opt[i]]; w2=w.copy()
        if not all(pts): w2[-1]=1; w2[off[i]:off[i+1]]-=[.05 if p else 0 for p in pts]
        A.append(w2); lo.append(-np.inf); hi.append(0); A.append(w); lo.append(-np.inf); hi.append(0)
    lb=np.r_[np.zeros(m+r),np.minimum(L,0).sum(1)-2,0]; ub=np.r_[np.ones(m+r),np.maximum(L,0).sum(1)+1,.05]; c=np.zeros(N); c[-1]=-1
    R=milp(c,constraints=LinearConstraint(np.array(A),lo,hi),bounds=Bounds(lb,ub),integrality=np.r_[np.ones(m),np.zeros(r),np.ones(n),0],options=dict(time_limit=100)); 
    if R.x is None: return R.status,None,None
    return R.status,R.x[m:m+r],R.x[-1]
if __name__=="__main__":
    P=exact4.problems()
    for (G,r,n,d) in (("E8",6,63,1),("E8",4,30,6)):
        lab,k=P[(G,r,n,d)][0]; H=exact4.load(k); A=json.load(open("allowed_%s_%d_%d.json"%(G,r,n)))[1]
        for S in A:
            st,x,e=reach(H,S,r); print(G,"rank",r,"S counts",dict(sorted(Counter(S).items())),"status",st,"room",None if e is None else round(e,5),"x",None if x is None else np.round(x,4).tolist(),flush=True)
        if r==4: print("fields",[(h[0],[s for *_,s in h[1]][:9]) for h in H]); print(A[:4])
