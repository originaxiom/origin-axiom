"""Peer check of Q0139 (card at b58c324a6), by fam1-v1-unset-03, the web seat.

INPUT. relays/chat1_2026-12-01_census_import/census_snappy.json, this seat's own SnapPy 3.3.2 import of the 1199
orientable one-cusped census manifolds to 6 tetrahedra (presentations, peripheral words, H_1), not main's frozen
census, which this seat does not open. Its SHA-256 is pinned below. The import ran before this check was written;
its output was not read before this check's run.

DEFINITIONS, the card's (none masked). BD_5 = <r, j | r^5 = 1, j^2 = -1, j r j^-1 = r^-1> (order 20), here as pairs
(a, e) = r^a j^e with (a1, e1)(a2, e2) = (a1 + (-1)^e1 a2 mod 5, e1 + e2 mod 4); 2T = SL(2, F_3) (24 matrices). A
surjection has H_per = C_4 when <rho(m), rho(l)> has order 4. F_25 = F_5[d]/(d^2 - 2). A full-2D parabolic hit:
generators' images in SL(2, F_25) with every relator = I, the meridian's image M = s_m [[1, 1], [0, 1]] and the
longitude's L = s_l [[1, tau], [0, 1]], s_m, s_l in {+1, -1}, tau in F_25 outside F_5, onto SL(2, F_25). Hits are
counted up to conjugation by {[[1, v], [0, 1]]}, which fixes M and L (orbits by a canonical form). alpha_Z =
(1_{s_m = -1}, 1_{s_l = -1}); beta_j = (1_{ord rho(m) = 4}, 1_{ord rho(l) = 4}) for a BD_5 surjection with H_per =
C_4. kills_128: a hit with alpha_Z != 0 and a C_4 surjection exist; kills_248: a hit and a C_4 surjection with
alpha_Z != beta_j.
Mod-5 reflection: tau -> -Frob(tau), Frob(a + b d) = a - b d; broken when the hits' tau set is not closed under it.

METHOD for the hits (this seat's own code; the card's solving route is the natural one and is followed): every a in
SL(2, F_25) (all 15 600, not orbit representatives), then b and c from the peripheral words: s573 (m = ba, l = bcAA):
b = M a^-1, c = b^-1 L a^2; s754 (m = Caabb, l = BBAAAAA): every b with b^2 = a^-5 L^-1, c = a^2 b^2 M^-1; s890
(m = B, l = AbCAcB): b = M^-1, every c in SL(2, F_25) with a^-1 c = c X, X = b^-1 a L b (a linear system over
F_25). Then the relators (from the import), then surjectivity by closing <a, b, c> (15 600 elements or fewer).

CONDITION (written before any run; each T holds or the verdict is False):
T0 the input's SHA-256 is the pinned one; the 18 named manifolds (m201, m207, m235, m261, s051, s426, s556, s573,
   s640, s733, s754, s788, s837, s854, s882, s890, s942, s961) are in it with three generators each; the import's
   peripheral words for s573, s754 and s890 are the card's.
T1 all 18 admit a BD_5 surjection with H_per = C_4; 10 of them admit a 2T surjection; 4 have H_1 = Z; exactly s573,
   s754 and s890 have both.
T2 hits up to conjugation: 0 for s573, 0 for s890, 4 for s754, with sign pairs {(-1, -1), (1, -1)} and tau set
   {2 + d, 2 - d}.
T3 s754: kills_128 and kills_248 hold, and its tau set is broken by the mod-5 reflection.
Reported, not in the verdict: how many of the import's three-generator manifolds admit a BD_5 surjection with H_per =
C_4 (the card's companion Q0138 says 18); candidates passing every relator whose image is a proper subgroup.

PLANTS (one wrong input per condition; --plant T# runs that one and exits 1 if caught; --control runs all and exits 1
if every plant is caught): T1 BD_5's j^2 = +1 (e taken mod 2). T2 only s_m = +1 searched. T3 the reflection taken as
tau -> Frob(tau). T0, a hash and word check, has no plant.

NOT CHECKED HERE: the card's frozen file and its equality with SnapPy's census (this seat's import is SnapPy's; the two
likely share an upstream source, so input errors would be shared); the card's 15 600-element self-check of its
solver; P-876, P-581, B993, Q0019; the card's controls, float count and seal chain.

PRIOR: PEER_Q0047 (2026-11-29) found H_1 = Z with a 2T surjection exactly at s573, s754, s890 of these 18, from its
own SnapPy import; T2 and T3 unknown. WHAT THIS SEAT KNEW BEFORE: PEER_Q0047, PEER_Q0140 and PEER_Q0137 (the frame);
SnapPy's m004 words, seen when checking the import's format; the card via the mask (no masked line). Not blind to the
mass ratios (W-L1); nothing here uses them.

Decisive lines print booleans, counts and exact values only.

RUNS. Run 1 (q0139_run1_*.txt) printed all four decisive lines, each True, then crashed before its last two lines: the
reported line's improper counts were stored under the same keys as s754's results. Run 2 stores them under their own
keys and rewraps one docstring line; nothing else changed. Run 3 rewraps one more docstring line (too long);
run 2's outputs are kept as q0139_run2_*.txt. That rewrap made the next line too long, so run 4 rewraps it; run 4's
outputs are the record, run 3's kept as q0139_run3_*.txt.
"""
import hashlib
import itertools
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
SNAP = HERE.parent / "chat1_2026-12-01_census_import" / "census_snappy.json"
SNAP_SHA = "57379c1eabedb3f1280d2ee7ba5daec4e642c706547a54644f8063a6b9c89617"
NAMES = ["m201", "m207", "m235", "m261", "s051", "s426", "s556", "s573", "s640", "s733", "s754", "s788", "s837",
         "s854", "s882", "s890", "s942", "s961"]
WORDS = {"s573": ("ba", "bcAA"), "s754": ("Caabb", "BBAAAAA"), "s890": ("B", "AbCAcB")}
PLANT = sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == "--plant" else None
CONTROL = len(sys.argv) > 1 and sys.argv[1] == "--control"


# ---------------- words
def eval_word(word, imgs, mul, inv):
    out = None
    for ch in word:
        g = imgs[ch.lower()] if ch.islower() else inv(imgs[ch.lower()])
        out = g if out is None else mul(out, g)
    return out


# ---------------- BD_5 and 2T
def bd_mul_factory(plant=None):
    mod_e = 2 if plant == "T1" else 4

    def mul(x, y):
        return ((x[0] + (1 if x[1] % 2 == 0 else -1) * y[0]) % 5, (x[1] + y[1]) % mod_e)
    return mul, [(a, e) for a in range(5) for e in range(mod_e)], (0, 0)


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


def make_inv(elems, mul, ident):
    table = {}
    for x in elems:
        for y in elems:
            if mul(x, y) == ident:
                table[x] = y
                break
    return lambda x: table[x]


def sl2f3():
    els = []
    for a, b, c, d in itertools.product(range(3), repeat=4):
        if (a * d - b * c) % 3 == 1:
            els.append((a, b, c, d))
    return els


def m3(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return ((a * e + b * g) % 3, (a * f + b * h) % 3, (c * e + d * g) % 3, (c * f + d * h) % 3)


def surjections(m, elems, mul, ident, want_periph=False):
    """All images of the generators onto the group; with peripheral images if asked."""
    inv = make_inv(elems, mul, ident)
    gens = m["generators"]
    out = []
    n = len(elems)
    for imgs in itertools.product(elems, repeat=len(gens)):
        im = dict(zip(gens, imgs))
        if all(eval_word(r, im, mul, inv) == ident for r in m["relators"]):
            if len(closure(list(imgs), mul, ident)) == n:
                if want_periph:
                    out.append((eval_word(m["meridian"], im, mul, inv), eval_word(m["longitude"], im, mul, inv)))
                else:
                    out.append(imgs)
                    return out
    return out


def order_of(x, mul, ident):
    k, p = 1, x
    while p != ident:
        p = mul(p, x)
        k += 1
    return k


def bd5_c4(m, plant=None):
    mul, els, ident = bd_mul_factory(plant)
    res = []
    for (pm, pl) in surjections(m, els, mul, ident, want_periph=True):
        if len(closure([pm, pl], mul, ident)) == 4:
            res.append((int(order_of(pm, mul, ident) == 4), int(order_of(pl, mul, ident) == 4)))
    return res


# ---------------- F_25 and SL(2, F_25)
F = [(a, b) for b in range(5) for a in range(5)]  # index a + 5 b
IDX = {x: i for i, x in enumerate(F)}
MUL = [[IDX[((x[0] * y[0] + 2 * x[1] * y[1]) % 5, (x[0] * y[1] + x[1] * y[0]) % 5)] for y in F] for x in F]
ADD = [[IDX[((x[0] + y[0]) % 5, (x[1] + y[1]) % 5)] for y in F] for x in F]
NEG = [IDX[((-x[0]) % 5, (-x[1]) % 5)] for x in F]
INV = [None] + [next(j for j in range(1, 25) if MUL[i][j] == 1) for i in range(1, 25)]
ZERO, ONE = 0, 1
D = IDX[(0, 1)]


def sub(x, y):
    return ADD[x][NEG[y]]


def mmul(A, B):
    a, b, c, d = A
    e, f, g, h = B
    return (ADD[MUL[a][e]][MUL[b][g]], ADD[MUL[a][f]][MUL[b][h]], ADD[MUL[c][e]][MUL[d][g]], ADD[MUL[c][f]][MUL[d][h]])


def minv(A):  # det 1
    a, b, c, d = A
    return (d, NEG[b], NEG[c], a)


I2 = (ONE, ZERO, ZERO, ONE)
SL2 = [(a, b, c, d) for a in range(25) for b in range(25) for c in range(25) for d in range(25)
       if sub(MUL[a][d], MUL[b][c]) == ONE]
SQRT = {}
for _x in SL2:
    SQRT.setdefault(mmul(_x, _x), []).append(_x)


def scal(s, A):
    return tuple(MUL[s][x] for x in A)


def mpow(A, n):
    if n < 0:
        A, n = minv(A), -n
    out = I2
    for _ in range(n):
        out = mmul(out, A)
    return out


def solve_commuting(Ai, X):
    """All c in SL(2, F_25) with Ai c = c X (4 linear equations in c's entries)."""
    a, b, c_, d = Ai
    e, f, g, h = X
    # unknowns (p, q, r, s) = c; Ai c - c X = 0
    rows = [
        [sub(a, e), NEG[g], b, ZERO],   # entry (0,0): a p + b r - (p e + q g)
        [NEG[f], sub(a, h), ZERO, b],   # entry (0,1): a q + b s - (p f + q h)
        [c_, ZERO, sub(d, e), NEG[g]],  # entry (1,0): c p + d r - (r e + s g)
        [ZERO, c_, NEG[f], sub(d, h)],  # entry (1,1): c q + d s - (r f + s h)
    ]
    # Gaussian elimination over F_25
    rows = [r[:] for r in rows]
    piv_cols = []
    rr = 0
    for col in range(4):
        piv = next((i for i in range(rr, 4) if rows[i][col] != ZERO), None)
        if piv is None:
            continue
        rows[rr], rows[piv] = rows[piv], rows[rr]
        iv = INV[rows[rr][col]]
        rows[rr] = [MUL[iv][x] for x in rows[rr]]
        for i in range(4):
            if i != rr and rows[i][col] != ZERO:
                fct = rows[i][col]
                rows[i] = [sub(rows[i][k], MUL[fct][rows[rr][k]]) for k in range(4)]
        piv_cols.append(col)
        rr += 1
    free = [c for c in range(4) if c not in piv_cols]
    sols = []
    for vals in itertools.product(range(25), repeat=len(free)):
        v = [ZERO] * 4
        for c, x in zip(free, vals):
            v[c] = x
        for i, pc in enumerate(piv_cols):
            tot = ZERO
            for c in free:
                tot = ADD[tot][MUL[rows[i][c]][v[c]]]
            v[pc] = NEG[tot]
        C = tuple(v)
        if sub(MUL[C[0]][C[3]], MUL[C[1]][C[2]]) == ONE:
            sols.append(C)
    return sols


U = [(ONE, v, ZERO, ONE) for v in range(25)]


def canon(triple):
    best = None
    for u in U:
        ui = minv(u)
        t = tuple(mmul(mmul(u, g), ui) for g in triple)
        if best is None or t < best:
            best = t
    return best


def hits(m, plant=None, report=None):
    name = m["name"]
    gens = m["generators"]
    found = {}
    improper = 0
    signs = [(1, 1), (1, -1)] if plant == "T2" else [(1, 1), (1, -1), (-1, 1), (-1, -1)]
    taus = [t for t in range(25) if F[t][1] != 0]
    one, mone = ONE, NEG[ONE]
    for (sm, sl) in signs:
        S_m = one if sm == 1 else mone
        S_l = one if sl == 1 else mone
        M = scal(S_m, (ONE, ONE, ZERO, ONE))
        for t in taus:
            L = scal(S_l, (ONE, t, ZERO, ONE))
            for a in SL2:
                cands = []
                if name == "s573":
                    b = mmul(M, minv(a))
                    c = mmul(mmul(minv(b), L), mmul(a, a))
                    cands.append((a, b, c))
                elif name == "s754":
                    X = mmul(mpow(a, -5), minv(L))
                    for b in SQRT.get(X, []):
                        c = mmul(mmul(mmul(a, a), mmul(b, b)), minv(M))
                        cands.append((a, b, c))
                elif name == "s890":
                    b = minv(M)
                    X = mmul(mmul(minv(b), a), mmul(L, b))
                    ai = minv(a)
                    if ADD[ai[0]][ai[3]] != ADD[X[0]][X[3]]:  # an invertible c needs a^-1 and X conjugate
                        continue
                    for c in solve_commuting(ai, X):
                        cands.append((a, b, c))
                for tr in cands:
                    im = dict(zip(gens, tr))
                    if eval_word(m["meridian"], im, mmul, minv) != M or eval_word(m["longitude"], im, mmul, minv) != L:
                        continue
                    if not all(eval_word(r, im, mmul, minv) == I2 for r in m["relators"]):
                        continue
                    key = canon(tr)
                    if key in found:
                        continue
                    size = len(closure(list(tr), mmul, I2))
                    if size == len(SL2):
                        found[key] = (sm, sl, t)
                    else:
                        improper += 1
    if report is not None:
        report[("improper", name)] = improper
    return found


def frob(t):
    a, b = F[t]
    return IDX[(a, (-b) % 5)]


def run(plant=None, report=None):
    raw = SNAP.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    C = {m["name"]: m for m in json.loads(raw)["manifolds"]}
    t0 = sha == SNAP_SHA and all(n in C and len(C[n]["generators"]) == 3 for n in NAMES) and all(
        (C[n]["meridian"], C[n]["longitude"]) == WORDS[n] for n in WORDS)
    res = {"T0": t0}
    if plant in (None, "T1"):
        c4 = {n: bd5_c4(C[n], plant) for n in NAMES}
        els2t = sl2f3()
        tt = {n: bool(surjections(C[n], els2t, m3, (1, 0, 0, 1))) for n in NAMES}
        h1z = {n: C[n]["homology"] == "Z" for n in NAMES}
        res["T1"] = all(c4[n] for n in NAMES) and sum(tt.values()) == 10 and sum(h1z.values()) == 4 and \
            sorted(n for n in NAMES if tt[n] and h1z[n]) == ["s573", "s754", "s890"]
        if report is not None:
            report["T1"] = (sum(1 for n in NAMES if c4[n]), sum(tt.values()), sum(h1z.values()),
                            sorted(n for n in NAMES if tt[n] and h1z[n]))
            report["c4"] = c4
            three = [n for n in C if len(C[n]["generators"]) == 3]
            report["three_c4"] = sum(1 for n in three if bd5_c4(C[n]))
            report["three"] = len(three)
    if plant in (None, "T2", "T3"):
        H = {n: hits(C[n], plant if plant == "T2" else None, report) for n in WORDS}
        sp = sorted(set((v[0], v[1]) for v in H["s754"].values()))
        taus = sorted(set(v[2] for v in H["s754"].values()))
        res["T2"] = len(H["s573"]) == 0 and len(H["s890"]) == 0 and len(H["s754"]) == 4 and \
            sp == [(-1, -1), (1, -1)] and taus == sorted([IDX[(2, 1)], IDX[(2, 4)]])
        c4 = report["c4"]["s754"] if report is not None and "c4" in report else bd5_c4(C["s754"])
        alphas = [(int(v[0] == -1), int(v[1] == -1)) for v in H["s754"].values()]
        k128 = any(al != (0, 0) for al in alphas) and bool(c4)
        k248 = any(al != be for al in alphas for be in c4)
        refl = (lambda t: NEG[frob(t)]) if plant != "T3" else frob
        broken = set(refl(t) for t in taus) != set(taus)
        res["T3"] = k128 and k248 and broken
        if report is not None:
            report["T2"] = {n: len(H[n]) for n in H}
            report["s754"] = (sp, [str(F[t][0]) + " + " + str(F[t][1]) + " d" for t in taus], k128, k248, broken)
    return res


def main():
    if PLANT:
        held = run(PLANT)[PLANT]
        print("DECISIVE: plant %s alone, its check holds: %s" % (PLANT, held))
        sys.exit(1 if not held else 0)
    if CONTROL:
        caught = {k: not run(k)[k] for k in ("T1", "T2", "T3")}
        print("CONTROL: plants %s; each planted check fails: %s (%s)" % (sorted(caught), all(caught.values()), caught))
        sys.exit(1 if all(caught.values()) else 0)
    rep = {}
    v = run(None, rep)
    print("DECISIVE: T0 input SHA-256 pinned, the 18 three-generator, the three manifolds' peripheral words the "
          "card's: %s" % v["T0"])
    print("DECISIVE: T1 BD_5 with H_per = C_4 on %d of 18, 2T on %d, H_1 = Z on %d, both on %s: %s"
          % (rep["T1"] + (v["T1"],)))
    print("DECISIVE: T2 hits up to conjugation %s; s754's sign pairs %s and tau %s: %s"
          % (rep["T2"], rep["s754"][0], rep["s754"][1], v["T2"]))
    print("DECISIVE: T3 s754 kills_128 %s, kills_248 %s, mod-5 reflection broken %s: %s"
          % (rep["s754"][2], rep["s754"][3], rep["s754"][4], v["T3"]))
    print("  reported: %d of the import's %d three-generator manifolds admit BD_5 with H_per = C_4; candidates (not up "
          "to conjugation) passing every relator with a proper image: s573 %d, s754 %d, s890 %d"
          % (rep["three_c4"], rep["three"], rep[("improper", "s573")], rep[("improper", "s754")],
             rep[("improper", "s890")]))
    print("VERDICT: T0 to T3 hold: %s" % all(v.values()))


if __name__ == "__main__":
    main()
