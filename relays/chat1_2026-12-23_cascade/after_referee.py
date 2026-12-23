"""After the cold referee's report: its points recomputed by this seat. numpy, scipy.   python3 after_referee.py"""
import math, random, cmath, numpy as np
from collections import defaultdict
from scipy.optimize import minimize_scalar, brentq
rad = math.radians; RULES = {"trivial": (0, 0), "A": (90, 90), "B": (15, -15), "C": (15, 165)}
print("1. |H| on the twelve characters (R1)")
for nm, (a, b) in RULES.items():
    v = [2*math.cos(rad(a+30*k))+2*math.cos(rad(b-30*k)) for k in range(12)]; m = max(map(abs, v)); 
    if m > 1e-9: print("   rule %-7s max |H| %.4f at k = %s" % (nm, m, [(k, "%+.4f" % v[k]) for k in range(12) if abs(v[k]) > m-1e-9]))
print("2. rules that are strictly their own mirror image, a and b in {0, 180}, and strictly symmetric under L <-> R, a = b (R4); class (a + b, 12 a)")
print("   strict mirror:", {(a, b): ((a+b) % 360, 12*a % 360) for a in (0, 180) for b in (0, 180)}); print("   equal phases among mirror-symmetric classes:", {(a, a): (2*a % 360, 12*a % 360) for a in range(0, 360, 15) if 2*a % 180 == 0 and 12*a % 180 == 0})
print("3. the tops on the histories' space from the free sum F + (+-F)', upper edge = least value of K_F + K_F' - 1/g (R9)")
def K(vals, g): f = lambda z: sum(1/(z-v) for v in vals)/3-g; hi = max(vals); return brentq(f, hi+1e-13*max(1, abs(hi))+1e-12, hi+2/g+10)
def edge(x, y): r = minimize_scalar(lambda t: K(x, math.exp(t))+K(y, math.exp(t))-math.exp(-t), bounds=(-6, 6), method="bounded", options={"xatol": 1e-12}); return r.fun
for nm, (a, b) in RULES.items():
    for sg in (1, -1):
        c = cmath.exp(-1j*rad(a))*(1 if sg > 0 else 1j); d = cmath.exp(1j*rad(b))*(1 if sg > 0 else 1j); th = [2*math.pi*k/6 for k in ((0, 2, 4) if sg > 0 else (1, 3, 5))]
        F = [2*(c*cmath.exp(1j*t)).real if abs(c-d) < 1e-9 else 2*(c*cmath.exp(1j*t)).imag for t in th]; s = 1 if abs(c-d) < 1e-9 else -1; G = [s*x for x in F]; t = max(edge(F, G), edge([-x for x in F], [-x for x in G]))
        w = lambda V: {round(x, 6): sum(abs(x-y) < 1e-9 for y in V)/3 for x in V}; at = {round(x+y, 5): round(p+q-1, 4) for x, p in w(F).items() for y, q in w(G).items() if p+q > 1+1e-9}
        print("   rule %-7s -1 -> %+d: top %.5f; point masses of F + G (weights over 1): %s" % (nm, sg, t, at or "none"))
print("   1 + 2 sqrt 2 = %.5f; sqrt((11 + 5 sqrt 5)/2) = %.5f" % (1+2*math.sqrt(2), math.sqrt((11+5*math.sqrt(5))/2)))
mul = lambda g, h: (g[0]*h[0]+g[1]*h[2], g[0]*h[1]+g[1]*h[3], g[2]*h[0]+g[3]*h[2], g[2]*h[1]+g[3]*h[3]); inv = lambda g: (g[3], -g[1], -g[2], g[0]); E, L, R = (1, 0, 0, 1), (1, 1, 0, 1), (1, 0, 1, 1)
print("4. the same histories read in two ways (R3): size over separate matrices, and ends counted as one when they agree modulo 4 (that is all rule A's doublet sees)")
def small(g): return tuple(x % 4 for x in g)
for nm, (a, b) in RULES.items():
    ph = [(L, cmath.exp(1j*rad(a))), (inv(L), cmath.exp(-1j*rad(a))), (R, cmath.exp(1j*rad(b))), (inv(R), cmath.exp(-1j*rad(b)))]; psi = {E: 1+0j}; pre = 1.; pf = 1.
    for n in range(1, 13):
        nw = defaultdict(complex)
        for g, z in psi.items():
            for m, p in ph: nw[mul(g, m)] += z*p
        psi = {g: z for g, z in nw.items() if abs(z) > 1e-12}; f = defaultdict(complex)
        for g, z in psi.items(): f[small(g)] += z
        s2, sf = sum(abs(z)**2 for z in psi.values()), sum(abs(z)**2 for z in f.values()); g1, g2 = math.sqrt(s2/pre), math.sqrt(sf/pf); pre, pf = s2, sf
    print("   rule %-7s growth of the size in move 12: separate ends %.4f; ends modulo 4 %.4f" % (nm, g1, g2))
print("5. does the start get forgotten in both orders? (R11)"); import mpmath as mp; mp.mp.dps = 80; rn = random.Random(5); d1, d2 = [], []
im = lambda g, z: (g[0]*z+g[1])/(g[2]*z+g[3]); ch = lambda z, w: abs(z-w)/mp.sqrt((1+abs(z)**2)*(1+abs(w)**2)); z1, z2 = mp.mpc(0, 1), mp.mpc(2, 3)
for _ in range(200):
    A = B = E
    for k in range(400): m = rn.choice([L, inv(L), R, inv(R)]); A = mul(A, m); B = mul(m, B)
    d1.append(ch(im(A, z1), im(A, z2))); d2.append(ch(im(B, z1), im(B, z2)))
print("   median distance between two starts after 400 moves: later moves first %s, later moves last %s" % (mp.nstr(sorted(d1)[100], 3), mp.nstr(sorted(d2)[100], 3)))
print("6. rule B's phase against everything else at strength q: 2(1+q) cos 15 stays the maximum from q = 0.14 (R4a): taken from the referee's bounds, not recomputed here")
