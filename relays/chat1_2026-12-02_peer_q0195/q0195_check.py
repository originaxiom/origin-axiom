#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0195 (fam3-v1-high-03; refiles Q0187 per M93, which refiled Q0017: the same
claims, with the character-defect ground written out and the Level-30 extension to P^1(F_2) x O_81 restated as
character identities over G_4). A second computation in this seat's own code: T1 to T4 and U1 to U4 rerun this seat's
PEER_Q0187 check, copied in as q0187_core.py with the PEER_Q0017 core it imports (q0017_core.py; SHA-256 pinned below);
U5 is redone here with the reading of y_odd* this seat now has; V1 is new. Nothing of the producer's is read or run;
nothing is compared with any measured value.

    python3 relays/chat1_2026-12-02_peer_q0195/q0195_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-02_peer_q0195/q0195_check.py --control    # each plant alone in turn; exits 1 if all
                                                                           # are caught
    python3 relays/chat1_2026-12-02_peer_q0195/q0195_check.py --plant V1   # one plant alone; exits 1 if caught

THE CARD, through the mask (unmasked but for its referee line). Q0187's text (PEER_Q0187's docstring restates it), with
three changes: the character-defect vanishing written as (chi_{O_{3^k}}(g) - chi_{Q_6}(g))(1 - rho(g)) = 0 over all
216 and 1944 elements, equivalently |Fix_O(g)| = |Fix_{Q_6}(g)| wherever rho(g) != 1; the extension to P^1(F_2) x
O_81^(3,3,3) x Leg(5) grounded on (chi_{O_81} - chi_{Q_6})(1 - rho) = 0 and chi_{P^1(F_2) x Q_6}(g)(1 - rho(g)) = 0
over G_4, which give |Fix_{P^1(F_2) x O_81}(g)| = 0 wherever rho(g) != 1; and the remark that the fixed-point counts of
O_{3^k} and Q_6 differ on 108 of 1944 elements in ker(rho) at k = 4 and on 12 of 216 at k = 3. The decisive script,
output hash and lines are Q0187's. y_odd* is still not defined on the card.

READINGS. As PEER_Q0187's, and: G_k acts on P^1(F_2) through the diagonal generators of the Level-30 bundle, (L_tr, L)
and (R_tr, R) with L, R mod 2; "over G_4" is read as over that diagonal group, judged to have |G_k| elements (so that the
P^1(F_2) action factors through G_k); rho is read off the O-part. "In ker(rho)" counts g with rho(g) = 1. y_odd* is read
as PEER_Q0187's post hoc and its referee placed it: a point of Re tau = 0 where Pi Phi lies on the odd line of one of
the three class mirrors tau_mir, C_3 tau_mir C_3^-1, C_3^2 tau_mir C_3^-2 restricted to E_{phi^2} (its component on
that mirror's +1 line zero), where I_6 is the circle's minimum 1/10.

WHAT THIS SEAT KNEW BEFORE: PEER_Q0187 (all of T1 to T4 and U1 to U5 but y_odd* held; its post hoc found I_6^gold =
1/10 at the card's point, azimuth -30 deg, and its referee placed that on the |tau - 1| = 1 mirror's odd line, a +
sqrt3 b = 0 at 1.2945608104044); PEER_Q0017. Not known: the diagonal group's order, the P^1(F_2) fixed points, the
ker(rho) counts. Not blind to the mass ratios (W-L1); nothing here uses them.

THE CONDITION, written before this script's first run. The card holds where this seat checks it iff T1 to T4, U1 to
U4, U5' and V1 hold:
  T1-T4, U1-U4. PEER_Q0187's conditions (q0187_core.py's docstring), all True again.
  U5'. PEER_Q0187's U5 with its y_odd* item replaced: on E_{phi^2} the -1 lines of the three class mirrors have I_6 =
      1/10 exactly and their +1 lines 11/90 (sympy); for one of the three mirrors, the component of Pi Phi(iy) on its +1
      line changes sign within 1e-9 of 1.2945608104, and there |I_6^gold - 1/10| < 1e-20. Its other items as written
      there (gold_frac < 1e-40, ||Phi||^2, the three wall points, the azimuth, the grid, the minima and Hessians).
  V1. For k = 3, 4 the diagonal group <(L_tr, L), (R_tr, R)> on O_{3^k}^(3,3,3) x P^1(F_2) has |G_k| = 216, 1944
      elements; for every g with rho(g) != 1, |Fix_{P^1(F_2)}(g)| |Fix_{Q_6}(g)| = 0 and |Fix_{P^1(F_2)}(g)|
      |Fix_O(g)| = 0; among g with rho(g) = 1, |Fix_O(g)| != |Fix_{Q_6}(g)| for exactly 12 (k = 3) and 108 (k = 4).
  A failure is a fault in the card as this seat reads it, or in this seat's reading or code; the note says which.
Reported, not judged: which mirror's line y_odd* is on; the counts of g with rho(g) != 1 having a fixed line of
P^1(F_2).

PLANTS (--plant P runs that part alone, exits 1 if caught; --control runs each alone in turn): T1 to T4 and U1 to U4
the cores' own; U5' B_2(u) = u^2 + 1/6 (the core's T3 plant); V1 the product condition tested where rho(g) = 1.

NOT CHECKED HERE: as PEER_Q0187's list, less the Level-30 extension's ground (V1).
"""
import hashlib
import pathlib
import sys

_argv = sys.argv
sys.argv = sys.argv[:1]
import q0187_core as K  # noqa: E402  (this seat's PEER_Q0187 check, copied in; it imports q0017_core)
sys.argv = _argv

Q, mp, sp = K.Q, K.mp, K.sp
HERE = pathlib.Path(__file__).resolve().parent
SHAS = {"q0187_core.py": "068873fa8294d3e144d3d72f3009857df3f53cafdbb31a5a3aad9b75fd550f27",
        "q0017_core.py": "319a5be641a500443d119252f58f5529f5018c9652b06c1133b0b0cddcc22c4d"}
KPARTS = ["T1", "T2", "T3", "T4", "U1", "U2", "U3", "U4"]
PARTS = KPARTS + ["U5'", "V1"]
PLANT = sys.argv[sys.argv.index("--plant") + 1] if "--plant" in sys.argv else None
CONTROL = "--control" in sys.argv


def say(text):
    print("DECISIVE: " + text, flush=True)


# ---------------------------------------------------------------- U5': the projected lock, with y_odd* re-read
def mirror_lines(ep_s, em_s):
    """for each class mirror, its +1 and -1 unit lines in E_{phi^2} (coefficients on e_+, e_-), exact"""
    C3 = tuple(-x for x in Q.C_om)
    C3i = Q.minv(C3)
    out = []
    for j in range(3):
        M = Q.smat5(Q.mmul(Q.mpow(C3, j), Q.mmul(Q.TAU, Q.mpow(C3i, j))))
        B = sp.Matrix.hstack(ep_s, em_s)
        A = (B.T * M * B).applyfunc(sp.simplify)
        lines = {}
        for lam in (1, -1):
            ns = (A - lam * sp.eye(2)).nullspace(simplify=True)
            v = ns[0] / sp.sqrt(sp.simplify((ns[0].T * ns[0])[0]))
            lines[lam] = v.applyfunc(sp.simplify)
        out.append(lines)
    return out


def u5p(plant=None, rep=None):
    mp.mp.dps = 45
    ep, em, ep_s, em_s = K.golden_basis()
    pl = "T3" if plant == "U5'" else None

    def proj(t):
        v = Q.phi_siegel(t, pl)
        a = sum(ep[i] * v[i] for i in range(6))
        b = sum(em[i] * v[i] for i in range(6))
        return v, a, b

    out = {}
    w = mp.mpc(mp.mpf(1) / 2, mp.sqrt(3) / 2)
    v, a, b = proj(w)
    nrm = sum(abs(v[i]) ** 2 for i in range(6))
    gold = (abs(a) ** 2 + abs(b) ** 2) / nrm
    ok = gold < mp.mpf(10) ** -40 and abs(nrm - mp.mpf("0.3632875795")) < mp.mpf(10) ** -9
    out["gold_frac < 1e-40"] = bool(gold < mp.mpf(10) ** -40)
    out["||Phi||^2"] = mp.nstr(nrm, 12)
    walls = {}
    for name, t in (("i", mp.mpc(0, 1)), ("exp(5 pi i/12)", mp.exp(5j * mp.pi / 12)),
                    ("1/2 + 3.380451106 i", mp.mpc(mp.mpf(1) / 2, mp.mpf("3.380451106")))):
        v, a, b = proj(t)
        i6 = K.I6_of(mp.matrix([a * ep[i] + b * em[i] for i in range(6)]))
        az = mp.degrees(mp.atan2(mp.re(b), mp.re(a)))
        good = abs(i6 - mp.mpf(11) / 90) < mp.mpf(10) ** -30
        walls[name] = {"I_6^gold = 11/90 to 1e-30": bool(good), "azimuth": mp.nstr(az, 8)}
        ok = ok and good
        if name.startswith("1/2"):
            d = (az + 60) % 180
            ok = ok and min(d, 180 - d) < mp.mpf(10) ** -20
    out["walls"] = walls
    # the class mirrors' lines on E_{phi^2}
    lines = mirror_lines(ep_s, em_s)

    def i6_line(c):
        vec = c[0] * ep_s + c[1] * em_s
        return sp.simplify(sum(x ** 6 for x in vec) / sum(x ** 2 for x in vec) ** 3)
    exact = all(sp.simplify(i6_line(L[-1]) - sp.Rational(1, 10)) == 0 and
                sp.simplify(i6_line(L[1]) - sp.Rational(11, 90)) == 0 for L in lines)
    out["odd lines 1/10, even 11/90"] = exact
    ok = ok and exact
    # y_odd*: one mirror's +1 component of Pi Phi(iy) changes sign within 1e-9 of 1.2945608104
    mp.mp.dps = 30
    y0 = mp.mpf("1.2945608104")
    lo, hi = y0 - mp.mpf(10) ** -9, y0 + mp.mpf(10) ** -9
    found = []
    for j, L in enumerate(lines):
        u = [mp.mpf(sp.N(L[1][0], 50)), mp.mpf(sp.N(L[1][1], 50))]
        f = lambda y: u[0] * mp.re(proj(mp.mpc(0, y))[1]) + u[1] * mp.re(proj(mp.mpc(0, y))[2])  # noqa: E731
        if f(lo) * f(hi) < 0:
            r = mp.findroot(f, (lo, hi), solver="anderson")
            found.append((j, r))
    mp.mp.dps = 45
    yodd = {"mirrors with a sign change": [j for j, _ in found]}
    if found:
        j, r = found[0]
        v, a, b = proj(mp.mpc(0, r))
        dev = K.I6_of(mp.matrix([a * ep[i] + b * em[i] for i in range(6)])) - mp.mpf(1) / 10
        yodd.update({"y": mp.nstr(r, 13), "|I_6^gold - 1/10| < 1e-20": bool(abs(dev) < mp.mpf(10) ** -20)})
        ok = ok and abs(dev) < mp.mpf(10) ** -20
    else:
        ok = False
    out["y_odd*"] = yodd
    grid = [mp.mpf(9 + k) / 10 for k in range(52)]
    mx = max(Q.I46(Q.phi_siegel(mp.mpc(mp.mpf(1) / 2, y), pl))[1] for y in grid)
    out["grid max of I6_Siegel on Re = 1/2 below 0.1"] = bool(mx < mp.mpf(1) / 10)
    ok = ok and mx < mp.mpf(1) / 10
    mp.mp.dps = 30
    mins = {}
    for k, x0, y0s, want in ((0, mp.mpf(1) / 2, mp.mpf("2.2726755929"), mp.mpf("0.1719481244")),
                             (1, mp.mpf(0), mp.mpf("2.3052230811"), mp.mpf("0.0304118994"))):
        F = lambda x, y: Q.I46(Q.phi_siegel(mp.mpc(x, y), pl))[k]  # noqa: E731
        val0 = F(x0, y0s)
        fxx = mp.diff(lambda x: F(x, y0s), x0, 2)
        fyy = mp.diff(lambda y: F(x0, y), y0s, 2)
        fxy = mp.diff(F, (x0, y0s), (1, 1))
        pd = fxx > 0 and fyy > 0 and fxx * fyy - fxy ** 2 > 0
        good = abs(val0 - want) < mp.mpf(10) ** -9 and pd
        mins["I4" if k == 0 else "I6"] = {"value within 1e-9": bool(abs(val0 - want) < mp.mpf(10) ** -9),
                                          "Hessian positive definite": bool(pd)}
        ok = ok and good
    mp.mp.dps = 45
    out["minima"] = mins
    if rep is not None:
        rep["U5'"] = out
    return bool(ok)


# ---------------------------------------------------------------- V1: the Level-30 ground over G_k
def v1(plant=None, rep=None):
    _, good, pts27, _ = Q.q6()
    bl, where = good[0]
    idx27 = {p: i for i, p in enumerate(pts27)}
    out, ok = {}, len(good) == 1
    for k, want_n, want_ker in ((3, 216, 12), (4, 1944, 108)):
        q = 3 ** k
        pts, _ = Q.orbit((3, 3, 3), q)
        ix = {p: i for i, p in enumerate(pts)}
        mv = Q.tr_maps(q)
        n = len(pts)
        # rho on <C_tr, sigma_tr>, as in U1
        gens = {"C": tuple(ix[mv["C"](p)] for p in pts), "s": tuple(ix[mv["s"](p)] for p in pts)}
        rv = {"C": 2, "s": 3}
        ident = tuple(range(n))
        label = {ident: 0}
        todo, consistent = [ident], True
        while todo:
            x = todo.pop()
            for gname, gp in gens.items():
                y = tuple(gp[i] for i in x)
                val = (label[x] + rv[gname]) % 6
                if y in label:
                    consistent = consistent and label[y] == val
                else:
                    label[y] = val
                    todo.append(y)
        # the diagonal group on O x P^1(F_2)
        r2 = {w: tuple(j for j, _ in Q.rho2(M)) for w, M in (("L", Q.Lm), ("R", Q.Rm))}
        dg = {w: (tuple(ix[mv[w](p)] for p in pts), r2[w]) for w in ("L", "R")}
        start = (ident, (0, 1, 2))
        D, todo = {start}, [start]
        while todo:
            x = todo.pop()
            for w, (gp, hp) in dg.items():
                y = (tuple(gp[i] for i in x[0]), tuple(hp[i] for i in x[1]))
                if y not in D:
                    D.add(y)
                    todo.append(y)
        red = [where[idx27[(p[0] % 27, p[1] % 27, p[2] % 27)]] for p in pts]
        rep_pt = {}
        for i, blk in enumerate(red):
            rep_pt.setdefault(blk, i)
        in_G = all(x[0] in label for x in D)
        bad, nontriv_fixline, ker_diff = 0, 0, 0
        for gperm, hperm in D:
            val = label.get(gperm)
            fo = sum(1 for i in range(n) if gperm[i] == i)
            fq = sum(1 for blk, i in rep_pt.items() if red[gperm[i]] == blk)
            fp = sum(1 for i in range(3) if hperm[i] == i)
            if val == 0:
                ker_diff += int(fo != fq)
            tested = (val == 0) if plant == "V1" else (val != 0)
            if tested:
                if fp * fq != 0 or fp * fo != 0:
                    bad += 1
                if val != 0 and fp:
                    nontriv_fixline += 1
        out["k=%d" % k] = {"|D|": len(D), "O-parts in G_k": in_G, "rho well defined": consistent, "failing": bad,
                           "ker(rho) with Fix_O != Fix_Q6": ker_diff, "rho != 1 with a fixed line": nontriv_fixline}
        ok = ok and len(D) == want_n and in_G and consistent and bad == 0 and ker_diff == want_ker
    if rep is not None:
        rep["V1"] = out
    return bool(ok)


def run(only, plant=None, rep=None):
    res = {}
    k_only = [p for p in only if p in KPARTS]
    if k_only:
        cores = all(hashlib.sha256((HERE / f).read_bytes()).hexdigest() == h for f, h in SHAS.items())
        kres = K.run(k_only, plant if plant in KPARTS else None, rep)
        for p in k_only:
            res[p] = bool(kres[p]) and cores
        if rep is not None:
            rep["cores pinned"] = cores
    if "U5'" in only:
        res["U5'"] = u5p(plant, rep)
    if "V1" in only:
        res["V1"] = v1(plant, rep)
    return res


def main():
    if PLANT:
        held = run([PLANT], PLANT)[PLANT]
        print("plant %s alone, its check holds: %s" % (PLANT, held))
        sys.exit(1 if not held else 0)
    if CONTROL:
        caught = {p: not run([p], p)[p] for p in PARTS}
        print("CONTROL: each planted check fails: %s (%s)" % (all(caught.values()), caught))
        sys.exit(1 if all(caught.values()) else 0)
    rep = {}
    res = run(PARTS, None, rep)
    say("cores pinned %s" % rep["cores pinned"])
    for p in ("U1", "U2", "U3", "U4", "U5'", "V1"):
        say("%s %s: %s" % (p, rep[p], res[p]))
    say("VERDICT: the card holds where this seat checks it (T1-T4, U1-U4, U5', V1): %s; %s" % (all(res.values()), res))


if __name__ == "__main__":
    main()
