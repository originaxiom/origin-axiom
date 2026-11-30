#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0132 (fam3-v1-high-03; it refiles Q0023): a second computation in other
code. It imports nothing of the producer's and reads no file of theirs, nor main's frozen census file: the census comes
from this seat's own SnapPy 3.3.2 import (q0132_extract.py, its output q0132_snappy.json, SHA-256 checked), because
main's rerun allows no snappy import. Order: this script and the extraction script are committed first; the
extraction then runs, its output committed unread; then SNAP_SHA is set to its hash in a commit that changes nothing
else; then this script runs.

    python3 relays/chat1_2026-11-30_peer_q0132/q0132_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-11-30_peer_q0132/q0132_check.py --control    # every plant at once; exits 1 if all caught
    python3 relays/chat1_2026-11-30_peer_q0132/q0132_check.py --plant G3   # one plant alone (G1-G5); exits 1 if caught

WHAT THIS SEAT KNEW BEFORE. It read the card through the mask. Its row-1 census (A96) holds 415 one-cusped census
manifolds with at most 5 tetrahedra. Its Q0126 and Q0129 checks counted surjections onto 2T and 2O for 14 and 7 named
manifolds (m004: 48 onto 2T, none onto 2O). The plants' outcomes are elementary (homomorphisms to Z/3 are H^1(F_3); a
two-generator group has dim H_1(F_2) <= 2), as is G5. This seat is not blind to the mass ratios (W-L1); nothing here
touches them.

THE DEFINITIONS USED: the card's, as this seat's masked copy shows them. The census: every orientable one-cusped
manifold of SnapPy's OrientableCuspedCensus with at most 6 tetrahedra, with SnapPy's default presentation. 2T =
SL(2, F_3), 2O = <(i + j)/sqrt 2, (1 + i + j + k)/2> in the unit quaternions over Q(sqrt 2), 2I = SL(2, F_5). A
surjection pi_1 ->> G is a tuple of images satisfying every relator and generating G; classes are counted as
surjections divided by |Aut(G)| = 24, 48, 120 (the card's orders, the standard ones). Surjections are counted with the
first generator's image over conjugacy-class representatives, weighted by class size (conjugation permutes
surjections). d_3 = dim_F3 H_1(M; F_3) from SnapPy's H_1 (the free rank plus the cyclic factors divisible by 3);
dim_F2 H_1 from the presentation (generators minus the F_2-rank of the relators' exponent matrix). G5: the 5 of SU(5)
with SU(3) on the first three entries and SU(2) on the last two; Y = (-1/6) diag(2, 2, 2, -3, -3),
T_3 = diag(0, 0, 0, 1/2, -1/2), Q = T_3 + Y; the kernel of SU(3) x SU(2) x U(1) -> S(U(3) x U(2)) as the triples
(omega^a I_3, (-1)^b I_2, x) with a/3 + 2x and b/2 - 3x integral, x mod 1.

THE CONDITION, written before any of this was run. The card holds where this seat checks it if and only if G1 to G5
all hold:
  G1. 1199 manifolds, 1041 with two generators and 158 with three; m004 among them.
  G2. 384 admit a surjection onto 2T, 304 have exactly 2 classes of them, 362 surject onto 2O, 609 onto 2I; m004 has
      2, 0, 0 classes onto 2T, 2O, 2I.
  G3. On all 1199, the number of nonzero homomorphisms onto Z/3 (counted from the presentation) is 3^d_3 - 1.
  G4. On all 1041 two-generator presentations, dim_F2 H_1 < 3 (so the (Z/2)^3 plant fails everywhere), and it agrees
      with SnapPy's H_1.
  G5. The kernel has 6 elements, cyclic, of orders [1, 2, 3, 3, 6, 6]; the traceless commutant of su(3) + su(2) in
      su(5) is one-dimensional, spanned by diag(2, 2, 2, -3, -3); Tr(T_3^2) / Tr(Q^2) = 3/8.
  A failure is a fault in the card as this seat reads it, or in this seat's reading; the note says which. The census is
  this seat's SnapPy import, not main's file: a count that differs because the presentations differ would be reported as
  such, with the counts as computed here.
Information lines, outside the verdict: the class-count distribution, the manifolds with the most surjections.

PRIOR, by hand, before the run: G3 to G5 hold; G1 holds if SnapPy's census is main's; G2 unknown.

RUNS. Run 1 (e75e9274b) printed G1 to G5 and the verdict; its G5 plant (Q = T_3 - Y) was inert, as T_3 - Y gives the
same traces. Run 2 (this version) plants Y doubled instead; nothing else changed.

NOT CHECKED HERE: the 400 B993 control manifolds' per-object match; main's frozen file and the card's projection of it
(not opened); |Aut(G)| itself; the card's identification I-9 and its controls.
"""
import hashlib
import json
import pathlib
import sys
from fractions import Fraction as Fr

import numpy as np
import sympy as sp

PLANTS = {"G1", "G2", "G3", "G4", "G5"}
if "--control" in sys.argv:
    PLANT = set(PLANTS)
elif "--plant" in sys.argv:
    PLANT = {sys.argv[sys.argv.index("--plant") + 1]}
    assert PLANT <= PLANTS
else:
    PLANT = set()
SNAP_SHA = "307fd48dde1b76b1b6931d859ca70a1cd78e7cec4f0839ccd6e7e77aab07eee7"


def say(text):
    print("DECISIVE: " + text, flush=True)


def info(text):
    print("  " + text, flush=True)


def snap():
    raw = pathlib.Path(__file__).with_name("q0132_snappy.json").read_bytes()
    if SNAP_SHA is not None and hashlib.sha256(raw).hexdigest() != SNAP_SHA:
        raise ValueError("q0132_snappy.json is not the committed import")
    return json.loads(raw.decode("utf-8"))["manifolds"]


# ---------------------------------------------------------------- the three groups as tables
def closure(gens, mul, one):
    el, ix, i = [one], {one: 0}, 0
    while i < len(el):
        for g in gens:
            h = mul(g, el[i])
            if h not in ix:
                ix[h] = len(el)
                el.append(h)
        i += 1
    return el, ix


class G:
    def __init__(self, name, gens, mul, one, aut):
        self.name, self.aut = name, aut
        el, ix = closure(gens, mul, one)
        n = len(el)
        self.n = n
        self.mt = np.array([[ix[mul(a, b)] for b in el] for a in el], dtype=np.int32)
        self.e = ix[one]
        self.inv = np.array([list(self.mt[i]).index(self.e) for i in range(n)], dtype=np.int32)
        cls, seen = [], set()
        for x in range(n):
            if x in seen:
                continue
            orb = {int(self.mt[self.mt[g, x], self.inv[g]]) for g in range(n)}
            seen |= orb
            cls.append((x, len(orb)))
        self.classes = cls

    def gen_size(self, tup):
        seen, st = {self.e}, [self.e]
        while st:
            x = st.pop()
            for g in tup:
                y = int(self.mt[g, x])
                if y not in seen:
                    seen.add(y)
                    st.append(y)
        return len(seen)


def matmul_p(p):
    def mul(A, B):
        a, b, c, d = A
        e, f, g, h = B
        return ((a * e + b * g) % p, (a * f + b * h) % p, (c * e + d * g) % p, (c * f + d * h) % p)
    return mul


F0, F1, HF = Fr(0), Fr(1), Fr(1, 2)


def nmul(u, v):
    return (u[0] * v[0] + 2 * u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def nsum(*us):
    return (sum(u[0] for u in us), sum(u[1] for u in us))


def nneg(u):
    return (-u[0], -u[1])


def qmul(p, q):
    a1, b1, c1, d1 = p
    a2, b2, c2, d2 = q
    return (nsum(nmul(a1, a2), nneg(nmul(b1, b2)), nneg(nmul(c1, c2)), nneg(nmul(d1, d2))),
            nsum(nmul(a1, b2), nmul(b1, a2), nmul(c1, d2), nneg(nmul(d1, c2))),
            nsum(nmul(a1, c2), nneg(nmul(b1, d2)), nmul(c1, a2), nmul(d1, b2)),
            nsum(nmul(a1, d2), nmul(b1, c2), nneg(nmul(c1, b2)), nmul(d1, a2)))


ZN = (F0, F0)
T2 = G("2T", [(0, 2, 1, 0), (0, 2, 1, 1)], matmul_p(3), (1, 0, 0, 1), 24)
O2 = G("2O", [(ZN, (F0, HF), (F0, HF), ZN), ((HF, F0),) * 4], qmul, ((F1, F0), ZN, ZN, ZN), 48)
I2 = G("2I", [(0, 4, 1, 0), (1, 1, 0, 1)], matmul_p(5), (1, 0, 0, 1), 120)


def surjections(grp, gens, rels):
    k = len(gens)
    n = grp.n
    total = 0
    for c, size in grp.classes:
        if k == 1:
            arrs = []
        elif k == 2:
            arrs = [np.arange(n, dtype=np.int32)]
        else:
            g2, g3 = np.meshgrid(np.arange(n, dtype=np.int32), np.arange(n, dtype=np.int32), indexing="ij")
            arrs = [g2.ravel(), g3.ravel()]
        m = len(arrs[0]) if arrs else 1
        valid = np.ones(m, dtype=bool)
        for r in rels:
            cur = np.full(m, grp.e, dtype=np.int32)
            for ch in r:
                i = ord(ch.lower()) - 97
                if i == 0:
                    img = np.full(m, c if ch.islower() else grp.inv[c], dtype=np.int32)
                else:
                    img = arrs[i - 1] if ch.islower() else grp.inv[arrs[i - 1]]
                cur = grp.mt[cur, img]
            valid &= cur == grp.e
        idx = np.nonzero(valid)[0]
        cnt = 0
        for j in idx:
            tup = [c] + [int(a[j]) for a in arrs]
            if grp.gen_size(tup) == n:
                cnt += 1
        total += cnt * size
    return total


def h1_rank_mod(gens, rels, p):
    M = sp.Matrix([[sum(1 if ch == g else -1 if ch == g.upper() else 0 for ch in r) for g in gens] for r in rels])
    if M.shape[0] == 0:
        return len(gens)
    # rank over F_p by row reduction mod p
    A = [[int(x) % p for x in row] for row in M.tolist()]
    r = 0
    cols = len(gens)
    for col in range(cols):
        piv = next((i for i in range(r, len(A)) if A[i][col] % p), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = pow(A[r][col], -1, p)
        A[r] = [(x * inv) % p for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][col] % p:
                f = A[i][col]
                A[i] = [(x - f * y) % p for x, y in zip(A[i], A[r])]
        r += 1
    return len(gens) - r


def d_from_homology(h, p):
    d = 0
    for part in h.replace(" ", "").split("+"):
        if part == "Z":
            d += 1
        elif part.startswith("Z/"):
            if int(part[2:]) % p == 0:
                d += 1
        elif part == "0":
            pass
    return d


def zthree_homs(gens, rels):
    import itertools
    cnt = 0
    for tup in itertools.product(range(3), repeat=len(gens)):
        if all(sum(t * sum(1 if ch == g else -1 if ch == g.upper() else 0 for ch in r)
                   for t, g in zip(tup, gens)) % 3 == 0 for r in rels) and any(tup):
            cnt += 1
    return cnt


def main():
    res = {}
    S = snap()
    if "G1" in PLANT:                                     # wrong on purpose (G1): tetrahedra to 5 only
        S = [m for m in S if m["tetrahedra"] <= 5]
    two = [m for m in S if len(m["generators"]) == 2]
    three = [m for m in S if len(m["generators"]) == 3]
    names = {m["name"] for m in S}
    res["G1"] = len(S) == 1199 and len(two) == 1041 and len(three) == 158 and "m004" in names
    say("G1 manifolds %d: %d two-generator, %d three-generator; m004 among them %s: %s"
        % (len(S), len(two), len(three), "m004" in names, res["G1"]))
    S = snap()
    aut2t = 12 if "G2" in PLANT else 24                  # wrong on purpose (G2): |Aut(2T)| read as 12
    counts = {"2T": [], "2O": [], "2I": []}
    m004 = None
    for m in S:
        row = {}
        for grp in (T2, O2, I2):
            s = surjections(grp, m["generators"], m["relators"])
            row[grp.name] = s
        counts["2T"].append(row["2T"])
        counts["2O"].append(row["2O"])
        counts["2I"].append(row["2I"])
        if m["name"] == "m004":
            m004 = (row["2T"] / aut2t, row["2O"] / 48, row["2I"] / 120)
    on2t = sum(1 for x in counts["2T"] if x > 0)
    two_cls = sum(1 for x in counts["2T"] if x / aut2t == 2)
    on2o = sum(1 for x in counts["2O"] if x > 0)
    on2i = sum(1 for x in counts["2I"] if x > 0)
    integral = all(x % 24 == 0 for x in counts["2T"]) and all(x % 48 == 0 for x in counts["2O"]) and \
        all(x % 120 == 0 for x in counts["2I"])
    dist = {}
    for x in counts["2T"]:
        dist[x // 24] = dist.get(x // 24, 0) + 1
    info("2T class-count distribution: %s; class counts integral for all three groups %s" % (sorted(dist.items()),
                                                                                         integral))
    res["G2"] = (on2t, two_cls, on2o, on2i) == (384, 304, 362, 609) and m004 == (2, 0, 0)
    say("G2 onto 2T %d, with exactly 2 classes %d, onto 2O %d, onto 2I %d; m004 %s: %s"
        % (on2t, two_cls, on2o, on2i, m004, res["G2"]))
    ok3, bad3 = True, []
    for m in S:
        d = d_from_homology(m["homology"], 3)
        want = 3 ** d if "G3" in PLANT else 3 ** d - 1   # wrong on purpose (G3): 3^d for 3^d - 1
        got = zthree_homs(m["generators"], m["relators"])
        if got != want:
            ok3 = False
            bad3.append(m["name"])
    res["G3"] = ok3
    say("G3 nonzero homomorphisms onto Z/3 = 3^d - 1 on all %d %s (first failures %s): %s"
        % (len(S), ok3, bad3[:3], res["G3"]))
    thr = 2 if "G4" in PLANT else 3                       # wrong on purpose (G4): the threshold 2 for 3
    ok4, agree = True, True
    for m in [x for x in S if len(x["generators"]) == 2]:
        d2 = h1_rank_mod(m["generators"], m["relators"], 2)
        ok4 = ok4 and d2 < thr
        agree = agree and d2 == d_from_homology(m["homology"], 2)
    res["G4"] = ok4 and agree
    say("G4 dim_F2 H_1 < 3 on all two-generator presentations %s; agrees with SnapPy's H_1 %s: %s"
        % (ok4, agree, res["G4"]))
    ker = []
    for k in range(6):
        x = Fr(k, 6)
        for a in range(3):
            for b in range(2):
                if (Fr(a, 3) + 2 * x).denominator == 1 and (Fr(b, 2) - 3 * x).denominator == 1:
                    ker.append((a, b, x))
    orders = []
    for (a, b, x) in ker:
        o = 1
        while not (o * a % 3 == 0 and o * b % 2 == 0 and (o * x).denominator == 1):
            o += 1
        orders.append(o)
    cyc = 6 in orders and len(ker) == 6
    X = sp.Matrix(5, 5, lambda i, j: sp.Symbol("x%d%d" % (i, j)))
    gens = []
    for i in range(3):
        for j in range(3):
            if i != j:
                E = sp.zeros(5)
                E[i, j] = 1
                gens.append(E)
    for (i, j) in ((3, 4), (4, 3)):
        E = sp.zeros(5)
        E[i, j] = 1
        gens.append(E)
    eqs = [e for Tm in gens for e in (X * Tm - Tm * X)] + [X.trace()]
    sol = sp.solve(eqs, list(X), dict=True)[0]
    Xs = X.subs(sol)
    free = sorted(Xs.free_symbols, key=str)
    comm_dim = len(free)
    spanned = comm_dim == 1 and sp.simplify(Xs / Xs[0, 0] - sp.diag(1, 1, 1, sp.Rational(-3, 2),
                                                                   sp.Rational(-3, 2))) == sp.zeros(5)
    T3 = sp.diag(0, 0, 0, sp.Rational(1, 2), sp.Rational(-1, 2))
    Yh = sp.Rational(-1, 6) * sp.diag(2, 2, 2, -3, -3)
    Q = T3 + 2 * Yh if "G5" in PLANT else T3 + Yh         # wrong on purpose (G5): Y doubled (run 2; run 1's T_3 - Y was inert)
    ratio = (T3 * T3).trace() / (Q * Q).trace()
    res["G5"] = cyc and sorted(orders) == [1, 2, 3, 3, 6, 6] and spanned and ratio == sp.Rational(3, 8)
    say("G5 kernel %d elements, orders %s, cyclic %s; commutant dimension %d, spanned by diag(2, 2, 2, -3, -3) %s; "
        "Tr(T_3^2)/Tr(Q^2) = %s: %s" % (len(ker), sorted(orders), cyc, comm_dim, spanned, ratio, res["G5"]))
    if PLANT:
        caught = all(not res[p] for p in PLANT)
        print("CONTROL: plants %s; each planted check fails: %s (results %s)" % (sorted(PLANT), caught, res))
        return 1 if caught else 0
    say("VERDICT: the card holds where this seat checks it (G1-G5): %s; %s" % (all(res.values()), res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
