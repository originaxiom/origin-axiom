#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0152: an own recomputation from the claim card's definitions, sharing nothing with
the producer's code. Derivation only: no value is compared with a measured one. L and R are read as L = sigma C^-1,
R = sigma C with C(x, y, z) = (y, z, x), sigma(x, y, z) = (y, x, x y - z) (the card leaves L and R to the lane).
  E1 O_81, O_9, G_4, G_2, K_4 = ker(G_4 -> G_2): order, type, regularity on fibers; the G_2-orbits on Dual(K_4);
  E2 Q_1 Q_2 Q_4 over Q(zeta_9); the nullities of Q_r(W_+) on each orbit's Fourier block (numerical); |S \ S_4 / H_chi|.
    python3 relays/claims/banking/q0152_own.py               the decisive run
    python3 relays/claims/banking/q0152_own.py --control     the failing control: +64 in place of +4 in Q_r
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
from collections import deque, Counter
import numpy as np
import sympy as sp

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
ok = True


def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False


def moves(n):
    C = lambda v: (v[1], v[2], v[0])
    Ci = lambda v: (v[2], v[0], v[1])
    sg = lambda v: (v[1], v[0], (v[0] * v[1] - v[2]) % n)
    return {"L": lambda v: sg(Ci(v)), "R": lambda v: sg(C(v)), "C": C}


def orbit(n):
    mv = moves(n)
    start = (3 % n, 3 % n, 3 % n)
    seen = {start}; dq = deque([start])
    while dq:
        v = dq.popleft()
        for k in ("L", "R"):
            u = mv[k](v)
            if u not in seen:
                seen.add(u); dq.append(u)
    # <L, R> is a group on a finite set, so the forward closure is the orbit
    O = sorted(seen)
    ix = {v: i for i, v in enumerate(O)}
    perm = {k: np.array([ix[f(v)] for v in O]) for k, f in mv.items() if all(f(v) in ix for v in O)}
    return O, ix, perm


O81, ix81, P81 = orbit(81)
O9, ix9, _ = orbit(9)
proj = np.array([ix9[tuple(c % 9 for c in v)] for v in O81])
def close(gens, N):
    e = tuple(range(N))
    G = {e: None}; dq = deque([e])
    while dq:
        a = dq.popleft()
        for g in gens:
            b = tuple(g[list(a)])
            if b not in G:
                G[b] = None; dq.append(b)
    return [np.array(g) for g in G]
G4 = close([P81["L"], P81["R"]], len(O81))
def induced(g):
    m = {}
    for i in range(len(O81)):
        m.setdefault(proj[i], set()).add(proj[g[i]])
    assert all(len(s) == 1 for s in m.values())
    return tuple(next(iter(m[f])) for f in range(len(O9)))
img = [induced(g) for g in G4]
G2 = sorted(set(img))
K4 = [g for g, h in zip(G4, img) if h == tuple(range(len(O9)))]
comp = lambda a, b: a[b]                      # a o b
abelian = all(np.array_equal(comp(x, y), comp(y, x)) for x in K4[:20] for y in K4)
ident = np.arange(len(O81))
def order(g):
    k, h = 1, g
    while not np.array_equal(h, ident):
        h = comp(g, h); k += 1
    return k
ords = Counter(order(g) for g in K4)
fibers = {f: [i for i in range(len(O81)) if proj[i] == f] for f in range(len(O9))}
regular = all(sorted(g[fibers[f][0]] for g in K4) == sorted(fibers[f]) for f in fibers)
type99 = ords.get(9, 0) == 72 and sum(v for k, v in ords.items() if k in (1, 3)) == 9
# generators a, b and coordinates
base = {f: fibers[f][0] for f in fibers}
a = next(g for g in K4 if order(g) == 9)
pw = [ident]
for _ in range(8):
    pw.append(comp(a, pw[-1]))
def span(a_pows, g):
    out, gj = set(), ident
    for j in range(9):
        for p in a_pows:
            out.add(tuple(comp(p, gj)))
        gj = comp(g, gj)
    return out
b = next(g for g in K4 if order(g) == 9 and len(span(pw, g)) == 81)
# check <a, b> = K4 with a^i b^j distinct
elems = {}
bj = ident
for j in range(9):
    for i in range(9):
        elems[tuple(comp(pw[i], bj))] = (i, j)
    bj = comp(b, bj)
gen_ok = len(elems) == 81
coord = {}                                    # site -> (fiber, i, j)
for f in fibers:
    for k, (i, j) in elems.items():
        coord[np.array(k)[base[f]]] = (f, i, j)
def kcoord(k):                                # element of K_4 -> (i, j)
    return elems[tuple(k)]
inv = lambda g: np.argsort(g)
# G_2 action on Dual(K_4): (g . chi)(k) = chi(g^-1 k g)
reps = {}
for g, h in zip(G4, img):
    reps.setdefault(h, g)
act = {}
for h, g in reps.items():
    gi = inv(g)
    ia, ja = kcoord(comp(gi, comp(a, g)))
    ib, jb = kcoord(comp(gi, comp(b, g)))
    act[h] = ((ia, ja), (ib, jb))
def chi_act(h, uv):
    (ia, ja), (ib, jb) = act[h]
    u, v = uv
    return ((u * ia + v * ja) % 9, (u * ib + v * jb) % 9)
chars = [(u, v) for u in range(9) for v in range(9)]
seen, orbs = set(), []
for c in chars:
    if c in seen:
        continue
    o = {chi_act(h, c) for h in act}
    seen |= o; orbs.append(sorted(o))
hist = dict(sorted(Counter(len(o) for o in orbs).items()))
show("E1 |O_81|, |O_9|, |G_4|, |G_2|, |K_4|; K_4 abelian, exponent 9 of type (Z/9)^2, regular on every fiber, generated by two "
     "order-9 elements; Dual(K_4) orbits and their size histogram:",
     (len(O81), len(O9), len(G4), len(G2), len(K4), abelian, bool(type99), regular, gen_ok, len(orbs), hist),
     (len(O81), len(O9), len(G4), len(G2), len(K4), abelian, bool(type99), regular, gen_ok, len(orbs), hist)
     == (648, 8, 1944, 24, 81, True, True, True, True, 19, {1: 3, 3: 6, 6: 10}))

# E2: the quartics over Q(zeta_9)
x, z = sp.symbols("x z")
Phi9 = z ** 6 + z ** 3 + 1
prod = sp.Integer(1)
for r in (1, 2, 4):
    t = z ** r + z ** (9 - r)
    prod = sp.expand(prod * (x ** 4 - (1 - 2 * t) * x ** 2 + 4))
red = sp.Poly(sp.rem(sp.Poly(prod, z), sp.Poly(Phi9, z)).as_expr(), x, z)
P12 = x ** 12 - 3 * x ** 10 + 3 * x ** 8 - 21 * x ** 6 + 12 * x ** 4 - 48 * x ** 2 + 64
p12_ok = sp.expand(red.as_expr() - P12) == 0
# Fourier blocks of W_+ = L + R
N = len(O81)
W = np.zeros((N, N))
for k in ("L", "R"):
    W[P81[k], np.arange(N)] += 1
zeta = np.exp(2j * np.pi / 9)
col = {}
F = np.zeros((N, N), dtype=complex)
cidx = 0
for f in fibers:
    for (u, v) in chars:
        for site in fibers[f]:
            _, i, j = coord[site]
            F[site, cidx] = zeta ** (-(u * i + v * j)) / 9
        col[(f, (u, v))] = cidx
        cidx += 1
What = F.conj().T @ W @ F
const = 64 if CONTROL else 4
hits, others_zero, gap = [], True, np.inf
inv_closed = []
for o in orbs:
    idxs = [col[(f, c)] for f in fibers for c in o]
    Wb = What[np.ix_(idxs, idxs)]
    leak = np.abs(What[np.ix_([i for i in range(N) if i not in set(idxs)], idxs)]).max() if len(idxs) < N else 0
    assert leak < 1e-9
    is_o9 = len(o) == 6 and all(np.gcd(np.gcd(u, v), 9) == 1 for u, v in o)
    closed = all(((-u) % 9, (-v) % 9) in o for u, v in o)
    I = np.eye(len(idxs))
    nul = []
    for r in (1, 2, 4):
        c_r = 1 - 2 * (zeta ** r + zeta ** (-r)).real
        Q = Wb @ Wb @ Wb @ Wb - c_r * Wb @ Wb + const * I
        sv = np.linalg.svd(Q, compute_uv=False)
        k = int((sv < 1e-8 * sv[0]).sum())
        if k:
            gap = min(gap, sv[sv >= 1e-8 * sv[0]].min() / max(sv[-1], 1e-300))
        nul.append(k)
    if is_o9 and closed:
        inv_closed.append(o)
        hits.append([[r, k] for r, k in zip((1, 2, 4), nul) if k])
    elif any(nul):
        others_zero = False
# Mackey double cosets
x0 = ix81[(3, 3, 3)]
S_img = sorted({h for g, h in zip(G4, img) if g[x0] == x0})
dcs = []
if inv_closed:
    chi = inv_closed[0][0]
    H = [h for h in act if chi_act(h, chi) == chi]
    def pmul(p, q):
        return tuple(p[i] for i in q)
    seen, cnt = set(), 0
    for g in G2:
        if g in seen:
            continue
        cnt += 1
        seen |= {pmul(s, pmul(g, hh)) for s in S_img for hh in H}
    dcs = (len(S_img), len(H), cnt)
print("least ratio of a non-zero to a zero singular value on the hit blocks: %.1e (not decisive)" % gap)
hits = sorted(hits)
show("E2 Q_1 Q_2 Q_4 = P_12 over Q(zeta_9); the non-zero nullities [r, k] on each inversion-closed order-9 size-6 orbit; all other "
     "orbits nullity 0; (|S|, |H_chi|, |S \\ S_4 / H_chi|):", (p12_ok, hits, others_zero, dcs),
     p12_ok and len(hits) == 3 and all(len(h) == 1 for h in hits) and sorted(h[0] for h in hits) == [[1, 8], [2, 8], [4, 8]]
     and others_zero and dcs == (3, 4, 2))
sys.exit(0 if not CONTROL else (1 if not ok else 0))
