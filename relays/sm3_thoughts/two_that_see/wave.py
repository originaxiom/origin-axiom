import sys, numpy as np
from scipy.special import hyp2f1
try:
    from scipy.special import sph_harm_y as sy; Yf=lambda m,l,ph,th: sy(l,m,th,ph)
except ImportError:
    from scipy.special import sph_harm as sh; Yf=lambda m,l,ph,th: sh(m,l,ph,th)
nm=sys.argv[1]; Lmax=int(sys.argv[2]); d=np.load(nm+".npz"); eta=np.diag([1.,-1,-1,-1])
G=[d['a'],d['b'],d['T']]; vol=float(d['vol'])
# centre: T's fixed point
w,v=np.linalg.eig(G[2]); i=np.argmin(abs(w-1)); p=v[:,i].real; p/=np.sqrt(p@eta@p); p*=np.sign(p[0])
def boost(p):
    B=np.eye(4); B[0,0]=p[0]; B[0,1:]=p[1:]; B[1:,0]=p[1:]; B[1:,1:]+=np.outer(p[1:],p[1:])/(1+p[0]); return B
B=boost(p); Bi=eta@B.T@eta; G=[Bi@g@B for g in G]; assert np.allclose(G[2],np.diag([1,-1,-1,-1]),atol=1e-7)
inv=lambda g: eta@g.T@eta
def clos(cut):
    els=[np.eye(4)]; gens=G+[inv(g) for g in G]; keys={}
    def key(g): return tuple(np.round(g.ravel(),4)+0.0)
    pool=list(gens); new=[np.eye(4)]; keys[key(new[0])]=new[0]
    big=max(cut,max(g[0,0] for g in gens)*1.01)
    # shorten generators first
    gs=list(gens)
    for _ in range(30):
        ch=False
        for i in range(len(gs)):
            for j in range(len(gs)):
                if i==j: continue
                for q in (gs[i]@gs[j],gs[j]@gs[i]):
                    if q[0,0]<gs[i][0,0]-1e-9 and not np.allclose(gs[i],inv(gs[j]),atol=1e-6): gs[i]=q; ch=True
        if not ch: break
    gs+= [inv(g) for g in gs]+[G[2]]
    while new:
        nx=[]
        for x in new:
            for g in gs:
                y=x@g
                if y[0,0]<cut:
                    k=key(y)
                    if k not in keys: keys[k]=y; nx.append(y)
        new=nx
        if len(keys)>60000: break
    return list(keys.values()),gs
els,gs=clos(40.); els=np.array(els); P=els[:,:,0]
P=np.unique(np.round(P[P[:,0]>1+1e-6],7),axis=0)
# Dirichlet radius in direction n: cosh r = p0 cosh r - p.n sinh r -> tanh r=(p0-1)/(p.n)
import os
nt,nph=int(os.environ.get('NT',48)),2*int(os.environ.get('NT',48)); x,wt=np.polynomial.legendre.leggauss(nt); ph=(np.arange(nph)+.5)*2*np.pi/nph
th=np.arccos(x); TH,PH=np.meshgrid(th,ph,indexing='ij'); W=np.repeat(wt[:,None],nph,1)*2*np.pi/nph
N=np.stack([np.sin(TH)*np.cos(PH),np.sin(TH)*np.sin(PH),np.cos(TH)],-1).reshape(-1,3); W=W.ravel()
def rad(N):
    q=N@P[:,1:].T; t=(P[:,0]-1)/np.where(q>1e-9,q,1e-9); return np.arctanh(np.minimum(t.min(1),1-1e-12)), t.argmin(1)
rd,face=rad(N); V=(W*(np.sinh(2*rd)/4-rd/2)).sum()
print(nm,"group elements",len(els),"radius",rd.max().round(4),"domain volume/2",(V/2).round(5),"expected",round(vol,5))
if abs(V/2-vol)>.05: sys.exit("domain wrong")
lm=[(l,m) for l in range(2,Lmax+1) for m in range(-l,l+1)]; rm=rd.max()*1.1
par=None
def Rl(l,r):
    s=np.sinh(r); s0=np.sinh(rm); f=lambda s: hyp2f1((l+3)/2,(l-1)/2,l+1.5,-s*s); return (s/s0)**l*f(s)/f(s0)
def basis(X,ls):
    """X on or near the cone: degree-one extension"""
    rho=np.sqrt(X[:,0]**2-(X[:,1:]**2).sum(1)); X=X/rho[:,None]; r=np.arccosh(np.maximum(X[:,0],1)); s=np.linalg.norm(X[:,1:],axis=1)+1e-300
    t=np.arccos(np.clip(X[:,3]/s,-1,1)); f=np.arctan2(X[:,2],X[:,1]); out=np.empty((len(X),len(ls)))
    R={l:Rl(l,r) for l in sorted({l for l,_ in ls})}
    for i,(l,m) in enumerate(ls):
        y=Yf(abs(m),l,f,t); out[:,i]=R[l]*(y.real if m>=0 else y.imag)*(1 if m==0 else np.sqrt(2))
    return out*rho[:,None]
