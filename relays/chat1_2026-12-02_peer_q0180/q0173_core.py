#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0173 (fam3-v1-high-01; refiles Q0154 with O_{3^k}, the six moves as maps on
triples, and K_27 constructed on the card), in part: a second computation in this seat's own code. Its PEER_Q0154
check (q0154_core.py beside this script, a byte-for-byte copy of relays/chat1_2026-12-01_peer_q0154/q0154_check.py,
pinned by SHA-256) is rerun on the refiled card's flat claims, and the newly defined curved quotient Q_216 = O_243 /
K_27 is checked. Nothing of the producer's is read or imported; nothing is compared with any measured value.

    python3 relays/chat1_2026-12-02_peer_q0173/q0173_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-02_peer_q0173/q0173_check.py --control    # every plant at once; exits 1 if all caught
    python3 relays/chat1_2026-12-02_peer_q0173/q0173_check.py --plant G3   # one plant alone, its part alone; exits 1
                                                                           # if caught

THE CARD (refiled; its definitions now unmasked; its curved Schur values still masked). What is new against Q0154:
the map reading stated ((f o g)(u) = f(g(u)), (P_M)_{M(u), u} = 1, as this seat read it in PEER_Q0154); <L, R> on O_27
of order 216, simply transitive on the pair orbit of ((3, 3, 3), (3, 3, 6)), with L^12 = R^12 = (L R)^3 = (R L)^3 = id;
K_27 = <g_1, g_2>, g_1 = C o L^12 o C^-1 o L^-12, g_2 = C o R^12 o C^-1 o R^-12 on O_243, abelian Z/9 x Z/3 of order
27, normal under L, R, C, sigma, free with 216 orbits; Q_216 indexed by minimum representative, Fix_{Q_216}(C) =
{[(3, 3, 3)], [(3, 30, 219)], [(3, 57, 192)]} at indices [0, 13, 24]; diameters [4, 12, 24, 24, 8] (Q_216's 8); the
Neumann bound on all 933 pairs (215 on Q_216); the flat Schur complements symmetric and the curved one an asymmetric
Z/3-circulant with non-zero chiral vorticity; the sizes [3, 12, 21], [3, 30, 57], [3, 84, 165], [3, 246, 489] at
k = 3..6, read here as the balls of radius 0, 1, 2 around Fix(C).

THE CONDITION, written before this script's first run. The card holds where this seat checks it if and only if G1 to
G4 all hold:
  G1. PEER_Q0154's H0 to H5 hold again (the refiled card's flat claims, unchanged in its visible text).
  G2. On O_27, <L, R> acting on the orbit of the pair ((3, 3, 3), (3, 3, 6)) gives 216 pairs, and the group generated
      (as permutations of O_27) has order 216; L^12, R^12, (L R)^3 and (R L)^3 are the identity on O_27; the balls of
      radius 0, 1, 2 around Fix(C) under the six moves have sizes [3, 12, 21], [3, 30, 57], [3, 84, 165] and
      [3, 246, 489] for k = 3..6.
  G3. On O_243: K_27 = <g_1, g_2> has order 27, is abelian with an element of order 9 and exponent 9 (Z/9 x Z/3), is
      normalised by L, R, C and sigma, and acts freely with 216 orbits; on Q_216 (orbits indexed by minimum triple)
      Fix(C) is the three classes of (3, 3, 3), (3, 30, 219), (3, 57, 192), at indices 0, 13, 24.
  G4. On Q_216 with the induced six moves: the largest distance from Fix(C) is 8; (7 I - W_6)^-1 e_{p_0} satisfies
      0 < g_x <= (6/7)^dist(x, p_0) at all 215 x != p_0; Sigma_DN(6 I - W_6) is a symmetric Z/3-circulant;
      Sigma_DN(6 I - Y_1) is a Z/3-circulant with c_1 != c_2 (non-zero chiral vorticity).
  A failure is a fault in the card as this seat reads it, or in this seat's reading or computation; the note says which.
Information: the curved rows and the vorticity (masked on the card: reported, not compared).

WHAT THIS SEAT KNEW BEFORE: its PEER_Q0154 (H0 to H5, the flat levels, the map reading); the towers and their group
orders (PEER_Q0051, Q0092, Q0123: |G_5| = 52488 = 216 x 243); not the quotient Q_216 (undefined until now). Not blind to
the mass ratios (W-L1); nothing here uses them.

PRIOR, by hand: G1 holds (the card's flat text is unchanged); G2's group facts follow from |G_3| = 216 (PEER_Q0123's
orders); the balls: (t, t, t) has three distinct neighbours (L and R agree there), so 3 + 9 = 12 at k = 3, as listed;
G3 and G4 unknown.

PLANTS (--control: all at once; --plant G#: one alone, running its part alone; exit 1 if caught): G1 PEER_Q0154's H0
plant (L's third entry x z + y); G2 (L R)^2 in place of (L R)^3; G3 g_1 built with L^11 in place of L^12; G4 Y_1
replaced by W_6 (symmetric, no vorticity).
"""
import hashlib
import pathlib
import sys
from collections import deque

import flint

HERE = pathlib.Path(__file__).resolve().parent
if hashlib.sha256((HERE / "q0154_core.py").read_bytes()).hexdigest() != \
        "f86ee89a19217e88320a29e79f4e4fe03a2e8994d6090ee11aa084ab15dd4326":
    raise SystemExit("q0154_core.py does not match its pin")
_argv = sys.argv
sys.argv = sys.argv[:1]
import q0154_core as Q  # noqa: E402
sys.argv = _argv

PARTS = ["G1", "G2", "G3", "G4"]
if "--control" in sys.argv:
    PLANT = set(PARTS)
elif "--plant" in sys.argv:
    PLANT = {sys.argv[sys.argv.index("--plant") + 1]}
else:
    PLANT = set()


def say(text):
    print("DECISIVE: " + text, flush=True)


def info(text):
    print("  (information) " + text, flush=True)


def compose(*fs):
    """the map f_1 o f_2 o ... (rightmost applied first)"""
    def h(u):
        for f in reversed(fs):
            u = f(u)
        return u
    return h


def power(f, n):
    return compose(*([f] * n)) if n else (lambda u: u)


def g1():
    held = {}
    for h in ("H0", "H1", "H2", "H3", "H4", "H5"):
        held[h] = Q.CHECKS[h]("H0" if ("G1" in PLANT and h == "H0") else None)[0]
    ok = all(held.values())
    say("G1 PEER_Q0154's H0 to H5 on the refiled card: %s: %s" % (held, ok))
    return ok


def g2():
    pts, mv = Q.orbit(3)
    L, R = mv["L"], mv["R"]
    pair0 = ((3, 3, 3), (3, 3, 6))
    seen, todo = {pair0}, deque([pair0])
    while todo:
        a, b = todo.popleft()
        for f in (L, R):
            p = (f(a), f(b))
            if p not in seen:
                seen.add(p)
                todo.append(p)
    idx = {u: i for i, u in enumerate(pts)}
    gens = [tuple(idx[L(u)] for u in pts), tuple(idx[R(u)] for u in pts)]
    ident = tuple(range(len(pts)))
    grp, todo = {ident}, deque([ident])
    while todo:
        p = todo.popleft()
        for g in gens:
            q = tuple(g[i] for i in p)
            if q not in grp:
                grp.add(q)
                todo.append(q)
    e3 = 2 if "G2" in PLANT else 3
    tests = ((L, 12), (R, 12), (compose(L, R), e3), (compose(R, L), 3))
    ids = all(power(f, n)(u) == u for u in pts for f, n in tests)
    balls = {}
    for k in (3, 4, 5, 6):
        _, dist = Q.diameter(k, "map")
        balls[k] = [sum(1 for d in dist.values() if d <= r) for r in (0, 1, 2)]
    want = {3: [3, 12, 21], 4: [3, 30, 57], 5: [3, 84, 165], 6: [3, 246, 489]}
    ok = len(seen) == 216 and len(grp) == 216 and ids and balls == want
    say("G2 on O_27: %d pairs, group order %d, L^12 = R^12 = (LR)^3 = (RL)^3 = id %s; balls of radius 0, 1, 2 %s: %s"
        % (len(seen), len(grp), ids, balls, ok))
    return ok


def build_k27(plant=False):
    pts, mv = Q.orbit(5)
    idx = {u: i for i, u in enumerate(pts)}
    L, R, C, Li, Ri, Ci = (mv[k] for k in ("L", "R", "C", "Li", "Ri", "Ci"))
    nL = 11 if plant else 12
    f1 = compose(C, power(L, nL), Ci, power(Li, 12))
    f2 = compose(C, power(R, 12), Ci, power(Ri, 12))
    gens = [tuple(idx[f(u)] for u in pts) for f in (f1, f2)]
    ident = tuple(range(len(pts)))
    grp, todo = {ident}, deque([ident])
    while todo and len(grp) < 10000:
        p = todo.popleft()
        for g in gens:
            q = tuple(g[i] for i in p)
            if q not in grp:
                grp.add(q)
                todo.append(q)
    return pts, mv, idx, gens, grp


def perm_order(p):
    ident = tuple(range(len(p)))
    q, n = p, 1
    while q != ident:
        q = tuple(p[i] for i in q)
        n += 1
    return n


def quotient(pts, grp):
    cls = {}
    for i in range(len(pts)):
        orb = {g[i] for g in grp}
        cls[i] = min(orb)
    reps = sorted(set(cls.values()))
    return cls, reps


def g3():
    pts, mv, idx, gens, grp = build_k27(plant="G3" in PLANT)
    order = len(grp)
    abel = all(tuple(a[i] for i in b) == tuple(b[i] for i in a) for a in gens for b in gens)
    orders = sorted({perm_order(g) for g in grp}) if order <= 1000 else []
    q = 243
    sig = lambda u: (u[1], u[0], (u[0] * u[1] - u[2]) % q)  # noqa: E731
    gset = set(grp)
    normal = True
    for M in (mv["L"], mv["R"], mv["C"], sig):
        Mp = tuple(idx[M(u)] for u in pts)
        Minv = [0] * len(pts)
        for i, j in enumerate(Mp):
            Minv[j] = i
        for g in gens:
            conj = tuple(Mp[g[Minv[i]]] for i in range(len(pts)))
            normal = normal and conj in gset
    cls, reps = quotient(pts, grp) if order <= 1000 else ({}, [])
    sizes = sorted({sum(1 for i in cls if cls[i] == r) for r in reps}) if reps else []
    fixq = []
    if reps:
        ridx = {r: n for n, r in enumerate(reps)}
        for r in reps:
            if cls[idx[mv["C"](pts[r])]] == r:
                fixq.append((ridx[r], pts[r]))
    ok = (order == 27 and abel and orders == [1, 3, 9] and normal and len(reps) == 216 and sizes == [27]
          and fixq == [(0, (3, 3, 3)), (13, (3, 30, 219)), (24, (3, 57, 192))])
    say("G3 K_27: order %d, abelian %s, element orders %s, normal under L, R, C, sigma %s; orbits %d of sizes %s; "
        "Fix(C) on Q_216 %s: %s" % (order, abel, orders, normal, len(reps), sizes, fixq, ok))
    return ok


def g4():
    pts, mv, idx, gens, grp = build_k27()
    cls, reps = quotient(pts, grp)
    ridx = {r: n for n, r in enumerate(reps)}
    n = len(reps)

    def induced(word):
        f = Q.word_map(mv, word, "map")
        return [ridx[cls[idx[f(pts[r])]]] for r in reps]
    six = [induced(w) for w in Q.SIX["map"]]
    terms = six if "G4" in PLANT else [induced(w) for w in Q.Y1]
    cmap = induced(["C"])
    fix = [i for i in range(n) if cmap[i] == i]
    dist = {i: 0 for i in fix}
    todo = deque(fix)
    while todo:
        u = todo.popleft()
        for m in six:
            v = m[u]
            if v not in dist:
                dist[v] = dist[u] + 1
                todo.append(v)
    diam = max(dist.values()) if len(dist) == n else None
    p0 = ridx[cls[idx[(3, 3, 3)]]]
    d0 = {p0: 0}
    todo = deque([p0])
    while todo:
        u = todo.popleft()
        for m in six:
            v = m[u]
            if v not in d0:
                d0[v] = d0[u] + 1
                todo.append(v)

    def mat(ms):
        A = [[0] * n for _ in range(n)]
        for m in ms:
            for u in range(n):
                A[m[u]][u] += 1
        return A
    W = mat(six)
    M7 = flint.fmpq_mat(n, n, [(7 if i == j else 0) - W[i][j] for i in range(n) for j in range(n)])
    gv = M7.solve(flint.fmpq_mat(n, 1, [1 if i == p0 else 0 for i in range(n)]))
    viol = sum(1 for i in range(n) if i != p0 and not (gv[i, 0] > 0 and gv[i, 0] <= flint.fmpq(6, 7) ** d0[i]))

    def schur(A):
        F, B = fix, [i for i in range(n) if i not in fix]
        Lm = lambda i, j: (6 if i == j else 0) - A[i][j]  # noqa: E731
        LBB = flint.fmpq_mat(len(B), len(B), [Lm(i, j) for i in B for j in B])
        LBF = flint.fmpq_mat(len(B), 3, [Lm(i, j) for i in B for j in F])
        LFB = flint.fmpq_mat(3, len(B), [Lm(i, j) for i in F for j in B])
        LFF = flint.fmpq_mat(3, 3, [Lm(i, j) for i in F for j in F])
        S = LFF - LFB * LBB.solve(LBF)
        return [[S[i, j] for j in range(3)] for i in range(3)]
    Sw, Sy = schur(W), schur(mat(terms))
    wsym = Q.circulant(Sw) and all(Sw[i][j] == Sw[j][i] for i in range(3) for j in range(3))
    ycirc = Q.circulant(Sy)
    vort = Sy[0][1] - Sy[0][2]
    ok = bool(diam == 8 and n - 1 == 215 and viol == 0 and wsym and ycirc and vort != 0)
    say("G4 on Q_216: diameter from Fix(C) %s; Neumann pairs %d, violations %d; Sigma_DN(6I - W_6) symmetric "
        "circulant %s; Sigma_DN(6I - Y_1) circulant %s with c_1 - c_2 != 0 %s: %s"
        % (diam, n - 1, viol, wsym, ycirc, vort != 0, ok))
    info("Q_216's Sigma_DN(6I - W_6) row_0 %s; Sigma_DN(6I - Y_1) row_0 %s; vorticity |c_1 - c_2| = %s"
         % ([str(x) for x in Sw[0]], [str(x) for x in Sy[0]], str(abs(vort))))
    return ok


def main():
    res = {}
    only = PLANT if "--plant" in sys.argv else set(PARTS)
    for p, f in (("G1", g1), ("G2", g2), ("G3", g3), ("G4", g4)):
        if p in only:
            res[p] = bool(f())
    if only == set(PARTS):
        verdict = all(res[p] for p in PARTS)
        say("VERDICT: the card holds where this seat checks it (G1-G4): %s; %s" % (verdict, {p: res[p] for p in PARTS}))
    if PLANT:
        caught = all(not res[p] for p in PLANT)
        print("plants %s caught: %s" % (sorted(PLANT), caught))
        sys.exit(1 if caught else 0)


if __name__ == "__main__":
    main()
