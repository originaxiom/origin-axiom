"""usage: python3 torsion_check.py CASE
Outside check with the theorem analytic torsion = combinatorial torsion (Cheeger, Mueller).
A = sum_p (-1)^p p log det' Delta_p.  In terms of the classes n (weights read off the bundles):
 coefficients R_chi:          A = logdet'(n=1, nu^2) - 2 logdet'(n=0, nu^2+1)
 coefficients R^{3,1} x chi:  A = logdet (n=2, nu^2) - 2 logdet (n=0, nu^2+4)
Left: from geodesics + volume term + low spectrum.  Right: 2 log|torsion| from Fox calculus on the
two-complex of the cusped space, closed up by the core curve; for the trivial sign 2 log(|H_1|/vol)."""
import sys,json,warnings; warnings.filterwarnings('ignore')
from lib import *
from scipy.integrate import quad
from geom import manifold,mod2_signs,lorentz
case=int(sys.argv[1]); f=open('torsion_check_%d_out.txt'%case,'w')
def log(*a): print(*a); print(*a,file=f)
X=Space(case); low=json.load(open('low_%d.json'%case)); T=1.25; gE=0.5772156649015329
def logdet(sg,n,m2,h):
    """zeta-regularised log det' of nu^2+m2 on class n; h = number of zero modes (with sign)"""
    l=X.l; mu=X.meas(sg,n); m=np.sqrt(m2); q=l/(2*np.sqrt(T))
    k=erfc(q)/l if m==0 else np.exp(-m*l)*erfc(q-m*np.sqrt(T))/(2*l)+np.exp(-q*q-m2*T)*erfcx(q+m*np.sqrt(T))/(2*l)
    geo=float(mu@k)
    c=X.V/(4*np.pi**2)*(1 if n==0 else 2)*np.sqrt(np.pi)
    # finite part of int_0^T dt/t c (t^-3/2 /2 + n^2 t^-1/2) exp(-m2 t)
    G=lambda a: (4*np.sqrt(np.pi)/3*m**3 if a==1.5 else -2*np.sqrt(np.pi)*m)
    def part(a):
        if m==0: return -T**(-a)/a
        return G(a)-quad(lambda t:t**(-a-1)*np.exp(-m2*t),T,np.inf,epsabs=1e-13)[0]
    idt=c*(0.5*part(1.5)+n*n*part(0.5))
    nu,mlt=map(np.array,low['%s,%d'%(sg,n)]); sp=(mlt*exp1((nu**2+m2)*T)).sum()
    if sg=='1' and n==0 and m2>1: sp+=exp1((m2-1)*T)
    return -(geo+idt+sp)+h*(np.log(T)+gE)
from sympy import Matrix,ZZ
from sympy.matrices.normalforms import smith_normal_form
M=manifold(case)
def sl(G,x):
    m=G.SL2C(x); A=np.array([[complex(m[i,j]) for j in range(2)] for i in range(2)]); return lorentz(A/np.sqrt(np.linalg.det(A)))
def foxrows(rels,rep,g,dim):
    I=np.eye(dim); W=dict(rep); W.update({x.upper():np.linalg.inv(rep[x]) for x in g}); rows=[]; bad=0
    for r in rels:
        J={x:np.zeros((dim,dim)) for x in g}; A=I.copy()
        for c in r:
            if c.islower(): J[c]+=A; A=A@W[c]
            else: A=A@W[c]; J[c.lower()]-=A
        bad=max(bad,abs(A-I).max()); rows.append([J[x] for x in g])
    assert bad<1e-5,bad
    return rows,W
def integer_torsion():
    """sign coefficients over Z: |torsion| = |H_1(N;Z_chi)| / (|H_0| |H_2|) = |H_1|/4 when b1(chi)=0"""
    G=M.fundamental_group(False,False,False); g=G.generators(); sig,_=mod2_signs(G); out=[]
    for e in (sig[0],sig[1],(sig[0]+sig[1])%2):
        rep={x:np.array([[(-1.)**e[i]]]) for i,x in enumerate(g)}
        rows,_=foxrows(G.relators(),rep,g,1); J=np.array([[int(round(z[0,0])) for z in r] for r in rows])
        d=[abs(int(x)) for x in smith_normal_form(Matrix(J.tolist()),domain=ZZ).diagonal() if x!=0]
        out.append((len(g)-1-len(d),int(np.prod(d))))
    return out
def drilled():
    """drill a short dual curve c of N, so that N = (cusped space) + (solid torus with core c);
    A = 2( log|minor| - log|det(x-1)| - log|det(c-1)| ) when all is acyclic"""
    res=[]
    for c in M.dual_curves()[:12]:
        try: Y=M.drill(c).filled_triangulation()
        except Exception: continue
        if Y.num_cusps()!=1: continue
        G0=Y.fundamental_group(False,False,False)
        Y.dehn_fill((1,0)); 
        if abs(float(Y.volume())-X.V)>1e-6: continue
        G=Y.fundamental_group(False,False,False); g=G.generators(); rel=G0.relators()
        if G0.generators()!=g or len(rel)!=len(g)-1: continue
        try: sig,_=mod2_signs(G)
        except Exception: continue
        L={x:sl(G,x) for x in g}; lon=G.peripheral_curves()[0][1]
        # skip degenerate solutions: the holonomy of the core must have the length of the drilled curve
        cl=G.complex_length(lon)
        if abs(float(cl.real())-float(c.filled_length.real()))>1e-5: continue
        for e in (sig[0],sig[1],(sig[0]+sig[1])%2):
            rep={x:(-1.)**e[i]*L[x] for i,x in enumerate(g)}
            try: rows,W=foxrows(rel,rep,g,4)
            except AssertionError: continue
            cr=np.eye(4)
            for q in lon: cr=cr@W[q]
            dc=np.linalg.det(cr-np.eye(4))
            if abs(dc)<1e-6: continue
            v=[]
            for k,x in enumerate(g):
                d=np.linalg.det(rep[x]-np.eye(4))
                if abs(d)<1e-4: continue
                mn=np.block([[r[i] for i in range(len(g)) if i!=k] for r in rows])
                sv=np.linalg.svd(mn,compute_uv=False)
                v.append((sv[-1]/sv[0],2*(np.linalg.slogdet(mn)[1]-np.log(abs(d))-np.log(abs(dc)))))
            if v and v[0][0]>1e-12: res.append((float(np.real(c.filled_length)),dc,[a for a,_ in v][:1],[b for _,b in v]))
    return res
H=M.homology().order()
a=logdet('1',1,0,-1)-2*logdet('1',0,1,1); log('case',case,'trivial sign, real coefficients: analytic %.6f  2 log(|H1|/vol) %.6f'%(a,2*np.log(int(H)/X.V)))
if ZM[case]['a'][0]==0:
    it=integer_torsion(); an=logdet('a',1,0,0)-2*logdet('a',0,1,0)
    for sg,(b1,h) in zip(('a','b','ab'),it):
        if b1==0: log('sign',sg,'real coefficients: analytic %.6f  combinatorial 2 log(%d/4) = %.6f'%(an,h,2*np.log(h/4)))
        else: log('sign',sg,'b1 =',b1,'torsion part of H_1(N;Z_chi):',h)
a=logdet('ab',1,0,1)-2*logdet('ab',0,1,0); log('kept sign, real coefficients (one zero mode): analytic %.6f'%a,' exp(A/2) = %.6f'%np.exp(a/2))
log('sign a, R^{3,1} coefficients: analytic %.6f'%(logdet('a',2,0,0)-2*logdet('a',0,4,0)))
for r in drilled(): log('  combinatorial, drilled curve of length %.4f, det(c-1)=%.4f, conditioning %.1e :'%(r[0],r[1],r[2][0]),' '.join('%.6f'%x for x in r[3][:4]))
