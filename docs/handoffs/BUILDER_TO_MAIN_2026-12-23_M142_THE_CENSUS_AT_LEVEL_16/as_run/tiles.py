"""the Gram matrix of a large bundle as its lower tiles only, one per pair of groups of cusp lines, and a Cholesky on the tiles: half the
memory of the full matrix, for rank 320 and 480"""
from fastlow import *
def tiles(p,group=16):
    pt,here,there,p.back,seen=p.p,[],[],[],{}
    for k in p.k:
        key=tuple(np.round(k,7))
        if key not in seen:
            a=p._modes(pt.z,np.full(len(pt.z),pt.height),k); back=np.linalg.inv(np.linalg.qr(a,mode="r"))
            tu=np.einsum("pst,ptk->psk",pt.us,a.reshape(len(pt.z),2,len(k))).reshape(a.shape); seen[key]=(tu@back,p._modes(pt.zs,pt.ts,k)@back,back)
        for l,m in zip((here,there,p.back),seen[key]): l.append(m)
    cuts=list(range(0,p.d,group))+[p.d]; o=p.off; T={}
    for A in range(len(cuts)-1):
        for C in range(A+1):
            t=np.zeros((o[cuts[A+1]]-o[cuts[A]],o[cuts[C+1]]-o[cuts[C]]),complex,order="F")
            for i in range(cuts[A],cuts[A+1]):
                for j in range(cuts[C],cuts[C+1]):
                    s=(slice(o[i]-o[cuts[A]],o[i+1]-o[cuts[A]]),slice(o[j]-o[cuts[C]],o[j+1]-o[cuts[C]]))
                    if i==j: t[s]+=there[i].conj().T@there[i]+np.eye(len(p.k[i]))
                    e=np.repeat(p.e[:,i,j],2); f=np.repeat(p.e[:,j,i],2)
                    if abs(e).max()>1e-13: t[s]-=(there[i].conj().T*e)@here[j]
                    if abs(f).max()>1e-13: t[s]-=((there[j].conj().T*f)@here[i]).conj().T
            T[A,C]=t
    return T,[o[c] for c in cuts]
def factor(T,m,shift=1e-13):
    for k in range(m):
        d=T[k,k]; d[np.arange(len(d)),np.arange(len(d))]+=shift; T[k,k]=L.cholesky(d,lower=True,overwrite_a=True,check_finite=False)
        for i in range(k+1,m): T[i,k]=L.blas.ztrsm(1.0,T[k,k],T[i,k],side=1,lower=1,trans_a=2,overwrite_b=1)
        for i in range(k+1,m):
            for j in range(k+1,i+1): T[i,j]=L.blas.zgemm(-1.0,T[i,k],T[j,k],1.0,T[i,j],trans_b=2,overwrite_c=1)
def solve(T,m,x):
    x=[y.copy() for y in x]
    for k in range(m):
        x[k]=L.solve_triangular(T[k,k],x[k],lower=True,check_finite=False)
        for i in range(k+1,m): x[i]-=T[i,k]@x[k]
    for k in reversed(range(m)):
        for i in range(k+1,m): x[k]-=T[i,k].conj().T@x[i]
        x[k]=L.solve_triangular(T[k,k],x[k],lower=True,trans="C",check_finite=False)
    return x
def lowest_tiled(p,count=6,block=12,steps=60,shift=1e-13):
    T,o=tiles(p); m=len(o)-1; factor(T,m,shift); n=o[-1]; rng=np.random.default_rng(3); x=np.linalg.qr(rng.normal(size=(n,block))+1j*rng.normal(size=(n,block)))[0]; old=None
    for _ in range(steps):
        y=np.concatenate(solve(T,m,[x[o[k]:o[k+1]] for k in range(m)])); g=x.conj().T@y; w,u=np.linalg.eigh((g+g.conj().T)/2); mu=1/w[::-1]-shift
        x=np.linalg.qr(y@u[:,::-1])[0]
        if old is not None and abs(mu[:count]-old[:count]).max()<1e-9*abs(mu[:count]).max()+1e-14: break
        old=mu
    return np.sqrt(np.maximum(mu[:count],0))
if __name__=="__main__":
    q=Big(8); fam=B.families()
    for f,i in (("1",163),("3",163),("3",150),("2",98)):
        r=B.tensor(fam[f],q.irrep(i)); p=Z.Problem(r,*Z.setting(len(r["a"]))); t=time.time(); v=lowest_tiled(p); t1=time.time(); w=lowest(p.gram()); print(f,i,len(r["a"]),"tiled %.1fs full %.1fs"%(t1-t,time.time()-t1),"differ %.1e"%abs(v-w).max(),v[:2],flush=True)
