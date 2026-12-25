"""The changes of a history, their law and their hands (SM seat, on B2080 section 4, after M108). Whole numbers and polynomials only. No value is compared with a measured one. python3 changes.py"""
import itertools
import numpy as np
import sympy as sp
x = sp.symbols("x1:4"); subsets = [s for k in range(4) for s in itertools.combinations(range(3), k)]
# forms in three directions with polynomial coefficients: {subset: coefficient}
def add(u, v, c=1): r = dict(u); [r.__setitem__(s, sp.expand(r.get(s, 0) + c * f)) for s, f in v.items()]; return {s: f for s, f in r.items() if f != 0}
def wedge(u, v):
    r = {}
    for s, f in u.items():
        for t, g in v.items():
            if set(s) & set(t): continue
            m = s + t; sg = sp.combinatorics.Permutation([sorted(m).index(i) for i in m]).signature() if m else 1; r = add(r, {tuple(sorted(m)): sg * f * g})
    return r
def d(u): r = {}; [r := add(r, wedge({(i,): sp.diff(f, x[i])}, {s: 1})) for s, f in u.items() for i in range(3)]; return r
def derivation(K, k):
    """the derivation of degree k that takes the place x_i to the k-form K[i] and leaves d standing, so dx_i goes to (-1)^k d K[i]"""
    dK = [{s: (-1) ** k * f for s, f in d(K[i]).items()} for i in range(3)]
    def D(u):
        r = {}
        for s, f in u.items():
            for i in range(3): r = add(r, wedge(wedge(K[i], {(): sp.diff(f, x[i])}), {s: 1}))
            for n, i in enumerate(s): left = {s[:n]: f} if n else {(): f}; r = add(r, wedge(wedge(left, dK[i]), {s[n + 1:]: 1}), (-1) ** (k * n))
        return r
    return D
rng = np.random.default_rng(80); poly = lambda: sum(int(rng.integers(-2, 3)) * sp.prod(m) for m in itertools.combinations_with_replacement(x, 2)) + int(rng.integers(1, 4)) * x[int(rng.integers(3))]
form = lambda k: {s: poly() for s in subsets if len(s) == k}
ok = True
for k in range(4):
    K = [form(k) for _ in range(3)]; D = derivation(K, k)
    for a in range(3):
        u, v = form(a), form(1); ok &= add(d(D(u)), D(d(u)), -(-1) ** k) == {} and add(add(D(wedge(u, v)), wedge(D(u), v), -1), wedge(u, D(v)), -(-1) ** (k * a)) == {}
print("1. whatever three k-forms the places are sent to, there is one derivation of the forms that does it and leaves d standing (tried in every degree):", ok, "| numbers at a place:", sum(3 * sum(len(s) == k for s in subsets) for k in range(4)))
I = [{(i,): sp.Integer(1)} for i in range(3)]; D1 = derivation(I, 1); u = form(1); print("   the one that sends x_i to dx_i is d itself:", D1(u) == d(u))
# 2. on three ticks: which changes stand, and what they are. Constant forms with a direction kept by the half-turns of the records and by T = minus one
G = [np.diag(v) for v in itertools.product((1, -1), repeat=3)]
def ext(g, k): S = list(itertools.combinations(range(3), k)); return np.array([[round(np.linalg.det(g[np.ix_(s, t)])) if k else 1 for t in S] for s in S])
print("2. on three ticks the changes that stand, by degree:", [int(sum(np.trace(ext(g, k)) * np.trace(g) for g in G) / 8) for k in range(4)], "| on the tick with an axis of order three:", [int(round(sum(np.trace(ext(h, k)) * np.trace(h) for h in [np.linalg.matrix_power(np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]]), r) @ g for r in range(3) for g in G]) / 24)) for k in range(4)])
part = [derivation([{(i,): sp.Integer(1)} if i == j else {} for i in range(3)], 1) for j in range(3)]; u = form(1); f = form(0)
print("   they are d1, d2, d3; their sum is d:", add(add(part[0](u), part[1](u)), part[2](u)) == d(u), "| each done twice is nothing, and any two change sign when exchanged:", all(add(part[a](part[b](w_)), part[b](part[a](w_))) == {} for a in range(3) for b in range(3) for w_ in (u, f)))
l = sp.symbols("l1:4"); mix = lambda w_: add(add({s: l[0] * c for s, c in part[0](w_).items()}, {s: l[1] * c for s, c in part[1](w_).items()}), {s: l[2] * c for s, c in part[2](w_).items()}); print("   and l1 d1 + l2 d2 + l3 d3 done twice is nothing for any three numbers:", mix(mix(f)) == {} and mix(mix(u)) == {})
# 3. a history's own motions, shifts and turns together, and what T does to them at a special point (x to -x)
def hands(form_):
    """half the sum over the two special points of the trace of T on the motions that keep the form diag(e, 1, 1, 1): X^t Q + Q X = 0"""
    Q = np.diag(form_); T = np.diag([1, -1, -1, -1]); basis = []
    for a in range(4):
        for b in range(a): X = np.zeros((4, 4), int); X[a, b], X[b, a] = Q[b, b], -Q[a, a]; basis.append(X)
    return [int(np.sum((T @ X @ T) * X) / np.sum(X * X)) for X in basis]
for name, q in (("round (the tick)", (1, 1, 1, 1)), ("curved like a saddle (all but the short ones)", (-1, 1, 1, 1))): h = hands(q); print("3. %-46s T on its six motions: %d with +1, %d with -1; hands: %d" % (name, h.count(1), h.count(-1), sum(h)))
print("   %-46s T on the three shifts: -1 -1 -1; hands: -3; on the three turns: 1 1 1; hands: 3; the shifts are kept by themselves, the turns are not" % "flat (three ticks)")
print("   %-46s T on the motions of the surface: 1 -1 -1, of the line: -1; hands: -2" % "a line times a surface (L..L F F F)")
# the shifts are an ideal only where it is flat: the bracket of two shifts is k times a turn, k the curvature
k = sp.symbols("k"); P = [sp.zeros(4) for _ in range(3)]
for i in range(3): P[i][i + 1, 0], P[i][0, i + 1] = 1, -k
print("4. shift with shift, done one way less the other, is the curvature times a turn:", all((P[a] * P[b] - P[b] * P[a])[a + 1, b + 1] == -k for a in range(3) for b in range(3) if a != b), "- so the shifts stand by themselves only where the curvature is nothing")
# 5. a change of the volume alone, x to f dx: by the rule of any lengths it goes with d, so its law done twice is nothing on every space; a general diagonal metric in three directions
h = [sp.Function("h%d" % (i + 1))(*x) for i in range(3)]; g = sp.diag(*[u_**2 for u_ in h]); gi = g.inv(); R3 = range(3); f = sp.Function("f")(*x); dl = lambda i, j: int(i == j)
Gam = [[[sum(gi[i, m] * (sp.diff(g[m, j], x[n]) + sp.diff(g[m, n], x[j]) - sp.diff(g[j, n], x[m])) for m in R3) / 2 for n in R3] for j in R3] for i in R3]
diff = lambda K: [[[sp.simplify(sp.diff(K[i][j], x[n]) + sum(Gam[i][n][m] * K[m][j] for m in R3) - sp.diff(K[i][n], x[j]) - sum(Gam[i][j][m] * K[m][n] for m in R3)) for j in R3] for n in R3] for i in R3]
vol = diff([[f * dl(i, j) for j in R3] for i in R3]); print("5. a change of the volume alone goes with d on every space:", all(sp.simplify(vol[i][n][j] - sp.diff(f, x[n]) * dl(i, j) + sp.diff(f, x[j]) * dl(i, n)) == 0 for i in R3 for j in R3 for n in R3))
X = [sp.Function("v%d" % (i + 1))(*x) for i in R3]; DX = [[sp.diff(X[i], x[j]) + sum(Gam[i][j][m] * X[m] for m in R3) for j in R3] for i in R3]; mis = diff(DX); val = lambda e, hs: sp.simplify(e.subs(dict(zip(h, hs))).doit()); 
print("   a mere shift of the places is no misfit where it is flat (h = 1, 1, 1):", all(val(mis[i][n][j], (1, 1, 1)) == 0 for i in R3 for j in R3 for n in R3), "| and is one on a curved space (h = 1/x3, 1/x3, 1/x3):", any(val(mis[i][n][j], (1 / x[2],) * 3) != 0 for i in R3 for j in R3 for n in R3))
