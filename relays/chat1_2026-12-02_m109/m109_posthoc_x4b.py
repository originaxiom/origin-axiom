#!/usr/bin/env python3
"""Second post hoc to this seat's M109 check (written after the first post hoc was killed for memory, exit 137, before
this script's own run): C2.3 one level up, by sampling, without building the group.

The first post hoc built sympy permutation groups of degree about 52,500 for (9,9,9) at k = 8 and (3,3,3) at k = 6 and
was killed after 27 s (exit 137, memory). This one never builds the group. It takes Schreier generators of S = Stab(p_0):
s = u_y^-1 g u_x for a seeded random sample of points x of O_k and g in {C, sigma}, y = g(x), u_x the breadth-first word
from p_0 to x, each applied to single points as maps. Since S = K_psi x <C> and S's image in G_{2m+1} is <C> (C2.2), each
s acts on O_{2m+1} as C^j for one j; then s C^-j lies in K_psi. C2.3 says such an element fixes every point of O_k over
Fix_C(O_{k-1}); that is, s acts on those points as C^j.

    python3 relays/chat1_2026-12-02_m109/m109_posthoc_x4b.py

HOW IT IS READ (set before its run): for (9,9,9) at k = 8 (m = 2) and (3,3,3) at k = 6 (m = 1), on 300 seeded Schreier
generators: C2.3's pointwise claim holds on the sample iff every s acts on the points over Fix_C(O_{k-1}) as its C^j.
The sample tests K_psi non-vacuously only if some s C^-j moves a sampled point of O_k (reported as the count of such s).
A sample is not a proof; this is a test of the lemma at a level the run did not reach.
"""
import random
import sys

K_LEVELS = ((9, 2, 8), (3, 1, 6))
N = 300


def maps(M):
    def C(p):
        return (p[1], p[2], p[0])

    def Ci(p):
        return (p[2], p[0], p[1])

    def s(p):
        return (p[1], p[0], (p[0] * p[1] - p[2]) % M)
    return {"C": C, "c": Ci, "s": s}


def run(x0, m, k, rng):
    M, Mb, Mp = 3 ** k, 3 ** (2 * m + 1), 3 ** (k - 1)
    g = maps(M)
    p0 = (x0, x0, x0)
    parent = {p0: None}
    order = [p0]
    i = 0
    while i < len(order):
        p = order[i]
        for a in ("C", "s"):
            q = g[a](p)
            if q not in parent:
                parent[q] = (p, a)
                order.append(q)
        i += 1
    n = len(order)

    def word(x):
        w = []
        while parent[x] is not None:
            x, a = parent[x]
            w.append(a)
        return w[::-1]                     # letters applied first to last

    inv = {"C": "c", "s": "s"}

    def apply(w, q):
        for a in w:
            q = g[a](q)
        return q

    def apply_inv(w, q):
        for a in reversed(w):
            q = g[inv[a]](q)
        return q

    def red(q, mod):
        return (q[0] % mod, q[1] % mod, q[2] % mod)

    fixprev = {((x0 + 3 ** (k - 2) * c) % Mp,) * 3 for c in range(3)}
    over = [q for q in order if red(q, Mp) in fixprev]
    # a reference point whose image in O_{2m+1} is not C-fixed, and a sample of points to see K's non-triviality
    ref = next(q for q in order if red(g["C"](q), Mb) != red(q, Mb))
    probe = rng.sample(order, 200)
    held, nontriv, bad_j = 0, 0, 0
    for _ in range(N):
        x = order[rng.randrange(n)]
        a = rng.choice(("C", "s"))
        y = g[a](x)
        wx, wy = word(x), word(y)

        def s_(q):
            return apply_inv(wy, g[a](apply(wx, q)))
        assert s_(p0) == p0
        sref = red(s_(ref), Mb)
        js = [j for j in range(3) if red(apply(["C"] * j, ref), Mb) == sref]
        if len(js) != 1:
            bad_j += 1
            continue
        j = js[0]
        Cj = ["C"] * j
        if all(s_(q) == apply(Cj, q) for q in over):
            held += 1
        if any(s_(q) != apply(Cj, q) for q in probe):
            nontriv += 1
    return {"|O|": n, "points over Fix_C(O_{k-1})": len(over), "sampled": N, "j undetermined": bad_j,
            "acting as C^j on them": held, "with s C^-j moving a probe point": nontriv}


def main():
    rng = random.Random(109)
    for x0, m, k in K_LEVELS:
        r = run(x0, m, k, rng)
        ok = r["acting as C^j on them"] == r["sampled"] and r["j undetermined"] == 0
        print("POST HOC (%d,%d,%d) k=%d: %s; C2.3's pointwise claim holds on the sample: %s; non-vacuous: %s"
              % (x0, x0, x0, k, r, ok, r["with s C^-j moving a probe point"] > 0), flush=True)


if __name__ == "__main__":
    sys.exit(main())
