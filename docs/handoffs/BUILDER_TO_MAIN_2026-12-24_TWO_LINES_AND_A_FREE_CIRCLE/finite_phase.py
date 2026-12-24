"""1. The stabilizer's first homology, whole: free rank and finite factors, and the values its characters take on turning runs.  2. The two lines on matrices."""
import sys,numpy as np; from free_phase import *; from sympy import Matrix,ZZ; from sympy.matrices.normalforms import smith_normal_form
def homology(n):
    V=[(a,b) for a in range(n) for b in range(n) if gcd(gcd(a,b),n)==1]; ix={v:i for i,v in enumerate(V)}; E={c:i for i,c in enumerate("LRP")}
    act=lambda m,v:((m[0]*v[0]+m[1]*v[1])%n,(m[2]*v[0]+m[3]*v[1])%n); par={V[0]:None}; todo=[V[0]]; tree=set()
    while todo:
        x=todo.pop()
        for c in "LRP":
            y=act(G[c],x)
            if y not in par: par[y]=c; tree.add(3*ix[x]+E[c]); todo.append(y)
    free=[e for e in range(3*len(V)) if e not in tree]; col={e:i for i,e in enumerate(free)}; rows=[]
    for w in REL:
        for v in V:
            r=[0]*len(free); x=v
            for c in reversed(w):
                if c.isupper(): e,s=3*ix[x]+E[c],1; x=act(G[c],x)
                else: x=act(inv(G[c.upper()]),x); e,s=3*ix[x]+E[c.upper()],-1
                if e in col: r[col[e]]+=s
            if any(r): rows.append(r)
    import flint
    S=flint.fmpz_mat(rows).snf(); d=[abs(int(S[i,i])) for i in range(min(S.nrows(),S.ncols()))]; return [x for x in d if x>1],len(free)-sum(x>0 for x in d)
for n in range(1,14): t,f=homology(n); print("n = %2d  finite factors %s, free %d"%(n,t,f),flush=True)
s0,s1,s2,s3=np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1]); i_,j_=1j*s3,1j*s2
L=(np.eye(2)+i_)/2**.5; P=(i_+j_)/2**.5                             # B2053's lifts: a quarter turn about an axis, a half turn about an edge
M=np.kron(s0,s3); J=np.kron(s0,s1); up=lambda u:np.kron(u,s0); turn=1j*np.kron(P,s0)@M; add=up(-L)
print("swap twice:",np.allclose(turn@turn,np.eye(4)),"| M kept by add and swap:",np.allclose(M@add,add@M),np.allclose(M@turn,turn@M),"| J kept by add, turned over by swap:",np.allclose(J@add,add@J),np.allclose(J@turn,-turn@J),"| M J = - J M:",np.allclose(M@J,-J@M))
