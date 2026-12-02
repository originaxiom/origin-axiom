#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0178 (fam3-v1-high-02; refiles Q0146: m004, m015 = 5_2 and s447, their
Alexander polynomials and Mahler measures, Brown fibredness, finite-target surjections, parabolic SL(2, F_25)
surjections and the two-register E_8 peripheral counts). A second computation in this seat's own code: the
topological and finite-group parts reuse this seat's PEER_Q0146 check, copied in as q0146_core.py (SHA-256 pinned
below); the E_8 parts, mu_hom, the card's own 2O generators and the BD_5 lifts are new here. Nothing of the producer's
is read or run; main's census file is not opened (the card writes the presentations inline).

    python3 relays/chat1_2026-12-02_peer_q0178/q0178_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-02_peer_q0178/q0178_check.py --control    # each plant alone in turn; exits 1 if all
                                                                           # are caught
    python3 relays/chat1_2026-12-02_peer_q0178/q0178_check.py --plant V5   # one plant alone; exits 1 if caught

THE CARD'S DEFINITIONS (unmasked), as read here. m004 R = aaabABBAb, (mer, lon) = (ab, aBAbABab); m015 R =
abbAAbbaBBB, (bA, abbAAAbb); s447 R = aabbbbaabbbbABBBAbbbb, (Ba, bbbaaabbbb); uppercase is the inverse. alpha(a),
alpha(b) = +-(-r_b, r_a) with w_mer = alpha(mer) > 0, w_lon = alpha(lon); lon_hom = mer^(-w_lon) lon^(w_mer); mu_hom =
mer^p lon^q with p w_mer + q w_lon = 1 and |p| + |q| least. Delta, Mahler measure and Brown's criterion as in
PEER_Q0146. 2O: the group generated in SL(2, F_9), F_9 = F_3[i], by diag(1 + i, 2 + i) and [[1, 1], [1, 2]]. F_25 =
F_5[d]/(d^2 - 2), x = (x_0, x_1) = x_0 + x_1 d. w_reps = sorted({min(x, -x)}), weil_weights = [2 x^2 : x in w_reps],
planes = sorted({min(y, -y) : y in weil_weights, y != 0}), spin_weights = [3 sum_k s_k planes[k] : s in {-1, 1}^6]
(in the card's order, itertools.product over (-1, 1)). On each SL(2, F_25) surjection with rho(mer) of trace +-2:
rho(mu_hom) = eps_m (I + N_m), rho(lon_hom) = eps_l (I + N_l), N_l = r N_m, r = r_0 + r_1 d; periph(y) = (8 y_0 mod
20, 8 (r_0 y_0 + 2 r_1 y_1 mod 5) mod 20); sm_z, sl_z = 10 when eps_m, eps_l = -1, else 0; even = the 120 sums mod 20
of pairs i < j from vec = [periph(w) : w in weil_weights] + [(0, 0), (10 sheet, 0), (10 sheet, 0)]; odd = the 128
pairs ((pm(y) + sm_z + sgn 5 sheet) mod 20, (pl(y) + sl_z) mod 20), y in spin_weights, sgn = -1, 1. Sheet 0 is the
geometric register; sheet 1 is used when |Delta(-1)| = 0 mod 5. lon_gauge = #{even : pl = 0}, torus_gauge = #{even =
(0, 0)}, lon_spin = #{odd : pl = 10}, periodic_spin = #{odd = (0, 10)}, antiperiodic_spin = #{odd = (10, 10)}, d_0 =
max(periodic_spin, antiperiodic_spin), the boundary domain U(d_0) of real dimension d_0^2. Reading: the card's
"lon_gauge pl==0" is read on the 120 even pairs and "lon_spin pl==10" on the 128 odd ones.

WHAT THIS SEAT KNEW BEFORE: PEER_Q0146 (2026-12-01): every part of V1 and V2; V3's counts with the quaternion 2O
(the referee then found the same with the card's generators) and, post hoc, the 2T orders of rho(lon_hom), 2 (m004)
and 1 (s447); U4's traces -2; m015's windings (1, 2) from the card's words. Not known: the E_8 counts, mu_hom, r, the
BD_5 lifts. Not blind to the mass ratios (W-L1); nothing here uses them.

THE CONDITION, written before this script's first run. The card holds where this seat checks it iff V0 to V5 hold:
  V0. gcd(r_a, r_b) = 1 for all three; (w_mer, w_lon) = (1, 0), (1, 2), (11, 13) for m004, m015, s447; mu_hom's
      (p, q) = (1, 0), (1, 0), (6, -5), each the unique least.
  V1. Delta(m004) = t^2 - 3t + 1, Delta(m015) = 2t^2 - 3t + 2, s447's monic of degree 18, c_0 = c_top for all three;
      |Delta(-1)| = 5, 7, 15; Mahler measures within 1e-15 of 2.618033988749895, 2, 1.447258819735331.
  V2. Brown: m004 fibred, span 2; m015 not fibred, endpoint counts (2, 2); s447 fibred, span 18.
  V3. The card's 2O has order 48, and for each of the three its surjection count equals the quaternion 2O's; m015 has
      none onto 2T, 2O or D_5; m004 and s447 have 2T surjections, and rho(lon_hom) has order 2 on every one of m004's
      and 1 on every one of s447's.
  V4. On every SL(2, F_25) surjection with rho(mer) at one of the four non-central classes of trace +-2: N_m != 0,
      N_m^2 = 0, N_l = r N_m for an r in F_25, and eps_l = -1 (tr rho(lon_hom) = -2).
  V5. The card's listed w_reps, weil_weights and planes are reproduced, with 64 spin weights; on every such surjection
      d_0 = 8 at sheet 0 for all three, d_0 = 0 at sheet 1 for m004 and s447, and (lon_gauge, lon_spin) = (36, 32) for
      m004 and (24, 24) for s447 at both sheets.
  A failure is a fault in the card as this seat reads it, or in this seat's reading or code; the note says which.
Reported, not in the verdict: m015's (lon_gauge, lon_spin); torus_gauge, periodic_spin, antiperiodic_spin; the sets of
(eps_m, eps_l, r); the surjection counts and orbits onto 2T, 2O, D_5, 2I; the surjections onto BD_5 and the lifts of
each D_5 surjection; the parabolic counts.

PRIOR, by hand: V0 to V4 hold (PEER_Q0146); V5's sheet-1 collapse is forced (at sheet 1 every odd pm is odd, so never 0
or 10); V5's counts unknown.

PLANTS (one wrong input per condition; --plant V# runs that part alone and exits 1 if caught; --control runs each plant
alone in turn): V0 s447's lon with its last letter dropped; V1 alpha(b) with the wrong sign; V2 Brown's endpoint test
accepting counts up to 2; V3 D_5's reflection acting trivially (so Z_10); V4 lon_hom = mer^(1 - w_lon) lon^(w_mer); V5
the sheet's spinor shift 10 in place of 5.

NOT CHECKED HERE: the frozen census file; S02, S03, P-876, P-886, P-887, Q0008's branching; the Atiyah-Kirby-Melvin
sign; the self-adjoint domain theory behind U(d_0); 2I and SL(2, F_25) orbit counts beyond the report; the card's
referee, control and seal chain.
"""
import hashlib
import itertools
import math
import pathlib
import sys

_argv = sys.argv
sys.argv = sys.argv[:1]
import q0146_core as C  # noqa: E402  (this seat's PEER_Q0146 check, copied in)
sys.argv = _argv

HERE = pathlib.Path(__file__).resolve().parent
CORE_SHA = "aa3c22fece7b1b6af1569f5bc09744d67e0b7c3fd527098accddd57865d3b0d7"
CARD = {"m004": ("aaabABBAb", "ab", "aBAbABab"), "m015": ("abbAAbbaBBB", "bA", "abbAAAbb"),
        "s447": ("aabbbbaabbbbABBBAbbbb", "Ba", "bbbaaabbbb")}
PARTS = ["V0", "V1", "V2", "V3", "V4", "V5"]
PLANT = sys.argv[sys.argv.index("--plant") + 1] if "--plant" in sys.argv else None
CONTROL = "--control" in sys.argv


def say(text):
    print("DECISIVE: " + text, flush=True)


def words(n, plant=None):
    R, mer, lon = CARD[n]
    if plant == "V0" and n == "s447":
        lon = lon[:-1]
    return R, mer, lon


def periph_words(n, plant=None):
    R, mer, lon = words(n, plant)
    al = C.alpha_of(R, mer)
    wm, wl = C.aval(mer, al), C.aval(lon, al)
    sols = sorted((abs(p) + abs(q), p, q) for p in range(-40, 41) for q in range(-40, 41) if p * wm + q * wl == 1)
    unique = len(sols) == 1 or sols[0][0] < sols[1][0]
    p, q = sols[0][1], sols[0][2]
    lon_hom = C.wpow(mer, (1 - wl) if plant == "V4" else -wl) + C.wpow(lon, wm)
    mu_hom = C.wpow(mer, p) + C.wpow(lon, q)
    return (wm, wl), (p, q), unique, mu_hom, lon_hom


# ---------------- the card's 2O in SL(2, F_9), F_9 = F_3[i]
def f9m(x, y):
    return ((x[0] * y[0] - x[1] * y[1]) % 3, (x[0] * y[1] + x[1] * y[0]) % 3)


def f9a(x, y):
    return ((x[0] + y[0]) % 3, (x[1] + y[1]) % 3)


def m9(A, B):
    a, b, c, d = A
    e, f, g, h = B
    return (f9a(f9m(a, e), f9m(b, g)), f9a(f9m(a, f), f9m(b, h)), f9a(f9m(c, e), f9m(d, g)), f9a(f9m(c, f), f9m(d, h)))


def card_2o():
    one, zero = (1, 0), (0, 0)
    ident = (one, zero, zero, one)
    g1 = ((1, 1), zero, zero, (2, 1))
    g2 = (one, one, one, (2, 0))
    return C.group_from([g1, g2], m9, ident), m9, ident


# ---------------- BD_5 = <x, y | x^10, y^2 = x^5, y x y^-1 = x^-1>, elements (k, e) = x^k y^e
def bd5_mul(u, v):
    k, e = u
    m, f = v
    k2 = (k + (m if e == 0 else -m)) % 10
    if e + f == 2:
        return ((k2 + 5) % 10, 0)
    return (k2, e + f)


def bd5_lifts(R, mer, lon):
    els = [(k, e) for k in range(10) for e in range(2)]
    inv = {x: next(y for y in els if bd5_mul(x, y) == (0, 0)) for x in els}
    lifts = {}
    for a in els:
        for b in els:
            im = {"a": a, "b": b}
            if C.ev(R, im, bd5_mul, inv) != (0, 0) or len(C.closure([a, b], bd5_mul, (0, 0))) != 20:
                continue
            key = ((a[0] % 5, a[1]), (b[0] % 5, b[1]))
            lifts[key] = lifts.get(key, 0) + 1
    return sum(lifts.values()), sorted(set(lifts.values()))


# ---------------- F_25 and the E_8 registers
def fneg(x):
    return ((-x[0]) % 5, (-x[1]) % 5)


def fmul(x, y):
    return ((x[0] * y[0] + 2 * x[1] * y[1]) % 5, (x[0] * y[1] + x[1] * y[0]) % 5)


W_REPS_CARD = [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2), (1, 3), (1, 4), (2, 0), (2, 1), (2, 2), (2, 3), (2, 4)]
WEIL_CARD = [(0, 0), (4, 0), (1, 0), (2, 0), (1, 4), (3, 3), (3, 2), (1, 1), (3, 0), (2, 3), (4, 1), (4, 4), (2, 2)]
PLANES_CARD = [(1, 0), (1, 1), (1, 4), (2, 0), (2, 2), (2, 3)]


def weights():
    k = [(a, b) for a in range(5) for b in range(5)]
    w_reps = sorted({min(x, fneg(x)) for x in k})
    weil = [fmul((2, 0), fmul(x, x)) for x in w_reps]
    planes = sorted({min(y, fneg(y)) for y in weil if y != (0, 0)})
    spin = [((3 * sum(s * y[0] for s, y in zip(ss, planes))) % 5, (3 * sum(s * y[1] for s, y in zip(ss, planes))) % 5)
            for ss in itertools.product((-1, 1), repeat=6)]
    return w_reps, weil, planes, spin


def registers(eps_m, eps_l, r, sheet, weil, spin, plant=None):
    def periph(y):
        return (8 * y[0]) % 20, (8 * ((r[0] * y[0] + 2 * r[1] * y[1]) % 5)) % 20
    sm_z = 10 if eps_m == -1 else 0
    sl_z = 10 if eps_l == -1 else 0
    vec = [periph(w) for w in weil] + [(0, 0), (10 * sheet, 0), (10 * sheet, 0)]
    even = [((vec[i][0] + vec[j][0]) % 20, (vec[i][1] + vec[j][1]) % 20) for i in range(16) for j in range(i + 1, 16)]
    shift = 10 if plant == "V5" else 5
    odd = [((periph(y)[0] + sm_z + sgn * shift * sheet) % 20, (periph(y)[1] + sl_z) % 20)
           for y in spin for sgn in (-1, 1)]
    per, anti = odd.count((0, 10)), odd.count((10, 10))
    return {"n": (len(even), len(odd)), "lon_gauge": sum(1 for e in even if e[1] == 0),
            "torus_gauge": even.count((0, 0)), "lon_spin": sum(1 for o in odd if o[1] == 10),
            "periodic_spin": per, "antiperiodic_spin": anti, "d0": max(per, anti)}


def para_surj(R, mer):
    squares = set(C.FM[x][x] for x in range(1, 25))
    nonsq = next(x for x in range(1, 25) if x not in squares)
    inv = C._Inv()
    for s in (1, C.FN[1]):
        for u in (1, nonsq):
            M = (s, C.FM[s][u], 0, s)
            for a in C.SL25:
                if mer == "ab":
                    b = C.mm(C.mi(a), M)
                elif mer == "bA":
                    b = C.mm(M, a)
                elif mer == "Ba":
                    b = C.mi(C.mm(M, C.mi(a)))
                else:
                    raise ValueError(mer)
                im = {"a": a, "b": b}
                if C.ev(R, im, C.mm, inv) != C.I2 or C.ev(mer, im, C.mm, inv) != M:
                    continue
                if len(C.closure([a, b], C.mm, C.I2)) != len(C.SL25):
                    continue
                yield im


def unip(A):
    """A = eps (I + N) with N^2 = 0? Returns (eps, N as F_25 index tuple) or None."""
    tr = C.FA[A[0]][A[3]]
    two = C.FI[(2, 0)]
    if tr == two:
        eps = 1
    elif tr == C.FN[two]:
        eps = -1
    else:
        return None
    B = A if eps == 1 else tuple(C.FN[x] for x in A)
    N = (C.FA[B[0]][C.FN[1]], B[1], B[2], C.FA[B[3]][C.FN[1]])
    N2 = C.mm(N, N)
    return (eps, N) if N2 == (0, 0, 0, 0) else None


def ratio(Nl, Nm):
    """r in F_25 with Nl = r Nm, or None."""
    for r in range(25):
        if tuple(C.FM[r][x] for x in Nm) == Nl:
            return r
    return None


def run(plant=None, report=None):
    report = {} if report is None else report
    res = {}
    only = [plant] if plant else PARTS
    if "V0" in only:
        ok = hashlib.sha256((HERE / "q0146_core.py").read_bytes()).hexdigest() == CORE_SHA
        W, PQ = {}, {}
        for n in CARD:
            R, mer, lon = words(n, plant)
            ok = ok and math.gcd(C.esum(R, "a"), C.esum(R, "b")) == 1
            w, pq, uniq, _, _ = periph_words(n, plant)
            W[n], PQ[n] = w, pq
            ok = ok and uniq
        ok = ok and W == {"m004": (1, 0), "m015": (1, 2), "s447": (11, 13)} and \
            PQ == {"m004": (1, 0), "m015": (1, 0), "s447": (6, -5)}
        res["V0"] = ok
        report["V0"] = (W, PQ)
    if "V1" in only:
        pl = "U1" if plant == "V1" else None
        D = {n: C.alexander(CARD[n][0], CARD[n][1], pl) for n in CARD}
        ok = D["m004"] == [1, -3, 1] and D["m015"] == [2, -3, 2] and all(D[n] and D[n][0] == D[n][-1] for n in CARD)
        ok = ok and bool(D["s447"]) and D["s447"][-1] == 1 and len(D["s447"]) == 19
        dm1 = {n: abs(sum(c * (-1) ** i for i, c in enumerate(D[n]))) if D[n] else None for n in CARD}
        Ms = {n: C.mahler(D[n]) if D[n] else C.mp.mpf(0) for n in CARD}
        want = {"m004": C.mp.mpf("2.618033988749895"), "m015": C.mp.mpf(2), "s447": C.mp.mpf("1.447258819735331")}
        ok = ok and dm1 == {"m004": 5, "m015": 7, "s447": 15} and all(abs(Ms[n] - want[n]) < C.mp.mpf("1e-15")
                                                                       for n in CARD)
        res["V1"] = bool(ok)
        report["V1"] = ({n: D[n] for n in ("m004", "m015")}, dm1, {n: C.mp.nstr(Ms[n], 16) for n in CARD})
    if "V2" in only:
        Bw = {}
        for n in CARD:
            f, span, ends = C.brown(CARD[n][0], CARD[n][1])
            if plant == "V2":
                f = span > 0 and ends[0] <= 2 and ends[1] <= 2
            Bw[n] = (f, span, ends)
        ok = Bw["m004"][:2] == (True, 2) and not Bw["m015"][0] and Bw["m015"][2] == (2, 2) and \
            Bw["s447"][:2] == (True, 18)
        res["V2"] = ok
        report["V2"] = Bw
    if "V3" in only:
        o_card = card_2o()
        groups = {"2T": (C.sl2(3), C.m3, (1, 0, 0, 1)), "2O": C.two_o(), "2O card": o_card,
                  "D5": C.d5("U3" if plant == "V3" else None), "2I": (C.sl2(5), C.m5, (1, 0, 0, 1))}
        S = {}
        for n in CARD:
            R, mer, lon = CARD[n]
            lon_hom = periph_words(n)[4]
            for g in groups:
                S[(n, g)] = C.surj(R, mer, lon_hom, *groups[g])
        ok = len(o_card[0]) == 48 and all(S[(n, "2O")][0] == S[(n, "2O card")][0] for n in CARD)
        ok = ok and all(S[("m015", g)][0] == 0 for g in ("2T", "2O", "D5"))
        ok = ok and S[("m004", "2T")][0] > 0 and S[("s447", "2T")][0] > 0 and S[("m004", "2T")][2] == [2] and \
            S[("s447", "2T")][2] == [1]
        res["V3"] = ok
        report["V3"] = {"%s->%s" % k: v for k, v in S.items()}
        report["BD5"] = {n: bd5_lifts(*CARD[n]) for n in CARD}
    if "V4" in only or "V5" in only:
        w_reps, weil, planes, spin = weights()
        lists_ok = w_reps == W_REPS_CARD and weil == WEIL_CARD and planes == PLANES_CARD and len(spin) == 64
        ok4, ok5 = True, lists_ok
        P = {}
        for n in CARD:
            R, mer, lon = CARD[n]
            _, _, _, mu_hom, lon_hom = periph_words(n, plant)
            D = C.alexander(R, mer)
            sheets = (0, 1) if abs(sum(c * (-1) ** i for i, c in enumerate(D))) % 5 == 0 else (0,)
            count, keys, regs = 0, set(), {}
            for im in para_surj(R, mer):
                count += 1
                um = unip(C.ev(mu_hom, im, C.mm, C._Inv()))
                ul = unip(C.ev(lon_hom, im, C.mm, C._Inv()))
                if um is None or ul is None or um[1] == (0, 0, 0, 0):
                    ok4 = False
                    continue
                r = ratio(ul[1], um[1])
                if r is None or ul[0] != -1:
                    ok4 = False
                if r is None:
                    continue
                keys.add((um[0], ul[0], C.FE[r]))
                for sh in sheets:
                    g = registers(um[0], ul[0], C.FE[r], sh, weil, spin, plant)
                    key = (sh, g["lon_gauge"], g["lon_spin"], g["torus_gauge"], g["periodic_spin"],
                           g["antiperiodic_spin"], g["d0"], g["n"])
                    regs[key] = regs.get(key, 0) + 1
            P[n] = (count, sorted(keys), regs)
            ok4 = ok4 and count > 0
        want = {"m004": (36, 32), "m015": None, "s447": (24, 24)}
        for n in CARD:
            for key in P[n][2]:
                sh, lg, ls, _, _, _, d0, nn = key
                ok5 = ok5 and nn == (120, 128) and d0 == (8 if sh == 0 else 0)
                if want[n] is not None:
                    ok5 = ok5 and (lg, ls) == want[n]
            ok5 = ok5 and {k[0] for k in P[n][2]} == ({0} if n == "m015" else {0, 1})
        res["V4"], res["V5"] = ok4, ok5
        report["V4"] = {n: (P[n][0], P[n][1]) for n in CARD}
        report["V5"] = {n: sorted(P[n][2].items()) for n in CARD}
        report["lists"] = lists_ok
    return res


def main():
    if PLANT:
        held = run(PLANT)[PLANT]
        print("DECISIVE: plant %s alone, its check holds: %s" % (PLANT, held))
        sys.exit(1 if not held else 0)
    if CONTROL:
        caught = {k: not run(k)[k] for k in PARTS}
        print("CONTROL: plants %s; each planted check fails: %s (%s)" % (PARTS, all(caught.values()), caught))
        sys.exit(1 if all(caught.values()) else 0)
    rep = {}
    v = run(None, rep)
    say("V0 windings (w_mer, w_lon) and mu_hom's (p, q) %s: %s" % (rep["V0"], v["V0"]))
    say("V1 Delta %s, |Delta(-1)| %s, Mahler %s: %s" % (*rep["V1"], v["V1"]))
    say("V2 Brown (fibred, span, endpoint counts) %s: %s" % (rep["V2"], v["V2"]))
    say("V3 surjections (count, orbits, orders of rho(lon_hom)) %s: %s" % (rep["V3"], v["V3"]))
    print("BD_5 surjections (count, lifts per D_5 surjection) %s" % rep["BD5"])
    say("V4 parabolic SL(2, F_25) surjections (count, the set of (eps_m, eps_l, r)) %s: %s" % (rep["V4"], v["V4"]))
    say("V5 lists reproduced %s; registers {(sheet, lon_gauge, lon_spin, torus_gauge, periodic_spin, "
        "antiperiodic_spin, d_0, (#even, #odd)): surjections} %s: %s" % (rep["lists"], rep["V5"], v["V5"]))
    say("VERDICT: the card holds where this seat checks it (V0-V5): %s; %s" % (all(v.values()), v))


if __name__ == "__main__":
    main()
