"""Zero modes by group cohomology (Fox calculus), all three cases.
 one-forms: H^1(N; R_chi).  n=2, nu=0 (kernel of D_{3/2}): H^1(N; R^{3,1} x chi)."""
import warnings; warnings.filterwarnings('ignore')
import numpy as np
from geom import manifold,mod2_signs,lorentz
f=open('zeromodes_out.txt','w')
def log(*a): print(*a); print(*a,file=f)
def h1(G,rep,dim):
    g=G.generators(); n=len(g)
    I=np.eye(dim)
    M={x:rep(x) for x in g}; M.update({x.upper():np.linalg.inv(M[x]) for x in g})
    rows=[]
    for r in G.relators():
        J={x:np.zeros((dim,dim)) for x in g}; A=I.copy()
        for c in r:
            if c.islower(): J[c]+=A; A=A@M[c]
            else: A=A@M[c]; J[c.lower()]-=A
        assert abs(A-I).max()<1e-6,abs(A-I).max()
        rows.append(np.hstack([J[x] for x in g]))
    d1=np.vstack(rows); d0=np.vstack([M[x]-I for x in g])
    s1=np.linalg.svd(d1,compute_uv=False); s0=np.linalg.svd(d0,compute_uv=False)
    assert abs(d1@d0).max()<1e-6
    r1=(s1>1e-6*s1[0]).sum(); r0=(s0>1e-6*s0[0]).sum()
    tail=[x for x in s1 if x<1e-3*s1[0]]
    return n*dim-r1-r0, dim-r0, s1[r1-1], s1[r1:].max() if r1<len(s1) else 0
for case in (1,2,3):
    M=manifold(case); G=M.fundamental_group(False,False,False); sg,_=mod2_signs(G); g=G.generators()
    L={}
    for x in g:
        m=G.SL2C(x); A=np.array([[complex(m[i,j]) for j in range(2)] for i in range(2)]); L[x]=lorentz(A/np.sqrt(np.linalg.det(A)))
    three=(sg[0],sg[1],(sg[0]+sg[1])%2) if case<3 else (sg[1],(sg[0]+sg[1])%2,sg[0])   # last one: the kept sign
    for name,e in zip(('1','a','b','ab'),(0*sg[0],)+three):
        c={x:(-1.)**e[i] for i,x in enumerate(g)}
        b1=h1(G,lambda x:np.array([[c[x]]]),1); r=h1(G,lambda x:c[x]*L[x],4)
        log('case',case,'sign %2s'%name,'dim H1(R_chi)',b1[0],' dim H1(R^{3,1} chi)',r[0],' smallest kept / largest dropped singular value %.2e %.2e'%r[2:])
