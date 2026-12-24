"""M152: the finite part of the one-loop energy on the run L P L P L P (three ticks), four flat dimensions beside it, by analytic continuation in the power of t.
Tr e^{-t D^2} and Tr e^{-t Delta} = volume + cusp + closed paths (exact, Selberg). Below t = T the closed paths are summed, above it the eigenvalues; the answer may not depend on T.
  G(psi)   = AC int_0^inf t^-3 Tr e^{-t D^2} dt,      the Dirac field in the common point's doublet, cusp's phase psi = 2 theta (T acts by e(theta))
  H(theta) = AC int_0^inf t^-3 Tr e^{-t Delta} dt,    functions with T -> e(theta); H3 the same with the parity on the fibre
Energy per unit of the four dimensions, curvature -1: a complex Dirac field in seven dimensions + 2 G/(4 pi)^2 (half of it with the condition that it is its own conjugate); a real function - H/(2 (4 pi)^2).
Run: python3 energies.py   (needs snappy, numpy, scipy; about a minute)"""
import json,os,sys; from fractions import Fraction as Fr; import numpy as np; from scipy.special import expn,exp1,gamma,gammaincc
HERE=os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode=True; sys.path.insert(0,HERE); import closed_paths as P
EV=json.load(open(os.path.join(HERE,"eigenvalues.json"))); VOL=2.0298832128193; A=2*3**.5; RD,RF=float(os.environ.get("RD","5")),5.; r4=np.sqrt(4*np.pi)


def S(u,v,N=9):                                                        # sum' e(mu+nv)/|m+n 2 sqrt3 i|^2 over the cusp's lattice (Ewald)
    m,n=np.meshgrid(np.arange(-4*N,4*N+1),np.arange(-N,N+1)); g=m**2+12.*n**2; k=g>0; return np.sum(np.cos(2*np.pi*(m*u+n*v))[k]*np.exp(-np.pi*g[k]/A)/g[k])+np.pi/A*np.sum(exp1(np.pi*A*((m+u)**2+(n+v)**2/12.)))-np.pi/A


# ---- Dirac, on the figure-eight with the doublet turned by x (a -> e(x)); a mode at 0 counts once, the others in pairs +-lambda
def two(R):
    D,_,_=P.two_sided(R); out=[]
    for l,c,w,n in D:
        ph,th=np.arccos(np.clip(c,-1,1)),np.arccos(np.clip(w/2,-1,1)); out+=[(m*l,2*l*2*np.cos(m*ph)*2*np.cos(m*th)/(2*(np.cosh(m*l)-np.cos(2*m*ph))),m*n) for m in range(1,int(R/l+1e-9)+1)]
    return np.array(out).T


def cusp2(x): return A*(S(x+1/3,0)+S(x-1/3,0))/np.pi/r4
def F(x,T):
    x=float(min(x%1,1-x%1)); l,w,n=E2; a=l*l/4; ev=np.array(EV["dirac"]["%.6f"%round(x,6)]); m=np.where(ev<1e-6,1.,2.)
    return np.sum(w*np.cos(2*np.pi*n*x)*a**-2.5*gammaincc(2.5,a/T))*gamma(2.5)/r4+np.sum(m*expn(3,T*ev**2))/T**2-cusp2(x)*T**-2.5/2.5-4*VOL*(4*np.pi)**-1.5*(T**-3.5/3.5+.5*T**-2.5/2.5)
def miss2(x,t):                                                        # both sides of the trace formula at one t: the independent check
    x=float(min(x%1,1-x%1)); l,w,n=E2; ev=np.array(EV["dirac"]["%.6f"%round(x,6)]); m=np.where(ev<1e-6,1.,2.)
    return np.sum(m*np.exp(-t*ev**2))-4*VOL*(4*np.pi*t)**-1.5*(1+t/2)-cusp2(x)/t**.5-np.sum(w*np.cos(2*np.pi*n*x)*np.exp(-l*l/4/t))/(r4*t**.5)


# ---- functions, on the quotient by one tick (T -> e(x)), and the triplet of parities
gx,gw=np.polynomial.legendre.leggauss(120)
def ac(p,T): return sum((-1)**k*T**(k+p+1)/(gamma(k+1)*(k+p+1)) for k in range(60))         # AC int_0^T t^p e^-t dt
def cusp1(x): return (3**.5*S(2*x,0)+np.pi*np.arctanh(np.cos(2*np.pi*x)))/(2*np.pi)
def cuspf(x,k): return cusp1(x) if k=="1" else sum(cusp1(x+j/3) for j in range(3))
def H1(k,x,T):
    x=float(x)%1; x=min(x,1-x) if k=="1" else x; mu=np.array(EV["functions"]["%s %.6f"%(k,x)]); x=x-1e-5 if min(abs(x%1-.5),abs((x+1/3)%1-.5))<1e-6 else x; l,w,n,c=E1; s=T*np.exp((gx-1)*6.); g=(gw*6*s**-2.5*np.exp(-s))@np.exp(-np.multiply.outer(1/s,l*l/4))/r4
    return (2*w*np.cos(2*np.pi*n*x)*(c if k=="3" else 1))@g+np.sum(expn(3,T*mu))/T**2+cuspf(x,k)*ac(-3.5,T)/r4+(3 if k=="3" else 1)*VOL/2*(4*np.pi)**-1.5*ac(-4.5,T)


if __name__=="__main__":
    E2,E1=two(RD),P.expand0(P.one_sided(RF)[0],RF).T; SP=(.6,.7,.8); sp=lambda v:(v[1],max(v)-min(v)); G={}
    print("closed paths: %d (two-sided, to length %.1f), %d (one-sided, to %.1f)\n\nDIRAC\n  psi     G(psi)   spread over T   worst miss of the trace formula, t = .6, .8   cutoff's 5th power"%(E2.shape[1],RD,E1.shape[1],RF))
    for p in map(Fr,"1/100 1/50 1/20 1/10 1/5 1/4 3/10 2/5 1/2".split()):
        xs=[(p+k)/3 for k in range(3)]; G[p],e=sp([sum(F(x,T) for x in xs)/2 for T in SP]); print("%.3f  %9.5f   %.0e           %.0e   %37.4f"%(p,G[p],e,max(abs(miss2(x,t)) for x in xs for t in (.6,.8)),.4*sum(cusp2(float(x)) for x in xs)/2))
    print("\nFUNCTIONS\n theta   H, plain          H3, parity on the fibre   H3 - H     cusp (the 5th power / .4 x sqrt(4 pi)), the same for both")
    for p in map(Fr,"1/100 1/50 1/20 1/10 3/20 1/5 1/4 3/10 7/20 2/5 9/20 1/2".split()):
        a,e=sp([sum(H1("1",(p+k)/3,T) for k in range(3)) for T in SP]); b,f=sp([H1("3",p/3,T) for T in SP]); print("%.3f  %8.4f (%.0e)  %8.4f (%.0e)     %9.4f  %8.4f"%(p,a,e,b,f,b-a,cuspf(float(p)/3-1e-6,"3")))
    q=sorted(G); (a1,g1),(a2,g2)=[(float(p)**2,G[p]) for p in q[1:3]]; G0=g1-(g2-g1)/(a2-a1)*a1      # the wall itself, by the parabola through psi = 1/50 and 1/20
    from scipy.interpolate import CubicSpline
    X=np.array([0.]+[float(p) for p in q]); C=CubicSpline(np.r_[-X[:0:-1],X,1-X[-2::-1]],np.r_[[G[p] for p in q[::-1]],G0,[G[p] for p in q],[G[p] for p in q[-2::-1]],G0]); c=lambda z:float(C(min(z%1,1-z%1)))
    M=lambda f:sum(n*c(2*y*f) for n,y in ((6,1),(3,4),(3,2),(1,6),(2,3)))
    print("\nG at the wall, psi -> 0: %.4f\nA GENERATION, the sum of G over its fifteen charged states (between the angles above by a cubic spline)\n"%G0+"\n".join("  phi = %-7s %8.4f"%(n,M(eval(n))) for n in "0 1/20 1/10 3/20 1/6 0.18 1/5 0.21 0.22 0.23 0.24 1/4 3/10 1/3 2/5 1/2".split()))
