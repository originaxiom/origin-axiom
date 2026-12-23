"""Second post hoc to card W-G3. No input files.
5 the characters of the knot's image at deeper levels (2-power 8 and 16; 3 and 9; 12); 6 the same rule read at the two primes of norm 7."""
import itertools, sys
from fractions import Fraction as Fr
import numpy as np
bad = []
def ck(n, ok): print(("ok    " if ok else "FAILS ")+n, flush=True); (None if ok else bad.append(n))
def make(m):
    def mul(g, h):
        a, b, c, d, e, f, p, q = g; A, B, C, D, E, F, P, Q = h                 # entries x + y w, rows first, w^2 = -1 - w
        bD = b*B; dF = d*F; r1 = (a*A-bD+c*E-dF) % m; s1 = (a*B+b*A-bD+c*F+d*E-dF) % m
        bd = b*D; dq = d*Q; r2 = (a*C-bd+c*P-dq) % m; s2 = (a*D+b*C-bd+c*Q+d*P-dq) % m
        fb = f*B; qf = q*F; r3 = (e*A-fb+p*E-qf) % m; s3 = (e*B+f*A-fb+p*F+q*E-qf) % m
        fd = f*D; qq = q*Q; r4 = (e*C-fd+p*P-qq) % m; s4 = (e*D+f*C-fd+p*Q+q*P-qq) % m
        return r1, s1, r2, s2, r3, s3, r4, s4
    n = lambda *x: tuple(v % m for v in x)
    return mul, {"a": n(1, 0, 1, 0, 0, 0, 1, 0), "A": n(1, 0, -1, 0, 0, 0, 1, 0), "b": n(1, 0, 0, 0, 0, -1, 1, 0), "B": n(1, 0, 0, 0, 0, 1, 1, 0)}, n(1, 0, 0, 0, 0, 0, 1, 0)
def size(gs, mul, one):
    S = {one}; st = [one]
    while st:
        x = st.pop()
        for g in gs:
            y = mul(x, g)
            if y not in S: S.add(y); st.append(y)
    return S
print("5. the abelian quotient, order(G) / order(normal closure of [a, b])"); AB = {}
for m, full in ((4, 320), (8, 320*64), (16, 320*64*64), (3, 648), (9, 648*729), (12, 320*648)):
    mul, G, one = make(m); N = len(size((G["a"], G["b"]), mul, one)); c = mul(mul(G["a"], G["b"]), mul(G["A"], G["B"])); gens = {c}
    for _ in range(3): gens |= {mul(mul(G[s], h), G[s.swapcase()]) for h in gens for s in "abAB"}
    pick = sorted(gens)[::max(1, len(gens)//4)][:4]+[c]; H = size(pick, mul, one)
    while True:
        out = [h for h in gens if h not in H] or [y for h in pick for s in "abAB" for y in (mul(mul(G[s], h), G[s.swapcase()]),) if y not in H]
        if not out: break
        pick.append(out[0]); gens.add(out[0]); H = size(pick, mul, one)
    AB[m] = N//len(H); print("   level %2d: order %8d (expected %8d), commutator subgroup %7d, abelian quotient %d" % (m, N, full, len(H), AB[m]), flush=True); ck("order as expected at level %d" % m, N == full)
ck("2-power levels 4, 8 and 16: Z/4 each", AB[4] == AB[8] == AB[16] == 4); ck("levels 3 and 9: Z/3 each", AB[3] == AB[9] == 3); ck("level 12: 12", AB[12] == 12)
print("\n6. the primes of norm 7: E a representation of SL(2, 7) on functions on the projective line, minus the constants (Steinberg, dimension 7)")
LONG = "BabAAbaB"; third, half = Fr(1, 3), Fr(1, 2)
for w in (2, 4):
    M = {"a": (1, 1, 0, 1), "A": (1, -1, 0, 1), "b": (1, 0, -w, 1), "B": (1, 0, w, 1)}; mu = lambda g, h: ((g[0]*h[0]+g[1]*h[2]) % 7, (g[0]*h[1]+g[1]*h[3]) % 7, (g[2]*h[0]+g[3]*h[2]) % 7, (g[2]*h[1]+g[3]*h[3]) % 7)
    n = len(size([tuple(x % 7 for x in M[s]) for s in "ab"], mu, (1, 0, 0, 1))); pts = [(x, 1) for x in range(7)]+[(1, 0)]
    def nrm(v): return ((v[0]*pow(v[1], -1, 7)) % 7, 1) if v[1] % 7 else (1, 0)
    def perm(g): return np.array([[1. if nrm(((g[0]*q[0]+g[1]*q[1]) % 7, (g[2]*q[0]+g[3]*q[1]) % 7)) == p else 0. for q in pts] for p in pts])
    R = {s: perm(M[s]) for s in M}; L = np.eye(8)
    for c in LONG: L = L@R[c]
    def parts(d):                                                               # joint phases of a and L on the permutation representation, minus one trivial part
        out = {}
        for t in range(7):
            for l in range(7):
                x = sum(np.trace(np.linalg.matrix_power(R["a"], i)@np.linalg.matrix_power(L, j))*np.exp(-2j*np.pi*(i*t+j*l)/7) for i in range(7) for j in range(7))/49
                if abs(x) > 1e-9: out[Fr(t, 7), Fr(l, 7)] = int(round(x.real))
        out[Fr(0), Fr(0)] -= 1; return {k: v for k, v in out.items() if v}
    P = parts(7); W = {}
    for (t, l), k in P.items():
        for s in (third, -third):
            if (l+half) % 1 == half: x = -(t+s+half) % 1; W[x] = W.get(x, 0)+k   # F = 2 and the character of value -1
    print("   w = %d: order %d, parts of E %s\n      2 x E x (value -1), rank 14: walls %s" % (w, n, {(str(a), str(b)): k for (a, b), k in P.items()}, {str(x if x <= half else x-1): k for x, k in W.items()})); ck("order 336 and exactly two walls, +-1/6, once each", n == 336 and W == {Fr(1, 6): 1, Fr(5, 6): 1})
print("\n%d checks fail" % len(bad)); sys.exit(1 if bad else 0)
