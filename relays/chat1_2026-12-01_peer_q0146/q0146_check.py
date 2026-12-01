"""Peer check of Q0146 (card at d7ffcf0ef), by fam1-v1-unset-03, the web seat: its topological and finite-group
parts; its E_8 parts are not checked (they rest on Q0008's weights, which the card does not state in full).

INPUT. The card's inline presentations and peripheral words (its definitions; title and effect lines 1 and 8's
names are partly masked, the definitions are not): m004 R = aaabABBAb, (mer, lon) = (ab, aBAbABab); m015 R =
abbAAbbaBBB, (bA, abbAAAbb); s447 R = aabbbbaabbbbABBBAbbbb, (Ba, bbbaaabbbb). Compared with this seat's own SnapPy
3.3.2 census import (relays/chat1_2026-12-01_census_import, hash pinned), not main's frozen file.

DEFINITIONS, the card's. (r_a, r_b) the exponent sums of R; alpha(a), alpha(b) = +-(-r_b, r_a), oriented so w_mer =
alpha(mer) > 0; w_lon = alpha(lon); lon_hom = mer^(-w_lon) lon^(w_mer). Delta(t) = (dR/da)^alpha / ((t^|alpha(b)| -
1)/(t - 1)) (or with b when alpha(b) = 0), normalised to a polynomial with c_0 != 0 and positive top coefficient;
Mahler measure M = |c_top| prod_{|z| > 1} |z|. Fibredness by Brown's criterion: a Nielsen change of free basis (a,
b) -> (x, t) with alpha(x) = 0, alpha(t) = 1, R rewritten and cyclically reduced in x_k = t^k x t^-k; ker alpha free
of rank span = k_max - k_min, fibred of genus span / 2 (one boundary component), iff the lowest and highest levels
each occur once. Surjections onto 2T = SL(2, F_3), 2O (here the unit quaternions of the binary octahedral group, not
the card's SL(2, F_9) matrices: the count is the group's), D_5 (order 10), 2I = SL(2, F_5). Parabolic SL(2, F_25)
surjections (F_25 = F_5[d]/(d^2 - 2)): rho(mer) conjugated to s [[1, u], [0, 1]], s = +-1, u in {1, a non-square}
(the two classes of non-central parabolics of each sign), every a in SL(2, F_25), b from the meridian word, the
relator checked, the image closed to all of SL(2, F_25).

CONDITION (written before any run; each U holds or the verdict is False):
U0 the import's hash is pinned; its presentations and peripheral words for the three are the card's; H_1 = Z for
   each; (w_mer, w_lon) = (1, 0) for m004 and m015 and (11, 13) for s447.
U1 Delta(m004) = t^2 - 3t + 1, Delta(m015) = 2t^2 - 3t + 2 (c_0 = c_top for all three); |Delta(-1)| of m015 is 7;
   the Mahler measures, to 1e-15, are 2.618033988749895 (m004), 2 (m015) and 1.447258819735331 (s447), so s447 < m015
   < m004.
U2 Brown: m004 fibred of genus 1; m015 not fibred; s447 fibred of genus 9 (span 18); Delta of a fibred one is monic of
   degree 2g.
U3 m015 has no surjection onto 2T, 2O or D_5; m004 and s447 each have one onto D_5.
U4 every parabolic SL(2, F_25) surjection of the three has tr rho(lon_hom) = -2.
Reported, not in the verdict: the surjection counts and conjugacy orbits onto each group; Brown's endpoint counts for
m015; the order of rho(lon) over the 2T surjections of m004 and s447 (the card: 2 and 1); the parabolic counts.

PLANTS (one wrong input per condition; --plant U# runs that one and exits 1 if caught; --control runs all and exits 1
if every plant is caught): U1 alpha(b) taken with the wrong sign. U2 s447's relator with its last letter dropped.
U3 D_5's reflection acting trivially (so Z_10). U4 (run 2) lon_hom = mer^(1 - w_lon) lon^(w_mer). U0 has no plant.

NOT CHECKED HERE: the E_8 two-register spectra, the 8 -> 0 collapse, the multiplicities (36, 32) and (24, 24), the
U(d_0) boundary domains (they need Q0008's weights y and r_0, r_1, not stated in full); the frozen file; S02, S03,
P-876, P-886, Q0008; the card's referee, controls and seal chain.

PRIOR, by hand or from before, before the run: m004's Delta, fibred genus 1, and m015 = 5_2's Delta and |Delta(-1)| = 7
are classical; 5_2 is not fibred (classical; its Delta is not monic). PEER_Q0129 computed Alexander polynomials and
|Delta(-1)| for six manifolds including m004 and s447 (from SnapPy); PEER_Q0126 and A102 concern s447; A96's census
ordered by Mahler measure (s447's value may have been seen there); PEER_Q0047 found s447 H_1 = Z. s447's genus, its
winding and U4 unknown. WHAT THIS SEAT KNEW BEFORE: those notes and A96; SnapPy's m004 words (seen checking the import's
format); the card via the mask. Not blind to the mass ratios (W-L1); nothing here uses them.

Decisive lines print booleans, counts and exact values only (the Mahler measures rounded to 15 decimals).

RUNS. Run 1 (q0146_run1_*.txt) printed the verdict False on U0 alone: m015's (w_mer, w_lon) is (1, 2), not the (1, 0)
this condition expected. That expectation was this seat's (SnapPy's longitude for m015 is not the homological one);
the card claims no winding for m015. U0 is left as written. Run 1's U4 plant (mer^(w_lon)) was inert, since
commuting parabolics' traces do not see that sign; run 2 replaces that plant only.
"""
import hashlib
import itertools
import json
import math
import pathlib
import sys

import mpmath as mp

mp.mp.dps = 60
HERE = pathlib.Path(__file__).resolve().parent
SNAP = HERE.parent / "chat1_2026-12-01_census_import" / "census_snappy.json"
SNAP_SHA = "57379c1eabedb3f1280d2ee7ba5daec4e642c706547a54644f8063a6b9c89617"
CARD = {"m004": ("aaabABBAb", "ab", "aBAbABab"), "m015": ("abbAAbbaBBB", "bA", "abbAAAbb"),
        "s447": ("aabbbbaabbbbABBBAbbbb", "Ba", "bbbaaabbbb")}
PLANT = sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == "--plant" else None
CONTROL = len(sys.argv) > 1 and sys.argv[1] == "--control"


def esum(w, g):
    return w.count(g) - w.count(g.upper())


def alpha_of(R, mer, plant=None):
    ra, rb = esum(R, "a"), esum(R, "b")
    al = (-rb, ra)
    if plant == "U1":
        al = (-rb, -ra)
    if al[0] * esum(mer, "a") + al[1] * esum(mer, "b") < 0:
        al = (-al[0], -al[1])
    return al


def aval(w, al):
    return al[0] * esum(w, "a") + al[1] * esum(w, "b")


# ---------------- Laurent polynomials as dicts exponent -> integer
def fox(R, g, al):
    out = {}
    pre = 0
    for ch in R:
        if ch == g:
            out[pre] = out.get(pre, 0) + 1
        step = al[0] if ch.lower() == "a" else al[1]
        step = step if ch.islower() else -step
        if ch == g.upper():
            out[pre + step] = out.get(pre + step, 0) - 1
        pre += step
    return {k: v for k, v in out.items() if v}


def to_poly(d):
    lo = min(d)
    hi = max(d)
    return [d.get(k, 0) for k in range(lo, hi + 1)]  # ascending


def pdiv(num, den):
    num = num[:]
    q = [0] * (len(num) - len(den) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = num[i + len(den) - 1]
        if c % den[-1]:
            return None
        q[i] = c // den[-1]
        for j, dc in enumerate(den):
            num[i + j] -= q[i] * dc
    if any(num[:len(den) - 1]):
        return None
    return q


def alexander(R, mer, plant=None):
    al = alpha_of(R, mer, plant)
    g, other = ("a", al[1]) if al[1] != 0 else ("b", al[0])
    num = to_poly(fox(R, g, al))
    n = abs(other)
    den = [1] * n  # (t^n - 1)/(t - 1)
    q = pdiv(num, den)
    if q is None:
        return None
    while q and q[0] == 0:
        q = q[1:]
    while q and q[-1] == 0:
        q = q[:-1]
    if q and q[-1] < 0:
        q = [-c for c in q]
    return q


def mahler(p):
    if len(p) == 1:
        return mp.mpf(abs(p[0]))
    roots = mp.polyroots(list(reversed(p)), maxsteps=400, extraprec=200)
    m = mp.mpf(abs(p[-1]))
    for z in roots:
        if abs(z) > 1:
            m *= abs(z)
    return m


# ---------------- Brown's criterion
def inv_word(w):
    return [(g, -e) for (g, e) in reversed(w)]


def reduce_word(w):
    out = []
    for g, e in w:
        if out and out[-1][0] == g and out[-1][1] == -e:
            out.pop()
        else:
            out.append((g, e))
    return out


def cyc_reduce(w):
    w = reduce_word(w)
    while len(w) > 1 and w[0][0] == w[-1][0] and w[0][1] == -w[-1][1]:
        w = w[1:-1]
    return w


def wpow_l(w, k):
    return w * k if k >= 0 else inv_word(w) * (-k)


def sub_sym(word, i, repl):
    out = []
    for s_, e in word:
        if s_ == i:
            out += repl if e == 1 else inv_word(repl)
        else:
            out.append((s_, e))
    return reduce_word(out)


def brown(R, mer, plant=None):
    al = alpha_of(R, mer)
    basis = [[("a", 1)], [("b", 1)]]  # current free basis, as words in a, b
    vals = [al[0], al[1]]
    expr = {"a": [(0, 1)], "b": [(1, 1)]}  # a and b as words in the current basis's symbols 0, 1
    while vals[0] != 0 and vals[1] != 0:
        i, j = (0, 1) if abs(vals[0]) >= abs(vals[1]) else (1, 0)
        k = int(vals[i] / vals[j])
        basis[i] = reduce_word(basis[i] + wpow_l(basis[j], -k))   # new B_i = B_i B_j^-k
        vals[i] -= k * vals[j]
        for g in expr:                                            # old B_i = new B_i B_j^k
            expr[g] = sub_sym(expr[g], i, [(i, 1)] + wpow_l([(j, 1)], k))
    xi = 0 if vals[0] == 0 else 1
    ti = 1 - xi
    if vals[ti] < 0:
        basis[ti] = inv_word(basis[ti])
        vals[ti] = -vals[ti]
        for g in expr:
            expr[g] = sub_sym(expr[g], ti, [(ti, -1)])
    assert vals[ti] == 1
    names = {xi: "x", ti: "t"}
    # sanity: the basis words substituted into expr give back a and b
    for g in expr:
        back = []
        for s_, e in expr[g]:
            back += basis[s_] if e == 1 else inv_word(basis[s_])
        assert reduce_word(back) == [(g, 1)]
    Rw = [(ch.lower(), 1 if ch.islower() else -1) for ch in R]
    if plant == "U2" and R == CARD["s447"][0]:
        Rw = Rw[:-1]
    rew = []
    for g, e in Rw:
        piece = [(names[s_], ee) for s_, ee in expr[g]]
        rew += piece if e == 1 else inv_word(piece)
    rew = cyc_reduce(rew)
    lev = 0
    levels = []
    for g, e in rew:
        if g == "t":
            lev += e
        else:
            levels.append(lev)
    if lev != 0:
        return False, -1, (0, 0)
    kmin, kmax = min(levels), max(levels)
    cmin, cmax = levels.count(kmin), levels.count(kmax)
    return cmin == 1 and cmax == 1, kmax - kmin, (cmin, cmax)


# ---------------- finite groups
def closure(gens, mul, ident):
    seen = {ident}
    frontier = [ident]
    while frontier:
        nxt = []
        for g in frontier:
            for h in gens:
                p = mul(g, h)
                if p not in seen:
                    seen.add(p)
                    nxt.append(p)
        frontier = nxt
    return seen


def group_from(gens, mul, ident):
    return sorted(closure(gens, mul, ident))


def ev(word, im, mul, inv):
    out = None
    for ch in word:
        g = im[ch.lower()] if ch.islower() else inv[im[ch.lower()]]
        out = g if out is None else mul(out, g)
    return out


def surj(R, mer, lon, els, mul, ident):
    inv = {}
    for x in els:
        for y in els:
            if mul(x, y) == ident:
                inv[x] = y
                break
    n = len(els)
    count = 0
    orbits = set()
    lon_orders = set()
    for a in els:
        for b in els:
            im = {"a": a, "b": b}
            if ev(R, im, mul, inv) != ident:
                continue
            if len(closure([a, b], mul, ident)) != n:
                continue
            count += 1
            orbits.add(min((mul(mul(g, a), inv[g]), mul(mul(g, b), inv[g])) for g in els))
            L = ev(lon, im, mul, inv)
            k, p = 1, L
            while p != ident:
                p = mul(p, L)
                k += 1
            lon_orders.add(k)
    return count, len(orbits), sorted(lon_orders)


def m3(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return ((a * e + b * g) % 3, (a * f + b * h) % 3, (c * e + d * g) % 3, (c * f + d * h) % 3)


def m5(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return ((a * e + b * g) % 5, (a * f + b * h) % 5, (c * e + d * g) % 5, (c * f + d * h) % 5)


def sl2(p):
    return [x for x in itertools.product(range(p), repeat=4) if (x[0] * x[3] - x[1] * x[2]) % p == 1]


# binary octahedral as unit quaternions with coordinates in (1/2) Z[sqrt 2]: entries as pairs (u, v) = (u + v sqrt2)/2
def qmul(p, q):
    def m(x, y):  # ((x0 + x1 r)/2)((y0 + y1 r)/2) = (x0 y0 + 2 x1 y1 + (x0 y1 + x1 y0) r)/4 -> keep as /2 by halving
        return (x[0] * y[0] + 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])

    def add(*xs):
        return (sum(x[0] for x in xs), sum(x[1] for x in xs))

    def neg(x):
        return (-x[0], -x[1])

    a1, b1, c1, d1 = p
    a2, b2, c2, d2 = q
    r = (add(m(a1, a2), neg(m(b1, b2)), neg(m(c1, c2)), neg(m(d1, d2))),
         add(m(a1, b2), m(b1, a2), m(c1, d2), neg(m(d1, c2))),
         add(m(a1, c2), neg(m(b1, d2)), m(c1, a2), m(d1, b2)),
         add(m(a1, d2), m(b1, c2), neg(m(c1, b2)), m(d1, a2)))
    return tuple((x[0] // 2, x[1] // 2) for x in r)  # product of halves is /4; store as /2


def two_o():
    one = ((2, 0), (0, 0), (0, 0), (0, 0))
    i = ((0, 0), (2, 0), (0, 0), (0, 0))
    w = ((1, 0), (1, 0), (1, 0), (1, 0))      # (1 + i + j + k)/2
    s = ((0, 1), (0, 1), (0, 0), (0, 0))      # (1 + i)/sqrt 2
    els = group_from([i, w, s], qmul, one)
    return els, qmul, one


def d5(plant=None):
    def mul(x, y):
        if plant == "U3":
            return ((x[0] + y[0]) % 5, (x[1] + y[1]) % 2)
        return ((x[0] + (1 if x[1] == 0 else -1) * y[0]) % 5, (x[1] + y[1]) % 2)
    return [(a, e) for a in range(5) for e in range(2)], mul, (0, 0)


# ---------------- SL(2, F_25)
FE = [(a, b) for b in range(5) for a in range(5)]
FI = {x: i for i, x in enumerate(FE)}
FM = [[FI[((x[0] * y[0] + 2 * x[1] * y[1]) % 5, (x[0] * y[1] + x[1] * y[0]) % 5)] for y in FE] for x in FE]
FA = [[FI[((x[0] + y[0]) % 5, (x[1] + y[1]) % 5)] for y in FE] for x in FE]
FN = [FI[((-x[0]) % 5, (-x[1]) % 5)] for x in FE]


def mm(A, B):
    a, b, c, d = A
    e, f, g, h = B
    return (FA[FM[a][e]][FM[b][g]], FA[FM[a][f]][FM[b][h]], FA[FM[c][e]][FM[d][g]], FA[FM[c][f]][FM[d][h]])


def mi(A):
    a, b, c, d = A
    return (d, FN[b], FN[c], a)


I2 = (1, 0, 0, 1)
SL25 = [(a, b, c, d) for a in range(25) for b in range(25) for c in range(25) for d in range(25)
        if FA[FM[a][d]][FN[FM[b][c]]] == 1]


def wpow(word, k):
    if k >= 0:
        return word * k
    inv = "".join(ch.swapcase() for ch in reversed(word))
    return inv * (-k)


def parabolic(R, mer, lon, wm, wl, plant=None):
    squares = set(FM[x][x] for x in range(1, 25))
    nonsq = next(x for x in range(1, 25) if x not in squares)
    lon_hom = wpow(mer, 1 - wl if plant == "U4" else -wl) + wpow(lon, wm)
    traces = set()
    count = 0
    for s in (1, FN[1]):
        for u in (1, nonsq):
            M = (s, FM[s][u], 0, s)
            for a in SL25:
                # meridian word -> b
                if mer == "ab":
                    b = mm(mi(a), M)
                elif mer == "bA":
                    b = mm(M, a)
                elif mer == "Ba":
                    b = mi(mm(M, mi(a)))
                else:
                    raise ValueError(mer)
                im = {"a": a, "b": b}
                if ev(R, im, mm, _Inv()) != I2:
                    continue
                if len(closure([a, b], mm, I2)) != len(SL25):
                    continue
                count += 1
                L = ev(lon_hom, im, mm, _Inv())
                traces.add(FA[L[0]][L[3]])
    return count, traces


class _Inv(dict):
    def __missing__(self, key):
        return mi(key)


def run(plant=None, report=None):
    raw = SNAP.read_bytes()
    C = {m["name"]: m for m in json.loads(raw)["manifolds"]}
    res = {}
    wind = {}
    for n, (R, mer, lon) in CARD.items():
        al = alpha_of(R, mer)
        wind[n] = (aval(mer, al), aval(lon, al))
    res["U0"] = hashlib.sha256(raw).hexdigest() == SNAP_SHA and all(
        C[n]["relators"] == [CARD[n][0]] and (C[n]["meridian"], C[n]["longitude"]) == CARD[n][1:] and
        C[n]["homology"] == "Z" for n in CARD) and wind == {"m004": (1, 0), "m015": (1, 0), "s447": (11, 13)}
    if report is not None:
        report["wind"] = wind
    if plant in (None, "U1"):
        D = {n: alexander(CARD[n][0], CARD[n][1], plant) for n in CARD}
        ok = D["m004"] == [1, -3, 1] and D["m015"] == [2, -3, 2] and all(D[n] and D[n][0] == D[n][-1] for n in CARD)
        ok = ok and abs(sum(c * (-1) ** i for i, c in enumerate(D["m015"]))) == 7
        Ms = {n: mahler(D[n]) if D[n] else mp.mpf(0) for n in CARD}
        want = {"m004": mp.mpf("2.618033988749895"), "m015": mp.mpf(2), "s447": mp.mpf("1.447258819735331")}
        ok = ok and all(abs(Ms[n] - want[n]) < mp.mpf("1e-15") for n in CARD) and Ms["s447"] < Ms["m015"] < Ms["m004"]
        res["U1"] = ok
        if report is not None:
            report["D"] = D
            report["M"] = {n: mp.nstr(Ms[n], 16) for n in CARD}
            report["D-1"] = {n: abs(sum(c * (-1) ** i for i, c in enumerate(D[n]))) for n in CARD if D[n]}
    if plant in (None, "U2"):
        Bw = {n: brown(CARD[n][0], CARD[n][1], plant) for n in CARD}
        D = report["D"] if report is not None and "D" in report else \
            {n: alexander(CARD[n][0], CARD[n][1]) for n in CARD}
        ok = Bw["m004"][0] and Bw["m004"][1] == 2 and not Bw["m015"][0] and Bw["s447"][0] and Bw["s447"][1] == 18
        ok = ok and all(D[n][-1] == 1 and len(D[n]) - 1 == Bw[n][1] for n in CARD if Bw[n][0])
        res["U2"] = ok
        if report is not None:
            report["B"] = Bw
    if plant in (None, "U3"):
        groups = {"2T": (sl2(3), m3, (1, 0, 0, 1)), "2O": two_o(), "D5": d5(plant), "2I": (sl2(5), m5, (1, 0, 0, 1))}
        S = {(n, g): surj(CARD[n][0], CARD[n][1], CARD[n][2], *groups[g]) for n in CARD for g in groups}
        ok = S[("m015", "2T")][0] == 0 and S[("m015", "2O")][0] == 0 and S[("m015", "D5")][0] == 0 and \
            S[("m004", "D5")][0] > 0 and S[("s447", "D5")][0] > 0 and len(groups["2O"][0]) == 48
        res["U3"] = ok
        if report is not None:
            report["S"] = S
    if plant in (None, "U4"):
        P = {n: parabolic(CARD[n][0], CARD[n][1], CARD[n][2], *wind[n], plant) for n in CARD}
        res["U4"] = all(P[n][1] <= {FI[(3, 0)]} for n in CARD)
        if report is not None:
            report["P"] = {n: (P[n][0], sorted(str(FE[t]) for t in P[n][1])) for n in CARD}
    return res


def main():
    if PLANT:
        held = run(PLANT)[PLANT]
        print("DECISIVE: plant %s alone, its check holds: %s" % (PLANT, held))
        sys.exit(1 if not held else 0)
    if CONTROL:
        caught = {k: not run(k)[k] for k in ("U1", "U2", "U3", "U4")}
        print("CONTROL: plants %s; each planted check fails: %s (%s)" % (sorted(caught), all(caught.values()), caught))
        sys.exit(1 if all(caught.values()) else 0)
    rep = {}
    v = run(None, rep)
    print("DECISIVE: U0 presentations and words the import's, H_1 = Z, windings %s: %s" % (rep["wind"], v["U0"]))
    print("DECISIVE: U1 Delta %s, Mahler %s, |Delta(-1)| %s: %s" % (rep["D"], rep["M"], rep["D-1"], v["U1"]))
    print("DECISIVE: U2 Brown (fibred, span, endpoint counts) %s: %s" % (rep["B"], v["U2"]))
    print("DECISIVE: U3 surjections (count, orbits, orders of rho(lon)) %s: %s"
          % ({"%s->%s" % k: val for k, val in rep["S"].items()}, v["U3"]))
    print("DECISIVE: U4 parabolic SL(2, F_25) surjections (count, traces of rho(lon_hom) as (a, b) = a + b d) %s: %s"
          % (rep["P"], v["U4"]))
    print("VERDICT: U0 to U4 hold: %s" % all(v.values()))


if __name__ == "__main__":
    main()
