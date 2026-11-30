"""sm3 (fam1-v1-unset-06): banking recomputation for Q0074, from the card's definitions (mpmath, sympy; a float twin of
the potentials only for the search over the fundamental domain).

F_RS(a, b; tau) = -2 ln|theta_(1/2-a, 1/2-b)(0, tau) / eta(tau)| on the 288 primitive order-30 pairs; chord averages for
SM-15, UNW-5, FUND; the exact cusp slopes; the minima over F; m004's twisted torsions on Riley's presentation.
Plain run: DECISIVE lines, exit 0 whatever they say. --control plants the up charge -3 for -4 in SM-15; the slopes and
rankings then fail and the run exits 1.
"""
import sys
import math
from fractions import Fraction as Fr
import mpmath as mp
import sympy as sp
import rs_mine as R
import tor_mine as T
import census_mine as C


def main(control):
    SM15 = ((6, 1), (3, -3), (3, 2), (2, -3), (1, 6)) if control else R.SM15
    P, CH = R.chords()
    out, ok = [], True
    # 1. covariance on ten words, law (g tau, v g^-1)
    mp.mp.dps = 50
    t = mp.mpc("0.17", "1.13")
    words = [(1, 1, 0, 1), (0, -1, 1, 0), (2, 1, 1, 1), (1, -1, 1, 0), (0, -1, 1, 2), (3, 1, 2, 1), (1, -2, 1, -1),
             (5, 2, 2, 1), (2, -1, 3, -1), (1, 0, -3, 1)]
    worst = mp.mpf(0)
    for a, b, c, d in words:
        tg = (a * t + b) / (c * t + d)
        for v in P:
            w = ((v[0] * d - v[1] * c) % 1, (-v[0] * b + v[1] * a) % 1)
            worst = max(worst, abs(R.F_RS(w[0], w[1], tg) - R.F_RS(v[0], v[1], t)))
    c1 = worst < mp.mpf(10) ** -44
    out.append("covariance F_RS(g tau, v g^-1) = F_RS(tau, v) on 10 words and all 288 pairs, below 1e-44: %s" % c1)
    # 2. per chord: T, mirror, S
    taus = [mp.mpc("0.17", "1.13"), mp.mpc("0.31", "1.6"), mp.mpc("-0.2", "2.3")]
    wT = wM = mp.mpf(0)
    leastS = {}
    for name, w in (("SM-15", SM15), ("UNW-5", R.UNW5), ("FUND", R.FUND)):
        sl = []
        for j in R.J12:
            best = mp.mpf(0)
            for tt in taus:
                v0 = R.V(w, CH[j], tt)
                wT = max(wT, abs(R.V(w, CH[j], tt + 1) - v0))
                wM = max(wM, abs(R.V(w, CH[j], -mp.conj(tt)) - v0))
                best = max(best, abs(R.V(w, CH[j], -1 / tt) - v0))
            sl.append(best)
        leastS[name] = min(sl)
    c2 = wT < mp.mpf(10) ** -44 and wM < mp.mpf(10) ** -44
    out.append("each chord average T-invariant and mirror-symmetric below 1e-44 (three weightings, three moduli): %s" % c2)
    out.append("each chord's largest S-difference over three moduli exceeds 0.1: SM-15 %s, UNW-5 %s, FUND %s"
               % tuple(leastS[k] > mp.mpf("0.1") for k in ("SM-15", "UNW-5", "FUND")))
    # 3. zero modes
    zero = sum(1 for j in R.J12 for v in CH[j] for n, q in SM15 if ((q * v[0]) % 1, (q * v[1]) % 1) == (0, 0))
    out.append("zero modes among the %d (5-part pair, SM-15 charge) cases: %d" % (sum(len(CH[j]) for j in R.J12) * 5, zero))
    # 4. all-288 vanishing; the order-5 mean
    van, five = True, True
    for tt in (t, mp.mpc(mp.mpf(1) / 2, mp.sqrt(3) / 2), mp.mpc(0, 1)):
        van = van and abs(sum(R.F_RS(v[0], v[1], tt) for v in P)) < mp.mpf(10) ** -45
        P5 = R.pairs(5)
        five = five and abs(sum(R.F_RS(v[0], v[1], tt) for v in P5) / len(P5) + mp.log(5) / 12) < mp.mpf(10) ** -40
    out.append("the all-288 FUND sum vanishes below 1e-45 at three points: %s; the order-5 mean is -ln 5/12: %s" % (van, five))
    # 5. slopes
    sgn = {}
    sl_ok = True
    for name, w in (("SM-15", SM15), ("UNW-5", R.UNW5), ("FUND", R.FUND)):
        ex = {j: R.slope(w, j) for j in R.J12}
        pos = [j for j in R.J12 if ex[j] > 0]
        mp.mp.dps = 70
        tt = mp.mpc("0.13", 20)
        dev = max(abs(R.V(w, CH[j], tt) / (2 * mp.pi * 20) - mp.mpf(ex[j].numerator) / ex[j].denominator) for j in R.J12)
        sl_ok = sl_ok and dev < mp.mpf(10) ** -6
        ext = min(R.J12, key=lambda j: ex[j])
        out.append("%s slopes %s; positive on %s; least %s at j = %d; V/(2 pi y) at y = 20 within 1e-6: %s"
                   % (name, [str(ex[j]) for j in R.J12], pos, ex[ext], ext, dev < mp.mpf(10) ** -6))
        if name == "SM-15":
            sgn = {j: (1 if ex[j] > 0 else -1) for j in R.J12}
            sm_pos, sm_ext, j6, j12 = pos, ext, ex[6], ex[12]
    # 6. minima over F (float grid, then the corner at 40 digits)
    corner = True
    for j in R.J12:
        best = None
        for ix in range(0, 41):
            x = 0.5 * ix / 40
            y0 = math.sqrt(1 - x * x)
            for iy in range(0, 60):
                y = y0 + iy * 0.04
                v = R.V_f(SM15, CH[j], complex(x, y), sgn[j])
                if best is None or v < best[0] - 1e-12:
                    best = (v, ix, iy)
        corner = corner and best[1] == 40 and best[2] == 0
    mp.mp.dps = 40
    om = mp.mpc(mp.mpf(1) / 2, mp.sqrt(3) / 2)
    vals = {j: R.V(SM15, CH[j], om, sgn[j]) for j in R.J12}
    ferm = sorted([j for j in R.J12 if sgn[j] > 0], key=lambda j: vals[j])
    bos = sorted([j for j in R.J12 if sgn[j] < 0], key=lambda j: vals[j])
    out.append("every SM-15 chord's cusp-bounded potential is least at omega_+ on the grid: %s" % corner)
    out.append("rankings at omega_+: fermionic %s, bosonic %s; j = 3 %s, j = 8 %s; j = 8's margins over j = 7 and j = 4: %s, %s"
               % (ferm, bos, mp.nstr(vals[ferm[0]], 12), mp.nstr(vals[bos[0]], 12), mp.nstr(vals[7] - vals[8], 6),
                  mp.nstr(vals[4] - vals[8], 6)))
    # 7. torsions
    tt_ = T.t
    one = {"x": sp.Matrix([[1]]), "y": sp.Matrix([[1]])}
    w_ = sp.Rational(1, 2) * (-1 + sp.sqrt(3) * sp.I)
    hyp = {"x": sp.Matrix([[1, 1], [0, 1]]), "y": sp.Matrix([[1, 0], [-w_, 1]])}
    adh = {"x": T.ad_sl2(hyp["x"]), "y": T.ad_sl2(hyp["y"])}
    tor = {"trivial": T.normal(T.wada(one)[2]), "hyperbolic": T.normal(sp.expand(T.wada(hyp)[2])),
           "Ad hyperbolic": T.normal(sp.expand(T.wada(adh)[2]))}
    from itertools import product
    h = Fr(1, 2)
    els = set()
    for i in range(4):
        for s in (1, -1):
            v = [Fr(0)] * 4
            v[i] = Fr(s)
            els.add(tuple(v))
    for sg in product((h, -h), repeat=4):
        els.add(sg)
    els = sorted(els)

    def qmul(p, q):
        a1, b1, c1, d1 = p
        a2, b2, c2, d2 = q
        return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2, a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
                a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2, a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)
    inv = lambda g: (g[0], -g[1], -g[2], -g[3])
    e1 = (Fr(1), Fr(0), Fr(0), Fr(0))
    sur = [(gx, gy) for gx in els for gy in els if C.evaluate(C.RELATOR, {"x": gx, "y": gy}, qmul, inv, e1) == e1
           and C.generated([gx, gy], qmul, e1) == 24]
    two, adt = set(), set()
    for gx, gy in sur:
        M = {"x": T.quat_matrix(gx), "y": T.quat_matrix(gy)}
        two.add(str(T.normal(sp.expand(T.wada(M)[2]))))
        A = {"x": T.ad_su2(M["x"]), "y": T.ad_su2(M["y"])}
        adt.add(str(T.normal(sp.expand(T.wada(A)[2]))))
    out.append("m004 torsions: trivial %s, hyperbolic %s, its adjoint %s; 2T over %d surjective pairs %s; Ad(2T) %s"
               % (tor["trivial"], tor["hyperbolic"], tor["Ad hyperbolic"], len(sur), sorted(two), sorted(adt)))
    polys = {"Alexander": tt_ ** 2 - 3 * tt_ + 1, "Milnor": (tt_ ** 2 - 3 * tt_ + 1) / (tt_ - 1), "2T+": (tt_ - 1) ** 2,
             "2T-": (tt_ + 1) ** 2, "Ad 2T": tt_ ** 3 - 1, "hyperbolic": tt_ ** 2 - 4 * tt_ + 1,
             "Ad hyperbolic": (tt_ - 1) * (tt_ ** 2 - 5 * tt_ + 1)}
    sel = {}
    for k, p in polys.items():
        f = sp.lambdify(tt_, p, "mpmath")
        mods = {j: abs(f(mp.exp(2j * mp.pi * j / 30))) for j in R.J12}
        least = min(mods.values())
        sel[k] = sorted(j for j in R.J12 if abs(mods[j] - least) < mp.mpf(10) ** -20)
    fa = sp.lambdify(tt_, tt_ ** 3 - 1, "mpmath")
    shells = {}
    for j in R.J12:
        shells.setdefault(mp.nstr(abs(fa(mp.exp(2j * mp.pi * j / 30))), 12), []).append(j)
    out.append("least modulus on J12 at t = e^(2 pi i j/30): %s" % sorted(sel.items()))
    out.append("Ad(2T)'s shells: %s" % sorted((v, k) for k, v in shells.items()))
    tor_ok = (str(tor["hyperbolic"]) == str(sp.factor(tt_ ** 2 - 4 * tt_ + 1)) and two == {"(t - 1)**2", "(t + 1)**2"}
              and adt == {"(t - 1)*(t**2 + t + 1)"} and len(shells) == 4)
    ok = (c1 and c2 and all(leastS[k] > mp.mpf("0.1") for k in ("SM-15",)) and zero == 0 and van and five and sl_ok
          and sm_pos == [1, 2, 3] and sm_ext == 12 and j12 == Fr(-7, 10) and j6 == Fr(-3, 10) and corner
          and ferm == [3, 2, 1] and bos == [8, 7, 4, 14, 9, 6, 13, 11, 12] and tor_ok)
    for l in out:
        print("DECISIVE: " + l)
    print("DECISIVE: the card's claim holds on this recomputation: %s" % ok)
    return ok


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
