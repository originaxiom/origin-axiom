# referee's own: closed odd history  <x,y,T | T x T = phi(x), T y T = phi(y), T T = 1>, T the inversion at the origin of H^3.
# matrices in SL2C: inversion acts as X -> X^{-dagger}.  Tensor waves h = sum b(n) k k /(X.k), b in harmonics of even l >= 2.
import numpy as np, sys, time
from scipy.optimize import least_squares
from scipy.special import sph_harm_y
SIG=[np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]])]
def lor(A): return np.array([[0.5*np.trace(SIG[m]@A@SIG[n]@A.conj().T).real for n in range(4)] for m in range(4)])
def inv(A): return np.array([[A[1,1],-A[0,1]],[-A[1,0],A[0,0]]])
def phi(word,X,Y):
    for c in word:
        if c=='L': X,Y=X,Y@X
        else: X,Y=Y@X,X
    return X,Y
def unpack(v): c=(v[:8]+1j*v[8:]).reshape(2,2,2); return c[0],c[1]
def res(v,word,s):
    X,Y=unpack(v); P,Q=phi(word,X,Y); d1=np.linalg.det(X)-1; d2=np.linalg.det(Y)-1
    e=np.concatenate([(inv(X).conj().T-s[0]*P).ravel(),(inv(Y).conj().T-s[1]*Q).ravel(),[d1,d2]])
    return np.concatenate([e.real,e.imag])
def group(gens,Dmax,cap=6000):
    # elements with displacement < Dmax by closing under small elements
    key=lambda G: tuple(np.round(G.ravel(),4)+0.0)
    ch=np.cosh(Dmax); E=np.eye(4); seen={key(E):E}; front=[E]
    allg=gens+[np.linalg.inv(g) for g in gens]
    lim=max(ch,max(g[0,0] for g in allg)*1.01)
    while front:
        new=[]
        for G in front:
            for g in allg:
                H=G@g
                if H[0,0]<lim*1.5:
                    k=key(H)
                    if k not in seen:
                        seen[k]=H; new.append(H)
                        if len(seen)>cap: return None
        front=new
    return [G for G in seen.values()]
def find(word,tries=400,seed=0,verbose=True,tmax=60):
    rng=np.random.default_rng(seed); best=None; t0=time.time(); vols={}
    for n in range(tries):
        if time.time()-t0>tmax: break
        s=[(1,1),(1,-1),(-1,1),(-1,-1)][n%4]
        r=least_squares(res,rng.normal(size=16)*0.8,args=(word,s),method='trf',max_nfev=120)
        if r.cost>1e-22: continue
        X,Y=unpack(r.x)
        A,B=lor(X),lor(Y)
        if np.linalg.norm(A@B-B@A)<1e-3 or max(A[0,0],B[0,0])<1.0001: continue
        T=np.diag([1.,-1,-1,-1])
        G=group([A,B],2.6,cap=2500)
        if G is None: continue
        d=np.array([g[0,0] for g in G]); d=d[d>1+1e-6]
        if len(d)==0 or d.min()<1.0005: continue
        return X,Y,A,B,G,(n,d.min())
    return None
def frame(X): # boost taking origin to X, columns 1..3
    x0,x=X[...,0],X[...,1:]; E=np.zeros(X.shape[:-1]+(4,3)); E[...,0,:]=x
    E[...,1:,:]=np.eye(3)+x[...,:,None]*x[...,None,:]/(1+x0)[...,None,None]; return E
class Waves:
    def __init__(s,Lmax,R,nt=44):
        u,w=np.polynomial.legendre.leggauss(nt); np_=2*nt; ph=2*np.pi*np.arange(np_)/np_
        U,P=np.meshgrid(u,ph,indexing='ij'); W=np.repeat(w[:,None],np_,1)*2*np.pi/np_
        th=np.arccos(U).ravel(); P=P.ravel(); s.w=W.ravel()
        s.k=np.stack([np.ones_like(th),np.sin(th)*np.cos(P),np.sin(th)*np.sin(P),np.cos(th)],1)
        B=[];t=np.tanh(R/2)
        for l in range(2,Lmax+1,2):
            for m in range(0,l+1):
                y=sph_harm_y(l,m,th,P)*t**(-l)
                B.append(y.real*s.w)
                if m: B.append(y.imag*s.w)
        s.B=np.array(B).T
    def h(s,X,E,coef=None):
        # frame components (6: 11 22 33 12 13 23)
        B=s.B if coef is None else s.B@coef
        den=X[:,0:1]*s.k[:,0]-X[:,1:]@s.k[:,1:].T             # -X.k > 0
        eta=np.diag([-1.,1,1,1]); kl=s.k@eta
        ke=np.einsum('nmi,jm->nij',E,kl)
        out=[]
        for a,b in ((0,0),(1,1),(2,2),(0,1),(0,2),(1,2)):
            out.append((ke[:,a]*ke[:,b]/den)@B)
        return np.stack(out,1)
def boundary(G,dirs):
    # r(n): distance to the Dirichlet boundary about the origin; and which element
    C=np.array([g[:,0] for g in G if g[0,0]>1+1e-6]); GG=[g for g in G if g[0,0]>1+1e-6]
    # equidistant: cosh r = c0 cosh r - (c.n) sinh r  -> tanh r = (c0-1)/(c.n)
    cn=dirs@C[:,1:].T; t=np.where(cn>1e-12,(C[:,0]-1)/np.where(cn>1e-12,cn,1),9.)
    i=t.argmin(1); return np.arctanh(np.minimum(t[np.arange(len(dirs)),i],0.999999)),i,GG
def full(word,Lmax=16,seed=0,nb=700,verbose=True,tmax=60):
    t0=time.time(); f=find(word,seed=seed,tmax=tmax)
    if f is None: print(word,'no discrete solution found'); return None
    X,Y,A,B,G,info=f
    rng=np.random.default_rng(1); d=rng.normal(size=(nb,3)); d/=np.linalg.norm(d,axis=1)[:,None]
    r,i,GG=boundary(G,d); R=r.max()
    for _ in range(3):
        G=group([A,B]+[GG[j] for j in set(i)],max(2*R+0.05,1),cap=20000); 
        if G is None: print(word,'group blows up'); return None
        r,i,GG=boundary(G,d); R=r.max()
    # volume of the domain
    u,w=np.polynomial.legendre.leggauss(60); ph=2*np.pi*np.arange(120)/120
    UU,PP=np.meshgrid(u,ph,indexing='ij'); st=np.sqrt(1-UU**2)
    dq=np.stack([st*np.cos(PP),st*np.sin(PP),UU],-1).reshape(-1,3); wq=(np.repeat(w[:,None],120,1)*2*np.pi/120).ravel()
    rq,_,_=boundary(G,dq); vol=np.sum(wq*(np.sinh(2*rq)-2*rq)/4)
    W=Waves(Lmax,min(R,rq.max()))
    P=np.concatenate([np.cosh(r)[:,None],np.sinh(r)[:,None]*d],1); E=frame(P)
    Gi=np.array([np.linalg.inv(GG[j]) for j in i]); P2=np.einsum('nab,nb->na',Gi,P); E2=np.einsum('nab,nbi->nai',Gi,E)
    h1=W.h(P,E); h2=W.h(P2,E2); 
    J=(h1-h2)*np.array([1,1,1,2**.5,2**.5,2**.5])[None,:,None]; K=h1*np.array([1,1,1,2**.5,2**.5,2**.5])[None,:,None]
    J=J.reshape(-1,J.shape[2]);K=K.reshape(-1,K.shape[2])
    # generalised singular values: mismatch over size at the boundary
    q,rr=np.linalg.qr(np.vstack([K,1e-9*np.eye(K.shape[1])])); JJ=np.linalg.solve(rr.T,J.T).T
    uu,ss,vv=np.linalg.svd(JJ,full_matrices=False); 
    co=np.linalg.solve(rr,vv[-2:].T)
    out=dict(word=word,A=A,B=B,G=G,R=R,vol=vol,W=W,co=co,ss=ss[::-1][:4],n=len(G),time=time.time()-t0)
    # integrate over the domain
    x,wx=np.polynomial.legendre.leggauss(10)
    nt=26; u,w=np.polynomial.legendre.leggauss(nt); ph=2*np.pi*np.arange(2*nt)/(2*nt); UU,PP=np.meshgrid(u,ph,indexing='ij'); st=np.sqrt(1-UU**2)
    dq=np.stack([st*np.cos(PP),st*np.sin(PP),UU],-1).reshape(-1,3); wq=(np.repeat(w[:,None],2*nt,1)*np.pi/nt).ravel()
    half=dq[:,2]>0; dq,wq=dq[half],wq[half]*2      # all is even under T
    rq,_,_=boundary(G,dq); rr=(rq[:,None]*(x+1)/2); ww=(wq[:,None]*rq[:,None]/2*wx*np.sinh(rr)**2).ravel()
    Pq=np.concatenate([np.cosh(rr)[...,None],np.sinh(rr)[...,None]*dq[:,None,:]],-1).reshape(-1,4)
    H=np.concatenate([W.h(p,frame(p),co) for p in np.array_split(Pq,max(1,len(Pq)//800))])
    g=np.array([1,1,1,2,2,2.]); V=ww.sum(); gram=np.einsum('n,nia,nib,i->ab',ww,H,H,g)/V
    L=np.linalg.inv(np.linalg.cholesky(gram)).T; H=H@L; out['co']=co@L
    def mat(c): return np.stack([np.stack([c[:,0],c[:,3],c[:,4]],-1),np.stack([c[:,3],c[:,1],c[:,5]],-1),np.stack([c[:,4],c[:,5],c[:,2]],-1)],1)
    det=lambda c: np.linalg.det(mat(c))
    a,b=H[:,:,0],H[:,:,1]
    m=lambda q: np.sum(ww*q)/V
    c0,c3=m(det(a)),m(det(b)); s1,s2=m(det(a+b)),m(det(a-b))
    c1=(s1-s2)/2-c3; c2=(s1+s2)/2-c0
    out['C']=np.array([c0,c1,c2,c3]); 
    n2=np.einsum('nia,nia,i->na',H,H,g); out['V4']=m(n2[:,0]**2),m(n2[:,1]**2)
    out['absdet']=m(np.abs(det(a))); out['tr']=np.abs(H[:,:3].sum(1)).max()
    out['Vint']=V
    # rotation-invariant split of C: harmonic (spin 3) part and spin 1 part
    out['spin3']=np.hypot((c0-c2)/4,(c3-c1)/4)*1.0; out['spin1']=np.hypot((3*c0+c2)/4,(3*c3+c1)/4)
    if verbose:
        print(f"{word:10s} vol {vol:.4f} R {R:.3f} elements {len(G)} disp-start {info[1]:.3f}  mismatch of the last four: {out['ss']}  [{time.time()-t0:.0f}s]")
        print(f"           C (volume-normalised) {np.round(out['C'],5)}  spin3 {out['spin3']:.5f} spin1(trace) {out['spin1']:.5f}  mean|det h1| {out['absdet']:.4f} trace-check {out['tr']:.1e}",flush=True)
    return out
if __name__=='__main__':
    for w in sys.argv[2:]: full(w,Lmax=int(sys.argv[1]))
