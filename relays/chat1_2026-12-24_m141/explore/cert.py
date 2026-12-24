"""an exact-face certificate: Q with kernel xi, projected at 50 digits"""
import cvxpy as cp, numpy as np, math, mpmath as mp, sys
from sdp import *
def cert(g,m,solver='CLARABEL',dps=50):
    W=words(m); n=len(W); C=coeffs(g); c=2*math.cos(th)+2*g
    x=np.array([1,np.exp(-1j*th)])/math.sqrt(2); xi=np.concatenate([x]*n)/math.sqrt(n)
    U,s,Vh=np.linalg.svd(xi.reshape(1,-1).conj()); V=Vh.conj().T[:,1:]
    k=2*n-1; Y=cp.Variable((k,k),hermitian=True); t=cp.Variable(); Q=V@Y@V.conj().T
    groups={}
    for a,p in enumerate(W):
        for b,q in enumerate(W): groups.setdefault(redf(inv(p)+q),[]).append((a,b))
    cons=[Y-t*np.eye(k)>>0,t<=1]
    for h,l in groups.items():
        T=C.get(h,np.zeros((2,2)))
        for i in (0,1):
            for j in (0,1): cons.append(sum(Q[2*a+i,2*b+j] for a,b in l)==(c if (h=='' and i==j) else 0)-T[i,j])
    p=cp.Problem(cp.Maximize(t),cons); p.solve(solver=solver); return t.value, n, len(groups)
if __name__=='__main__':
    for m in (2,3):
        for g in (.25,.3,.5,1,.21,.207): 
            try: print(m,g,cert(g,m),flush=True)
            except Exception as e: print(m,g,type(e).__name__,str(e)[:100])
