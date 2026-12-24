"""Card M139: the anomaly of an adjoint E8 fermion in seven dimensions on Pin+ manifolds. Exact fractions; standard library only.   python3 anomaly7.py
Convention (Tachikawa and Yonekura): eta = (sum of the signs of the non-zero eigenvalues + dim ker)/2, the phase of the theory on X is exp(-2 pi i eta(X)), a reflection squaring to +1 is Pin+."""
import itertools
from fractions import Fraction as F
from math import comb
from collections import Counter
mod1 = lambda x: x-(x.numerator//x.denominator)
print("== 1. one fermion on real projective space, by a sum")
print("On the sphere S^2m in R^(2m+1), with spinors read in C^(2^m), the eigenspaces of the Dirac operator are the monogenic polynomials P_k of degree k (eigenvalue m + k) and x P_k (eigenvalue -(m + k)). Under x -> -x the first has parity k, the second k + 1. So RP^2m keeps one sign for each k, (-1)^k.")
def eta_rp(m):
    dim = lambda k: 2**m*(comb(k+2*m, 2*m)-(comb(k+2*m-1, 2*m) if k else 0)); assert all(dim(k) == 2**m*comb(k+2*m-1, 2*m-1) for k in range(30))
    n = 2*m; S = F(0); P = [F((-1)**0)]                                    # Abel sum of (-1)^k C(k+n-1, n-1) = (1 - x)^-n at x = -1; checked by Euler's transformation, exact for polynomials
    seq = [F(comb(k+n-1, n-1)) for k in range(4*n)]; d = seq[:]; S = F(0)
    for j in range(n+2): S += (-1)**j*d[0]/F(2)**(j+1); d = [q-p for p, q in zip(d, d[1:])]
    assert S == F(1, 2**n); return F(2**m)*S/2
for m in (1, 2, 3, 4): print("   eta(RP^%d) = %s" % (2*m, eta_rp(m)), "(dimension 4: order %d for a Dirac fermion, 16 for a Majorana one, as known)" % eta_rp(m).denominator if m == 2 else "(dimension 8: order 32, as in the literature)" if m == 4 else "")
e8 = eta_rp(4); e4 = eta_rp(2)
print("\n== 2. the adjoint of E8: roots, involutions, indices")
R = [tuple(F(s[0]) if i == p[0] else F(s[1]) if i == p[1] else F(0) for i in range(8)) for p in itertools.combinations(range(8), 2) for s in itertools.product((1, -1), repeat=2)]+[tuple(F(s, 2) for s in t) for t in itertools.product((1, -1), repeat=8) if sum(x < 0 for x in t) % 2 == 0]; assert len(R) == 240
dot = lambda u, v: sum(p*q for p, q in zip(u, v)); inv = Counter()
for v in R+[tuple(p+q for p, q in zip(R[0], s)) for s in R if dot(R[0], s) == 0]: inv[8+sum(1-2*(int(dot(v, r)) % 2) for r in R)] += 1            # g = exp(i pi v), v in the root lattice
print("   traces of the involutions exp(i pi v) on the 248 (v a root, or a sum of two orthogonal roots):", dict(inv), "| the identity: 248 | modulo 32:", {t % 32 for t in inv}, 248 % 32)
al = R[0]; br = Counter(int(dot(al, r)) for r in R); print("   the 248 under the SU(2) of a root: %d of weight 2, %d doublets, the rest singlets" % (br[2], br[1]//1), "-> sum of (weight)^2/2 over the 248 =", sum(int(dot(al, r))**2 for r in R)//2, " and of (weight)^4/24 =", F(sum(int(dot(al, r))**4 for r in R), 24))
c2, c4 = F(sum(int(dot(al, r))**2 for r in R), 2), F(sum(int(dot(al, r))**4 for r in R), 24)       # ch = 248 + c2 a + c4 a^2, a = x^2 the generator of H^4
print("   ch(248) = 248 + %s a + %s a^2 + ..." % (c2, c4))
index8 = lambda A8, ap1, aa: 248*A8+c2*F(-ap1, 24)+c4*aa
print("\n== 3. the phase -2 pi i eta on test spaces (X, a); eta modulo 1")
rows = []
for k in (0, 1, 2, 3): i = index8(0, 2*k, k*k); rows.append(("HP^2, a = %d u" % k, mod1(F(i)/2), k*k % 2, k % 2, 0)); assert i.denominator == 1    # p_1 = 2u, w_4 = u, Ahat = 0; on an orientable X eta = index/2 modulo 1
rows.append(("Bott manifold, a = 0", mod1(F(index8(1, 0, 0))/2), 0, 0, 0))
for p, q in ((1, 0), (1, 1), (0, 1), (2, 1)): i = index8(0, 2*(p+q), p*p+q*q); rows.append(("Gr(2, 4), a = (%d, %d)" % (p, q), mod1(F(i)/2), (p*p+q*q) % 2, (p+q) % 2, 0))   # p_1 = 2 s1^2, s1^2 = s2 + s11, Ahat = 0
for p, q in ((1, 1), (1, 0), (2, 3)): rows.append(("S^4 x S^4, a = (%d, %d)" % (p, q), mod1(F(index8(0, 0, 2*p*q))/2), 0, 0, 0))
for t, nm in [(248, "a = 0")]+[(t, "a = x^4, holonomy of trace %d" % t if t == -8 else "holonomy of trace %d" % t) for t in sorted(inv)]: rows.append(("RP^8, %s" % nm, mod1(t*e8), None, 0, None))
for j in (0, 1, 2): rows.append(("S^4 x RP^4, instanton number %d" % j, mod1(c2*j*e4), 0, j % 2, j % 2))                                  # w_4(RP^4) = C(5, 4) = 1 mod 2, w_1^4 = 1
for j in (0, 1): rows.append(("K3 x RP^4, instanton number %d" % j, mod1((248*2+c2*j)*e4), 0, j % 2, j % 2))
g = mod1(248*e8)
for nm, v, aa, aw4, aw14 in rows:
    base = g if nm.startswith("RP^8") else F(0); print("   %-44s eta = %-5s  a w_4 = %d  -> formula (24 eta_1 + a w_4 / 2): %s" % (nm, v, aw4, mod1(base+F(aw4, 2)) == v)); assert mod1(base+F(aw4, 2)) == v
print("   w_4(RP^8) = C(9, 4) = %d = 0 mod 2; Pin+: w_2(RP^8) = C(9, 2) = %d, w_2(RP^4) = C(5, 2) = %d, both 0 mod 2" % (comb(9, 4), comb(9, 2), comb(5, 2)))
print("\n== 4. repairs: n+ and n- adjoints, m+ and m- neutral fermions, for the two signs of the reflection. Conditions: 248 (n+ - n-) + (m+ - m-) = 0 mod 32, n+ + n- even (or a topological field for a w_4)")
sol = []
for np_, nm_, mp_, mm_ in itertools.product(range(0, 5), range(0, 5), range(0, 33), range(0, 33)):
    if np_ < 1 or np_ < nm_ or (mp_ and mm_): continue
    grav, gauge = (248*(np_-nm_)+mp_-mm_) % 32 == 0, (np_+nm_) % 2 == 0
    if grav: sol.append((248*(np_+nm_)+mp_+mm_, np_, nm_, mp_, mm_, gauge, np_-nm_))
print("   fields needed, smallest first: (count of seven-dimensional fermions, n+, n-, m+, m-, a w_4 cancelled too, net hands in units of one adjoint's)")
for s in sorted(sol)[:9]: print("     ", s)
print("   with both cancelled and a hand left:", min(s for s in sol if s[5] and s[6]), "| with adjoints alone:", min(s for s in sol if s[5] and s[6] and s[3] == s[4] == 0))
print("\n== 5. X^4 x N: a mapping torus is W^5 x Y^3 with W spin. w_4(W x Y) = w_4(W) = 0, since w_1(W) = w_2(W) = w_3(W) = 0 and w_4(W^5) = v_4 = 0 (4 > 5/2); W bounds, as the spin bordism group in dimension 5 is 0. So both parts are trivial there.")
