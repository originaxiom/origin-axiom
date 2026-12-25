import numpy as np, sys, time, hyp
from hyp import *
def words(A,B,n):
    g=[A,np.linalg.inv(A),B,np.linalg.inv(B)]; cur=[(i,g[i]) for i in range(4)]; al=[x for _,x in cur]
    for _ in range(n-1):
        cur=[(j,G@g[j]) for i,G in cur for j in range(4) if j!=i^1]; al+=[x for _,x in cur]
    return al
rng0=np.random.default_rng(3); D0=rng0.normal(size=(300,3)); D0/=np.linalg.norm(D0,axis=1)[:,None]
def find2(word,seed=0,tmax=60):
    rng=np.random.default_rng(seed); t0=time.time(); sols={}
    n=0
    while time.time()-t0<tmax:
        s=[(1,1),(1,-1),(-1,1),(-1,-1)][n%4]; n+=1
        try: r=least_squares(res,rng.normal(size=16)*rng.uniform(.4,1.),args=(word,s),method='trf',max_nfev=80)
        except Exception: continue
        if r.cost>1e-20: continue
        A,B=map(lor,unpack(r.x)); k=(round(A[0,0],3),round(B[0,0],3),round((A@B)[0,0],3))
        if k in sols or np.linalg.norm(A@B-B@A)<1e-3: continue
        al=words(A,B,6); d=np.array([g[0,0] for g in al])
        if np.any((d<1.02)&(np.array([np.linalg.norm(g-np.eye(4)) for g in al])>1e-3)): sols[k]=None; continue
        G=[g for g in al if g[0,0]>1.001]
        rr,i,GG=boundary(G,D0); 
        if rr.max()>3.5: sols[k]=None; continue
        faces=[GG[j] for j in set(i)]
        G=group(faces,max(2.2,1.0),cap=4000)
        if G is None: sols[k]=None; continue
        rr,i,GG=boundary(G,D0); vol=np.mean(np.sinh(2*rr)-2*rr)*np.pi
        if min(g[0,0] for g in G if g[0,0]>1+1e-9)<1.02: sols[k]=None; continue
        sols[k]=(vol,A,B,[GG[j] for j in set(i)],rr.max())
        # accept the first with a closed small domain
        return unpack(r.x)+(faces[0],None,G,(n,rr.max())),faces
    return None
_f=[None]
def patched(word,seed=0,tmax=60,**k):
    r=find2(word,seed,tmax)
    if r is None: return None
    (X,Y,_,_,G,info),faces=r; return X,Y,lor(X),lor(Y),G,info
hyp.find=patched
# BFS from faces only: replace the group closing in full by using small elements
_old=hyp.group
def g2(gens,Dmax,cap=20000):
    gs=sorted(gens,key=lambda g:g[0,0]); 
    c=[g for g in gs if g[0,0]<np.cosh(3.6)]
    return _old(c if len(c)>2 else gs,Dmax,cap)
hyp.group=g2
if __name__=='__main__':
    L=int(sys.argv[1])
    for w in sys.argv[2:]:
        try: hyp.full(w,Lmax=L,tmax=70)
        except Exception as e: print(w,'error',e,flush=True)
