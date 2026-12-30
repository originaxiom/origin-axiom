"""B2132, made by main on 2026-12-30: which pairs may join.  Made-up numbers; no history, nothing measured.
Rows of Q: the step (label 1/2) and two bendings (3/2); columns: the size (1/2) and two bendings (3/2).
The law of P-979: what gives mass joins UNLIKE labels, and like ones only by a small count e.  The other rule (agy-002, M197): it joins LIKE labels, and unlike ones only by e."""
import numpy as np
eps3=np.zeros((3,3,3))
for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]: eps3[i,j,k]=1; eps3[i,k,j]=-1
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1.,-1]).astype(complex)]
P1=np.block([[s[a]@s[b]/3 for b in range(3)] for a in range(3)]); P3=np.eye(6)-P1
rng=np.random.default_rng(5); H=rng.normal(size=3); n=np.linalg.norm
ops={"7a eps_abc H_c":np.block([[-1j*sum(H[k]*eps3[k,a,b] for k in range(3))*np.eye(2) for b in range(3)] for a in range(3)]),
"7b H.J (all together)":np.block([[(sum(H[k]*s[k] for k in range(3))/2*(a==b)-1j*sum(H[k]*eps3[k,a,b] for k in range(3))*np.eye(2)) for b in range(3)] for a in range(3)]),
"7c symmetric":np.block([[H[b]*s[a]+H[a]*s[b] for b in range(3)] for a in range(3)]),
"7d antisymmetric":np.block([[H[b]*s[a]-H[a]*s[b] for b in range(3)] for a in range(3)])}
print("which labels each term joins: 1/2-1/2, 3/2-3/2, 1/2-3/2")
for k,O in ops.items(): print("  %-24s %.2f  %.2f  %.2f"%(k,n(P1@O@P1),n(P3@O@P3),n(P1@O@P3)))
def TL(Yd,Yu):
    U,sd,_=np.linalg.svd(Yd); V,su,_=np.linalg.svd(Yu); return np.sqrt(max(0,1-abs(V[:,0].conj()@U[:,0])**2)), sd[2]/sd[0]
def ours(e,rho,seed,m=.05):
    r=np.random.default_rng(seed); a,b=r.uniform(0,2*np.pi,2); p=np.array([np.cos(a),np.sin(a)]); c=m*np.array([np.cos(b),np.sin(b)]); C=r.normal(size=(2,2)); Cu=r.normal(size=(2,2))
    d=np.zeros((3,3)); d[0,1:]=p; d[1:,0]=c; u=d.copy(); d[1:,1:]=e*C; u[1:,1:]=rho*e*Cu; return TL(d,u)
def like(e,seed,m=.05):
    r=np.random.default_rng(seed); out=[]
    B=[np.zeros((3,3)) for _ in range(2)]
    for M in B: M[0,0]=1; M[1:,1:]=m*r.normal(size=(2,2)); M[0,1:]=e*r.normal(size=2); M[1:,0]=e*r.normal(size=2)
    return TL(*B)
print("\nturning over lightness, for a small number e (three made-up tables; e = 1e-3, 1e-4, 1e-5)")
for sd in (1,2,3):
    print("  ours, u-table empty there :"," ".join("%8.3f"%(lambda t:t[0]/t[1])(ours(e,0,sd)) for e in (1e-3,1e-4,1e-5)),
          "| the other rule:"," ".join("%9.5f"%(lambda t:t[0]/t[1])(like(e,sd)) for e in (1e-3,1e-4,1e-5)))
print("\nours, if the u-table has a share rho of the d-table's there: change of the ratio, median of 2000 (nine in ten below)")
for rho in (.003,.04,.3,1.):
    x=[abs((lambda t:t[0]/t[1])(ours(1e-5,rho,k))/(lambda t:t[0]/t[1])(ours(1e-5,0,k))-1) for k in range(2000)]; print("  rho %.3f: %.3f (%.3f)"%(rho,np.median(x),np.quantile(x,.9)))
