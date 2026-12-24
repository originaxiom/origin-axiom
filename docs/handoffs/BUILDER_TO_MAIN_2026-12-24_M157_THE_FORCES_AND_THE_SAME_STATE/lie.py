"""exceptional Lie algebras by structure constants; every SU(2) in them (characteristics with labels 0,1,2); and for each turn of the cube the torus left gauged with the fields it sees"""
import numpy as np,itertools,sys
C={"E8":[(0,2),(2,3),(3,4),(4,5),(5,6),(6,7),(1,3)],"E7":[(0,2),(2,3),(3,4),(4,5),(5,6),(1,3)],"E6":[(0,2),(2,3),(3,4),(4,5),(1,3)],"D4":[(0,1),(1,2),(1,3)]}
def simply(name):
    n=int(name[1]); A=2*np.eye(n,dtype=int)
    for i,j in C[name]: A[i,j]=A[j,i]=-1
    R={tuple(int(i==j) for j in range(n)) for i in range(n)}; new=set(R)
    while new:
        nx=set()
        for r in new:
            for i in range(n):
                if (np.array(r)@A)[i]<0: s=list(r); s[i]+=1; nx.add(tuple(s))
        new=nx-R; R|=nx
    P=sorted(R,key=sum); R=P+[tuple(-x for x in r) for r in P]; ix={r:k for k,r in enumerate(R)}; N=len(R); d=N+n
    B=np.tril(A,-1)+np.eye(n,dtype=int); eps=lambda a,b:(-1)**int(np.array(a)@B@np.array(b)); ad=np.zeros((d,d,d))       # ad[x][:,y] = [x,y]; basis: root vectors, then h_i
    for a in R:
        i=ix[a]; av=np.array(a)
        for b in R:
            s=tuple(av+np.array(b))
            if s in ix: ad[i][ix[s],ix[b]]=eps(a,b)
            elif not any(s): ad[i][N:,ix[b]]=-av*1.0*(1)                 # [e_a,e_-a] = eps(a,-a) a^vee ; eps(a,-a) = (-1)^{(a,a)/2} = -1
        for k in range(n): v=float((av@A)[k]); ad[N+k][i,i]=v; ad[i][i,N+k]=-v
    return A,R,ad
def folded(name):                                                      # F4 in E6, G2 in D4, as the fixed algebra of the diagram automorphism
    big,perm=("E6",[5,1,4,3,2,0]) if name=="F4" else ("D4",[2,1,3,0]); A,R,ad=simply(big); n=len(A); N=len(R); d=N+n; ix={r:k for k,r in enumerate(R)}
    s=np.zeros((d,d)); val={}
    for k in range(n): s[N+perm[k],N+k]=1
    simple=[tuple(int(i==j) for j in range(n)) for i in range(n)]; pr=lambda r:tuple(r[perm.index(j)] for j in range(n))
    for sg in (1,-1):
        for i in range(n): val[tuple(sg*x for x in simple[i])]=1.
        for r in sorted([r for r in R if sum(r)*sg>1],key=lambda r:abs(sum(r))):
            for i in range(n):
                q=tuple(sg*x for x in simple[i]); p=tuple(np.array(r)-np.array(q))
                if p in ix: c=ad[ix[q]][ix[r],ix[p]]; c2=ad[ix[pr(q)]][ix[pr(r)],ix[pr(p)]]; val[r]=val[p]*c2/c; break
    for r in R: s[ix[pr(r)],ix[r]]=val[r]
    o=2 if name=="F4" else 3; P=sum(np.linalg.matrix_power(s,k) for k in range(o))/o; w,V=np.linalg.eigh((P+P.T)/2) if np.allclose(P,P.T) else (None,None); F=V[:,w>.5]; m=F.shape[1]
    sub=np.einsum("xi,xab,ak,bj->ikj",F,ad,F,F,optimize=True); H=[k for k in range(m)]; orb=[]; seen=set()
    for i in range(n):
        if i not in seen: O={i}; [O.add(perm[x]) for _ in range(3) for x in list(O)]; seen|=O; orb.append(sorted(O))
    hs=np.zeros((len(orb),d))
    for t,O in enumerate(orb): 
        for i in O: hs[t,N+i]=1
    return sub,hs@F,F                                                   # hs: simple coroots of the fixed algebra
def algebra(name):
    """structure constants in a basis orthonormal for the invariant hermitian form (roots orthonormal, the Cartan algebra by A), the simple coroots, and D with ad(D x) = ad(x)^T"""
    big=name if name in C else ("E6" if name=="F4" else "D4"); A,R,ad=simply(big); d=len(ad); n=len(A); S=np.eye(d); S[d-n:,d-n:]=np.linalg.inv(np.linalg.cholesky(A.astype(float))).T; Si=np.linalg.inv(S); H=np.zeros((n,d)); H[:,d-n:]=np.eye(n)
    if name not in C: _,_,F=folded(name); F=np.linalg.qr(Si@F)[0]; Hf=folded(name)[1]@folded(name)[2].T
    ad=np.einsum("xi,xab,ka,bj->ikj",S,ad,Si,S,optimize=True); H=(H if name in C else Hf)@Si.T
    if name not in C: ad=np.einsum("xi,xab,ak,bj->ikj",F,ad,F,F,optimize=True); H=H@F; d=F.shape[1]
    g=np.einsum("xab,yab->xy",ad,ad,optimize=True); assert np.abs(g-g[0,0]*np.eye(d)).max()<1e-8; D=np.einsum("xba,yab->yx",ad,ad,optimize=True)/g[0,0]; x=np.random.default_rng(0).normal(size=d); assert np.abs(np.tensordot(D@x,ad,1)-np.tensordot(x,ad,1).T).max()<1e-9
    return ad,H,D
def unitary(ad,D,h,e,f):
    """the same SU(2) with f = e^dagger: the gradient flow of |[e, D e] - h|^2 inside the group of h"""
    A=lambda x:np.tensordot(x,ad,1); ee=e*np.sqrt((h@h)/2/(e@e)); g=lambda x:A(x)@(D@x)-h; m=g(ee); n=m@m; t=.05
    for step in range(6000):
        if n<1e-24: break
        M=A(m); x=ee-t*(M@ee); x=x+t*t/2*(M@(M@ee)); x=x*np.sqrt((h@h)/2/(x@x)); mx=g(x); nx=mx@mx
        if nx<n: ee,m,n,t=x,mx,nx,t*1.25
        else: t*=.5
    assert n<1e-18,n; return ee,D@ee
def characteristics(ad,H,rng):
    """h in the Cartan algebra with simple-root labels 0,1,2 for which a generic e of degree 2 has h in [e, g_-2]"""
    r=len(H); adh=np.einsum("ix,xab->iab",H,ad); w=np.stack([np.linalg.eigvalsh((m+m.T)/2) for m in adh]) if False else None
    X=np.random.default_rng(5).normal(size=r); M=np.einsum("i,iab->ab",X,adh); ev,V=np.linalg.eigh(M); W=np.round(np.einsum("ka,iab,kb->ki",V.T,adh,V.T)).astype(int)          # root values on simple coroots
    nz=[k for k in range(len(ev)) if any(W[k])]; pos=[k for k in nz if ev[k]>0]; P=[tuple(W[k]) for k in pos]; S=set(P); simple=[p for p in P if not any(tuple(np.array(p)-np.array(q)) in S for q in P)]; Sm=np.array(simple); assert len(simple)==r
    out=[]
    for lab in itertools.product((0,1,2),repeat=r):
        if not any(lab): continue
        c=np.linalg.solve(Sm,np.array(lab,float)); deg=np.rint(W@c).astype(int) if True else 0; g2=np.where(deg==2)[0]; g_2=np.where(deg==-2)[0]; g0=(deg==0).sum()
        if len(g2)==0 or len(g2)>g0 or (deg==1).sum()+g0<(deg==0).sum(): continue
        e=V[:,g2]@rng.integers(-3,4,size=len(g2)).astype(float) if False else V[:,g2]@rng.normal(size=len(g2)); ade=np.tensordot(e,ad,1); h=c@H; L=ade@V[:,g_2]; f,res,_,_=np.linalg.lstsq(L,h,rcond=None)
        if np.abs(L@f-h).max()<1e-8: out.append((lab,h,e,V[:,g_2]@f))
    return out
if __name__=="__main__":
    import time
    for nm in sys.argv[1:]:
        t=time.time(); ad,H,D=algebra(nm); d=len(ad); rng=np.random.default_rng(1); x,y,z=rng.normal(size=(3,d)); br=lambda a,b:np.tensordot(a,ad,1)@b; print(nm,"dim",d,"Jacobi %.0e"%np.abs(br(x,br(y,z))+br(y,br(z,x))+br(z,br(x,y))).max(),end=" "); O=characteristics(ad,H,rng); n=max(np.abs(np.tensordot(unitary(ad,D,h,e,f)[0],ad,1)@(D@unitary(ad,D,h,e,f)[0])-h).max() for _,h,e,f in O) if d<100 else 0; print("unitary to %.0e"%n,"SU(2)s:",len(O),"%.0fs"%(time.time()-t),flush=True)
