"""functions on the one-sided quotient (one tick), T -> e(x) or the triplet of parities: spectrum mu of the Laplacian by collocation"""
import sys,itertools,numpy as np; from scipy.interpolate import CubicSpline; import dirac_spectrum as fast; Z,B,F=fast.Z,fast.B,fast.F
s3=3**.5; W3=np.exp(2j*np.pi/3); ga=np.array([[1,1],[0,1]],complex); gb=np.array([[1,0],[-W3,1]],complex); p0=(1+1j*s3)/2; LONG="BabAAbaB"
def word(w,m):
    o=np.eye(len(m["a"]),dtype=complex)
    for c in w: o=o@(m[c] if c.islower() else np.linalg.inv(m[c.lower()]))
    return o
def tick():                                                            # T b T^-1 as a word
    P=np.array([[1,p0],[0,1]]); t=P@gb.conj()@np.linalg.inv(P)
    for n in range(1,8):
        for w in itertools.product("abAB",repeat=n):
            g=word(w,{"a":ga,"b":gb})
            if min(abs(g-t).max(),abs(g+t).max())<1e-9: return "".join(w)
TB=tick()
def rep(kind,x):
    if kind=="1": a=b=np.eye(1,dtype=complex)*np.exp(4j*np.pi*x); X=np.eye(1)*np.exp(2j*np.pi*x); return {"a":a,"b":word("b",{"a":a,"b":a})},X   # n(b)=n(a)
    r={g:np.asarray(fast.FAM["3"][g],complex) for g in "ab"}; w=np.linalg.matrix_power(r["a"],3)[0,0]; u=w**(-1/3); r={g:u*r[g] for g in "ab"}; d=3
    if abs(word(LONG,r)-np.eye(3)).max()>1e-6: raise SystemExit("longitude")
    I=np.eye(3); rb=word(TB,r); M=np.vstack([np.kron(I,r["a"].T)-np.kron(r["a"],I),np.kron(I,r["b"].T)-np.kron(rb,I)]); s,vh=np.linalg.svd(M)[1:]; X=vh[-1].conj().reshape(3,3); c=np.linalg.matrix_power(X,3)[0,0]; X=X/c**(1/3)
    e=[abs(np.linalg.matrix_power(X*q,2)-r["a"]).max() for q in (1,W3,W3**2)]; k=int(np.argmin(e)); X=X*(1,W3,W3**2)[k]; assert s[-1]<1e-6 and min(e)<1e-6,(s[-1],e)
    return {g:r[g]*np.exp(4j*np.pi*x) for g in "ab"},X*np.exp(2j*np.pi*x)
class Scan:
    def __init__(self,kind,x,cut,h=.74,nx=10,ny=36):
        r,X=rep(kind,x); L=word(LONG,r); self.h=h; p=self.p=Z.horocycle(h,nx,ny); d=self.d=len(X); _,V=np.linalg.eig(X+.3*r["a"]); V=np.linalg.qr(V)[0]; dg=lambda M:np.diag(V.conj().T@M@V)
        al,be=(np.angle(dg(r["a"]))/2/np.pi,np.angle(dg(L))/2/np.pi); self.X=V.conj().T@X@V; top=cut/h; m,n=np.meshgrid(np.arange(-int(top/6.28)-3,int(top/6.28)+4),np.arange(-int(top*s3/np.pi)-3,int(top*s3/np.pi)+4)); self.k=[]
        for a in al: k=(2*np.pi*(m+a)+1j*np.pi*n/s3).ravel(); self.k.append(k[(abs(k)<top)&(abs(k)>1e-9)])
        self.o=np.r_[0,np.cumsum([len(k) for k in self.k])]; P=[V.conj().T@word(w,r)@V for _,w in F.FACES]; kn={}
        for mv in set(p.moves):
            e=np.eye(d,dtype=complex)
            for s in mv: e=P[s[1]]@e if s[0]=="f" else np.exp(2j*np.pi*s[1]*al)[:,None]*e
            kn[mv]=e
        self.e=np.array([kn[q] for q in p.moves])
    def low(self,mu,q=3):
        p=self.p; n=len(p.z); kall=np.concatenate(self.k); ak=abs(kall); x=np.exp(np.linspace(np.log(ak.min()*min(self.h,p.ts.min()))-.01,np.log(ak.max()*p.ts.max())+.01,700)); nu=np.sqrt(complex(mu-1)); U,W=fast.U_,fast.W_
        sp=CubicSpline(np.log(x),((np.exp(-np.multiply.outer(x,np.cosh(U)-1))*np.cos(nu*U).real)@W));
        def modes(z,t): y=np.multiply.outer(t,ak); return sp(np.log(y))*np.exp(1j*np.multiply.outer(z,kall.conj()).real-(y-ak*self.h))*t[:,None]
        T=np.full(n,self.h); a,b,c=modes(p.z,T),modes(p.zs,p.ts),modes(p.z.conj()+p0,T); N=self.o[-1]; A=np.zeros((n,self.d,N),complex); X=np.zeros((2,n,self.d,N),complex)
        for j in range(self.d):
            s=slice(self.o[j],self.o[j+1]); A[:,j,s]=a[:,s]; X[0,:,j,s]+=b[:,s]; X[1,:,j,s]+=c[:,s]; X[0,:,:,s]-=np.einsum("nk,ne->nek",a[:,s],self.e[:,:,j]).transpose(0,1,2); X[1,:,:,s]-=np.einsum("nk,e->nek",a[:,s],self.X[:,j])
        r=np.linalg.qr(A.reshape(-1,N),mode="r"); Y=np.linalg.solve(r.T,X.reshape(-1,N).T).T; return np.sqrt(np.maximum(np.linalg.eigvalsh(Y.conj().T@Y)[:q],0))
def f(a): k,x,mu=a; return Scan(k,x,13+mu**.5).low(mu)
def roots(k,x,hi=15.):
    from multiprocessing import Pool
    g=np.r_[np.linspace(.004,1,24),np.linspace(1.06,hi,150)]
    with Pool(4) as p: v=np.array(p.map(f,[(k,x,m) for m in g],chunksize=3))
    out=[]
    for j in (0,1):
        for i in range(1,len(g)-1):
            if v[i,j]<v[i-1,j] and v[i,j]<=v[i+1,j] and v[i,0]<.09:
                h=np.linspace(g[i-1],g[i+1],13); u=[f((k,x,m))[j] for m in h]; m=int(np.argmin(u))
                if u[m]<.012+.02*(g[i]>8): out.append(round(float(h[m]),4))
    return out


if __name__=="__main__": print(sys.argv[1:3],roots(sys.argv[1],float(sys.argv[2])))     # python3 function_spectrum.py 1 0.25   ("1" plain, "3" the triplet of parities)
