"""Space, group, signs and a Dirichlet domain (own construction).
usage: python3 geom.py CASE   -> geom_CASE.npz, geom_CASE_out.txt
The holonomy matrices come from SnapPy, all the rest is done here."""
import sys, warnings, itertools
warnings.filterwarnings('ignore')
import numpy as np, snappy
from scipy.spatial import HalfspaceIntersection, ConvexHull
from scipy.optimize import minimize
RUNS={1:'LFLFLF',2:'FLFLFLLL',3:'FFFFFL'}
def word(run):
    s=(run*2).replace('F','LP'); bit=0; out=''
    for c in s:
        if c=='P': bit^=1
        else: out+='R' if bit else 'L'
    assert bit==0
    return out
def manifold(case):
    M=snappy.Manifold('b++'+word(RUNS[case])); M.dehn_fill((0,1)); return M
SIG=[np.array(m,dtype=complex) for m in ([[1,0],[0,1]],[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]])]
def lorentz(A):
    # action X -> A X A^* on hermitian matrices, basis 1, sigma_i
    L=np.zeros((4,4))
    for j in range(4):
        Y=A@SIG[j]@A.conj().T
        for i in range(4): L[i,j]=0.5*np.trace(Y@SIG[i]).real
    return L
def mod2_signs(G):
    """homomorphisms pi_1 -> Z/2 as bit vectors on the generators"""
    g=G.generators(); rel=G.relators(); n=len(g)
    R=np.array([[ (r.count(x)+r.count(x.upper()))%2 for x in g] for r in rel])
    sols=[b for b in itertools.product([0,1],repeat=n) if not ((R@np.array(b))%2).any()]
    basis=[]
    span={tuple([0]*n)}
    for b in sols:
        if b not in span:
            basis.append(b); span|={tuple((np.array(b)+np.array(s))%2) for s in span}
    return np.array(basis),len(sols)
def boost(p):
    """SL(2,C) hermitian matrix taking the origin to the point with hermitian matrix P=B^2, p in R^3 (geodesic normal coords)"""
    r=np.linalg.norm(p)
    if r<1e-15: return np.eye(2,dtype=complex)
    n=p/r; N=sum(n[i]*SIG[i+1] for i in range(3))
    return np.cosh(r/2)*np.eye(2)+np.sinh(r/2)*N
def domain(els,p):
    """Dirichlet domain about the point p; els: list (A,bits)."""
    B=boost(p); Bi=np.linalg.inv(B)
    As=np.array([Bi@A@B for A,_ in els])
    # image of origin: X=A A^*
    X=As@np.conj(np.transpose(As,(0,2,1)))
    x0=0.5*(X[:,0,0]+X[:,1,1]).real; x3=0.5*(X[:,0,0]-X[:,1,1]).real
    x1=X[:,0,1].real; x2=-X[:,0,1].imag
    # points y with <y,o> closer: x0' : y0 <= x0 y0 - x.y ; Klein k=y/y0:  x.k <= x0-1
    keep=(x0>1+1e-9)&(x0<np.cosh(5.5))
    idx=np.nonzero(keep)[0]
    H=np.stack([x1[idx],x2[idx],x3[idx],-(x0[idx]-1)],1)
    nrm=np.linalg.norm(H[:,:3],axis=1,keepdims=True); H=H/nrm
    box=np.array([[1,0,0,-1.],[-1,0,0,-1.],[0,1,0,-1.],[0,-1,0,-1.],[0,0,1,-1.],[0,0,-1,-1.]])
    hs=HalfspaceIntersection(np.vstack([H,box]),np.zeros(3))
    V=hs.intersections; 
    r2=(V**2).sum(1)
    d=H[:,:3]@V.T+H[:,3:4]
    faces=[k for k in range(len(idx)) if (np.abs(d[k])<1e-9).sum()>=3]
    return As,idx,H,faces,V,r2
def volume(H,faces,V):
    """hyperbolic volume in the Klein model, by cones over the faces"""
    x,w=np.polynomial.legendre.leggauss(24); x=(x+1)/2; w=w/2
    tot=0
    for k in faces:
        P=V[np.abs(V@H[k,:3]+H[k,3])<1e-9]
        P=np.unique(np.round(P,10),axis=0)
        n=H[k,:3]; h=-H[k,3]; c=P.mean(0)
        e1=P[0]-c; e1/=np.linalg.norm(e1); e2=np.cross(n,e1)
        an=np.arctan2((P-c)@e2,(P-c)@e1); P=P[np.argsort(an)]
        for a,b in zip(P,np.roll(P,-1,0)):
            J=np.linalg.norm(np.cross(a-c,b-c))
            for u,wu in zip(x,w):
                q=c+u*((a-c)[None]*(1-x[:,None])+(b-c)[None]*x[:,None])
                rho2=(q**2).sum(1); rho=np.sqrt(rho2)
                # int_0^1 s^2 ds/(1-s^2 rho2)^2
                I=(1/(2*rho2))*(1/(1-rho2)-np.arctanh(rho)/rho)
                tot+=(w*I).sum()*wu*u*J*h
    return tot
def build(case,log=print):
    M=manifold(case)
    G=M.fundamental_group(False,False,False)
    gens=G.generators()
    signs,ns=mod2_signs(G)
    log('run',RUNS[case],'word',word(RUNS[case]),'volume %.10f'%M.volume(),'H1',M.homology(),'number of signs (with trivial)',ns)
    S=[]
    for i,g in enumerate(gens):
        m=G.SL2C(g); A=np.array([[complex(m[i,j]) for j in range(2)] for i in range(2)]); A/=np.sqrt(np.linalg.det(A))
        b=int(signs[0,i])+2*int(signs[1,i])
        S+= [(A,b),(np.linalg.inv(A),b)]
    # recentre: find a point moved little by the generators
    def f(p):
        Bi=np.linalg.inv(boost(p)); B=boost(p)
        return max(np.linalg.norm(Bi@A@B)**2 for A,_ in S)
    best=min((minimize(f,np.random.default_rng(s).normal(size=3)*0.5,method='Nelder-Mead',options=dict(maxiter=4000)) for s in range(6)),key=lambda r:r.fun)
    B=boost(best.x); S=[(np.linalg.inv(B)@A@B,b) for A,b in S]
    # closure: collect group elements with small norm
    def key(A):
        L=lorentz(A)[:, :].round(5)+0.0
        return tuple(L.ravel())
    rad=4.6
    def closure(mult,rad):
        els={key(np.eye(2,dtype=complex)):(np.eye(2,dtype=complex),0)}
        front=list(els.values()); cap=2*np.cosh(rad)
        while front:
            new=[]
            for A,b in front:
                for C,c in mult:
                    D=A@C
                    if (abs(D)**2).sum()<=cap:
                        k=key(D)
                        if k not in els: els[k]=(D,b^c); new.append((D,b^c))
            front=new
        return els
    def full(S,rad):
        els=closure(S,rad)
        # further passes with all the short elements found as multipliers
        for _ in range(4):
            E=sorted(els.values(),key=lambda e:(abs(e[0])**2).sum())
            n0=len(E); els=closure(E[1:80]+S,rad)
            if len(els)==n0: break
        return sorted(els.values(),key=lambda e:(abs(e[0])**2).sum())
    E=full(S,rad)
    log('group elements collected',len(E),'expected about',np.pi*(np.sinh(2*rad)-2*rad)/float(M.volume()))
    def outrad(p):
        try:
            _,_,_,_,V,r2=domain(E,p); m=r2.max()
            return np.arctanh(np.sqrt(m)) if m<1 else 10+m
        except Exception: return 50.
    rng=np.random.default_rng(1)
    for turn in range(3):
        c=[(outrad(p),tuple(p)) for p in [rng.normal(size=3)*0.6 for _ in range(120)]]; c.sort()
        r=min((minimize(outrad,np.array(q),method='Nelder-Mead',options=dict(maxiter=200,xatol=1e-4,fatol=1e-4)) for _,q in c[:4]),key=lambda r:r.fun)
        log('turn',turn,'outer radius after search %.4f'%r.fun)
        if turn==2: break
        # move the origin there and collect the elements again
        B=boost(r.x); Bi=np.linalg.inv(B)
        E=full([(Bi@A@B,b) for A,b in E[1:120]],rad)
        log('elements about the new origin',len(E))
    p=r.x+rng.normal(size=3)*0.01   # generic point, no ties
    As,idx,H,faces,V,r2=domain(E,p)
    R=np.arctanh(np.sqrt(r2.max()))
    vol=volume(H,faces,V)
    log('faces',len(faces),'outer radius %.4f'%R,'inner radius %.4f'%np.arctanh(min(-H[k,3] for k in faces)),'volume of the domain %.8f'%vol)
    F=np.array([As[idx[k]] for k in faces]); bits=np.array([E[idx[k]][1] for k in faces])
    # closed under inverse?
    inv=[]
    for A in F:
        Ai=np.linalg.inv(A); d=[min(abs(Ai-C).max(),abs(Ai+C).max()) for C in F]; j=int(np.argmin(d)); assert d[j]<1e-8; inv.append(j)
    assert (bits==bits[inv]).all()
    planes=np.array([H[k] for k in faces])
    np.savez('geom_%d.npz'%case,F=F,bits=bits,inv=np.array(inv),planes=planes,R=R,vol=float(M.volume()),signs=signs)
    return M
if __name__=='__main__':
    case=int(sys.argv[1]); f=open('geom_%d_out.txt'%case,'w')
    def log(*a):
        print(*a); print(*a,file=f)
    build(case,log)
