"""Added after the seat's RESULTS.md was read through the mask. numpy, cvxpy (through cascade_check's program).   python3 exact_and_controls.py
Part 1: the exact maxima by hand, checked. Part 2: controls: unequal strengths; the swap of L and R; how far the histories' own space stays below the maximum."""
import math, re, numpy as np, cvxpy as cp
from collections import defaultdict
rad = math.radians; RULES = {"A": (90, 90), "B": (15, -15), "C": (15, 165)}
print("== 1. In each half (-1 acts as +1 or -1) write S = T or S = iT with T a reflection (T^2 = 1). Then H is a commutator or an anticommutator of T with a function of U.")
def ident(a, b, sg, N=6, seed=1):
    """returns the function F of U's angle with H = {T, F(U)} (rule B) or H = c [T, F(U)] (rules A, C), checked on a random T and U"""
    rg = np.random.default_rng(seed); q = lambda: np.linalg.qr(rg.normal(size=(N, N))+1j*rg.normal(size=(N, N)))[0]; V = q(); T = V@np.diag([1]*(N//2)+[-1]*(N//2))@V.conj().T; th = [2*np.pi*k/6 for k in ((0, 2, 4) if sg > 0 else (1, 3, 5))]; W = q(); fu = lambda f: (W*np.array([f(t) for t in th]*(N//3)))@W.conj().T
    U = fu(lambda t: np.exp(1j*t)); S = T if sg > 0 else 1j*T; L, R = U.conj().T@S.conj().T, U@S; H = np.exp(1j*rad(a))*L+np.exp(1j*rad(b))*R; H = H+H.conj().T
    c = np.exp(-1j*rad(a))*(1 if sg > 0 else 1j)                          # H = c T U + c* U* T + d U T + d* T U*, with d = e(b) S/T
    d = np.exp(1j*rad(b))*(1 if sg > 0 else 1j); anti = abs(c-d) < 1e-9; comm = abs(c+d) < 1e-9; assert anti != comm
    if anti: F = lambda t: 2*(c*np.exp(1j*t)).real; X = fu(F); ok = np.allclose(H, T@X+X@T)
    else: F = lambda t: 2*(c*np.exp(1j*t)).imag; X = fu(F); ok = np.allclose(H, 1j*(T@X-X@T))
    ev = [F(t) for t in th]; return "anticommutator" if anti else "commutator", ok, ev
exact = {"A": 2*math.sqrt(3), "B": math.sqrt(8+4*math.sqrt(3)), "C": math.sqrt(6+3*math.sqrt(3))}; top = {}
for nm, (a, b) in RULES.items():
    for sg in (1, -1):
        kind, ok, ev = ident(a, b, sg); bound = 2*max(map(abs, ev)) if kind == "anticommutator" else max(ev)-min(ev); top[nm] = max(top.get(nm, 0), bound); dist = len(set(np.round(ev, 9))) == 3
        print("   rule %s, -1 -> %+d: %s with F(U), identity checked: %s; F's three values %s (all different: %s); bound %s = %.7f" % (nm, sg, kind, ok, np.round(ev, 5), dist, "2 max|F|" if kind == "anticommutator" else "max F - min F", bound))
    print("      -> rule %s: %.9f; closed form %.9f" % (nm, top[nm], exact[nm])); assert abs(top[nm]-exact[nm]) < 1e-9
src = open("cascade_check.py").read().split('OUT = {}')[0]; import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(src)                  # the group, the program and the representations of cascade_check.py
print("\n== 2a. The swap L <-> R and the mirror on the classes (a + b, 12 a)")
cls = lambda a, b: ((a+b) % 360, (12*a) % 360)
for nm, (a, b) in {"trivial": (0, 0), **RULES}.items(): print("   rule %-7s class %s; swapped %s; mirrored %s; has a representative with equal phases: %s" % (nm, cls(a, b), cls(b, a), cls(-a, -b), any((a+30*k-b+30*k) % 360 == 0 for k in range(12))))
print("\n== 2b. Unequal strengths: H = p (L part) + q (R part), p = 1")
for nm, (a, b) in RULES.items():
    row = []
    for q in (1., .9, .7, .5, .25):
        G = cp.Variable((8, 8), hermitian=True); con = [G >> 0, cp.real(G[0, 0]) == 1]+[G[P[0]] == G[p] for P in ELS.values() for p in P[1:]]; ea, eb = np.exp(1j*rad(a)), q*np.exp(1j*rad(b))
        pr = cp.Problem(cp.Maximize(2*cp.real(ea*G[ELS[L][0]]+eb*G[ELS[R][0]])), con); pr.solve(solver=cp.CLARABEL, tol_gap_abs=1e-10, tol_gap_rel=1e-10, tol_feas=1e-10); bd = {}
        for d in (1, 2, 3, 4):
            bd[d] = -9.
            for sign in (1, -1):
                for ks in itertools.product(range(d+1), repeat=2):
                    for ku in itertools.product(range(d+1), repeat=3):
                        if sum(ks) != d or sum(ku) != d or (d > 1 and (max(ks) == d or max(ku) == d)): continue
                        def f(x):
                            s, u = rep(d, sign, ks, ku, x); X = ea*ev(WL, s, u)+eb*ev(WR, s, u); return -np.linalg.eigvalsh(X+X.conj().T)[-1]
                        for tr in range(1 if d == 1 else 2): bd[d] = max(bd[d], -f(np.zeros(1)) if d == 1 else -minimize(f, np.random.default_rng(tr+7).normal(size=d*(d-1)), method="BFGS").fun)
        row.append((q, round(pr.value, 6), next((d for d in bd if bd[d] > pr.value-1e-5), None), {d: round(float(x), 5) for d, x in bd.items()}))
    print("   rule %s:" % nm); [print("      q = %.2f: maximum %.6f, reached in dimension %s; best by dimension %s" % r) for r in row]
print("\n== 2c. On the histories: the largest share of |amplitude|^2 on one matrix, and the growth per move against the maximum")
for nm, (a, b) in {"trivial": (0, 0), **RULES}.items():
    psi = {E: 1+0j}; ph = {L: np.exp(1j*rad(a)), R: np.exp(1j*rad(b))}; ph[inv(L)] = ph[L].conjugate(); ph[inv(R)] = ph[R].conjugate(); rec = []; tot = 1.
    for n in range(1, 14):
        nw = defaultdict(complex)
        for g, z in psi.items():
            for m, p in ph.items(): nw[mul(g, m)] += z*p
        psi = {g: z for g, z in nw.items() if abs(z) > 1e-12}; t2 = sum(abs(z)**2 for z in psi.values()); rec.append((max(abs(z)**2 for z in psi.values())/t2, math.sqrt(t2/tot))); tot = t2
    print("   rule %-7s largest share after 4, 8, 13 moves: %.4f, %.4f, %.4f; growth of the norm in move 13: %.4f; the maximum: %.4f" % (nm, rec[3][0], rec[7][0], rec[12][0], rec[12][1], {"trivial": 4., **exact}[nm]))
print("\n== 3. Do this seat's own numbers occur in the seat's RESULTS.md? (searched for one by one; its digits are not printed)")
try:
    t = open("/tmp/results_sm2.md").read()
    for w, lab in (("3.464", "A's maximum"), ("3.346", "C's maximum"), ("3.864", "B's maximum"), ("0.415", "count by size"), ("1/2", "count by moves"), ("order 12", "order of A's image"), ("order 6", "group of the doublet"), ("dimension 2", "A, C"), ("dimension 1", "B"), ("(90, 90)", "A"), ("(15, 165)", "C"), ("(15, -15)", "B")): print("   %-10s %-22s %s" % (w, lab, w in t))
except FileNotFoundError: print("   (file not here)")
