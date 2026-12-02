"""sm3 (fam1-v1-unset-06): banking recomputation for Q0138 (the frozen census's D_5, BD_5, C_4 and 2T surjections, and
the Fricke SL(2, F_25) parabolic lock census).

bpg.py: finite groups by multiplication table, surjections, Aut-orbits; grp2.py: D_5 and BD_5 as r^k j^e, the
surjections and word evaluation; fricke.py: F_25 = F_5[d]/(d^2 - 2), the Fricke triples, a pair per triple, the
closure bound |<A, B>| > 240. The census is data/census/census_le6_one_cusped.json (SHA-256 checked).
Reading the card leaves unstated: the Thurston gluing counts (326, 634, 9) are not computed (sgn(v, u_0, u_1, u_2) and
the edge-type vertices are not defined on the card).
Plain run: DECISIVE lines, exit 0. --control drops the condition tau not in F_5; the lock counts then differ, exit 1.
"""
import sys, os, json, hashlib
import numpy as np
import bpg, grp2
import fricke as F

CENSUS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "data", "census", "census_le6_one_cusped.json")


def groups(C):
    D5, _ = grp2.dihedral_like(2)
    BD5, _ = grp2.dihedral_like(4)
    T2 = bpg.Group(*bpg.sl2(3))
    rows = {}
    for m in C:
        g, r = m["generators"], m["relators"]
        bl = grp2.surj_list(BD5, g, r)
        c4, betas = False, set()
        for tup in bl:
            M, L = grp2.evalw(BD5, m["meridian"], g, tup), grp2.evalw(BD5, m["longitude"], g, tup)
            if len(BD5.gen([M, L])) == 4:
                c4 = True
                betas.add((int(BD5.order(M) == 4), int(BD5.order(L) == 4)))
        tors = [int(x[2:]) for x in m["homology"].replace(" ", "").split("+") if x.startswith("Z/")]
        rows[m["name"]] = {"ngen": len(g), "tet": m["tetrahedra"], "D5": len(grp2.surj_list(D5, g, r)) > 0,
                           "BD5": len(bl) > 0, "C4": c4, "betas": betas, "2T": T2.surjections(g, r) // 24,
                           "H1Z": m["homology"].replace(" ", "") == "Z", "even_tor": any(t % 2 == 0 for t in tors)}
    return rows


def hits(m, A, B, T, control):
    n = len(T)
    R = F.word(m["relators"][0], m["generators"], [A, B], n)
    idx = np.where((R[0] == F.ONE) & (R[1] == F.ZERO) & (R[2] == F.ZERO) & (R[3] == F.ONE))[0]
    out = []
    if not len(idx):
        return out
    sub = lambda X: tuple(x[idx] for x in X)
    M = F.word(m["meridian"], m["generators"], [sub(A), sub(B)], len(idx))
    L = F.word(m["longitude"], m["generators"], [sub(A), sub(B)], len(idx))
    sg = lambda t: 1 if t == F.TWO else (-1 if t == F.NEG[F.TWO] else 0)
    for q, i in enumerate(idx):
        Mq, Lq = tuple(int(x[q]) for x in M), tuple(int(x[q]) for x in L)
        sm, sl = sg(int(F.ADD[Mq[0], Mq[3]])), sg(int(F.ADD[Lq[0], Lq[3]]))
        if not sm or not sl:
            continue
        Is = lambda s: F.ONE if s == 1 else int(F.NEG[F.ONE])
        Mc = (F.sub(Mq[0], Is(sm)), Mq[1], Mq[2], F.sub(Mq[3], Is(sm)))
        Lc = (F.sub(Lq[0], Is(sl)), Lq[1], Lq[2], F.sub(Lq[3], Is(sl)))
        if all(x == F.ZERO for x in Mc) or all(x == F.ZERO for x in Lc):
            continue
        k = next(j for j in range(4) if Mc[j] != F.ZERO)
        tau = int(F.MUL[Lc[k], F.INV[Mc[k]]])
        if any(int(F.MUL[tau, Mc[j]]) != Lc[j] for j in range(4)):
            continue
        if tau in F.F5 and not control:
            continue
        if not F.group_size_above(tuple(int(x[i]) for x in A), tuple(int(x[i]) for x in B)):
            continue
        out.append((sm, sl))
    return out


def main(control):
    raw = open(CENSUS, "rb").read()
    sha_ok = hashlib.sha256(raw).hexdigest() == "217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d"
    C = json.loads(raw)["manifolds"]
    G = groups(C)
    V = G.values()
    d5, bd5 = sum(r["D5"] for r in V), sum(r["BD5"] for r in V)
    obst = [r for r in V if r["D5"] and not r["BD5"]]
    c4_2 = sum(r["C4"] and r["ngen"] == 2 for r in V)
    c4_3 = sum(r["C4"] and r["ngen"] == 3 for r in V)
    print("DECISIVE: census SHA-256 checked: %s, %d manifolds; D5 %d, BD5 %d, obstructed %d (even H_1 torsion on all: %s), "
          "BD5 not D5 %d; C_4 on %d two-generator and %d three-generator manifolds; m003 D5 %s BD5 %s"
          % (sha_ok, len(C), d5, bd5, len(obst), all(r["even_tor"] for r in obst),
             sum(r["BD5"] and not r["D5"] for r in V), c4_2, c4_3, G["m003"]["D5"], G["m003"]["BD5"]))

    T = F.triples()
    P = [F.pair(*t) for t in T]
    A = tuple(np.array([p[0][k] for p in P], dtype=np.int64) for k in range(4))
    B = tuple(np.array([p[1][k] for p in P], dtype=np.int64) for k in range(4))
    Cm = {m["name"]: m for m in C}
    names = sorted(nm for nm, r in G.items() if r["BD5"] and r["ngen"] == 2) + ["m003"]
    H = {nm: hits(Cm[nm], A, B, T, control) for nm in names}
    l128, l248, coh = [], [], []
    for nm in names:
        r = G[nm]
        hs = [h for h in H[nm] if h != (1, 1)]
        if not r["C4"] or not hs:
            continue
        l128.append(nm)
        al = {(int(a == -1), int(b == -1)) for a, b in hs}
        (l248 if any(a != b for a in al for b in r["betas"]) else coh).append(nm)
    tet = tuple(sum(G[n]["tet"] == t for n in l248) for t in range(2, 7))
    t2 = sorted(n for n in l248 if G[n]["2T"] > 0)
    z = [n for n in t2 if G[n]["H1Z"]]
    print("DECISIVE: Fricke triples %d; m003 hits %d; lock128 %d, lock248 %d, cohom120 %d, lock248 by tetrahedra 2..6 %s; "
          "lock248 with 2T %d %s; with H_1 = Z and 2T %d %s, Aut(2T)-classes %s"
          % (len(T), len(H["m003"]), len(l128), len(l248), len(coh), tet, len(t2), t2, len(z), z, [G[n]["2T"] for n in z]))
    return (len(l128), len(l248), len(coh)) == (57, 38, 19)


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
