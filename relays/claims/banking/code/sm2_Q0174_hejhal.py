#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0174 (refiling Q0122), the spectra recomputed by my own Hejhal collocation built from the
card's stated rule. Standard library and numpy.

    python3 relays/claims/banking/code/sm2_Q0174_hejhal.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0174_hejhal.py --control  # the spinor factor k_conj replaced by the identity: no dip at the card's eigenvalues, exit 1

  * Exact in Z[omega] (my Q0122 code):
    - the relators and the peripheral words on rho_1 and rho_2;
    - the sister map's identities;
    - m004's longitude.
    The least shifted dual frequencies give the ratio 2.
  * The modes are the card's. I checked separately, with mpmath derivatives to 17 digits, that D psi_mu = lambda psi_mu
    for D = -i[t(sigma_1 d_x + sigma_2 d_y + sigma_3 d_t) - sigma_3].
  * K_nu(x) for nu = i lambda -+ 1/2 and nu = i r comes from the trapezoid rule on int_0^oo e^(-x cosh u) cosh(nu u) du,
    step 0.08 (checked against mpmath to 1e-14 relative).
  * The pullback is the card's:
    - the cusp translations T(n_1, n_2) with the lift's signs;
    - the non-parabolic bottom-row classes of freely reduced words of length <= 8 with 0 < |c| <= 6;
    - argmax of Im_H3, alternating with the Lambda-reduction, until no class raises the point;
    - the points kept are those that end above Y.
    Automorphy is psi(z*, t*) - conj(s(z*, t*)^-1 gamma s(z0, Y)) psi(z0, Y) = 0 (the scalar: phi(z*, t*) = phi(z0, Y)).
  * My own choices, which the card leaves open:
    - r_cut = (pi lambda_max / 2 + 16)/(2 pi Y);
    - a Q_1 x Q_2 grid in the parallelogram's lattice coordinates, Q_k = 2 max |m_k| + 2, so that the grid resolves
      every kept frequency;
    - columns normalised to unit norm.
    The least singular value is scanned at Y = 0.80 in steps of 0.01. Every local minimum below half the scan's median
    is a dip, refined by golden section (to 1e-9) at Y = 0.80 and again at Y = 0.70. Maass multiplicity is the number of
    singular values below 1e-4 at the refined minimum.
"""
import sys, math, itertools
import numpy as np

CONTROL = "--control" in sys.argv
ok = {}
s3=math.sqrt(3); om=complex(-0.5,s3/2)
def M(a,b,c,d): return np.array([[a,b],[c,d]],dtype=complex)
NA3=M(om,-1,om**2,om**2-om); NB3=M(-om,1,om**2,1)
NA4=M(1,1,0,1); NB4=M(1,0,-om,1)
def setup(name):
    if name=='m003r1': g={'a':NA3,'b':NB3}; v=(2*om,2+0j); s=(1,-1)
    if name=='m003r2': g={'a':-NA3,'b':NB3}; v=(2*om,2+0j); s=(-1,-1)
    if name=='m004r1': g={'a':NA4,'b':NB4}; v=(1+0j,2+4*om); s=(1,-1)
    if name=='m004s': g={'a':NA4,'b':NB4}; v=(1+0j,2+4*om); s=(1,1)
    return g,v,s
def words(g,L=8,cmax=6):
    gen={'a':g['a'],'A':np.linalg.inv(g['a']),'b':g['b'],'B':np.linalg.inv(g['b'])}
    inv={'a':'A','A':'a','b':'B','B':'b'}
    out={}; frontier=[('',np.eye(2,dtype=complex))]
    for l in range(L):
        nf=[]
        for w,Mw in frontier:
            for ch in 'aAbB':
                if w and inv[ch]==w[-1]: continue
                Mn=Mw@gen[ch]; nf.append((w+ch,Mn))
                c,d=Mn[1,0],Mn[1,1]
                if 1e-9<abs(c)<=cmax+1e-9:
                    key=(round(c.real,6),round(c.imag,6),round(d.real,6),round(d.imag,6))
                    key2=(round(-c.real,6),round(-c.imag,6),round(-d.real,6),round(-d.imag,6))
                    if key not in out and key2 not in out: out[key]=Mn
        frontier=nf
    return list(out.values())
def mob(g,z,t):
    a,b,c,d=g[0,0],g[0,1],g[1,0],g[1,1]
    D=abs(c*z+d)**2+abs(c)**2*t**2
    return ((a*z+b)*np.conj(c*z+d)+a*np.conj(c)*t**2)/D, t/D
def pullback_all(G,v,s,Z0,Y):
    Gc=np.array([g[1,0] for g in G]); Gd=np.array([g[1,1] for g in G])
    B=np.array([[v[0].real,v[1].real],[v[0].imag,v[1].imag]]); Bi=np.linalg.inv(B)
    out=[]
    for z0 in Z0:
        z,t,gam=z0,Y,np.eye(2,dtype=complex)
        while True:
            n=np.round(Bi@np.array([z.real,z.imag])).astype(int)
            gam=(s[0]**(n[0]%2))*(s[1]**(n[1]%2))*M(1,-(n[0]*v[0]+n[1]*v[1]),0,1)@gam; z=z-n[0]*v[0]-n[1]*v[1]
            tt=t/(np.abs(Gc*z+Gd)**2+np.abs(Gc)**2*t*t); k=int(np.argmax(tt))
            if tt[k]<=t*(1+1e-12): break
            z,t=mob(G[k],z,t); gam=G[k]@gam
        out.append((z,t,gam))
    return out
def dual(v):
    Mx=np.array([[v[0].real,v[0].imag],[v[1].real,v[1].imag]]); Di=np.linalg.inv(Mx)   # rows v_j; want Re(conj(u_k) v_j)=u_k.v_j=delta
    return complex(Di[0,0],Di[1,0]), complex(Di[0,1],Di[1,1])
class Bess:
    def __init__(self,x,h=0.08):
        U=math.acosh(60/max(min(x.min(),59),1e-3))+1.0; self.u=np.arange(0,U+h/2,h); w=np.full(self.u.size,h); w[0]=h/2
        self.E=np.exp(-np.outer(x,np.cosh(self.u))); self.wc=w*np.cosh(self.u/2); self.ws=w*np.sinh(self.u/2); self.w=w
    def spin(self,lam):     # K_{i lam - 1/2}, K_{i lam + 1/2}
        a=self.E@(self.wc*np.cos(lam*self.u)); b=self.E@(self.ws*np.sin(lam*self.u)); return a-1j*b, a+1j*b
    def scal(self,r): return self.E@(self.w*np.cos(r*self.u))
def system(name,Y,lam_max,Qfac=1.3,margin=16,scalar=False,L=8,cmax=6):
    g,v,s=setup(name); G=words(g,L,cmax); u1,u2=dual(v)
    sh=[0 if x==1 else 0.5 for x in s]
    rcut=(math.pi*lam_max/2+margin)/(2*math.pi*Y)
    R=int(rcut/min(abs(u1),abs(u2)))+3
    mus=[ (m1+sh[0])*u1+(m2+sh[1])*u2 for m1 in range(-R,R+1) for m2 in range(-R,R+1)]
    idx=[(m1,m2) for m1 in range(-R,R+1) for m2 in range(-R,R+1) if 1e-12<abs((m1+sh[0])*u1+(m2+sh[1])*u2)<=rcut]
    mus=np.array([(m1+sh[0])*u1+(m2+sh[1])*u2 for m1,m2 in idx])
    Q1=2*max(abs(m1) for m1,m2 in idx)+2; Q2=2*max(abs(m2) for m1,m2 in idx)+2; Q=(Q1,Q2)
    Z0=[((i+0.5)/Q1-0.5)*v[0]+((j+0.5)/Q2-0.5)*v[1] for i in range(Q1) for j in range(Q2)]
    pb=pullback_all(G,v,s,Z0,Y)
    keep=[(z0,p) for z0,p in zip(Z0,pb) if p[1]>Y*(1+1e-9)]
    return dict(G=G,v=v,s=s,mus=mus,keep=keep,Y=Y,scalar=scalar,Q=Q)
def iwasawa(z,t): r=math.sqrt(t); return M(r,z/r,0,1/r)
def build(sysd):
    mus=sysd['mus']; keep=sysd['keep']; Y=sysd['Y']
    Zs=np.array([p[0] for _,p in keep]); Ts=np.array([p[1] for _,p in keep]); Z0=np.array([z0 for z0,_ in keep])
    ph_s=np.exp(2j*np.pi*np.real(np.conj(mus)[None,:]*Zs[:,None])); ph_0=np.exp(2j*np.pi*np.real(np.conj(mus)[None,:]*Z0[:,None]))
    xs=2*np.pi*np.abs(mus)[None,:]*Ts[:,None]; x0=2*np.pi*np.abs(mus)*Y
    allx=np.concatenate([xs.ravel(),x0]); B=Bess(allx)
    ks=[np.eye(2,dtype=complex) if CONTROL else np.conj(np.linalg.inv(iwasawa(z,t))@gam@iwasawa(z0,Y)) for z0,(z,t,gam) in keep]
    sysd.update(ph_s=ph_s,ph_0=ph_0,Ts=Ts,B=B,nx=xs.size,shape=xs.shape,ks=np.array(ks),eargs=np.exp(1j*np.angle(mus)))
def V(sysd,lam):
    B=sysd['B']; n=sysd['nx']; sh=sysd['shape']; Y=sysd['Y']; Ts=sysd['Ts']
    if sysd['scalar']:
        K=B.scal(lam); Ks=K[:n].reshape(sh); K0=K[n:]
        return sysd['ph_s']*Ts[:,None]*Ks - sysd['ph_0']*Y*K0[None,:]
    Km,Kp=B.spin(lam)
    ea=sysd['eargs']
    s1=sysd['ph_s']*Ts[:,None]**1.5*Km[:n].reshape(sh); s2=sysd['ph_s']*Ts[:,None]**1.5*(-1j)*ea[None,:]*Kp[:n].reshape(sh)
    o1=sysd['ph_0']*Y**1.5*Km[n:][None,:]; o2=sysd['ph_0']*Y**1.5*(-1j)*ea[None,:]*Kp[n:][None,:]
    k=sysd['ks']
    r1=s1-(k[:,0,0,None]*o1+k[:,0,1,None]*o2); r2=s2-(k[:,1,0,None]*o1+k[:,1,1,None]*o2)
    return np.vstack([r1,r2])
def sv(sysd,lam,k=3):
    A=V(sysd,lam); A=A/np.linalg.norm(A,axis=0)[None,:]
    return np.sort(np.linalg.svd(A,compute_uv=False))[:k]

def golden(f, a, b, tol=1e-9):
    g = (5 ** 0.5 - 1) / 2; c = b - g * (b - a); d = a + g * (b - a); fc = f(c); fd = f(d)
    while b - a > tol:
        if fc < fd: b, d, fd = d, c, fc; c = b - g * (b - a); fc = f(c)
        else: a, c, fc = c, d, fd; d = a + g * (b - a); fd = f(d)
    return (a + b) / 2
SYS = {}
def sysd(name, Y, lam_max, scalar=False):
    k = (name, Y, lam_max)
    if k not in SYS: SYS[k] = system(name, Y, lam_max, scalar=scalar); build(SYS[k])
    return SYS[k]
def spectrum(name, lo, hi, lam_max, scalar=False):
    S8 = sysd(name, 0.8, lam_max, scalar); L = np.arange(lo, hi + 1e-12, 0.01); sm = np.array([sv(S8, l, 1)[0] for l in L])
    med = np.median(sm); out = []
    for i in range(1, len(L) - 1):
        if sm[i] < sm[i - 1] and sm[i] < sm[i + 1] and sm[i] < 0.5 * med:
            ref = []
            for Y in (0.8, 0.7):
                Sy = sysd(name, Y, lam_max, scalar); x = golden(lambda l: sv(Sy, l, 1)[0], L[i - 1], L[i + 1]); ref.append((x, sv(Sy, x, 4)))
            out.append(ref)
    return out, med
# ---------------------------------------------------------------- the exact algebra
def add(x, y): return (x[0] + y[0], x[1] + y[1])
def neg(x): return (-x[0], -x[1])
def mul(x, y): return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0] - x[1] * y[1])
def conj(x): return (x[0] - x[1], -x[1])
Z0, Z1, W = (0, 0), (1, 0), (0, 1)
W2 = mul(W, W)
def mm(A, B): return tuple(tuple(add(mul(A[i][0], B[0][j]), mul(A[i][1], B[1][j])) for j in range(2)) for i in range(2))
def det(A): return add(mul(A[0][0], A[1][1]), neg(mul(A[0][1], A[1][0])))
def inv(A): return ((A[1][1], neg(A[0][1])), (neg(A[1][0]), A[0][0]))          # det 1
def mneg(A): return tuple(tuple(neg(x) for x in r) for r in A)
def mconj(A): return tuple(tuple(conj(x) for x in r) for r in A)
def word(w, g):
    R = ((Z1, Z0), (Z0, Z1))
    for ch in w: R = mm(R, g[ch])
    return R
I2 = ((Z1, Z0), (Z0, Z1))
A3 = ((W, (-1, 0)), (W2, add(W2, neg(W))))
B3 = ((neg(W), Z1), (W2, Z1))
def up(t): return ((Z1, t), (Z0, Z1))
reps = {'rho_1': {'a': A3, 'A': inv(A3), 'b': B3, 'B': inv(B3)}, 'rho_2': {'a': mneg(A3), 'A': inv(mneg(A3)), 'b': B3, 'B': inv(B3)}}
REL = 'abAAbabbb'                         # a b a^-2 b a b^3
LAM, MUI = 'ABAbab', 'bbaba'              # lambda_3 = a^-1 b^-1 a^-1 b a b; mu_3^-1 = b^2 a b a
want = {'rho_1': (up((0, 2)), mneg(up((2, 0)))), 'rho_2': (mneg(up((0, 2))), mneg(up((2, 0))))}
alg = {'det A_3 = det B_3 = 1': det(A3) == Z1 and det(B3) == Z1}
for r, g in reps.items():
    alg['%s: a b a^-2 b a b^3 = I' % r] = word(REL, g) == I2
    alg['%s: lambda_3, mu_3^-1 as the card states' % r] = (word(LAM, g), word(MUI, g)) == want[r]
# the sister map
g3, g3i = up(neg(W)), up(W)
X2 = mm(B3, mneg(A3)); Y2 = mm(mm(mm(mm(inv(B3), inv(mneg(A3))), inv(B3)), mneg(A3)), inv(B3))
h = {'x': X2, 'X': inv(X2), 'y': Y2, 'Y': inv(Y2)}
alg['g_3 conj(A_3) g_3^-1 = B_3 (-A_3) = X_2'] = mm(mm(g3, mconj(A3)), g3i) == X2
alg['g_3 conj(B_3) g_3^-1 = Y_2'] = mm(mm(g3, mconj(B3)), g3i) == Y2
alg['X_2^-1 Y_2 X_2 Y_2 X_2 = -A_3'] = word('Xyxyx', h) == mneg(A3)
alg['Y_2^-1 X_2^-1 Y_2^-1 X_2 = B_3'] = word('YXYx', h) == B3
# m004
A4, B4 = up(Z1), ((Z1, Z0), (neg(W), Z1))
g4 = {'a': A4, 'A': inv(A4), 'b': B4, 'B': inv(B4)}
alg["m004: l_4 = B A^-1 B^-1 A^2 B^-1 A^-1 B = -[[1, 2 + 4 omega], [0, 1]]"] = word('bABaaBAb', g4) == mneg(up((2, 4)))

s3 = math.sqrt(3)
ok["algebra"] = all(alg.values())
def least(name):
    g, v, s = setup(name); u1, u2 = dual(v); sh = [0 if x == 1 else 0.5 for x in s]
    return min(abs((i + sh[0]) * u1 + (j + sh[1]) * u2) for i in range(-6, 7) for j in range(-6, 7))
mu3, mu4 = least("m003r1"), least("m004r1")
ok["mu ratio"] = abs(mu3 - 1 / (2 * s3)) < 1e-12 and abs(mu4 - 1 / (4 * s3)) < 1e-12 and abs(least("m003r2") - mu3) < 1e-12 and abs(mu3 / mu4 - 2) < 1e-12
# ---------------------------------------------------------------- the spectra
m3, med3 = spectrum("m003r1", -5.0, 5.0, 5.5)
m4, med4 = spectrum("m004r1", 0.5, 6.5, 7.0)
ms, meds = spectrum("m004s", 3.0, 6.3, 6.8, scalar=True)
def vals(sp): return [r[0][0] for r in sp]
def drift(sp): return max((abs(r[0][0] - r[1][0]) for r in sp), default=1.0)
def depth(sp): return max((max(r[0][1][0], r[1][1][0]) for r in sp), default=1.0)
e3 = sorted(vals(m3), key=abs); e4 = vals(m4); er = vals(ms)
mult = [int(sum(1 for x in r[0][1] if x < 1e-4)) for r in ms]
f7 = lambda xs: [("%.6f" % x) for x in xs]
ok["m003"] = f7(e3) == ["2.069185", "-3.927871", "4.431932", "4.989421"] and drift(m3) < 1e-7 and not any(abs(a + b) < 1e-3 for a, b in itertools.combinations(e3, 2))
ok["m004 Dirac"] = f7(e4) == ["2.974551", "4.327822", "4.729050", "5.677209", "6.005163"] and drift(m4) < 1e-7
ok["m004 Maass"] = f7(er) == ["3.938917", "4.900085", "5.670720", "5.912918"] and mult == [2, 1, 2, 1] and drift(ms) < 1e-7
# rho_2: the negated values, refined at both heights near -lambda
neg = []
for lam in e3:
    for Y in (0.8, 0.7):
        Sy = sysd("m003r2", Y, 5.5); x = golden(lambda l: sv(Sy, l, 1)[0], -lam - 0.01, -lam + 0.01)
        neg.append((abs(x + lam), sv(Sy, x, 1)[0], sv(Sy, lam, 1)[0]))
ok["rho_2 negated"] = all(d < 1e-7 and a < 1e-6 and b > 1e-2 for d, a, b in neg)
# lambda = 0
k0 = {}
for Y in (0.8, 0.7):
    k0[("m003", Y)] = sv(sysd("m003r1", Y, 5.5), 0.0, 3); k0[("m004", Y)] = sv(sysd("m004r1", Y, 7.0), 0.0, 3)
sep = min(k0[("m003", Y)][0] for Y in (0.8, 0.7)) / max(k0[("m004", Y)][1] for Y in (0.8, 0.7))
ok["kernel"] = (sep > 1e8 and all(k0[("m003", Y)][0] > 0.5 for Y in (0.8, 0.7)) and all(k0[("m004", Y)][1] < 1e-9 and k0[("m004", Y)][2] > 0.2 for Y in (0.8, 0.7)))
# the 140 comparisons
cs = [0, 1, 0.25, -0.25, 1.5, -1.5, 2.25]
comps = [(abs(lD - math.sqrt(r * r + c)), i, n, c) for i, lD in enumerate(e4) for n, r in enumerate(er) for c in cs]
best = min(comps, default=(1.0, -1, -1, None))
ok["coincidence"] = len(comps) == 140 and best[1:] == (3, 2, 0) and "%.7f" % best[0] == "0.0064888" and best[0] > 6e-3
caught = sorted({round(lD, 1) for lD in e4 for r in er for c in cs if round(lD, 1) == round(math.sqrt(r * r + c), 1)})
print("exact algebra: %s; least shifted frequencies 1/(2 sqrt 3) (m003, both lifts), 1/(4 sqrt 3) (m004), ratio 2: %s" % (ok["algebra"], ok["mu ratio"]))
print("m003 rho_1 in [-5, 5]: %s (two-height drift %.1e, dip depth %.1e); rho_2 has them negated: %s" % (f7(e3), drift(m3), depth(m3), ok["rho_2 negated"]))
print("m004 rho_1 Dirac in (0.5, 6.5]: %s (drift %.1e, depth %.1e); Maass r in (3, 6.3]: %s, multiplicities %s (drift %.1e)" % (f7(e4), drift(m4), depth(m4), f7(er), mult, drift(ms)))
print("lambda = 0: m003 least singular values %s / %s; m004 %s / %s; separation above 1e8: %s" % (
    ["%.2f" % x for x in k0[("m003", 0.8)]], ["%.2f" % x for x in k0[("m003", 0.7)]], ["%.0e" % x for x in k0[("m004", 0.8)][:2]] + ["%.2f" % k0[("m004", 0.8)][2]],
    ["%.0e" % x for x in k0[("m004", 0.7)][:2]] + ["%.2f" % k0[("m004", 0.7)][2]], sep > 1e8))
print("140 comparisons: least gap %.7f at lambda_D%d against r_%d, c = %s; one-decimal coincidences at %s" % (best[0], best[1] + 1, best[2] + 1, best[3], caught))
print("DECISIVE: exact in Z[omega], the relators, peripheral words, sister-map identities and m004's longitude hold, and the frequency ratio is 2: %s" % (ok["algebra"] and ok["mu ratio"]))
print("DECISIVE: by my own collocation on the card's pullback rule, at Y = 0.80 and 0.70, (m003, rho_1) has exactly 2.069185, -3.927871, 4.431932, 4.989421 in [-5, 5]"
      " with no +-pair and rho_2 the negatives, and m004 has Dirac 2.974551, 4.327822, 4.729050, 5.677209, 6.005163 and Maass r = 3.938917, 4.900085, 5.670720,"
      " 5.912918 with multiplicities [2, 1, 2, 1]: %s" % (ok["m003"] and ok["rho_2 negated"] and ok["m004 Dirac"] and ok["m004 Maass"]))
print("DECISIVE: at lambda = 0, m004 has a two-dimensional kernel and m003 none (separation above 1e8), and the 140 comparisons have least gap 0.0064888"
      " (lambda_D4 against r_3): %s" % (ok["kernel"] and ok["coincidence"]))
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every claim reproduces" if good else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
