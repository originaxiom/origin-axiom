"""usage: python3 low.py CASE ; lowest spectral parameters from the trace formula.
Window: P(w) = sum_k [exp(-t(nu_k-w)^2)+exp(-t(nu_k+w)^2)] = 2 (identity + sum mu(l) G_t(l) cos(w l)).
Fit: positions |nu_k| and free real multiplicities m_k. Whole multiplicities are the check."""
import sys,json
from lib import *
from scipy.optimize import nnls,least_squares
case=int(sys.argv[1]); f=open('low_%d_out.txt'%case,'w')
def log(*a): print(*a); print(*a,file=f)
A=Space(case); C=Space(case,A.L-0.5); res={}
Z={}                                   # weight at nu=0 (group cohomology; -1 from the constant)
for q,(b1,z2) in ZM[case].items(): Z[q,1]=b1-(q=='1'); Z[q,2]=z2
def P(X,sg,n,t,w):
    mu=X.meas(sg,n); g=mu*np.exp(-X.l**2/(4*t))/np.sqrt(4*np.pi*t); k=g!=0
    v=np.cos(np.outer(w,X.l[k]))@g[k]
    c=X.V/(4*np.pi**2)*(1 if n==0 else 2)
    r=2*(c*np.sqrt(np.pi/t)*(1/(2*t)+w*w+n*n)+v)
    if sg=='1' and n==0: r-=2*np.exp(t*(1-w*w))*np.cos(2*t*w)     # constant function, nu=i
    r-=2*Z.get((sg,n),0)*np.exp(-t*w*w)
    return r
wm={0:5.0,1:4.2,2:3.6}
for sg in ('1','ab','a'):
    for n in (0,1,2):
        t=1.4; w=np.linspace(0,wm[n],140)
        p=P(A,sg,n,t,w); q=P(C,sg,n,t,w); err=abs(p-q).max()
        nu=np.arange(0,wm[n]+2.5,0.02)
        M=np.exp(-t*(w[:,None]-nu)**2)+np.exp(-t*(w[:,None]+nu)**2)
        x,_=nnls(M,p)
        # clusters: the fewest that reach the noise level (noise = change with the cutoff)
        k=np.nonzero(x>1e-3)[0]; best=None
        def model(y):
            m=len(y)//2; return (np.exp(-t*(w[:,None]-y[:m])**2)+np.exp(-t*(w[:,None]+y[:m])**2))@y[m:]
        for gap in (1.0,0.8,0.7,0.6,0.5,0.4,0.35,0.3,0.25,0.2,0.16,0.13,0.1):
            cl=[]
            for i in k:
                if cl and nu[i]-cl[-1][0][0]<gap: cl[-1].append((nu[i],x[i]))
                else: cl.append([(nu[i],x[i])])
            pos=np.array([sum(a*b for a,b in c)/sum(b for a,b in c) for c in cl]); mul=np.array([sum(b for a,b in c) for c in cl])
            r=least_squares(lambda y: model(y)-p,np.r_[pos,mul],xtol=1e-14,ftol=1e-14,gtol=1e-14,max_nfev=2000)
            if best is None or abs(r.fun).max()<0.3*abs(best.fun).max(): best=r
            if abs(best.fun).max()<max(3*err,2e-6): break
        s=best; pos=s.x[:len(s.x)//2]
        m=len(pos); o=np.argsort(s.x[:m]); y=np.r_[s.x[:m][o],s.x[m:][o]]
        log('sign %2s n=%d  cutoff change %.1e  fit residual %.1e'%(sg,n,err,abs(s.fun).max()))
        log('    |nu| : '+' '.join('%.4f'%v for v in y[:m])); log('    mult : '+' '.join('%.3f'%v for v in y[m:]))
        res['%s,%d'%(sg,n)]=[list(y[:m]),list(y[m:])]
json.dump(res,open('low_%d.json'%case,'w'))
