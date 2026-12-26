"""Trace formula pieces, from the binned geodesic measure.
Classes of representations: n=0,1,2, spectral parameter nu.  D_j^2 = (j+1/2)^2 - n^2 + nu^2.
Weights of S x V_j = V_{j+1/2} + V_{j-1/2}:  j=1/2: n=0 twice, n=1 once.  j=3/2: n=0 twice, n=1 twice, n=2 once."""
import numpy as np
from scipy.special import erfc,erfcx,exp1
SPEC={'1/2':[(0,2,1.),(1,1,0.)],'3/2':[(0,2,4.),(1,2,3.),(2,1,0.)]}   # (n, weight, mass^2)
# zero modes from zeromodes.py: (b1(chi), dim H^1(R^{3,1} x chi)).  "ab" is always the kept sign, "a","b" the mirror pair
ZM={1:{'1':(0,2),'ab':(1,2),'a':(0,0),'b':(0,0)}, 2:{'1':(0,2),'ab':(1,2),'a':(0,0),'b':(0,0)}, 3:{'1':(0,2),'ab':(1,2),'a':(1,0),'b':(1,0)}}
NAME={1:{},2:{},3:{'ab':'a','a':'b','b':'ab'}}
class Space:
    """The geodesic measure is known up to L.  Beyond L the known part of it is added when ext=True:
    a representation at nu contributes the density 2 cos(nu l), so the constant function gives 2 cosh l (n=0)
    and -2 (n=1), and each zero mode at nu=0 gives 2."""
    def __init__(s,case,L=None,ext=True):
        s.case=case; s.ext=ext
        z=np.load('bins_%d.npz'%case); s.B=z['B']; s.h=float(z['h']); s.L=float(z['L'])
        s.V=float(np.load('geom_%d.npz'%case)['vol']); N=s.B.shape[2]; s.l=np.arange(N)*s.h
        if L is not None: s.B=s.B*(s.l<=L); s.L=L
        s.l[0]=1e-9; s.B[:,:,0]=0
        N1=int(round(s.L/s.h)); s.N1=N1; M=int(round((s.L+9)/s.h))+1
        B=np.zeros((4,3,M)); B[:,:,:N1+1]=s.B[:,:,:N1+1]; s.B=B; s.l=np.arange(M)*s.h; s.l[0]=1e-9
    def meas(s,label,n):
        sign=NAME[s.case].get(label,label)
        e={'1':(1,1,1,1),'a':(1,-1,1,-1),'b':(1,1,-1,-1),'ab':(1,-1,-1,1)}[sign]
        r=sum(e[c]*s.B[c,n] for c in range(4))
        if s.ext:
            x=s.l[s.N1:]; b1,z2=ZM[s.case][label]
            d={0:2*np.cosh(x) if label=='1' else 0*x, 1:0*x+2*(b1-(label=='1')), 2:0*x+2*z2}[n]*s.h
            d[0]*=0.5; r[s.N1:]+=d
        return r
    def ident(s,n,t,w=0.):
        c=s.V/(4*np.pi**2)*(1 if n==0 else 2)
        return c*np.sqrt(np.pi/t)*np.exp(-w*w/(4*t))*(1/(2*t)-w*w/(4*t*t)+n*n)
    def geo(s,mu,t,w=0.):
        G=lambda x: np.exp(-x*x/(4*t))/np.sqrt(4*np.pi*t)
        return float(mu@(G(s.l) if w==0 else 0.5*(G(s.l-w)+G(s.l+w))))
    def trace(s,sign,n,t,w=0.):
        """sum over the class n of exp(-t nu^2) cos(w nu); the trivial representation counts exp(t)cosh(w) in n=0, -1 in n=1"""
        return s.ident(n,t,w)+s.geo(s.meas(sign,n),t,w)
    def dmeas(s,sign,n): return s.meas(sign,n)-s.meas('1',n)
    def S(s,j,sign,t):
        return 0.5*sum(w*np.exp(-m2*t)*s.geo(s.dmeas(sign,n),t) for n,w,m2 in SPEC[j])
    def low(s,j,sign,T):
        """int_0^T dt/t S_j(t), closed form for each length"""
        l=s.l; r=0.
        for n,w,m2 in SPEC[j]:
            m=np.sqrt(m2); q=l/(2*np.sqrt(T))
            if m==0: k=erfc(q)/l
            else:
                k=np.exp(-m*l)*erfc(q-m*np.sqrt(T))/(2*l)+np.exp(-q*q-m2*T)*erfcx(q+m*np.sqrt(T))/(2*l)
            r+=0.5*w*float(s.dmeas(sign,n)@k)
        return r
