"""usage: python3 final.py CASE ; E_j = (1/(3 pi)) [ int_0^T dt/t S_j (geodesics) + int_T^inf dt/t S_j (low spectrum) ]"""
import sys,json
from lib import *
case=int(sys.argv[1]); f=open('final_%d_out.txt'%case,'w')
def log(*a): print(*a); print(*a,file=f)
A=Space(case); C=Space(case,A.L-0.5); D=Space(case,A.L-1); N0=Space(case,ext=False); low=json.load(open('low_%d.json'%case))
def tail(j,sg,T,one=False):
    r=0.
    for n,w,m2 in SPEC[j]:
        for s,e in ((sg,1),('1',-1)):
            nu,mu=map(np.array,low['%s,%d'%(s,n)])
            if one: nu,mu=nu[:1],mu[:1]
            r+=0.5*w*e*(mu*exp1((nu**2+m2)*T)).sum()
        # the harmonic one-form of the kept sign, nu=0: at j=3/2 it sits at D^2=3.
        # the constant function cancels itself there (n=0: +, n=1: -); at j=1/2 all zero modes cancel in S.
        if n==1 and m2>0: r+=0.5*w*ZM[case][sg][0]*exp1(m2*T)
    return r
log('case',case,'kept sign ab.  columns: geodesic part, spectral part, E ; E with cutoff lowered by 0.5, by 1.0 ; E without the density beyond L')
for j in ('1/2','3/2'):
    for T in (0.75,1.0,1.25,1.5,1.75,2.0,2.25):
        a=A.low(j,'ab',T); b=tail(j,'ab',T); c=C.low(j,'ab',T); d=D.low(j,'ab',T); e=N0.low(j,'ab',T)
        log('j=%s T=%.2f  %.6f %.6f  E=%.6f   %.6f %.6f   %.6f'%(j,T,a,b,(a+b)/(3*np.pi),(c+b)/(3*np.pi),(d+b)/(3*np.pi),(e+b)/(3*np.pi)))
log('check without a spectrum: plain numerical integral of S_j dt/t up to T, then S_j(T)/(T r), r = log slope at T')
from scipy.integrate import quad
for j,T in (('1/2',1.25),('3/2',1.75)):
    q=quad(lambda u:A.S(j,'ab',np.exp(u)),np.log(1e-4),np.log(T),epsabs=1e-9,limit=500)[0]
    s=A.S(j,'ab',T); r=-np.log(A.S(j,'ab',T+0.05)/A.S(j,'ab',T-0.05))/0.1
    x=s*np.exp(r*T)*exp1(r*T)
    log('j=%s T=%.2f integral %.6f tail %.6f rate %.3f  E=%.6f'%(j,T,q,x,r,(q+x)/(3*np.pi)))
log('parts of E by class n (T=1.5):')
for j in ('1/2','3/2'):
    for n,w,m2 in SPEC[j]:
        SPEC['x']=[(n,w,m2)]
        log('j=%s n=%d weight %d: %.6f'%(j,n,w,(A.low('x','ab',1.5)+tail('x','ab',1.5))/(3*np.pi)) + ('   (zero modes: kept %d, trivial %d)'%((1,-1) if n==1 and j=='1/2' else (2,2) if n==2 else (0,0))))
log('the mirror pair a, b: S_j does not go to 0 when zero modes differ, then the integral diverges like S_j(inf) log t.')
log('finite part = (1/(3 pi)) [int_0^T + int_T^inf (S - S(inf)) dt/t - S(inf)(log T + gamma)] = -(1/(6 pi)) log of the ratio of det prime')
for j in ('1/2','3/2'):
    b1,z2=ZM[case]['a']; si=0.5*(b1-1) if j=='1/2' else 0.5*(z2-2)
    log('j=%s sign a: S(inf)=%.1f  finite part, T=1, 1.5, 2: '%(j,si)+' '.join('%.5f'%((A.low(j,'a',T)+tail(j,'a',T)-si*(np.log(T)+0.5772156649))/(3*np.pi)) for T in (1.,1.5,2.)))
log('S_j(t): '+' '.join('t=%.1f'%t for t in (0.2,0.4,0.6,0.8,1.0)))
for j in ('1/2','3/2'):
    for sg in ('ab','a','b'): log('j=%s sign %2s '%(j,sg)+' '.join('%.6f'%A.S(j,sg,t) for t in (0.2,0.4,0.6,0.8,1.0)))
