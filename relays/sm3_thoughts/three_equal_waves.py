import numpy as np
r=np.random.default_rng(5)
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
one=np.eye(2); e=np.array([[0,1],[-1,0]],complex)
def eps(k,l,m): return (k-l)*(l-m)*(m-k)/2
c=lambda:r.normal(size=(2,2))+1j*r.normal(size=(2,2))   # doublet x spin at a point
G=c()                                                   # any spin contraction
for split in (None,0,1,2):
    P=one if split is None else s[split]
    a,b=c(),c()
    d=np.sum((a.T@e@P@b)*G)                              # the one density
    D=np.zeros((3,3),complex);O=D.copy()
    for k in range(3):
        for l in range(3):
            q=s[k]@P@a;u=s[l]@b
            if k==l: D[k,l]=np.sum((q.T@e@u)*G)
            for m in range(3): O[k,l]+=eps(k,l,m)*np.sum((q.T@e@s[m]@u)*G)
    # is every entry a fixed constant times d ?
    print(split,'diag/d',np.round(np.diag(D)/d,9),'off/d',np.round([O[k,l]/d for k in range(3) for l in range(3) if k!=l],9))
# invariants of D x 3 x D x 3 under all of SU(2) and under the eight-element group only
def ad(U): return np.array([[np.trace(s[i]@U@s[j]@U.conj().T).real/2 for j in range(3)] for i in range(3)])
Q=[z*g for z in(1,-1) for g in [one]+[1j*x for x in s]]
print('invariants, eight elements only:',round(sum(np.trace(g)**2*np.trace(ad(g))**2 for g in Q).real/8,9))
t=(np.arange(20000)+.5)*np.pi/20000
print('invariants, all of SU(2):',round(float(np.sum((2*np.cos(t))**2*(1+2*np.cos(2*t))**2*np.sin(t)**2)*2/np.pi*np.pi/20000),6))
# same wave on both sides, scalar contraction
a=c();print('same wave, spin-antisymmetric: no split',abs(np.sum((a.T@e@a)*e)).round(6),' split',[abs(np.sum((a.T@e@x@a)*e)).round(12) for x in s])
