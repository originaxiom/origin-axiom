"""the flows of the two bundles of rank 320 that hold waves: their waves from the tiles, then flow.py as for the others"""
import json; from tiles import *
q=Big(16,"q16.pkl"); fam=B.families(); got={}
for f,i,n in (("2'",1033,2),("2",1032,4)):
    t=time.time(); r=B.tensor(fam[f],q.irrep(i)); p=Z.Problem(r,*Z.setting(len(r["a"]))); T,o=tiles(p); m=len(o)-1; factor(T,m); N=o[-1]; rng=np.random.default_rng(3)
    x=np.linalg.qr(rng.normal(size=(N,12))+1j*rng.normal(size=(N,12)))[0]
    for _ in range(8):
        y=np.concatenate(solve(T,m,[x[o[k]:o[k+1]] for k in range(m)])); g=x.conj().T@y; w,u=np.linalg.eigh((g+g.conj().T)/2); x=np.linalg.qr(y@u[:,::-1])[0]
    del T; y=x[:,:n]; w=[p.terms(y[:,j]) for j in range(n)]; miss=[F.Wave(r["a"],r["b"],v).section_miss() for v in w]; print(f,i,"values",np.sqrt(np.maximum(1/w0,0)) if (w0:=np.linalg.eigvalsh((g+g.conj().T)/2)[::-1][:n]) is not None else "","miss",max(miss),"%.0fs"%(time.time()-t),flush=True)
    fl=[float(v) for v in F.flows(r["a"],r["b"],w,n=10,tol=max(1e-6,20*max(miss)))[0]]; got["%s:%d"%(f,i)]=fl; print(fl,"%.0fs"%(time.time()-t),flush=True)
json.dump(got,open("bigflows.json","w"))
