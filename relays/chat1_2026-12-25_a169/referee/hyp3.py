import sys,time,numpy as np,hyp
from hyp import *
from hyp2 import words,D0
ETA=np.diag([1.,-1,-1,-1]); INV=lambda g:np.diag([-1.,1,1,1])@g.T@np.diag([-1.,1,1,1])
def small(A,B,rounds=6,keep=70):
    S={}
    def add(g):
        if g[0,0]>1+1e-6:
            for h in (g,INV(g),ETA@g@ETA,ETA@INV(g)@ETA): S.setdefault(tuple(np.round(h[:,0],3))+tuple(np.round(h[0,1:],3)),h)
    for g in words(A,B,5): add(g)
    last=None
    for _ in range(rounds):
        L=sorted(S.values(),key=lambda g:g[0,0])[:keep]
        for g in L:
            for h in L: 
                m=g@h
                if m[0,0]<L[-1][0,0]*3: add(m)
        rr,i,GG=boundary(list(S.values()),D0)
        if last is not None and abs(rr.max()-last)<1e-9 and rr.max()<4: break
        last=rr.max()
    return list(S.values()),rr.max(),[GG[j] for j in set(i)]
def find3(word,seed=0,tmax=60,**k):
    rng=np.random.default_rng(seed); t0=time.time(); n=0; tried=set()
    while time.time()-t0<tmax:
        s=[(1,1),(1,-1),(-1,1),(-1,-1)][n%4]; n+=1
        try: r=least_squares(res,rng.normal(size=16)*rng.uniform(.3,1.),args=(word,s),method='trf',max_nfev=60)
        except Exception: continue
        if r.cost>1e-18: continue
        r=least_squares(res,r.x,args=(word,s),method='trf',xtol=1e-15,ftol=1e-15,gtol=1e-15)
        X,Y=unpack(r.x); A,B=lor(X),lor(Y)
        kk=(round(A[0,0],3),round(B[0,0],3))
        if kk in tried or np.linalg.norm(A@B-B@A)<1e-3: continue
        tried.add(kk)
        al=words(A,B,6); d=np.array([g[0,0] for g in al]); ne=np.array([np.linalg.norm(g-np.eye(4)) for g in al])
        if d[ne>1e-3].min()<1.06: continue
        S,R,F=small(A,B)
        if R>3 or min(g[0,0] for g in S)<1.03: continue
        return X,Y,A,B,[np.eye(4)]+F,(n,min(g[0,0] for g in S))
    return None
hyp.find=find3
def group3(gens,Dmax,cap=20000):
    gs={tuple(np.round(g.ravel(),3)):g for g in gens if g[0,0]>1+1e-6}; gs=sorted(gs.values(),key=lambda g:g[0,0])[:60]
    gs=gs+[INV(g) for g in gs]; lim=np.cosh(Dmax); E=np.eye(4); seen={tuple(np.round(E[:,0],3)):E}; fr=[E]
    while fr:
        nw=[]
        for G in fr:
            for g in gs:
                H=G@g
                if H[0,0]<lim*1.6:
                    k=tuple(np.round(H[:,0]+1e-9,3))
                    if k not in seen:
                        seen[k]=H; nw.append(H)
                        if len(seen)>cap: return None
        fr=nw
    return list(seen.values())
hyp.group=group3
if __name__=='__main__':
    L=int(sys.argv[1])
    for w in sys.argv[2:]:
        try: hyp.full(w,Lmax=L,tmax=80,nb=900)
        except Exception as e: print(w,'error',repr(e),flush=True)
