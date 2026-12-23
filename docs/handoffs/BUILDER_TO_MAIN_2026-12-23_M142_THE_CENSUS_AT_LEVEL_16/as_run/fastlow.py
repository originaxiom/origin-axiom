"""the smallest singular values of a Problem by Cholesky and block inverse iteration, in place, for large ranks"""
from big import *
import zero_modes as Z, scipy.linalg as L
def lowest(h,count=6,block=12,steps=60,vectors=False):
    n=len(h); shift=1e-13; idx=np.arange(n)
    h=np.asfortranarray(h); assert h.flags.writeable; diag=h[idx,idx].copy(); h[idx,idx]+=shift
    c,info=L.lapack.zpotrf(h,lower=1,overwrite_a=1,clean=0)
    if info: raise ArithmeticError("not positive at %d"%info)
    rng=np.random.default_rng(3); x=np.linalg.qr(rng.normal(size=(n,block))+1j*rng.normal(size=(n,block)))[0]; old=None
    for k in range(steps):
        y,info=L.lapack.zpotrs(c,x,lower=1); m=x.conj().T@y; w,u=np.linalg.eigh((m+m.conj().T)/2); mu=1/w[::-1]-shift
        x=np.linalg.qr(y@u[:,::-1])[0]
        if old is not None and abs(mu[:count]-old[:count]).max()<1e-9*abs(mu[:count]).max()+1e-14: break
        old=mu
    y,_=L.lapack.zpotrs(c,x,lower=1); m=x.conj().T@y; w,u=np.linalg.eigh((m+m.conj().T)/2); mu=np.sqrt(np.maximum(1/w[::-1]-shift,0))
    return (mu[:count],x@u[:,::-1][:,:count]) if vectors else mu[:count]
def singular(r,count=6,s=Z.FIRST): return lowest(Z.Problem(r,*Z.setting(len(r["a"]),s)).gram(),count)
