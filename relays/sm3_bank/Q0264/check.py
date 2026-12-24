"""sm3 (fam1-v1-unset-06): banking recomputation for Q0264 (the cusp determinant's 2-torsion Hessians on 66 cusps; the Ad^3
and spin-lift Fox complexes on 14 manifolds). Standard library, mpmath, numpy; nothing of the producer's.

Shapes from main's frozen census by Newton (tri.py, mine for Q0140); the dual spine's group (hyp.py); D by its q-product
(torus.py), compared with the card's theta formula; the covariance as now displayed, at generic characters; the maximum
by a grid as well as Newton. Plain run: exit 0. --control reads the covariance as Q0250 printed it and doubles a letter of
one relator: the run exits 1.
"""
import hashlib
import sys
import mpmath as mp
import fox
import hyp
import torus
import tri

SADDLES = ["m003", "m010", "m029", "m116", "m118", "m119", "m141", "m160", "m170", "m180", "m185", "s772", "s779"]
EXTRA = ("s447", "s772", "s779")


def reduce_(tau):
    """into |Re| <= 1/2, |tau| >= 1 by SL(2, Z) alone"""
    if mp.im(tau) < 0:
        tau = mp.conj(tau)                                               # the other orientation; D's values are the same
    while True:
        tau = tau - mp.nint(mp.re(tau))
        if abs(tau) >= 1 - mp.mpf(10) ** -26:
            return tau
        tau = -1 / tau


def covariance(old):
    """the displayed law at generic characters and moduli; `old` is Q0250's wording, tau' = M^-1 . tau"""
    worst = mp.mpf(0)
    for (p, q, r, s) in ((1, 1, 0, 1), (0, -1, 1, 0), (2, 1, 1, 1), (3, -4, 1, -1), (5, 2, 7, 3)):
        for a, b, tau in ((mp.mpf("0.3"), mp.mpf("0.17"), mp.mpc("0.2", "1.3")), (mp.mpf("-0.41"), mp.mpf("0.77"), mp.mpc("-0.36", "1.05"))):
            t2 = (s * tau - q) / (-r * tau + p) if old else (s * tau + q) / (r * tau + p)
            worst = max(worst, abs(torus.D(a * p + b * r, a * q + b * s, t2) - torus.D(a, b, tau)))
    return worst


def main(planted):
    mp.mp.dps = 50
    f, M = hyp.census()
    sha = hashlib.sha256(f.read_bytes()).hexdigest()
    M4 = [m for m in M if m["tetrahedra"] <= 4]
    M3 = [m for m in M if m["tetrahedra"] <= 3]
    ex = [m for m in M if m["name"] in EXTRA]
    ok = sha.startswith("217e996cff6bbd29") and sha.endswith("0a6cfa932d") and (len(M4), len(M3), len(ex)) == (63, 11, 3)
    print("DECISIVE: main's census file, SHA-256 %s...; %d manifolds with at most 4 tetrahedra, %d with at most 3" % (sha[:16], len(M4), len(M3)))
    c = covariance(planted)
    ok &= c < mp.mpf(10) ** -40
    print("DECISIVE: D((a, b) M | (s tau + q)/(r tau + p)) = D(a, b | tau) at generic characters, five matrices: %s" % (c < mp.mpf(10) ** -40))
    if planted:
        m = M[0]
        T, z, tau, res = hyp.shapes(m, 50)
        mp.mp.dps = 50
        mats, rels = hyp.dual_group(T, z, True)
        d0J = fox.study([fox.ad3(g) for g in mats], rels, 3)
        print("DECISIVE: with a letter of a relator doubled, J d0 = 0: %s" % (d0J["chain"] < 1e-12))
        return False
    data, taus = {}, {}
    for m in M4 + ex:
        T, z, tau, res = hyp.shapes(m, 50)
        mp.mp.dps = 50
        assert res < mp.mpf(10) ** -40 and all(mp.im(x) > 0 for x in z)
        taus[m["name"]] = reduce_(tau)
        data[m["name"]] = (T, z)
    R = {n: torus.study(t) for n, t in taus.items()}
    th = max(abs(torus.D(a, b, t) - torus.theta_form(a, b, t)) for t in taus.values()
             for a, b in ((mp.mpf("0.31"), mp.mpf("0.12")), (mp.mpf("0.5"), mp.mpf("0.5"))))
    p4 = max(abs(r["product"] - 4) for r in R.values())
    ok &= th < 1e-35 and p4 < 1e-25
    print("DECISIVE: on all %d cusps my q-product equals the card's theta formula: %s; the three 2-torsion values multiply to 4 to "
          "1e-25: %s" % (len(R), th < 1e-35, p4 < 1e-25))
    sad = sorted(n for n, r in R.items() if r["lam"] > 0)
    ok &= sad == SADDLES and len(R) - len(sad) == 53
    print("DECISIVE: at the best 2-torsion point the Hessian is negative definite on %d cusps and has a positive eigenvalue on %d: "
          "%s; the smallest |top eigenvalue| is %s" % (len(R) - len(sad), len(sad), " ".join(sad),
                                                      mp.nstr(min(abs(r["lam"]) for r in R.values()), 4)))
    far = [n for n in sad if abs(mp.re(taus[n])) >= mp.mpf("0.4499")]
    near = {n: mp.nstr(abs(mp.re(taus[n])), 6) for n in sad if n not in far}
    lk = sorted(n for n in R if n not in sad and abs(mp.re(taus[n])) >= mp.mpf("0.4499"))
    ok &= len(far) == 10 and near == {"m141": "0.413978", "m170": "0.394545", "m185": "0.350753"} and lk == ["m015", "m035", "m038"]
    print("DECISIVE: |Re tau| >= 0.4499 on %d of the 13; the others %s; locked cusps with |Re tau| >= 0.4499: %s" % (len(far), near, lk))
    pk = all(R[n]["grad"] < 1e-20 and R[n]["peak_lam"] < 0 and R[n]["peak_value"] > R[n]["best"] for n in sad)
    gl = all(r["grid_below"] for r in R.values())
    third = sorted(mp.nstr(x, 12) for x in R["m003"]["peak"])
    s3 = abs(R["m003"]["peak_value"] - mp.sqrt(3)) < 1e-20
    s7 = int(mp.nint(R["s772"]["peak_value"] * 10 ** 8))
    t7 = abs(abs(mp.re(taus["s772"])) - 0.5) < 1e-30 and abs(mp.im(taus["s772"]) - mp.sqrt(7) / 2) < 1e-30
    ok &= pk and gl and s3 and s7 == 201466533 and t7 and abs(taus["m004"] - 2j * mp.sqrt(3)) < 1e-30
    print("DECISIVE: Newton reaches a strict maximum off the 2-torsion points on all 13: %s; no point of a 24 x 24 grid lies above "
          "the maximum on any of the 66: %s; m003's peak at %s is sqrt(3): %s; s772's, at (+-1 + i sqrt(7))/2 (%s), is %d e-8; m004's "
          "cusp is 2 i sqrt(3)" % (pk, gl, third, s3, t7, s7))
    tot, zero, adok, low, chain, drift = 0, 0, True, 9.0, mp.mpf(0), 0.0
    for m in M3 + ex:
        T, z = data[m["name"]]
        mats, rels = hyp.dual_group(T, z)
        A = fox.study([fox.ad3(g) for g in mats], rels, 3)
        adok &= A["null_J"] == 4 and A["h1"] == 1 and A["h0"] == 0 and A["rankJ"] == 3 * A["r"] - 4 and A["r"] == m["tetrahedra"] + 1
        chain, drift = max(chain, A["chain"]), max(drift, A["drift"])
        for sg in hyp.lifts(mats, rels):
            tot += 1
            B = fox.study([fox.two(tuple(s * x for x in g)) for s, g in zip(sg, mats)], rels, 2)
            zero += B["h0"] + B["h1"] > 0
            low = min(low, B["low0"], B["low1"])
            chain, drift = max(chain, B["chain"]), max(drift, B["drift"])
    ok &= adok and tot == 36 and zero == 0 and low > 1e-4 and chain < mp.mpf(10) ** -40 and drift < 1e-12
    print("DECISIVE: on the %d manifolds Ad^3 has right-nullity(J) = 4, rank 3r - 4 and b_1 = 1: %s; of %d spin lifts %d have a "
          "harmonic 0- or 1-cochain (smallest singular value above 1e-4: %s); J d0 = 0 to 1e-40: %s; a unitary change of basis "
          "moves no singular value by 1e-12: %s" % (len(M3 + ex), adok, tot, zero, low > 1e-4, chain < mp.mpf(10) ** -40, drift < 1e-12))
    print("DECISIVE: every result of the card agrees with mine: %s" % bool(ok))
    return ok


if __name__ == "__main__":
    sys.exit(0 if main("--control" in sys.argv) else 1)
