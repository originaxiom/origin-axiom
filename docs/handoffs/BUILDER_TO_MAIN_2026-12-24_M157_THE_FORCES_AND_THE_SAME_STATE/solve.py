"""is there a position x of c in the torus A for which some net matter stands and the linear and cubic anomalies vanish under all of A? S per weight is a step function of lambda(x); an integer programme, after the rank test"""
import json,sys,itertools,numpy as np,time; from fractions import Fraction as Fr; from scipy.optimize import milp,LinearConstraint,Bounds; from collections import Counter
def sg(q): q%=1; return 0 if q in (0,Fr(1,2)) else (1 if q<Fr(1,2) else -1)
def steps(ph):
    """the states of one field: (lo, hi, S), open intervals and, where lo = hi, points; equal neighbours joined"""
    b=sorted({(-Fr(p,24))%1 for p in ph}|{(Fr(1,2)-Fr(p,24))%1 for p in ph}); val=lambda t:sum(sg(t+Fr(p,24)) for p in ph); out=[]
    for i,x in enumerate(b):
        y=b[(i+1)%len(b)]+(1 if i+1==len(b) else 0); out.append((x,x,val(x))); out.append((x,y,val((x+y)/2)))
    return out
def fold(fields):
    F={}
    for lam,ph in fields:
        lam=tuple(lam)
        if any(lam): F[lam]=ph
    H=[]
    for lam in F:
        if lam>tuple(-a for a in lam):
            st=steps(F[lam]); n=tuple(-a for a in lam); assert n in F and all(S==-sum(sg(-((a+b)/2)+Fr(p,24)) for p in F[n]) for a,b,S in st)      # the conjugate field has the opposite hand
            if any(S for *_,S in st): H.append((lam,st))
    return H
def exact_null(M):
    from sympy import Matrix
    M=[[Fr(int(v)) for v in r] for r in M]; rows=[]; piv=[]
    n=len(M[0])
    for r in M:
        r=r[:]
        for p,q in zip(piv,rows):
            if r[p]: f=r[p]; r=[a-f*b for a,b in zip(r,q)]
        c=next((i for i,a in enumerate(r) if a),None)
        if c is None: continue
        f=r[c]; r=[a/f for a in r]; rows=[[a-q[c]*b for a,b in zip(q,r)] if q[c] else q for q in rows]; rows.append(r); piv.append(c)
    return n-len(rows),piv,rows
def anomalies(L):
    r=L.shape[1]; return np.array([L[:,i] for i in range(r)]+[L[:,i]*L[:,j]*L[:,k] for i in range(r) for j in range(i,r) for k in range(j,r)])
def solve(H,r,limit=60,ban=()):
    L=np.array([h[0] for h in H]); n=len(H); M=anomalies(L); dim,piv,rows=exact_null(M)
    if dim==0: return "rank",0,None
    off=[]; m=0
    for _,st in H: off.append(m); m+=len(st)
    zN,xN,nN,eN=m,r,n,1; N=zN+xN+nN+eN; A=[]; lo=[]; hi=[]
    def row(d,a,b): v=np.zeros(N); [v.__setitem__(k,v[k]+c) for k,c in d]; A.append(v); lo.append(a); hi.append(b)
    for i,(lam,st) in enumerate(H):
        row([(off[i]+s,1) for s in range(len(st))],1,1); lx=[(zN+k,float(lam[k])) for k in range(r)]+[(zN+xN+i,-1.)]
        row(lx+[(off[i]+s,-float(a)) for s,(a,b,_) in enumerate(st)]+[(off[i]+s,-1. if a!=b else 0) for s,(a,b,_) in enumerate(st)]+[(N-1,-1.)],-1.,np.inf)      # lam x - n >= lo + eps on open intervals ...
        A.pop(); lo.pop(); hi.pop()
        op=[(off[i]+s) for s,(a,b,_) in enumerate(st) if a!=b]; pt=[(off[i]+s) for s,(a,b,_) in enumerate(st) if a==b]
        row(lx+[(off[i]+s,-float(a)) for s,(a,b,_) in enumerate(st)]+[(k,-1.) for k in pt and []]+[(N-1,-1.)]+[(k,1.) for k in pt],0,np.inf); row(lx+[(off[i]+s,-float(b)) for s,(a,b,_) in enumerate(st)]+[(N-1,1.)]+[(k,-1.) for k in pt],-np.inf,0)
        row(lx+[(off[i]+s,-float(a)) for s,(a,b,_) in enumerate(st)],0,np.inf); row(lx+[(off[i]+s,-float(b)) for s,(a,b,_) in enumerate(st)],-np.inf,0)
    for rw in rows: row([(off[i]+s,float(rw[i])*S) for i,(_,st) in enumerate(H) for s,(*_,S) in enumerate(st) if S and rw[i]],0,0)
    row([(off[i]+s,abs(S)) for i,(_,st) in enumerate(H) for s,(*_,S) in enumerate(st)],1,np.inf)
    b=np.abs(L).sum(1); lb=np.r_[np.zeros(zN),np.zeros(r),np.minimum(L,0).sum(1)-2,0]; ub=np.r_[np.ones(zN),np.ones(r),np.maximum(L,0).sum(1)+1,.1]; c=np.zeros(N); c[-1]=-1
    integ=np.r_[np.ones(zN),np.zeros(r),np.ones(nN),0]; R=milp(c,constraints=LinearConstraint(np.array(A),lo,hi),bounds=Bounds(lb,ub),integrality=integ,options=dict(time_limit=limit,mip_rel_gap=.5))
    if R.status==2: return "none",dim,None
    if R.x is None: return "open",dim,R.message
    x=R.x[zN:zN+r]; S=[sum(st[s][2]*round(R.x[off[i]+s]) for s in range(len(st))) for i,(_,st) in enumerate(H)]; return ("found" if R.x[-1]>1e-6 else "edge"),dim,(x.tolist(),S,float(R.x[-1]))
def key(H): return json.dumps(sorted([l,[(str(a),str(b),s) for a,b,s in st]] for l,st in H))
def go(j):
    G,label,turn,r,fields=j; t=time.time(); H=fold(fields)
    if not H: return G,label,turn,r,0,"nothing",0,None,0
    try: a=solve(H,r)
    except Exception as z: a=("error",0,repr(z))
    return (G,label,turn,r,len(H))+a+(time.time()-t,)
if __name__=="__main__":
    from multiprocessing import Pool
    for G in sys.argv[2:]:
        J=[(p["G"],p["label"],p["turn"],p["rank"],p["fields"]) for p in __import__("nothing_put_in").load(G)]
        with Pool(int(sys.argv[1])) as P: out=P.map(go,J,chunksize=1)
        json.dump(out,open("solved_%s.json"%G,"w")); print(G,Counter((o[2],o[5]) for o in out))
        for o in out:
            if o[5] in("found","edge","open","error"): print("  ",o[:7],"%.0fs"%o[8],str(o[7])[:300])
