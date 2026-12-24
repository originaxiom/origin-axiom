import numpy as np, math
from scipy.optimize import minimize
from scipy.stats import unitary_group
th=math.pi/12; w=np.exp(2j*np.pi/3)
def H(e,u,g):
    A=np.exp(1j*th)*u.conj().T@e; A=A+A.conj().T; w2=e@u@e; B=g*np.exp(1j*th)*(u.conj().T+w2.conj().T)
    return np.block([[A,B],[B.conj().T,A]])
def herm(x,n):
    M=np.zeros((n,n),complex); k=0
    for i in range(n):
        M[i,i]=x[k]; k+=1
        for j in range(i+1,n): M[i,j]=x[k]+1j*x[k+1]; M[j,i]=x[k]-1j*x[k+1]; k+=2
    return M
from scipy.linalg import expm
def best(n,g,tries=6,seed=0):
    rng=np.random.default_rng(seed); out=(-9,)
    import itertools
    for p in range(n//2,n):           # e: p ones
        for d in itertools.combinations_with_replacement(range(3),n):
            if len(set(d))==1 and n>1: continue
            e0=np.diag([1.]*p+[-1.]*(n-p)).astype(complex) if n>1 else np.eye(1,dtype=complex); 
            for s in ((1,-1) if n>1 else (1,)):
                e=s*e0; D=np.diag([w**q for q in d])
                for _ in range(tries):
                    f=lambda x:-np.linalg.eigvalsh(H(e,(lambda V:V@D@V.conj().T)(expm(1j*herm(x,n))),g))[-1]
                    r=minimize(f,rng.normal(size=n*n),method="BFGS",options=dict(maxiter=200))
                    if -r.fun>out[0]+1e-9: out=(-r.fun,s*p,d)
    return out
for g in (0.0,0.02,0.05,0.1,0.15,0.2):
    print(g, 'pair',round(2*math.cos(th)+2*g,6), [ (n,round(best(n,g,3)[0],6)) for n in (2,3)])
