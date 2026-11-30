#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0129 (fam3-v1-high-02; it refiles Q0070): a second computation in other
code. It imports nothing of the producer's and reads no file of theirs. It reads the card's seven presentations as the
card writes them, and, as a check that they are the manifolds named, this seat's own SnapPy 3.3.2 import
(q0129_extract.py, its output q0129_snappy.json, SHA-256 checked), because main's rerun allows no snappy import.
Order: this script and the extraction script are committed first; the extraction then runs, its output committed
unread; then SNAP_SHA is set to that output's hash in a commit that changes nothing else; then this script runs.

    python3 relays/chat1_2026-11-30_peer_q0129/q0129_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-11-30_peer_q0129/q0129_check.py --control    # every plant at once; exits 1 if all caught
    python3 relays/chat1_2026-11-30_peer_q0129/q0129_check.py --plant X3   # one plant alone (X1-X6); exits 1 if caught

WHAT THIS SEAT KNEW BEFORE. Its note on Q0070 (PEER_Q0070, extended), the card this one refiles, computed from its own
SnapPy presentations: two classes of surjection onto 2T for each of the six; the Alexander polynomials, monic and
palindromic, of degrees 2, 40, 24, 18, 30, 12 with |Delta(-1)| = 5, 5, 5, 15, 15, 5, m004's t^2 - 3t + 1 coprime to the
rest; c^2 = -12 for m004's longitude by another route; and SnapPy's Chern-Simons values as a necessary condition for
amphicheirality. That note did not check the PSL(2, F_p) primes and the Bezout rule, the Groebner derivation, or that
m004 is amphicheiral. This seat read the card through the mask. On 2026-11-30 its Q0126 check printed the 2T counts of
the six (48 surjections each). This seat is not blind to the mass ratios (W-L1); nothing here touches them.

THE DEFINITIONS USED: the card's, as this seat's masked copy shows them. Words are read left to right; A = a^-1,
B = b^-1. The presentations (rel, mer, lon): m004 (aaabABBAb, ab, aBAbABab); m266 (aaaaabbbaabbbaaaaab, BAAAAABBB,
aaaBB); s136 (aaabbbbbAbbAbbbbb, AABBBBB, abbbaBBBBB); s447 (aabbbbaabbbbABBBAbbbb, Ba, bbbaaabbbb); s560
(aaabbaaaabbaaaabbaaaBAB, AAAB, AAAbabab); s850 (aBabbaabAbaabbaBabb, bbaab, AbabAB); the control m003 (abAAbabbb,
ABABB, ABAbab). w(a) = -exp_b(rel), w(b) = exp_a(rel), with the sign making the first nonzero of (w(a), w(b))
positive. Delta_M: Fox's d(rel)/da under t^w, shifted to least exponent 0, divided in Z[t] by (t^|w(b)| - 1)/(t - 1)
(d(rel)/db and w(a) if w(b) = 0), with positive leading coefficient. 2T = SL(2, F_3); its count is the number of
surjections divided by 24. Bezout: (p0, q0) from the extended Euclidean algorithm on (w(mer), w(lon)), this seat's
reading of the card's unstated choice; u = mer^p0 lon^q0, v = mer^-w(lon) lon^w(mer). For p in (5, 7, 11, 13, 17):
K_p = {key(u, v)} over all pairs (a, b) in SL(2, F_p)^2 with rel(a, b) = +-I; key(u, v) = the least over s1, s2 in
{1, p - 1} of (s1 tr u, s2 tr v, s1 s2 tr(uv)) mod p; the prime obstructs if no k in 0 .. lcm(p, (p-1)/2, (p+1)/2) - 1
has key(u v^k, v^-1) in K_p for every such pair; the card's list is the least obstructing prime, None if none. The
pairs are enumerated with a among GL(2, F_p)-conjugacy representatives of SL(2, F_p) and b over all of SL(2, F_p):
every key and the test are unchanged by conjugating a pair by GL(2, F_p), so this covers every pair's orbit. m004's
gauge: a = [[1, x1], [x2, x3]], b = a^-1 [[1, 1], [0, 1]] (so mer = ab), x3 - x1 x2 = 1.

THE CONDITION, written before any of this was run. The card holds where this seat checks it if and only if X1 to X6
all hold:
  X1. For the six as written, gcd(exp_a(rel), exp_b(rel)) = 1 (H_1 = Z), and for m003 it is 5; and for each of the six
      the card's presentation and SnapPy's give the same Delta_M and the same number of surjections onto 2T.
  X2. Delta_M is monic and palindromic for all six, of degrees [2, 40, 24, 18, 30, 12], with |Delta_M(-1)| =
      [5, 5, 5, 15, 15, 5]; only m004 has degree 2, and only m004's Delta_M has a common factor with t^2 - 3t + 1.
  X3. The 2T count is 2 for each of the six, and m003 has torsion 5 and 2T count 2.
  X4. The least obstructing primes are [None, 17, 17, 13, 13, 11] (m004, m266, s136, s447, s560, s850), so the
      amphicheiral survivors are ['m004'].
  X5. SnapPy's symmetry groups: m004 is amphicheiral and the other five are not.
  X6. For m004: rel(a, b) = I and the determinant condition hold on the branch x1 = -1, x2 = 1 - x3, x3^2 - x3 + 1 = 0;
      that branch is the whole non-abelian part (the lex Groebner basis of the ideal saturated by tr[a, b] - 2 is
      {x1 + 1, x2 + x3 - 1, x3^2 - x3 + 1}); and there lon = eps [[1, tau], [0, 1]] with eps = +1 or -1 and
      tau^2 = -12, modulo x3^2 - x3 + 1.
  A failure is a fault in the card as this seat reads it, or in this seat's reading; the note says which. If X4 fails
  only for this seat's Bezout choice, the primes for the shifted choices u v^m are printed and the failure is reported
  as a reading of the unstated choice, not as a fault.
Information lines, outside the verdict: every Delta_M; the SnapPy presentations and peripheral curves; the number of
pairs and keys per prime; the primes for u v^m, m = -2 .. 2; SnapPy's symmetry group orders.

PRIOR, by hand, before the run: X1 to X3 hold (as in this seat's Q0070 note, if the card's presentations are
SnapPy's); X4 unknown; X5 holds (m004 is the figure-eight knot's complement, which is amphicheiral); X6 holds.

NOT CHECKED HERE: the card's D_5 -> BD_5 spinor lifting (its effect line), fibredness beyond the monic test (the card
states that test as a necessary condition), the census file the card cites (not opened), its second computation and
controls.
"""
import hashlib
import json
import math
import pathlib
import sys
from functools import reduce

import numpy as np
import sympy as sp

PLANTS = {"X1", "X2", "X3", "X4", "X5", "X6"}
if "--control" in sys.argv:
    PLANT = set(PLANTS)
elif "--plant" in sys.argv:
    PLANT = {sys.argv[sys.argv.index("--plant") + 1]}
    assert PLANT <= PLANTS
else:
    PLANT = set()

PRES = {"m004": ("aaabABBAb", "ab", "aBAbABab"),
        "m266": ("aaaaabbbaabbbaaaaab", "BAAAAABBB", "aaaBB"),
        "s136": ("aaabbbbbAbbAbbbbb", "AABBBBB", "abbbaBBBBB"),
        "s447": ("aabbbbaabbbbABBBAbbbb", "Ba", "bbbaaabbbb"),
        "s560": ("aaabbaaaabbaaaabbaaaBAB", "AAAB", "AAAbabab"),
        "s850": ("aBabbaabAbaabbaBabb", "bbaab", "AbabAB"),
        "m003": ("abAAbabbb", "ABABB", "ABAbab")}
SIX = ["m004", "m266", "s136", "s447", "s560", "s850"]
SNAP_SHA = None                                           # set below from q0129_extract.py's committed output


def say(text):
    print("DECISIVE: " + text, flush=True)


def info(text):
    print("  " + text, flush=True)


def snap():
    f = pathlib.Path(__file__).with_name("q0129_snappy.json")
    raw = f.read_bytes()
    if SNAP_SHA is not None and hashlib.sha256(raw).hexdigest() != SNAP_SHA:
        raise ValueError("q0129_snappy.json is not the committed import")
    return json.loads(raw.decode("utf-8"))


# ---------------------------------------------------------------- abelianisation and Fox calculus
def exps(word):
    return (sum(1 if c == "a" else -1 if c == "A" else 0 for c in word),
            sum(1 if c == "b" else -1 if c == "B" else 0 for c in word))


def weights(rel):
    ea, eb = exps(rel)
    wa, wb = -eb, ea
    first = wa if wa != 0 else wb
    if first < 0:
        wa, wb = -wa, -wb
    return wa, wb


def wof(word, w):
    return sum({"a": w[0], "A": -w[0], "b": w[1], "B": -w[1]}[c] for c in word)


def fox(rel, x, w):
    """d(rel)/dx under t^w, as a dict exponent -> coefficient."""
    out, pre = {}, 0
    wx = w[0] if x == "a" else w[1]
    for c in rel:
        if c == x:
            out[pre] = out.get(pre, 0) + 1
        elif c == x.upper():
            sgn = +1 if "X2" in PLANT else -1                # wrong on purpose (X2): d(x^-1)/dx read as +x^-1
            out[pre - wx] = out.get(pre - wx, 0) + sgn
        pre += {"a": w[0], "A": -w[0], "b": w[1], "B": -w[1]}[c]
    return {e: c for e, c in out.items() if c}


T = sp.Symbol("t")


def alexander(rel):
    w = weights(rel)
    if w[1] != 0:
        d, n = fox(rel, "a", w), abs(w[1])
    else:
        d, n = fox(rel, "b", w), abs(w[0])
    m = min(d)
    P = sp.Poly(sum(c * T ** (e - m) for e, c in d.items()), T)
    Q = sp.Poly(sum(T ** j for j in range(n)), T)
    q, r = sp.div(P, Q)
    if not r.is_zero:
        return None
    c = q.all_coeffs()
    while c and c[-1] == 0:
        c.pop()
    if c and c[0] < 0:
        c = [-x for x in c]
    return [int(x) for x in reversed(c)]                  # constant term first


# ---------------------------------------------------------------- 2T counts
def sl2(p):
    return [(a, b, c, d) for a in range(p) for b in range(p) for c in range(p) for d in range(p)
            if (a * d - b * c) % p == 1]


def mul2(X, Y, p):
    a, b, c, d = X
    e, f, g, h = Y
    return ((a * e + b * g) % p, (a * f + b * h) % p, (c * e + d * g) % p, (c * f + d * h) % p)


def inv2(X, p):
    a, b, c, d = X
    return (d % p, -b % p, -c % p, a % p)


def ev2(word, A, B, p):
    Ai, Bi = inv2(A, p), inv2(B, p)
    cur = (1, 0, 0, 1)
    for ch in word:
        cur = mul2(cur, {"a": A, "A": Ai, "b": B, "B": Bi}[ch], p)
    return cur


def gen_size(gens, p):
    seen, st = {(1, 0, 0, 1)}, [(1, 0, 0, 1)]
    while st:
        x = st.pop()
        for g in gens:
            y = mul2(g, x, p)
            if y not in seen:
                seen.add(y)
                st.append(y)
    return len(seen)


SL3 = sl2(3)


def twot_surj(rels, ngen):
    import itertools
    n = 0
    for tup in itertools.product(SL3, repeat=ngen):
        if all(ev_gen(r, tup, 3) == (1, 0, 0, 1) for r in rels) and gen_size(tup, 3) == 24:
            n += 1
    return n


def ev_gen(word, tup, p):
    cur = (1, 0, 0, 1)
    invs = [inv2(x, p) for x in tup]
    for ch in word:
        i = ord(ch.lower()) - 97
        cur = mul2(cur, tup[i] if ch.islower() else invs[i], p)
    return cur


# ---------------------------------------------------------------- X1, X2, X3
def x123():
    S = snap()["manifolds"]
    alex, ok1, rows = {}, True, []
    for name in SIX + ["m003"]:
        rel = PRES[name][0]
        ea, eb = exps(rel)
        alex[name] = alexander(rel) if name != "m003" else None
        rows.append("%s gcd %d" % (name, math.gcd(ea, eb)))
    h1 = all(math.gcd(*exps(PRES[n][0])) == 1 for n in SIX) and math.gcd(*exps(PRES["m003"][0])) == 5
    agree = True
    for name in SIX:
        sname = "s136" if ("X1" in PLANT and name == "m266") else name   # wrong on purpose (X1): SnapPy's s136 for m266
        g = S[sname]
        sa = alexander(g["relators"][0]) if len(g["generators"]) == 2 and len(g["relators"]) == 1 else None
        same = sa is not None and sa == alex[name]
        agree = agree and same
        info("%s: card Delta %s; SnapPy relator %s, Delta agrees %s" % (name, alex[name], g["relators"], same))
    t2c = {n: twot_surj([PRES[n][0]], 2) for n in SIX + ["m003"]}
    t2s = {n: twot_surj(S[n]["relators"], len(S[n]["generators"])) for n in SIX}
    agree2 = all(t2c[n] == t2s[n] for n in SIX)
    ok1 = h1 and agree and agree2
    say("X1 H_1 = Z for the six, torsion 5 for m003 %s; the card's presentations give SnapPy's Delta %s and 2T "
        "surjections %s: %s" % (h1, agree, agree2, ok1))
    good = [a for a in (alex[n] for n in SIX) if a is not None]
    if len(good) == 6:
        monic = all(a[0] == 1 and a[-1] == 1 for a in good)
        pal = all(a == a[::-1] for a in good)
        degs = [len(a) - 1 for a in good]
        dm1 = [abs(sum(c * (-1) ** j for j, c in enumerate(a))) for a in good]
        g2 = sp.Poly(T ** 2 - 3 * T + 1, T)
        fac = [n for n, a in zip(SIX, good) if sp.gcd(sp.Poly(list(reversed(a)), T), g2).degree() > 0]
        deg2 = [n for n, d in zip(SIX, degs) if d == 2]
        ok2 = (monic and pal and degs == [2, 40, 24, 18, 30, 12] and dm1 == [5, 5, 5, 15, 15, 5]
               and deg2 == ["m004"] and fac == ["m004"] and good[0] == [1, -3, 1])
    else:
        monic = pal = False
        degs = dm1 = fac = deg2 = None
        ok2 = False
    say("X2 monic %s, palindromic %s, degrees %s, |Delta(-1)| %s, degree 2 only %s, common factor with t^2 - 3t + 1 "
        "only %s: %s" % (monic, pal, degs, dm1, deg2, fac, ok2))
    aut = 12 if "X3" in PLANT else 24                    # wrong on purpose (X3): |Aut(2T)| read as 12
    counts = [t2c[n] / aut for n in SIX]
    ok3 = all(c == 2 for c in counts) and t2c["m003"] / aut == 2 and math.gcd(*exps(PRES["m003"][0])) == 5
    say("X3 2T counts %s; m003 torsion %d and 2T count %s: %s"
        % ([int(c) if c == int(c) else c for c in counts], math.gcd(*exps(PRES["m003"][0])), t2c["m003"] / aut, ok3))
    return ok1, ok2, ok3


# ---------------------------------------------------------------- X4: the PSL(2, F_p) test
def egcd(x, y):
    if y == 0:
        return (1, 0) if x >= 0 else (-1, 0)
    q0, q1 = egcd(y, x % y)
    return (q1, q0 - (x // y) * q1)


def wpow(word, n):
    if n >= 0:
        return word * n
    inv = "".join({"a": "A", "A": "a", "b": "B", "B": "b"}[c] for c in reversed(word))
    return inv * (-n)


def sl_array(p):
    a, b, c, d = np.meshgrid(*[np.arange(p)] * 4, indexing="ij")
    m = ((a * d - b * c) % p) == 1
    M = np.stack([a[m], b[m], c[m], d[m]], axis=1).reshape(-1, 2, 2)
    return M.astype(np.int64)


def reps_gl(p):
    out = [np.array([[1, 0], [0, 1]]), np.array([[1, 1], [0, 1]]),
           np.array([[p - 1, 0], [0, p - 1]]), np.array([[p - 1, 1], [0, p - 1]])]
    for t in range(p):
        if t not in (2, p - 2):
            out.append(np.array([[0, p - 1], [1, t]]))
    return out


def ev_np(word, a, Bs, p):
    ai = np.array([[a[1, 1], -a[0, 1]], [-a[1, 0], a[0, 0]]]) % p
    Bi = np.stack([Bs[:, 1, 1], -Bs[:, 0, 1], -Bs[:, 1, 0], Bs[:, 0, 0]], axis=1).reshape(-1, 2, 2) % p
    cur = np.broadcast_to(np.eye(2, dtype=np.int64), Bs.shape).copy()
    for ch in word:
        if ch == "a":
            cur = (cur @ a) % p
        elif ch == "A":
            cur = (cur @ ai) % p
        elif ch == "b":
            cur = np.einsum("nij,njk->nik", cur, Bs) % p
        else:
            cur = np.einsum("nij,njk->nik", cur, Bi) % p
    return cur


def key(U, V, p):
    tu, tv, tuv = int(np.trace(U)) % p, int(np.trace(V)) % p, int(np.trace(U @ V)) % p
    best = None
    for s1 in (1, p - 1):
        for s2 in (1, p - 1):
            k = ((s1 * tu) % p, (s2 * tv) % p, (s1 * s2 * tuv) % p)
            best = k if best is None or k < best else best
    return best


def obstructs(name, p, shift=0):
    rel, mer, lon = PRES[name]
    w = weights(rel)
    wm, wl = wof(mer, w), wof(lon, w)
    p0, q0 = egcd(wm, wl)
    assert p0 * wm + q0 * wl == 1
    u = wpow(mer, p0) + wpow(lon, q0)
    v = wpow(mer, -wl) + wpow(lon, wm)
    if shift:
        u = u + wpow(v, shift)
    Bs = sl_array(p)
    I = np.eye(2, dtype=np.int64)
    pairs = []
    for a in reps_gl(p):
        R = ev_np(rel, a, Bs, p)
        hit = np.all(R == I, axis=(1, 2)) | np.all(R == (p - 1) * I, axis=(1, 2))
        for j in np.nonzero(hit)[0]:
            b = Bs[j]
            U = ev_np(u, a, b[None], p)[0]
            V = ev_np(v, a, b[None], p)[0]
            pairs.append((U, V))
    Kp = {key(U, V, p) for (U, V) in pairs}
    L = reduce(lambda x, y: x * y // math.gcd(x, y), (p, (p - 1) // 2, (p + 1) // 2))
    okk = np.ones(L, dtype=bool)
    for (U, V) in pairs:
        Vi = np.array([[V[1, 1], -V[0, 1]], [-V[1, 0], V[0, 0]]]) % p
        W = U.copy()
        for k in range(L):
            if okk[k] and key(W, Vi, p) not in Kp:
                okk[k] = False
            W = (W @ V) % p
        if not okk.any():
            break
    return (not okk.any()), len(pairs), len(Kp)


def x4():
    primes = (5, 7, 11, 13) if "X4" in PLANT else (5, 7, 11, 13, 17)   # wrong on purpose (X4): 17 left out
    least = []
    for name in SIX:
        lp = None
        for p in primes:
            ob, npairs, nk = obstructs(name, p)
            info("%s at p = %d: %d pairs, %d keys, obstructs %s" % (name, p, npairs, nk, ob))
            if ob:
                lp = p
                break
        least.append(lp)
    surv = [n for n, lp in zip(SIX, least) if lp is None]
    ok = least == [None, 17, 17, 13, 13, 11] and surv == ["m004"]
    if not ok and "X4" not in PLANT:
        for m in (-2, -1, 1, 2):
            alt = []
            for name in SIX:
                lp = None
                for p in (5, 7, 11, 13, 17):
                    if obstructs(name, p, shift=m)[0]:
                        lp = p
                        break
                alt.append(lp)
            info("(information) with u v^%d in place of u: least primes %s" % (m, alt))
    say("X4 least obstructing primes %s, amphicheiral survivors %s: %s" % (least, surv, ok))
    return ok


# ---------------------------------------------------------------- X5
def x5():
    S = snap()["manifolds"]
    amph = {n: S[n]["amphicheiral"] for n in SIX}
    for n in SIX:
        info("%s: symmetry group order %s, amphicheiral %s" % (n, S[n]["symmetry_order"], S[n]["amphicheiral"]))
    m004 = amph["s447"] if "X5" in PLANT else amph["m004"]   # wrong on purpose (X5): m004 read from s447's entry
    ok = m004 is True and all(amph[n] is False for n in SIX[1:])
    say("X5 SnapPy: m004 amphicheiral %s, the other five chiral %s: %s"
        % (m004, all(amph[n] is False for n in SIX[1:]), ok))
    return ok


# ---------------------------------------------------------------- X6
def x6():
    x1, x2, x3, z = sp.symbols("x1 x2 x3 z")
    g = 2 if "X6" in PLANT else 1                         # wrong on purpose (X6): the gauge [[1, 2], [0, 1]]
    a = sp.Matrix([[1, x1], [x2, x3]])
    ai = sp.Matrix([[x3, -x1], [-x2, 1]])                 # a^-1 when x3 - x1 x2 = 1
    P = sp.Matrix([[1, g], [0, 1]])
    b = ai * P
    bi = P.inv() * a
    M = {"a": a, "A": ai, "b": b, "B": bi}

    def ev(word):
        cur = sp.eye(2)
        for ch in word:
            cur = cur * M[ch]
        return cur.applyfunc(sp.expand)
    rel, mer, lon = PRES["m004"]
    R = ev(rel) - sp.eye(2)
    det = x3 - x1 * x2 - 1
    gens = [e for e in R] + [det]
    br = {x1: -1, x2: 1 - x3}
    m3 = sp.Poly(x3 ** 2 - x3 + 1, x3)
    on_branch = all(sp.rem(sp.Poly(sp.expand(e.subs(br)), x3), m3).is_zero for e in gens)
    comm = ev("abAB")
    trc = sp.expand(comm[0, 0] + comm[1, 1] - 2)
    G = sp.groebner(gens + [sp.expand(z * trc - 1)], z, x1, x2, x3, order="lex")
    Gx = [q for q in G.exprs if not q.has(z)]
    want = sp.groebner([x1 + 1, x2 + x3 - 1, x3 ** 2 - x3 + 1], x1, x2, x3, order="lex")
    whole = sp.groebner(Gx, x1, x2, x3, order="lex").exprs == want.exprs
    Lm = ev(lon).subs(br).applyfunc(lambda e: sp.rem(sp.Poly(sp.expand(e), x3), m3).as_expr())
    eps = Lm[0, 0]
    shape = sp.simplify(Lm[1, 0]) == 0 and sp.simplify(Lm[1, 1] - eps) == 0 and eps in (1, -1)
    tau = sp.expand(Lm[0, 1] * eps)
    t2 = sp.rem(sp.Poly(sp.expand(tau ** 2), x3), m3).as_expr()
    ok = on_branch and whole and shape and sp.simplify(t2 + 12) == 0
    info("m004's longitude on the branch: %s; tau = %s; tau^2 = %s mod x3^2 - x3 + 1" % (Lm.tolist(), tau, t2))
    say("X6 the branch satisfies rel = I and det %s; it is the whole non-abelian part %s; lon = eps [[1, tau], [0, 1]] "
        "%s with tau^2 = %s: %s" % (on_branch, whole, shape, t2, ok))
    return ok


def main():
    o1, o2, o3 = x123()
    res = {"X1": o1, "X2": o2, "X3": o3, "X4": x4(), "X5": x5(), "X6": x6()}
    if PLANT:
        caught = all(not res[p] for p in PLANT)
        print("CONTROL: plants %s; each planted check fails: %s (results %s)" % (sorted(PLANT), caught, res))
        return 1 if caught else 0
    say("VERDICT: the card holds where this seat checks it (X1-X6): %s; %s" % (all(res.values()), res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
