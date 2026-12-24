"""second method for the rank-4 case: the hands at every point of a fine grid and at random points, in integers; does any of them pass the anomalies with something standing?"""
import json,numpy as np,exact4,solve,sys
P=exact4.problems(); L=P[("E8",4,30,6)]
def run(lab,k,N,rnd):
    H=exact4.load(k); lam=np.array([h[0] for h in H]); M=solve.anomalies(lam).astype(float); val=[]
    for _,st in H: f=lambda t,st=st: next(s for a,b,s in st if (a==b and t%1==a) or (a<b and (a<t%1<b or a<t%1+1<b))); val.append(np.array([f(solve.Fr(i,2*N)) for i in range(2*N)]))
    bad=0; tot=0; g=np.arange(N)
    for a in range(N):
        X=np.stack(np.meshgrid([a],g,g,g,indexing="ij"),-1).reshape(-1,4)*2
        if rnd: X=np.random.default_rng(a).integers(0,2*N,size=(len(X)//4,4))
        T=(X@lam.T)%(2*N); S=np.stack([val[i][T[:,i]] for i in range(len(H))],1); ok=(np.abs(S@M.T).max(1)<1e-9)&(np.abs(S).sum(1)>0); bad+=ok.sum(); tot+=len(X)
    return bad,tot
print("grid of 48ths:",run(*L[0],48,0)); print("random on 1/5040:",run(*L[0],2520,1) if 0 else run(*L[0],60,1))
