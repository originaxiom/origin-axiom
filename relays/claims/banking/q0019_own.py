#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0019: an own recomputation, standard library only, sharing nothing with the
producer's code.
  A. F_25 = F_5[d]/(d^2 - 2) and SL(2, F_25): U(1) and Z U(-2d), their orders and commutation.
  B. The 13-dim even Weil module: the weight of U(v) on the pair {+-x} is Tr(2 v x^2) in F_5; the planes {x, 2x} carry
     opposite joint weights; the order-5 spin lift gives half-weight h(w) = 4 (3w mod 5) mod 20 to each plane; the 64
     spinor weights; the kernel counts on 248 = Lambda^2(13 + 3) + 64 x 2 in Z/20, with and without the sheet lift j.
  C. BD_5 in the normal form s r^a j^b; the figure-eight knot group by this seat's own Wirtinger presentation, checked by
     its Alexander polynomial; a longitude found by search and checked in every homomorphism to S_5; the surjective
     homomorphisms onto BD_5, with m^2 and the longitude's image.
    python3 relays/claims/banking/q0019_own.py                 the decisive run
    python3 relays/claims/banking/q0019_own.py --plant-no-j    the failing control: the joined holonomy without the
                                                               sheet lift, whose kernel must not be (0, 0)
Exit 0 when every value comes out as the card states; 1 otherwise."""
import sys
from itertools import product, permutations

ARGS = sys.argv[1:]
if ARGS not in ([], ["--plant-no-j"]):
    print("usage: no argument, or --plant-no-j"); sys.exit(2)
PLANT = ARGS == ["--plant-no-j"]
ok = True


def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got))
    if not good:
        ok = False

# A. F_25 and SL(2, F_25)
P = 5
def fm(u, v): return ((u[0] * v[0] + 2 * u[1] * v[1]) % P, (u[0] * v[1] + u[1] * v[0]) % P)
def fa(u, v): return ((u[0] + v[0]) % P, (u[1] + v[1]) % P)
def fneg(u): return ((-u[0]) % P, (-u[1]) % P)
def tr(u): return (2 * u[0]) % P
ZERO, ONE, D = (0, 0), (1, 0), (0, 1)
F = [(a, b) for a in range(P) for b in range(P)]
assert all(any(fm(u, v) == ONE for v in F) for u in F if u != ZERO)          # a field: d^2 = 2 is not a square mod 5
def mm(A, B):
    return tuple(tuple(fa(fm(A[i][0], B[0][j]), fm(A[i][1], B[1][j])) for j in range(2)) for i in range(2))
I2 = ((ONE, ZERO), (ZERO, ONE))
def U(v): return ((ONE, v), (ZERO, ONE))
Zm = ((fneg(ONE), ZERO), (ZERO, fneg(ONE)))
def order(A):
    k, B = 1, A
    while B != I2:
        B = mm(B, A); k += 1
    return k
m_el = U(ONE)
l_el = mm(Zm, U(fneg(fm((2, 0), D))))
comm = mm(m_el, l_el) == mm(l_el, m_el)
om, ol = order(m_el), order(l_el)

# B. weights
def weight(v, x): return tr(fm((2, 0), fm(v, fm(x, x))))
vm, vl = ONE, fneg(fm((2, 0), D))
nonzero = [x for x in F if x != ZERO]
pairs = []
for x in nonzero:
    if not any(x in p for p in pairs):
        pairs.append((x, fneg(x)))
planes, used = [], set()
for p in pairs:
    if p[0] in used:
        continue
    x2 = fm((2, 0), p[0])
    q = next(q for q in pairs if x2 in q)
    used |= set(p) | set(q)
    wm, wl = weight(vm, p[0]), weight(vl, p[0])
    assert (weight(vm, x2), weight(vl, x2)) == ((-wm) % 5, (-wl) % 5)
    planes.append((wm, wl))
h = lambda w: (4 * ((3 * w) % 5)) % 20
assert all((2 * h(w)) % 20 == (4 * w) % 20 and (5 * h(w)) % 20 == 0 for w in range(5))
spin64 = [(sum(e * h(wm) for e, (wm, wl) in zip(es, planes)) % 20, sum(e * h(wl) for e, (wm, wl) in zip(es, planes)) % 20)
          for es in product((1, -1), repeat=len(planes))]
w64_0 = sum(1 for s in spin64 if s[0] == 0)
w64_00 = sum(1 for s in spin64 if s == (0, 0))
show("A SL(2, F_25): orders of U(1) and Z U(-2d), commuting; 2-planes; spinor weights; zero ones (m alone, m and l)",
     (om, ol, comm, len(planes), len(spin64), w64_0, w64_00), (om, ol, comm, len(planes), len(spin64), w64_00) ==
     (5, 10, True, 6, 64, 4))

vec13 = [(0, 0)] + [((4 * wm) % 20, (4 * wl) % 20) for wm, wl in planes] + \
        [((-4 * wm) % 20, (-4 * wl) % 20) for wm, wl in planes]

def weights248(joined):
    j3 = [(0, 0), (10, 0), (10, 0)] if joined else [(0, 0)] * 3                 # j on the 3: (+1, -1, -1); l trivial
    j2 = [(5, 10), (15, 10)] if joined else [(0, 10), (0, 10)]                 # the 2: j's (+i, -i); Z = -1 under l
    v16 = vec13 + j3
    add = lambda a, b: ((a[0] + b[0]) % 20, (a[1] + b[1]) % 20)
    w120 = [add(v16[i], v16[k]) for i in range(16) for k in range(i + 1, 16)]
    w128 = [add(s, t) for s in spin64 for t in j2]
    return w120, w128

def kernel(w120, w128):
    per = [w for w in w120 + w128 if w == (0, 10)]
    anti = [w for w in w120 + w128 if w == (10, 10)]
    return len(per), len(anti), sum(1 for w in w120 if w in ((0, 10), (10, 10))), \
        sum(1 for w in w128 if w in ((0, 10), (10, 10)))
g120, g128 = weights248(False)
j120, j128 = weights248(not PLANT)
gk, jk = kernel(g120, g128), kernel(j120, j128)
msq = sorted({(2 * w[0]) % 20 for w in j128})
central = all(True for _ in g120) and all(((-1) * (-1)) == 1 for _ in g128)    # -1 of Spin(13) is +1 on vectors
show("B 248 = %d + %d; geometric kernel (periodic, antiperiodic, hits in 120, in 128); joined kernel; meridian-square "
     "phases on the 128 when joined" % (len(g120), len(g128)), (gk, jk, msq),
     (len(g120), len(g128)) == (120, 128) and gk == (8, 0, 0, 8) and jk[:2] == (0, 0) and msq == [2, 6, 10, 14, 18])

# C. BD_5 and the figure-eight knot group
def bmul(g, k):
    s1, a1, b1 = g; s2, a2, b2 = k
    s = s1 * s2 * (-1 if b1 and b2 else 1)
    return (s, (a1 + (a2 if b1 == 0 else -a2)) % 5, b1 ^ b2)
BD = [(s, a, b) for s in (1, -1) for a in range(5) for b in (0, 1)]
E, r, j, mone = (1, 0, 0), (1, 1, 0), (1, 0, 1), (-1, 0, 0)
def binv(g): return next(k for k in BD if bmul(g, k) == E)
def bpow(g, n):
    out = E
    for _ in range(n % 20):
        out = bmul(out, g)
    return out
rels = (bpow(r, 5) == E, bmul(j, j) == mone, bmul(bmul(j, r), binv(j)) == binv(r),
        all(bmul(mone, g) == bmul(g, mone) for g in BD))
assoc = all(bmul(bmul(a, b), c) == bmul(a, bmul(b, c)) for a in BD for b in BD for c in BD)

def word_eval(word, img, mul, inv, e):
    out = e
    for g, s in word:
        out = mul(out, img[g] if s == 1 else inv(img[g]))
    return out
inv_w = lambda w: [(g, -s) for g, s in reversed(w)]
W = [("x", -1), ("y", 1), ("x", 1), ("y", -1)]                                 # w = x^-1 y x y^-1
REL = W + [("x", 1)] + inv_w(W) + [("y", -1)]                                  # w x w^-1 y^-1

def fox(word, gen):                                                            # abelianised: Laurent dict in t
    out, ex = {}, 0
    for g, s in word:
        if s == 1:
            if g == gen:
                out[ex] = out.get(ex, 0) + 1
            ex += 1
        else:
            ex -= 1
            if g == gen:
                out[ex] = out.get(ex, 0) - 1
    return {k: v for k, v in out.items() if v}
alex = fox(REL, "x")
lo = min(alex); alex_n = [alex.get(k, 0) for k in range(lo, max(alex) + 1)]
if alex_n[0] < 0:
    alex_n = [-c for c in alex_n]
is_fig8 = alex_n == [1, -3, 1]

def pmul(p, q): return tuple(p[q[i]] for i in range(len(p)))                   # p o q
def pinv(p):
    out = [0] * len(p)
    for i, v in enumerate(p):
        out[v] = i
    return tuple(out)
S5 = list(permutations(range(5))); e5 = tuple(range(5))
homs5 = [(a, b) for a in S5 for b in S5 if word_eval(REL, {"x": a, "y": b}, pmul, pinv, e5) == e5]

def words(n):
    letters = [("x", 1), ("x", -1), ("y", 1), ("y", -1)]
    for wd in product(letters, repeat=n):
        if all(not (wd[i][0] == wd[i + 1][0] and wd[i][1] == -wd[i + 1][1]) for i in range(n - 1)) and \
                sum(s for _, s in wd) == 0:
            yield list(wd)
longitude = None
for n in range(2, 11, 2):
    for wd in words(n):
        imgs = [word_eval(wd, {"x": a, "y": b}, pmul, pinv, e5) for a, b in homs5]
        if all(g == e5 for g in imgs):
            continue
        if all(pmul(g, a) == pmul(a, g) for g, (a, b) in zip(imgs, homs5)) and wd[0][0] != "x" and wd[-1][0] != "x":
            longitude = wd
            break
    if longitude:
        break
lw = "".join(g if s == 1 else g.upper() for g, s in longitude) if longitude else None

def gen_size(gs):
    seen = {E}; frontier = [E]
    while frontier:
        nxt = []
        for a in frontier:
            for g in gs:
                c = bmul(a, g)
                if c not in seen:
                    seen.add(c); nxt.append(c)
        frontier = nxt
    return len(seen)
homsBD = [(a, b) for a in BD for b in BD if word_eval(REL, {"x": a, "y": b}, bmul, binv, E) == E]
surj = [(a, b) for a, b in homsBD if gen_size([a, b]) == 20]
msq_ok = all(bmul(a, a) == mone for a, b in surj)
long_ok = all(word_eval(longitude, {"x": a, "y": b}, bmul, binv, E) == E for a, b in surj)
to_j = sum(1 for a, b in surj if a == j)
to_j1 = sum(1 for a, b in surj if a[0] == 1 and a[2] == 1)                    # x -> r^a j (the sheet j^1, not j^-1)
show("C BD_5: order, relations, associative; figure-eight by Alexander polynomial; the longitude found (commutes with x "
     "in all %d homomorphisms to S_5)" % len(homs5), (len(BD), all(rels), assoc, alex_n, is_fig8, lw),
     len(BD) == 20 and all(rels) and assoc and is_fig8 and lw is not None)
show("C surjections of the knot group onto BD_5: count, with x -> j, with x -> r^a j, every one with m^2 = -1, the "
     "longitude trivial on every one", (len(surj), to_j, to_j1, msq_ok, long_ok),
     len(surj) == 40 and to_j1 == 20 and msq_ok and long_ok)
sys.exit(0 if ok else 1)
