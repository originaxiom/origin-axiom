"""sm3 (fam1-v1-unset-06): banking recomputation for Q0121, the parts the card defines (standard library, numpy).

G3 and G4 as the permutation groups C and sigma generate on the orbit of (3, 3, 3); the moves as the card writes them;
the stabiliser; rho(C) = w, rho(sigma) = -1 as a character; the conjugacy classes of subgroups by my own cyclic
extension. W, the sectors, p_neutral and S on a coset space are not defined on the card, so categories (a), (b), (c)
and the decisive counts 4 of 45 and 8 of 100 are not computed. Plain run: DECISIVE lines, exit 0. --control plants
sigma(x, y, z) = (y, x, xy + z); the group and its class counts then differ from the card's and the run exits 1.
"""
import sys
from itertools import product
import numpy as np
import sub_mine as S


def main(control):
    if control:
        orig = S.moves

        def planted(n):
            m = orig(n)
            m["sigma"] = lambda t: (t[1], t[0], (t[0] * t[1] + t[2]) % n)
            return m
        S.moves = planted
    n27 = 27
    mv = S.moves(n27)
    comp = lambda f, g: (lambda t: f(g(t)))
    ident = all(mv["L"](t) == comp(mv["sigma"], comp(mv["C"], mv["C"]))(t) and mv["R"](t) == comp(mv["sigma"], mv["C"])(t)
                for t in product(range(n27), repeat=3))
    out = {}
    for k in (3, 4):
        G = S.Group(k)
        n = 3 ** k
        reps, member = S.classes_by_extension(G)
        w = G.idx[(3, 3, 3)]
        stab = frozenset(i for i in range(G.order) if G.els[i][w] == w)
        stab_cls = member.get(stab)
        # rho(C) = w, rho(sigma) = -1: a character of G_k exactly when it is consistent along the Cayley graph
        val = {0: 0}                       # exponent mod 6 of e^(2 pi i/6): C -> 2, sigma -> 3
        ok_rho = True
        for i in range(G.order):
            for g, e in (("C", 2), ("sigma", 3)):
                j = int(G.mul[G.gidx[g], i])
                v = (val[i] + e) % 6 if i in val else None
                if v is None:
                    continue
                if j in val and val[j] != v:
                    ok_rho = False
                val.setdefault(j, v)
        ker = sum(1 for i in val if val[i] == 0)
        idx2 = sum(1 for H in reps if G.order // len(H) == 2)
        # the orbit of (3, 3, 3) under L, R and their inverses
        mvk = S.moves(n)
        seen, todo = {(3, 3, 3)}, [(3, 3, 3)]
        while todo:
            t = todo.pop()
            for f in (mvk["L"], mvk["R"]):
                u = f(t)
                if u not in seen:
                    seen.add(u)
                    todo.append(u)
        out[k] = dict(order=G.order, orbit=len(G.pts), classes=len(reps), subgroups=len(member), stab=len(stab),
                      stab_in=stab_cls is not None, rho=ok_rho, ker=ker, idx2=idx2, lr_orbit=len(seen))
    print("DECISIVE: the card's moves: L = sigma C^2 and R = sigma C as maps on (Z/27)^3: %s" % ident)
    for k in (3, 4):
        o = out[k]
        print("DECISIVE: mod %d: |G_%d| = %d on an orbit of %d; %d subgroups in %d conjugacy classes; the stabiliser of "
              "(3,3,3) has order %d and is among them %s; rho(C) = w, rho(sigma) = -1 is a character %s (kernel of order "
              "%d); classes of index 2: %d; the orbit of (3,3,3) under L, R and inverses has %d points"
              % (3 ** k, k, o["order"], o["orbit"], o["subgroups"], o["classes"], o["stab"], o["stab_in"], o["rho"],
                 o["ker"], o["idx2"], o["lr_orbit"]))
    agree = ident and out[3]["order"] == 216 and out[4]["order"] == 1944 and out[3]["classes"] == 45 and out[4]["classes"] == 100
    print("DECISIVE: the parts the card defines agree with it: %s; the decisive counts (4 of 45 and 8 of 100 in the whole's "
          "form) read W, the sectors, p_neutral and S on a coset space, which the card does not define: not computed" % agree)
    return agree


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
