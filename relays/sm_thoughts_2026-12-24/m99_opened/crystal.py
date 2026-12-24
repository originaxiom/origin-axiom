"""The closed tick as a crystal's space, and the flat shadow of every odd run (SM seat, for M99). Exact rational arithmetic. No value is compared with a measured one. python3 crystal.py
The fibre's a, b go to screws with half-turns about x and y (the common point's i, j as turns); T goes to minus the turn of the cube, with a shift; the relations T a T^-1 = psi(a), T b T^-1 = psi(b) are linear in the shifts."""
import collections
import itertools
import numpy as np
import sympy as sp
A0, B0, ID = np.diag([1, -1, -1]), np.diag([-1, 1, -1]), np.eye(3, dtype=int)
inv = lambda w: tuple(-g for g in reversed(w))
def red(w):
    out = []
    for g in w:
        if out and out[-1] == -g: out.pop()
        else: out.append(g)
    return tuple(out)
def sub(w, im): return red([h for g in w for h in (im[g] if g > 0 else inv(im[-g]))])
LL, PP = {1: (1,), 2: (2, 1)}, {1: (2,), 2: (1,)}                                                     # L: a -> a, b -> ba keeps l = [a, b] exactly, P: a <-> b turns it round exactly, so T below is the turn along the end; the tick L P: a -> ba, b -> a
def auto(run):
    im = {1: (1,), 2: (2,)}
    for c in run: m = LL if c == "L" else PP; im = {g: sub(m[g], im) for g in (1, 2)}                  # im = im o m
    return im
q = {1: np.array([0, 1, 0, 0]), 2: np.array([0, 0, 1, 0])}
def qm(x, y): a, b, c, d = x; e, f, g, h = y; return np.array([a * e - b * f - c * g - d * h, a * f + b * e + c * h - d * g, a * g - b * h + c * e + d * f, a * h + b * g - c * f + d * e])
conj = lambda x: x * np.array([1, -1, -1, -1])
def qw(w):
    r = np.array([1, 0, 0, 0])
    for g in w: r = qm(r, q[g] if g > 0 else conj(q[-g]))
    return r
def turn(im):
    """the turn of the cube: the rotation R with R(i) = psi(i), R(j) = psi(j) on the quaternions' imaginary part, signs included"""
    c1, c2 = qw(im[1])[1:], qw(im[2])[1:]; return np.array([c1, c2, np.cross(c1, c2)]).T
def aff(w, tr):
    """(linear part, matrix of the shift in the unknowns) of a word in a, b"""
    W, V = ID.copy(), sp.zeros(3, 9)
    for g in w:
        G = {1: A0, 2: B0}[abs(g)]; s = sp.zeros(3, 9); o = 0 if abs(g) == 1 else 3
        for k in range(3): s[k, o + k] = 1
        if g < 0: s = -sp.Matrix(G) * s
        V = V + sp.Matrix(W) * s; W = W @ G
    return W, V
def shifts(run, sign):
    im = auto(run); WT = sign * turn(im); tau = sp.zeros(3, 9)
    for k in range(3): tau[k, 6 + k] = 1
    rows = []
    for g in (1, 2):
        G, s = aff((g,), None); H, v = aff(im[g], None)
        if (WT @ G != H @ WT).any(): return None
        rows.append(tau + sp.Matrix(WT) * s - v - sp.Matrix(H) * tau)
    return WT, sp.Matrix.vstack(*rows).nullspace()
order = lambda M: next(k for k in range(1, 13) if (np.linalg.matrix_power(M, k) == ID).all())
com = lambda x, y: red(x + y + inv(x) + inv(y))
tab, keep = collections.defaultdict(collections.Counter), True
for n in range(1, 8):
    for w in itertools.product(("L", "LP"), repeat=n):
        if sum(c == "LP" for c in w) % 2:
            run = "".join(w); im = auto(run); keep &= com(im[1], im[2]) == inv(com((1,), (2,))); tab[order(turn(im))][tuple((len(shifts(run, s)[1]) - 3) for s in (-1, 1))] += 1
print("every odd run to size 7 turns l round exactly:", keep, "| shifts beyond a change of origin, with T = minus the turn and with T = plus the turn, by the order of the turn:", {t: dict(c) for t, c in sorted(tab.items())})


def group(run):
    """the flat shadow of a run whose T has a fixed point: a, b, T about that point, for the solution with the scales all equal"""
    WT, ns = shifts(run, -1); M = sp.Matrix.hstack(*ns); sol = M[6:9, :].nullspace(); vs = [M * s_ for s_ in sol]; v = sum(vs, sp.zeros(9, 1)) if len(vs) > 1 else vs[0]; v = v / max(abs(x) for x in v) / 2
    return WT, len(sol), [np.array([sp.Rational(x) for x in v[k:k + 3]], dtype=object) for k in (0, 3)]


WT, free, (al, be) = group("LP"); print("the tick: T is", WT.tolist(), "of order", order(WT), "about its fixed point; free scales:", free, "| a: half-turn about x, shift", [str(x) for x in al], "| b: half-turn about y, shift", [str(x) for x in be])
mul = lambda g, h: (g[0] @ h[0], g[0].astype(object) @ h[1] + g[1]); z3 = np.array([sp.Integer(0)] * 3, dtype=object); a, b, T = (A0, al), (B0, be), (WT, z3)
def inverse(g): W = np.round(np.linalg.inv(g[0])).astype(int); return W, -(W.astype(object) @ g[1])
rel = lambda g, h: (g[0] == h[0]).all() and all(x == y for x, y in zip(g[1], h[1])); print("   relations T a = ba T, T b = a T:", rel(mul(T, a), mul(mul(b, a), T)), rel(mul(T, b), mul(a, T)), "| l = [a, b] is the shift", [str(x) for x in mul(mul(a, b), mul(inverse(a), inverse(b)))[1]], "with no turn:", bool((mul(mul(a, b), mul(inverse(a), inverse(b)))[0] == ID).all()), "| T moves l to minus itself:", rel(mul(mul(T, mul(mul(a, b), mul(inverse(a), inverse(b)))), inverse(T)), inverse(mul(mul(a, b), mul(inverse(a), inverse(b))))))
# the lattice of pure shifts and the 24 operations
gens = [a, b, T]; gens += [inverse(g) for g in gens]; key = lambda g: (tuple(g[0].ravel()), tuple(g[1])); ball = {key((ID, z3)): (ID, z3)}; fr = [(ID, z3)]
for _ in range(9):
    nf = []
    for g in fr:
        for h in gens:
            t = mul(g, h); k = key(t)
            if k not in ball and max(abs(x) for x in t[1]) <= 3: ball[k] = t; nf.append(t)
    fr = nf
lat = [t[1] for t in ball.values() if (t[0] == ID).all() and any(t[1])]; den = sp.ilcm(*[x.q for v_ in lat for x in v_]); LM = sp.Matrix([[x * den for x in v_] for v_ in lat]); from sympy.matrices.normalforms import hermite_normal_form
H = hermite_normal_form(LM.T.applyfunc(sp.Integer)) / den; print("   pure shifts: lattice with basis", H.T.tolist(), "from %d elements" % len(ball)); size = H[0, 0]
ops = {(tuple(g[0].ravel()), tuple((x / size) % 1 for x in g[1])) for g in ball.values()}; print("   operations modulo the lattice:", len(ops), "| with determinant +1:", sum(round(np.linalg.det(np.array(o[0]).reshape(3, 3))) == 1 for o in ops))
h_ = sp.Rational(1, 2)
def close(gs):
    S_ = {(tuple(ID.ravel()), (sp.Integer(0),) * 3)}; fr = list(S_)
    while fr:
        nf = []
        for g in fr:
            for h in gs:
                W, V = np.array(g[0]).reshape(3, 3), np.array(h[0]).reshape(3, 3); t = (tuple((W @ V).ravel()), tuple((sum(W[i][k] * h[1][k] for k in range(3)) + g[1][i]) % 1 for i in range(3)))
                if t not in S_: S_.add(t); nf.append(t)
        fr = nf
    return S_
m = lambda rows, s: (tuple(np.array(rows).ravel()), tuple(sp.Rational(x) for x in s))
P213 = [m([[-1, 0, 0], [0, -1, 0], [0, 0, 1]], (h_, 0, h_)), m([[-1, 0, 0], [0, 1, 0], [0, 0, -1]], (0, h_, h_)), m([[0, 0, 1], [1, 0, 0], [0, 1, 0]], (0, 0, 0))]; std = close(P213 + [m(-ID, (0, 0, 0))])
hit = []
for perm in itertools.permutations(range(3)):
    for sg in itertools.product((1, -1), repeat=3):
        Q = np.zeros((3, 3), int)
        for i, p in enumerate(perm): Q[i, p] = sg[i]
        for o in itertools.product((sp.Integer(0), h_), repeat=3):
            im = set()
            for W_, w_ in ops:
                W = Q @ np.array(W_).reshape(3, 3) @ Q.T; w = Q.astype(object) @ np.array(w_, dtype=object) + np.array(o, dtype=object) - W.astype(object) @ np.array(o, dtype=object); im.add((tuple(W.ravel()), tuple(x % 1 for x in w)))
            if im == std: hit.append((Q.tolist(), [str(x) for x in o]))
print("   the same group as Pa-3 (International Tables, no. 205: P2_1 3 with the inversion), after a change of axes and origin:", bool(hit), "| ways:", len(hit), "| the part with determinant +1 is P2_1 3 (198):", len(close(P213)) == 12)
# special points: fixed points of operations of order 6 with determinant -1, modulo the group
pts = set()
for W_, w_ in ops:
    W = np.array(W_).reshape(3, 3)
    if round(np.linalg.det(W)) == -1 and order(W) in (2, 6) and round(np.linalg.det(ID - W)) != 0:
        for e in itertools.product((-1, 0, 1, 2), repeat=3): x = sp.Matrix(ID - W).inv() * sp.Matrix([w_[i] + e[i] for i in range(3)]); pts.add(tuple(c % 1 for c in x))
orb = []
while pts:
    p = next(iter(pts)); o = {tuple((sum(np.array(W_).reshape(3, 3)[i][k] * p[k] for k in range(3)) + w_[i]) % 1 for i in range(3)) for W_, w_ in ops}; orb.append((sorted([str(c) for c in x] for x in o), len(ops) // len(o))); pts -= o
print("   special points in a cell, by class (members, size of the group that keeps one):", orb)

l_ = mul(mul(a, b), mul(inverse(a), inverse(b))); fix = lambda g: tuple(sp.Matrix(ID - g[0]).inv() * sp.Matrix(list(g[1]))); p1, p2 = fix(T), fix(mul(T, l_)); T2 = mul(T, T); which = lambda p: next(k for k, (o, _) in enumerate(orb) if [str(c % 1) for c in p] in o)
print("   T stands still at", [str(c) for c in p1], "and T l at", [str(c) for c in p2], ": classes", which(p1), which(p2), "| half of l apart:", all(2 * (y - x) in (z, -z) for x, y, z in zip(p1, p2, l_[1])), "| T T is a turn of order", order(T2[0]), "that keeps the direction of l:", list(T2[0].astype(object) @ l_[1]) == list(l_[1]))
# killing T T kills the group: the double of the tick's space closed with n = 1 is simply connected, so T T is the meridian of a knot in the three-sphere (its complement is the figure-eight's)
im2 = auto("LPLP"); print("   T T acts by a ->", im2[1], ", b ->", im2[2], "(1 = a, 2 = b): a = aba and b = ba leave only the trivial group")
# the wave: spinor x doublet, turns by unit quaternions; T-hat = (reflection's lift) x X; the constants left alone by the fibre, and T-hat on them
sm = [np.eye(2), -1j * np.array([[0, 1], [1, 0]]), -1j * np.array([[0, -1j], [1j, 0]]), -1j * np.diag([1, -1])]; su = lambda q_: sum(c * m_ for c, m_ in zip(q_, sm))
def lift(R):
    import math
    for q_ in itertools.product((-1, 0, 1), repeat=4):
        n_ = sum(x * x for x in q_)
        if n_ in (1, 2, 4):
            U = su(np.array(q_) / math.sqrt(n_)); im_ = [U @ m_ @ U.conj().T for m_ in sm[1:]]
            if all(np.allclose(im_[k], sum(R[i][k] * sm[1 + i] for i in range(3))) for k in range(3)): return U
for run, nm in (("LP", "the tick"), ("LPLPLP", "three ticks"), ("LLP", "add, add, swap (its flat shadow)")):
    R = turn(auto(run)); U = lift(R); half = np.trace(U).real / 2; fib = [np.kron(sm[k], sm[k]) for k in (1, 2)]; _, sv, vh = np.linalg.svd(np.vstack([f - np.eye(4) for f in fib])); null = vh[sv < 1e-9].conj()
    ev = {}
    for th in (sp.Rational(1, 12), sp.Rational(1, 4), sp.Rational(5, 12), sp.Rational(3, 4)): X = np.exp(2j * np.pi * float(th)) * U; That = -1j * np.kron(U, X); v0 = null[0]; ev[str(th)] = complex(np.round(np.vdot(v0, That @ v0), 6))
    print("the wave on %s: constants the fibre leaves alone: %d; T-hat on it at theta =" % (nm, len(null)), ev)
# three ticks: n = 1, the orthorhombic group of the same kind
WT3, free3, (al3, be3) = group("LPLPLP"); a3, b3, T3 = (A0, al3), (B0, be3), (WT3, z3); print("three ticks: T is", WT3.tolist(), "; free scales:", free3, "| a, b shifts", [str(x) for x in al3], [str(x) for x in be3])
def modgroup(gs, box):
    S_ = {}; k_ = lambda g: (tuple(g[0].ravel()), tuple(x % c for x, c in zip(g[1], box))); fr = [(ID, z3)]; S_[k_(fr[0])] = 1
    while fr:
        nf = []
        for g in fr:
            for h in gs:
                t = mul(g, h); k = k_(t)
                if k not in S_: S_[k] = 1; nf.append((t[0], np.array(k[1], dtype=object)))
        fr = nf
    return set(S_)
g3 = modgroup([a3, b3, T3], (1, 1, 1)); Pbca = close([m([[-1, 0, 0], [0, -1, 0], [0, 0, 1]], (h_, 0, h_)), m([[-1, 0, 0], [0, 1, 0], [0, 0, -1]], (0, h_, h_)), m(-ID, (0, 0, 0))]); ok3 = False
for perm in itertools.permutations(range(3)):
    Q = np.zeros((3, 3), int)
    for i, p in enumerate(perm): Q[i, p] = 1
    for o in itertools.product((sp.Integer(0), h_, sp.Rational(1, 4), sp.Rational(3, 4)), repeat=3):
        im = set()
        for W_, w_ in g3: W = Q @ np.array(W_).reshape(3, 3) @ Q.T; w = Q.astype(object) @ np.array(w_, dtype=object) + np.array(o, dtype=object) - W.astype(object) @ np.array(o, dtype=object); im.add((tuple(W.ravel()), tuple(x % 1 for x in w)))
        ok3 |= im == Pbca
print("   %d operations; the same group as Pbca (no. 61):" % len(g3), ok3)
