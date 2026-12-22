#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0201, the complete m004 cusp Dirac, recomputed from the card's definitions. Standard library and sympy.

    python3 relays/claims/banking/code/sm2_Q0201_cusp.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0201_cusp.py --control  # the warp frozen (A in place of e^t A): the square loses its -e^t A term, exit 1

  * The conjugation:
    - the Dirac on dt^2 + e^(-2t) g_T is C (d_t + (1/2)(log vol)') + e^t A_0, with vol = e^(-2t) and A_0 = C A;
    - with psi = e^t u (u = e^(-t) psi), e^(-t) D e^t is C (d_t + e^t A), applied to a general u(t).
  * The square:
    - with C, A matrices satisfying C^2 = -1 and C A = -A C (C = i sigma_3 and A = a sigma_1 + b sigma_2 with a, b real symbols),
      D^2 u = -u'' + e^(2t) A^2 u - e^t A u, for a general u(t).
  * The tail bound:
    - for |mu| >= a > 0, t >= R and a e^R >= 2: e^(2t) mu^2 - e^t |mu| >= (a^2/2) e^(2R) (symbolic, by x = e^t |mu| >= 2);
    - it fails at a e^R = 1/2;
    - the quadratic form of -d_t^2 + e^(2t) A^2 - e^t A on an eigenvector of A is <u', u'> + int (e^(2t) mu^2 - e^t mu)|u|^2.
  * The Weyl sequence:
    - on A v = 0, C v = s i v (s = +-1), with u_n = e^(-s i lambda t) phi((t - 2n)/n) v and phi(x) = (1 - x^2)^3 on |x| < 1:
      (D - lambda) u_n = C phi'/n v;
    - ||(D - lambda) u_n||^2/||u_n||^2 = 39/(10 n^2) exactly -> 0, at lambda in {0, 1, -2.5, 7} for both s.
  * Spin restriction, in m004's exact holonomy over Z[omega] (a = [[1, 1], [0, 1]], b = [[1, 0], [-omega, 1]]):
    - a word w with w a w^-1 = +-b is found among words of length <= 8 (exact Z[omega] arithmetic), so a and b are conjugate
      (in the image; the meridians a, b are the knot group's conjugate generators) and the map a, b -> 1 mod 2 is a
      homomorphism (every relator of the group, a word in conjugates of a and b, has even exponent sum, since the relator
      w a w^-1 b^-1 that this exhibits does);
    - the longitude b A B a a B A b (= -[[1, 2 + 4 omega], [0, 1]]) has exponent sum 0, so the class is 0 on it and 1 on the meridian a;
    - the two spin structures differ on the meridian only, both bounding on the longitude.
Premises not recomputed: Q0008's flat connections, their semispin grading, the counts 8, 0, 0, 0 and the 120 even coefficients;
the essential self-adjointness cutoff and the Rellich step are the card's cited argument.
"""
import sys, itertools
import sympy as sp

CONTROL = "--control" in sys.argv
ok = {}
t = sp.Symbol("t", real=True); a, b = sp.symbols("a b", real=True)
C = sp.I * sp.Matrix([[1, 0], [0, -1]]); A = sp.Matrix([[0, a - sp.I * b], [a + sp.I * b, 0]])
ok["relations"] = C * C == -sp.eye(2) and sp.simplify(C * A + A * C) == sp.zeros(2, 2) and A.H == A
u = sp.Matrix([sp.Function("u1")(t), sp.Function("u2")(t)])
warp = 1 if CONTROL else sp.exp(t)
D = lambda f: C * (sp.diff(f, t) + warp * A * f)
# the conjugation: psi = e^t u, the warped Dirac C (d_t + (1/2) d_t log vol) psi + e^t (C A) psi, then e^(-t) times it
vol = sp.exp(-2 * t); psi = sp.exp(t) * u
Dw = C * (sp.diff(psi, t) + sp.diff(sp.log(vol), t) / 2 * psi) + sp.exp(t) * C * A * psi
ok["conjugation"] = sp.simplify(sp.exp(-t) * Dw - D(u)) == sp.zeros(2, 1)
sq = sp.simplify(D(D(u)) - (-sp.diff(u, t, 2) + sp.exp(2 * t) * A * A * u - sp.exp(t) * A * u))
ok["square"] = sq == sp.zeros(2, 1)
# the tail bound
mu, aa, R = sp.symbols("mu a R", positive=True); X = sp.Symbol("x", positive=True)
# with x = e^t mu >= e^R a >= 2: x^2 - x >= x^2/2 >= (a e^R)^2/2
ok["tail bound"] = (sp.simplify((X ** 2 - X) - X ** 2 / 2 - X * (X - 2) / 2) == 0
                    and all((sp.exp(2 * tt) * m ** 2 - sp.exp(tt) * m - aa_ ** 2 / 2 * sp.exp(2 * RR)).evalf() >= 0
                            for aa_ in (sp.Rational(1, 3), 1, 5) for RR in (sp.log(2 / aa_), sp.log(2 / aa_) + 1)
                            for tt in (RR, RR + sp.Rational(1, 2), RR + 3) for m in (aa_, 2 * aa_, 10 * aa_))
                    and (sp.exp(2 * sp.log(sp.Rational(1, 2))) - sp.exp(sp.log(sp.Rational(1, 2))) < 0))      # a e^R = 1/2, mu = a, t = R
# the quadratic form on an eigenvector of A (mu): integrating by parts with compact support, <-f'' + (e^(2t) mu^2 - e^t mu) f, f> = |f'|^2 + ...
f_ = (t - 1) ** 3 * (3 - t) ** 3; m_ = sp.Rational(3, 2)
lhs = sp.integrate((-sp.diff(f_, t, 2) + (sp.exp(2 * t) * m_ ** 2 - sp.exp(t) * m_) * f_) * f_, (t, 1, 3))
rhs = sp.integrate(sp.diff(f_, t) ** 2 + (sp.exp(2 * t) * m_ ** 2 - sp.exp(t) * m_) * f_ ** 2, (t, 1, 3))
ok["form"] = sp.simplify(lhs - rhs) == 0
# the Weyl sequence
n = sp.Symbol("n", positive=True); x = sp.Symbol("x", real=True)
phi = (1 - x ** 2) ** 3
weyl = True
for s in (1, -1):
    v = sp.Matrix([1, 0]) if s == 1 else sp.Matrix([0, 1])            # C v = s i v
    assert C * v == s * sp.I * v
    for lam in (0, 1, sp.Rational(-5, 2), 7):
        ph = phi.subs(x, (t - 2 * n) / n)
        un = sp.exp(-s * sp.I * lam * t) * ph * v
        # A v = 0 on the zero channel: D = C d_t there
        res = sp.simplify(C * sp.diff(un, t) - lam * un - C * sp.diff(ph, t) * sp.exp(-s * sp.I * lam * t) * v)
        weyl &= res == sp.zeros(2, 1)
num = sp.integrate(sp.diff(phi, x) ** 2, (x, -1, 1)) / n; den = sp.integrate(phi ** 2, (x, -1, 1)) * n
ratio = sp.simplify(num / den)
ok["Weyl"] = weyl and sp.limit(ratio, n, sp.oo) == 0
# spin restriction in the exact holonomy
# Z[omega] as pairs (x, y) = x + y omega, omega^2 = -1 - omega
def zm(p, q): return (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0] - p[1] * q[1])
def za(p, q): return (p[0] + q[0], p[1] + q[1])
def zn(p): return (-p[0], -p[1])
def mm(X, Y): return tuple(tuple(za(zm(X[i][0], Y[0][j]), zm(X[i][1], Y[1][j])) for j in range(2)) for i in range(2))
def minv(X): return ((X[1][1], zn(X[0][1])), (zn(X[1][0]), X[0][0]))          # det 1
def mneg(X): return tuple(tuple(zn(e) for e in r) for r in X)
Z0, Z1 = (0, 0), (1, 0)
Am = ((Z1, Z1), (Z0, Z1)); Bm = ((Z1, Z0), ((0, -1), Z1))
G = {"a": Am, "A": minv(Am), "b": Bm, "B": minv(Bm)}
def word(w):
    M = ((Z1, Z0), (Z0, Z1))
    for ch in w: M = mm(M, G[ch])
    return M
inv = {"a": "A", "A": "a", "b": "B", "B": "b"}
conj = None; sgn_c = 0
for L in range(1, 9):
    for w in itertools.product("aAbB", repeat=L):
        if any(w[i] == inv[w[i + 1]] for i in range(L - 1)): continue
        W = word(w); P_ = mm(mm(W, Am), minv(W))
        if P_ == Bm or P_ == mneg(Bm): conj = "".join(w); sgn_c = 1 if P_ == Bm else -1; break
    if conj: break
lon = "bABaaBAb"
exps = lambda w: sum(1 if ch in "ab" else -1 for ch in w)
ok["spin"] = (conj is not None and word(lon) == mneg(((Z1, (2, 4)), (Z0, Z1)))
              and exps(lon) == 0 and exps("a") == 1 and exps(conj + "a" + "".join(inv[c] for c in reversed(conj)) + "B") == 0)
print("C^2 = -1, CA = -AC, A hermitian %s; e^(-t) D_warped e^t = C (d_t + e^t A) %s; D^2 = -d_t^2 + e^(2t) A^2 - e^t A %s"
      % (ok["relations"], ok["conjugation"], ok["square"]))
print("tail bound (a^2/2) e^(2R) for a e^R >= 2, failing at a e^R = 1/2 %s; quadratic form by parts %s; Weyl: (D - lambda) u_n = C phi' v, ratio %s -> 0 %s"
      % (ok["tail bound"], ok["form"], ratio, ok["Weyl"]))
print("m004: %s a %s^-1 = %sb; longitude %s exponent sum %d, meridian 1: the mod-2 class flips the meridian only %s"
      % (conj, conj, "" if sgn_c == 1 else "-", lon, exps(lon), ok["spin"]))
print("DECISIVE: the cusp Dirac conjugates to C (d_t + e^t A) with square -d_t^2 + e^(2t) A^2 - e^t A, given C^2 = -1 and CA = -AC: %s"
      % (ok["relations"] and ok["conjugation"] and ok["square"]))
print("DECISIVE: a gap a of A gives the tail form bound (a^2/2) e^(2R) once a e^R >= 2, and a zero vector with C v = s i v gives Weyl sequences at every real lambda: %s"
      % (ok["tail bound"] and ok["form"] and ok["Weyl"]))
print("DECISIVE: in m004's holonomy the meridians are conjugate and the longitude has exponent sum 0, so both spin signs restrict bounding on the longitude: %s" % ok["spin"])
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every claim reproduces" if good else "the checks do not reproduce: %s" % [k_ for k_, v in ok.items() if not v]))
sys.exit(0 if good else 1)
