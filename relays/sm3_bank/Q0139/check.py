"""sm3 (fam1-v1-unset-06): banking recomputation for Q0139 (the eighteen three-generator BD_5 C_4 manifolds of the frozen
census, and the full-2D parabolic SL(2, F_25) search on s573, s754 and s890).

bpg.py, grp2.py: BD_5, 2T, surjections, H_per and beta_j (as in my Q0138 bank); fricke.py: F_25 = F_5[d]/(d^2 - 2);
sl25.py: SL(2, F_25) as index arrays, its classes with conjugators and centralisers; search.py: the card's gauge
M = s_m [[1, 1], [0, 1]], L = s_l [[1, tau], [0, 1]], a over all of SL(2, F_25), b and c from the peripheral words (every
square root for s754, every conjugator for s890), relators and peripheral words checked exactly, |<a, b, c>| > 240 by
closure, hits counted as orbits under conjugation by [[1, v], [0, 1]].
Reading the card leaves unstated: the "cusp spectrum" is the set of taus over the hits.
Plain run: DECISIVE line, exit 0. --control lets tau range over all of F_25 (F_5 included); s754's count then differs,
exit 1.
"""
import sys, os, json, hashlib
import numpy as np
import bpg, grp2, sl25, search
import fricke as F

CENSUS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "data", "census", "census_le6_one_cusped.json")


def group_rows(C):
    BD5, _ = grp2.dihedral_like(4)
    T2 = bpg.Group(*bpg.sl2(3))
    rows = {}
    for m in C:
        g, r = m["generators"], m["relators"]
        if len(g) != 3:
            continue
        bl = grp2.surj_list(BD5, g, r)
        c4, betas = False, set()
        for tup in bl:
            M, L = grp2.evalw(BD5, m["meridian"], g, tup), grp2.evalw(BD5, m["longitude"], g, tup)
            if len(BD5.gen([M, L])) == 4:
                c4 = True
                betas.add((int(BD5.order(M) == 4), int(BD5.order(L) == 4)))
        if c4:
            rows[m["name"]] = {"betas": betas, "2T": T2.surjections(g, r) > 0, "H1Z": m["homology"].replace(" ", "") == "Z"}
    return rows


def main(control):
    raw = open(CENSUS, "rb").read()
    sha_ok = hashlib.sha256(raw).hexdigest() == "217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d"
    CM = {m["name"]: m for m in json.loads(raw)["manifolds"]}
    R = group_rows(CM.values())
    names = sorted(R)
    both = sorted(n for n in names if R[n]["2T"] and R[n]["H1Z"])
    C = sl25.Conj()
    E = C.E
    # orbits of SL(2, F_25) under conjugation by [[1, v], [0, 1]]
    allk = np.stack([sl25.enc(sl25.mm(sl25.mm(sl25.const((F.ONE, v, F.ZERO, F.ONE), C.n), E),
                                      sl25.const((F.ONE, int(F.NEG[v]), F.ZERO, F.ONE), C.n))) for v in range(25)])
    orbits = len(np.unique(allk.min(axis=0)))
    res = {}
    for nm in ("s573", "s754", "s890"):
        h, st = search.hits(CM[nm], C, R[nm]["betas"], search.ALLF25 if control else None)
        al = {(int(v[0] == -1), int(v[1] == -1)) for v in h.values()}
        taus = sorted({F.EL[v[2]] for v in h.values()})
        refl = sorted({((-a) % 5, b) for a, b in taus})      # tau -> -Frob(tau): a + b d -> -a + b d
        res[nm] = (len(h), st["relators"], sorted({(v[0], v[1]) for v in h.values()}),
                   bool(al) and all(a != (0, 0) for a in al),
                   any(a != b for a in al for b in R[nm]["betas"]), taus, refl, refl != taus)
    s = res["s754"]
    print("DECISIVE: census SHA-256 checked: %s; three-generator BD_5 C_4 manifolds %d %s; with 2T %d, H_1 = Z %d, both %d %s; "
          "SL(2, F_25) %d elements, %d classes, %d orbits under unipotent conjugation; hits s573 %d, s890 %d, s754 %d "
          "(%d solutions), s754 sign pairs %s, kills_128 %s, kills_248 %s, taus (a + b d as (a, b)) %s, reflected %s, "
          "reflection broken %s"
          % (sha_ok, len(names), names, sum(R[n]["2T"] for n in names), sum(R[n]["H1Z"] for n in names), len(both), both,
             C.n, len(C.cent), orbits, res["s573"][0], res["s890"][0], s[0], s[1], s[2], s[3], s[4], s[5], s[6], s[7]))
    return (res["s573"][0], res["s754"][0], res["s890"][0]) == (0, 4, 0)


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
