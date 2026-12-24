"""closed geodesics by SnapPy. two_sided(R): the figure-eight, spin lift and doublet; one_sided(R): its quotient by one tick, T -> 1, and the triplet of parities"""

import snappy,itertools,numpy as np,warnings; from math import gcd; warnings.filterwarnings("ignore")
def listing(M,R): return [(complex(g.length),g.parity,str(g.topology),g.word) for g in M.length_spectrum(R,include_words=True,grouped=False)]
def quat():
    q=[np.array(v,float) for v in itertools.product((1,-1),(0,),(0,),(0,))]; el=[]
    for i in range(4):
        for s in (1,-1): e=np.zeros(4); e[i]=s; el.append(e)
    el+= [np.array(v)/2 for v in itertools.product((1.,-1.),repeat=4)]
    f=lambda q:np.array([[q[0]+1j*q[1],q[2]+1j*q[3]],[-q[2]+1j*q[3],q[0]-1j*q[1]]]); return [f(e) for e in el]
def ev(w,m,n=2):
    o=np.eye(n,dtype=complex)
    for c in w: o=o@(m[c] if c.islower() else np.linalg.inv(m[c.lower()]))
    return o
def two_sided(R):
    M=snappy.Manifold("m004"); L=listing(M,R); gens=None
    for args in itertools.product((True,False),repeat=3):
        G=M.fundamental_group(*args); g=G.generators()
        if not set("".join(x[3] for x in L[:40]).lower())<=set(g): continue
        S={c:np.array(G.SL2C(c)).astype(complex) if hasattr(G.SL2C(c),"astype") else np.array([[complex(G.SL2C(c)[i,j]) for j in range(2)] for i in range(2)]) for c in g}
        ok=all(abs(np.log(max(abs(np.linalg.eigvals(ev(x[3],S)))))*2-x[0].real)<1e-6 for x in L[:40])
        if ok: break
    else: raise SystemExit("no presentation fits")
    rel=G.relators()
    for sg in itertools.product((1,-1),repeat=len(g)):                 # the lift must satisfy the relations in SL(2,C), not only up to sign
        S2={c:s*S[c] for c,s in zip(g,sg)}; r=[np.trace(ev(q,S2)).real/2 for q in rel]
        if all(abs(v-1)<1e-6 for v in r): break
    else: raise SystemExit("no spin lift")
    print("signs of the relations before:",[int(round(np.trace(ev(q,S)).real/2)) for q in rel],"generators' signs",sg); S=S2; mu,la=G.peripheral_curves()[0]; ex=lambda w:np.array([w.count(c)-w.count(c.upper()) for c in g])
    A=np.array([ex(r) for r in rel]); n=np.linalg.svd(np.vstack([A,np.zeros(len(g))]))[2][-1].real; n=n/(n@ex(mu)); n=np.round(n).astype(int); assert abs(A@n).max()==0 and n@ex(la)==0
    T=quat(); homs=[]
    for im in itertools.product(range(24),repeat=len(g)):
        m={c:T[i] for c,i in zip(g,im)}
        if all(abs(ev(r,m)-np.eye(2)).max()<1e-9 for r in rel):
            t=abs(np.trace(ev(mu,m)))
            if abs(t-1)<1e-9 and abs(ev(la,m)+np.eye(2)).max()<1e-9: homs.append(m)
    m=homs[0]; s2=-np.sign(np.trace(ev(mu,m)).real); sv=np.sign(np.trace(ev(mu,S)).real); assert abs(np.trace(ev(la,S))+2)<1e-6
    out=[]
    for l,_,_,w in L:
        k=int(n@ex(w)); e=np.linalg.eigvals(ev(w,S)); e=e[np.argmax(abs(e))]*sv**k; out.append((2*np.log(abs(e)),(e/abs(e)).real,np.trace(ev(w,m)).real*s2**k,k,(e/abs(e))**2))
    return np.array([(a,b,c,d) for a,b,c,d,_ in out]),np.array([z for *_,z in out]),len(homs)
def one_sided(R):
    M=snappy.Manifold("m000"); L=listing(M,R); G=M.fundamental_group(); g=G.generators(); rel=G.relators(); print(g,rel)
    ex=lambda w:np.array([w.count(c)-w.count(c.upper()) for c in g]); r=ex(rel[0]); h=gcd(*map(int,r)); n=np.array([-r[1],r[0]])//h
    A4=[p for p in itertools.permutations(range(4)) if sum(p[i]>p[j] for i in range(4) for j in range(i,4))%2==0]; mul=lambda p,q:tuple(p[i] for i in q); inv=lambda p:tuple(np.argsort(p)); one=(0,1,2,3)
    def wd(w,m):
        o=one
        for c in w: o=mul(o,m[c] if c.islower() else inv(m[c.lower()]))
        return o
    hom=[dict(zip(g,im)) for im in itertools.product(A4,repeat=len(g)) if wd(rel[0],dict(zip(g,im)))==one]; gen=lambda m:len({wd("".join(w),m) for k in range(7) for w in itertools.product("abAB",repeat=k)})
    hom=[m for m in hom if gen(m)==12]; m=hom[0]; out=[]
    for l,par,_,w in L:
        k=int(n@ex(w)); q=wd(w,m); assert (k%3==0)==(sum(q[i]==i for i in range(4)) in (0,4)); out.append((l.real,l.imag,1 if "preserv" in par else -1,k,(3 if q==one else -1) if k%3==0 else 0)); assert (k%2==0)==("preserv" in par)
    return np.array(out),len(hom),wd
def expand0(D,L):                                                       # l, 1/|det| part, n, chi3 of the m-th power (a square of a parity is 1; for n not 0 mod 3 the cube lies in the kernel's V4 and is 1)
    out=[]
    for l,ph,s,n,c in D:
        for m in range(1,int(L/l+1e-9)+1):
            d=2*np.sinh(m*l) if s<0 and m%2 else 2*(np.cosh(m*l)-np.cos(m*ph)); c3=(3 if (c==3 or m%2==0) else -1) if n%3==0 else (0 if m%3 else 3); out.append((m*l,l/d,m*n,c3))
    return np.array(out)
