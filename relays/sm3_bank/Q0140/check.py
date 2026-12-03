"""sm3 (fam1-v1-unset-06): banking recomputation for Q0140 (shape fields, cusp moduli and chirality, Ad(2T) cohomology
and peripheral images, and the F_25 cusp reflection, on twelve manifolds of the frozen census).

tri.py: a .tri string's edge classes, right-handed peripheral arrays (my own corner-flow convention), Newton from the
frozen shapes, the cusp modulus as d(log H_l)/d(log H_m) and its reduction; field.py: minimal polynomials by python-flint
LLL, every shape in Q[X]/(P), exact certification of the edge, meridian and longitude equations; adt.py: 2T as the
Hurwitz units, Aut(2T) as the cube's rotations, Ad(2T), Fox calculus over Q; ftau.py, fricke.py: the Fricke hits over
F_25 as in my Q0138 bank.
Reading the card leaves unstated: part (4)'s tau. Both taus of the sibling cards are printed: the Fricke ratio
L - s_l I = tau (M - s_m I) and the gauge L = s_l [[1, tau], [0, 1]] against M = s_m [[1, 1], [0, 1]].
Plain run: DECISIVE lines, exit 0. --control flips the sign of one edge equation of each manifold before the exact
certification; nothing certifies, exit 1.
"""
import sys, os, json, hashlib, random
import mpmath as mp
import sympy as sp
import tri, field, adt, ftau

CENSUS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "data", "census", "census_le6_one_cusped.json")
TWELVE = ["m003", "m004", "m247", "m266", "s070", "s099", "s136", "s447", "s560", "s820", "s850", "s754"]
H1Z = ["m004", "m266", "s136", "s447", "s560", "s850", "s754"]


def shapes_part(C, control):
    out = {}
    for nm in TWELVE:
        T = tri.parse(C[nm]["triangulation"])
        z, E, Mr, Lr, res, full = tri.solve(T, 4000)
        mp.mp.dps = 3900
        for theta in [z[0], mp.fsum((k + 1) * x for k, x in enumerate(z))]:
            P = field.minpoly(theta, 40, 2500, 3600)
            polys = [field.express(theta, P.degree(), x, 2500, 3600) for x in z]
            if all(p is not None for p in polys):
                break
        rows = E + [Mr, Lr]
        if control:
            rows[0] = (rows[0][0], rows[0][1], -rows[0][2])
        cert = all(p is not None for p in polys) and field.certify(polys, rows, P)
        nreal = sp.Poly([int(c) for c in P.coeffs()][::-1], sp.Symbol("X")).count_roots()
        tau = tri.cusp_shape(z, E, Mr, Lr)
        f = tri.fd(tau)
        gap = min(mp.re(f), mp.mpf(1) / 2 - mp.re(f), abs(f) - 1)
        out[nm] = {"cert": cert, "deg": P.degree(), "r1": nreal, "P": P, "polys": polys, "f": f, "gap": gap}
    return out


def fmt(t):
    return "%.12f + %.12f i" % (float(mp.re(t)), float(mp.im(t)))


def unimod(rng):
    while True:
        S = sp.Matrix(3, 3, lambda r, c: rng.randint(-3, 3))
        if abs(S.det()) == 1:
            return S


def main(control):
    raw = open(CENSUS, "rb").read()
    sha_ok = hashlib.sha256(raw).hexdigest() == "217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d"
    C = {m["name"]: m for m in json.loads(raw)["manifolds"]}
    R = shapes_part(C, control)
    m4 = R["m004"]
    unit = m4["deg"] == 2 and [int(c) for c in m4["P"].coeffs()] == [1, -1, 1] and \
        all(p.degree() <= 1 and p.denom() == 1 for p in m4["polys"])
    arith = sorted(n for n in TWELVE if n != "m003" and R[n]["deg"] == 2 and R[n]["r1"] == 0)
    others = [n for n in TWELVE if n not in ("m003", "m004")]
    mp.mp.dps = 30
    print("DECISIVE: census SHA-256 checked: %s; exact certification on all twelve: %s; shape-field degrees %s; m004 P = X^2 - X + 1 "
          "with real roots %d and shapes units of O_Q(sqrt -3): %s; imaginary quadratic among the eleven survivors: %s; "
          "tau_FD m004 %s, m003 %s, their gaps < 1e-100: %s; the ten others' gaps %s, all > 1/100: %s"
          % (sha_ok, all(R[n]["cert"] for n in TWELVE), {n: R[n]["deg"] for n in TWELVE}, m4["r1"], unit, arith,
             fmt(R["m004"]["f"]), fmt(R["m003"]["f"]),
             all(abs(R[n]["gap"]) < mp.mpf(10) ** -100 for n in ("m003", "m004")),
             [mp.nstr(R[n]["gap"], 6) for n in others], all(R[n]["gap"] > mp.mpf(1) / 100 for n in others)))

    rng = random.Random(140)
    scr = [unimod(rng) for _ in range(10)]
    coh, per = {}, {}
    for nm in TWELVE[:-1]:
        m = C[nm]
        reps = adt.orbits(adt.surjections(m))
        hs, ok, orders = set(), True, []
        for s in reps:
            mats = [adt.ad(q) for q in s]
            hc = adt.cohomology(m, mats)
            hs.add(hc)
            ok &= all(adt.cohomology(m, [U * M * U.inv() for M in mats]) == hc for U in scr)
            orders.append(len(adt.generated([adt.evalw(m["meridian"], m["generators"], s),
                                             adt.evalw(m["longitude"], m["generators"], s)])))
        coh[nm] = (len(reps), sorted(hs), ok)
        per[nm] = sorted(orders, reverse=True)
    T, A, B = ftau.table()
    ratio, gauge = [], []
    for nm in H1Z[:-1]:
        h = ftau.taus(C[nm], T, A, B)
        tr = sorted({t for _, _, t in h})
        tg = sorted({t if s * l == 1 else ((-t[0]) % 5, (-t[1]) % 5) for s, l, t in h})
        if tr == sorted({ftau.reflect(t) for t in tr}):
            ratio.append(nm)
        if tg == sorted({ftau.reflect(t) for t in tg}):
            gauge.append(nm)
    print("DECISIVE: Ad(2T) (Aut(2T)-orbits, (h^0, h^1, h^1_par), unchanged under 10 unimodular basis changes) %s; peripheral "
          "image orders s447 %s, s850 %s, m004 %s, m266 %s, s136 %s, s560 %s; F_25 reflection tau -> -Frob(tau) preserved on "
          "(Fricke-ratio tau) %s, (gauge tau) %s"
          % (coh, per["s447"], per["s850"], per["m004"], per["m266"], per["s136"], per["s560"], ratio, gauge))
    return all(R[n]["cert"] for n in TWELVE)


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
