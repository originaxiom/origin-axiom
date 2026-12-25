"""The closed tick read up to the half-turn: its group of motions, and its ladder of waves, functions and one-forms, even and odd under h. Exact counts."""
from fractions import Fraction as Q
from itertools import product
from math import sqrt, pi, exp
import sympy as sp
I = sp.eye(3); D = lambda *v: sp.diag(*v)
mul = lambda g, k: (g[0] * k[0], g[0] * k[1] + g[1])
inv = lambda g: (g[0].inv(), -(g[0].inv() * g[1]))
def wrd(*g):
    r = (I, sp.zeros(3, 1))
    for x in g: r = mul(r, x)
    return r
# T A 1/T = B A, T B 1/T = A, T^6 = 1 (B2064, section 5)
v = sp.symbols("v0:9"); RA, RB = D(1, -1, -1), D(-1, 1, -1); RC = RA * RB
perm = None
for p in product((0, 1, 2), repeat=3):
    if len(set(p)) < 3: continue
    C = sp.zeros(3, 3)
    for i, j in enumerate(p): C[j, i] = 1
    if C.det() == 1 and C * RA * C.T == RB * RA and C * RB * C.T == RA: perm = C
A, B, T = (RA, sp.Matrix(v[:3])), (RB, sp.Matrix(v[3:6])), (-perm, sp.Matrix(v[6:]))
eq = list(wrd(T, A, inv(T))[1] - wrd(B, A)[1]) + list(wrd(T, B, inv(T))[1] - A[1]) + list(wrd(*[T] * 6)[1])
sol = sp.solve(eq, v, dict=True)[0]; free = [x for x in v if x not in sol]
sub = lambda g: (g[0], g[1].subs(sol))
A, B, T = map(sub, (A, B, T)); T0 = {x: 0 for x in free}
# origin at T's own point; one length is left
w = sp.symbols("w0:3"); c = sp.solve(list(T[0] * sp.Matrix(w) + T[1] - sp.Matrix(w)), w, dict=True)[0]
sh = (I, sp.Matrix(w).subs(c)); A, B, T = ((g[0], g[1].applyfunc(sp.expand)) for g in (wrd(inv(sh), g, sh) for g in (A, B, T)))
left = sorted(set().union(*(set(g[1].free_symbols) for g in (A, B, T))), key=str)
J = sp.Matrix(list(A[1]) + list(B[1]) + list(T[1])).jacobian(left)
print("free lengths:", J.rank())
s = [x for x in (A[1] + B[1]) if x != 0][0]; val = sp.solve(s - sp.Rational(1, 2), left[0])[0]
A, B, T = ((g[0], g[1].subs(left[0], val)) for g in (A, B, T))
# the half-turn: h A h = 1/A, h B h = 1/B, h h = 1
hs = []
for d in product((1, -1), repeat=3):
    h = (D(*d), sp.Matrix(w)); e = list(wrd(h, A, inv(h))[1] - inv(A)[1]) + list(wrd(h, B, inv(h))[1] - inv(B)[1]) + list(wrd(h, h)[1])
    r = sp.solve(e, w, dict=True)
    if r and wrd(h, A, inv(h))[0] == inv(A)[0]: hs.append((h[0], h[1].subs(r[0])))
hs = [h for h in hs if h[0].det() == 1 and not h[1].free_symbols]
assert len(hs) == 1; h = hs[0]
print("h turns by", list(h[0].diagonal()), "and shifts by", list(h[1]))
key = lambda g: (tuple(int(x) for x in g[0]), tuple(Q(int(sp.Rational(x).p), int(sp.Rational(x).q)) for x in g[1]))
def close(gens):
    """group modulo whole shifts"""
    m = lambda g: (g[0], tuple(x % 1 for x in g[1])); gens = [m(key(g)) for g in gens]
    def mu(a, b): return (tuple(sum(a[0][3 * i + k] * b[0][3 * k + j] for k in range(3)) for i in range(3) for j in range(3)),
                          tuple((sum(a[0][3 * i + k] * b[1][k] for k in range(3)) + a[1][i]) % 1 for i in range(3)))
    S = {((1, 0, 0, 0, 1, 0, 0, 0, 1), (Q(0),) * 3)}; todo = list(S)
    while todo:
        x = todo.pop()
        for g in gens:
            y = mu(x, g)
            if y not in S: S.add(y); todo.append(y)
    return S
G, G2 = close((A, B, T)), close((A, B, T, h))
pure = sorted(x[1] for x in G2 if x[0] == (1, 0, 0, 0, 1, 0, 0, 0, 1))
print("motions modulo whole shifts:", len(G), "and with h", len(G2), "; pure shifts with h:", [tuple(map(str, p)) for p in pure])
odd = G2 - G
import cmath
R = 18
byN = {}
for n in product(range(-R, R + 1), repeat=3):
    N = sum(x * x for x in n)
    if N <= 324: byN.setdefault(N, []).append(n)
def tr(N, S, form):
    t = 0
    for (M, sft) in S:
        k = M[0] + M[4] + M[8] if form else 1
        f = [float(x) for x in sft]
        for n in byN[N]:
            if all(M[j] * n[0] + M[3 + j] * n[1] + M[6 + j] * n[2] == n[j] for j in (0, 1, 2)): t += k * cmath.exp(2j * pi * (n[0] * f[0] + n[1] * f[1] + n[2] * f[2]))
    assert abs(t.imag) < 1e-5; return t.real
def count(N, form):
    a, b = tr(N, G, form), tr(N, odd, form); e, o = (a + b) / len(G2), (a - b) / len(G2)
    assert abs(e - round(e)) < 1e-6 and abs(o - round(o)) < 1e-6; return round(e), round(o)
print("mass squared in units of (2 pi / cell)^2; waves even / odd under h")
F, O = {}, {}
for N in sorted(byN):
    F[N], O[N] = count(N, 0), count(N, 1)
    if N <= 12: print(f"{N:3d}  bosons with spin one {F[N]}   scalars {tuple(o - f * (N > 0) for o, f in zip(O[N], F[N]))}")
fe, fo = min(N for N in F if N and F[N][0]), min(N for N in F if F[N][1])
print("lightest heavy copy of a gluon:", fe, " lightest boson outside the Standard Model's:", fo, " ratio of masses", round(sqrt(fo / fe), 4), " on the folded circle 0.5")
# what makes the three couplings differ: even less odd, for small t (strands: t^-1/2; points: constant)
def tw(t, Y): return sum((Y[N][0] - Y[N][1]) * exp(-t * N) for N in Y)
for nmY, Y in (("functions", F), ("one-forms", O)):
    t1, t2 = .05, .06                                               # small, so that motions with no fixed point do not matter
    a = (tw(t1, Y) - tw(t2, Y)) / (t1 ** -.5 - t2 ** -.5); b = tw(t1, Y) - a * t1 ** -.5
    print(nmY, "even less odd =", round(a, 5), "/ sqrt t +", round(b, 5), "; check at t = 0.055:", round(tw(.055, Y) - a * .055 ** -.5 - b, 7))
    globals()["ab" + nmY[0]] = (a, b)
q = lambda i: -11 / 3 * abf[i] + abo[i] / 6
print("running of the difference: strands", round(q(0), 5), " points", round(q(1), 5), " (-67/48 =", round(-67 / 48, 5), "); light forces alone", round(-11 / 3, 5))
