"""the record's Dirac problem at any eigenvalue (B2035), fast enough to scan: points and their images once, the Bessel functions from a table for each lam"""
import os,sys,numpy as np; from scipy.interpolate import CubicSpline
HERE=os.path.dirname(os.path.abspath(__file__)); WAVES=os.environ.get("WAVES") or os.path.join(HERE,"..","..","..","scripts","waves")   # the tool of M151
sys.dont_write_bytecode=True; sys.path.insert(0,WAVES); import zero_modes as Z, bundles as B, flow as F
FAM=B.families(); U_=np.linspace(0,7.5,181); W_=np.full(181,7.5/180); W_[0]/=2
def table(lam,xmin,xmax):
    x=np.exp(np.linspace(np.log(xmin)-.01,np.log(xmax)+.01,900)); k=(np.exp(-np.multiply.outer(x,np.cosh(U_)-1))*np.cosh((.5-1j*lam)*U_))@W_
    return CubicSpline(np.log(x),k)                                    # exp(x) K_{1/2 - i lam}(x); the other is its conjugate for real lam
class Scan:
    def __init__(self,r,cut,height=.74,nx=12,ny=44):
        self.P=Z.Problem(r,cut,Z.horocycle(height,nx,ny)); self.h=height
    def gram(self,lam):
        P=self.P; p=P.p; o=P.off; n=len(p.z); R=[]; kall=np.concatenate(P.k); ak=abs(kall); lo=ak.min()*min(self.h,p.ts.min()); sp=table(lam,lo,ak.max()*max(self.h,p.ts.max()))
        def modes(z,t):
            x=np.multiply.outer(t,ak); K=sp(np.log(x)); e=np.exp(1j*np.multiply.outer(z,kall.conj()).real-(x-ak*self.h))*(t**1.5)[:,None]
            return np.stack([e*K,e*K.conj()*(-1j*kall/ak)],1)
        a=modes(p.z,np.full(n,self.h)); b=modes(p.zs,p.ts); d=P.d; N=o[-1]; A=np.zeros((n,2,d,N),complex); Bm=np.zeros_like(A); T=np.zeros_like(A); ua=np.einsum("nst,ntk->nsk",p.us,a)
        for j in range(d):
            s=slice(o[j],o[j+1]); A[:,:,j,s]=a[:,:,s]; Bm[:,:,j,s]=b[:,:,s]; T[:,:,:,s]=np.einsum("nsk,ne->nsek",ua[:,:,s],P.e[:,:,j])
        A=A.reshape(-1,N); X=(Bm-T.reshape(n,2,d,N)).reshape(-1,N); r=np.linalg.qr(A,mode="r"); X=np.linalg.solve(r.T,X.T).T; return X
    def low(self,lam,q=3):
        X=self.gram(lam); return np.sqrt(np.maximum(np.linalg.eigvalsh(X.conj().T@X)[:q],0))
def doublet(x,f="2"): return {g:np.exp(2j*np.pi*x)*np.asarray(FAM[f][g],complex) for g in "ab"}
def f(a): x,l=a; return Scan(doublet(x),16+abs(l)).low(l,4)


def ref(a): x,l,j,h=a; r=minimize_scalar(lambda m:f((x,abs(m)))[j],bounds=(l-h,l+h),method="bounded",options={"xatol":2e-5,"maxiter":16}); return abs(float(r.x)),float(r.fun),j


if __name__=="__main__":                                               # python3 dirac_spectrum.py 0.2 0.25 ...   (about half a minute an angle on four cores)
    from multiprocessing import Pool; from scipy.optimize import minimize_scalar
    h=.008; g=np.arange(0,4.5,h)
    for xs in sys.argv[1:]:
        x=round(float(xs)*3000)/3000
        with Pool(4) as p:
            v=np.array(p.map(f,[(x,l) for l in g],chunksize=8)); c=[(x,g[i],j,h) for j in (0,1) for i in range(1,len(g)-1) if v[i,j]<v[i-1,j] and v[i,j]<=v[i+1,j] and v[i,0]<.06 and v[i,j]<.08]
            q=p.map(ref,c,chunksize=1)
        u=[]
        for l,s,_ in sorted([e for e in q if e[1]<3e-3]+([(0.,0.,0)] if v[0,0]<8e-4 else [])):
            if not u or l-u[-1]>4e-4: u.append(l)
        print(xs,[round(l,4) for l in u],flush=True)
