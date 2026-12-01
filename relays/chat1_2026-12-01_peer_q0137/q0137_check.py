"""Peer check of Q0137 (card at b58c324a6), by fam1-v1-unset-03, the web seat.

Q0137 refiles Q0026, the pure-algebra law of one flat E_8 adjoint through Spin(13) x Spin(3) -> Spin(16) -> Ss(16).
This seat never read Q0026 or its peer note. It did check Q0019 (PEER_Q0019, 2026-11-28), the m004-only two-register
construction in the same frame: the 12 pair-states into 6 opposite planes, the spinor rule h = 4(3w mod 5) with (0, 0)
four times among the 64, and the geometric count (8, 0) on 248 = 120 + 128, at one basis and one pair.

DEFINITIONS, the card's (none masked). F_25 = F_5[d]/(d^2 - 2), Tr(a + b d) = 2a mod 5. An ordered F_5-basis (v_1,
v_2) gives the pair {+-x} (x in F_25^*) the weight w(x) = (Tr(2 v_1 x^2), Tr(2 v_2 x^2)) mod 5, {0} the weight 0. The
6 planes: {+-x} with {+-2x} ((2x)^2 = -x^2, so opposite weights). Half-weights 4 (3 w mod 5) mod 20 per plane; the 64
Spin(13) weights are their signed sums in (Z/20)^2. The 13's weights: 0 and 4 w mod 20 over the 12 pairs. BD_5 = <r,
j | r^5 = 1, j^2 = -1, j r j^-1 = r^-1>, here built as SU(2) matrices r = diag(z^4, z^16), j = [[0, 1], [-1, 0]],
z = exp(2 pi i / 20). For a commuting pair (h_1, h_2), its 2 weights (Spin(3), the doublet) and 3 weights (SO(3), the
adjoint on su(2)) are found here by simultaneous diagonalisation, not from the card's formulas. Central signs (s_1, s_2)
!= (1, 1) give alpha_Z, adding 10 to coordinate t of the doublet's weights where s_t = -1. The 16 = the 13 and the 3;
the 120 = sums of distinct pairs of the 16's weights; the 128 = sums of a Spin(13) weight and a doublet weight.
k(sigma) for sigma in {0, 10}^2: the number of weights equal to sigma. H_per = <h_1, h_2>, closed as a group. For
H_per = C_4: beta_j(c) = 1 iff h_1^c_1 h_2^c_2 has order 4 (c in F_2^2), v_0 the nonzero c with beta_j(c) = 0, and
sigma_1, sigma_2 the spin structures with sigma(v_0) = 1. A basis change [[a, b], [c, d]] in SL(2, Z) maps (v_1, v_2)
to (a v_1 + b v_2, c v_1 + d v_2) mod 5, (h_1, h_2) to (h_1^a h_2^b, h_1^c h_2^d), the signs and sigma the same way
mod 2.

CONDITION (written before any run; each G holds or the verdict is False):
G1 480 ordered bases; on each, the 12 pair weights are distinct and nonzero and each plane's two are opposite; the 64
   weights' multiplicity histogram is {2: 12, 3: 12, 4: 1}, with (0, 0) the weight of multiplicity 4.
G2 BD_5 closes at order 20 with its relations; it has exactly 160 commuting ordered pairs; every H_per is cyclic, of
   order 1, 2, 4, 5 or 10.
G3 for all 480 bases, 160 pairs and 3 alpha_Z: K_128 = sum over sigma of k_128(sigma) is 0 if and only if H_per =
   C_4; it is 8 when H_per is C_1 or C_2, and 4 or 6 when it is C_5 or C_10.
G4 for all 480 bases, every pair with H_per = C_4 and every alpha_Z: beta_j is linear and nonzero; k_128 = 0 on all
   four sigma; k_120 = (8, 4, 0, 0) on (0, beta_j, sigma_1, sigma_2); and k_248 = k_120 + k_128 vanishes on alpha_Z
   and on both sigma_1 and sigma_2 if and only if alpha_Z != beta_j.
G5 under 12 SL(2, Z) matrices (listed in the code), for all 480 bases, 160 pairs and 3 alpha_Z: the order of H_per,
   whether alpha_Z = beta_j, and (k_120, k_128) at each sigma (carried to the new basis) are unchanged.
Reported, not in the verdict (the card does not define "degenerate 1D F_5 cusp lattices" further): for (v_1, v_2)
spanning one F_5-line, the trivial pair's K_128 for each alpha_Z, and the largest K_128 under C_4 pairs.

PLANTS (one wrong input per condition; --plant G# runs that one and exits 1 if caught; --control runs all and exits 1
if every plant is caught): G1 d^2 = 1 in place of d^2 = 2 (no longer a field). G2 j^2 = +1 (j = [[0, 1], [1, 0]]).
G3 alpha_Z adding 5 in place of 10 (run 2; see RUNS). G4 the 3's weights taken from the doublet (the 2's) in place
of the adjoint. G5 the pair mapped by the transpose, (h_1^a h_2^c, h_1^b h_2^d).

NOT CHECKED HERE: that this algebra is the E_8 of the route (Ss(16) in E_8 and the 248's split are taken); P-876 and
Q0019 as premises; the card's controls, float count and seal chain.

PRIOR, by hand, before the run: G1 at one basis (PEER_Q0019: (0, 0) four times among the 64); G3 and G4 follow by
parity from the definitions (the doublet's C_4 weights are odd multiples of 5, the 64's multiples of 4; the 120's
pattern (8, 4, 0, 0) from 6 opposite planes, the 3's weights (0, b, b) and the 13's 0); G2's 160 = 100 in C_10 and
5 x 12 in the C_4's. The full histogram on all 480 bases and G5 unknown.
WHAT THIS SEAT KNEW BEFORE: PEER_Q0019 (its note and script); the card via the mask (no masked line). Not blind to
the mass ratios (W-L1); nothing here uses them.

Decisive lines print booleans, counts and exact values only.

RUNS. Run 1's G3 plant, r = diag(z^2, z^18) of order 10, was inert (its G3 still held), so the control exited 0.
Run 2 replaces that plant by alpha_Z adding 5 in place of 10; nothing else changed. Run 1's outputs are kept as
q0137_run1_*.txt. Run 3 only rewraps the plants' paragraph of this docstring (a line was too long); its outputs are
the record.
"""
import cmath
import itertools
import sys
from collections import Counter

import numpy as np

PLANT = sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == "--plant" else None
CONTROL = len(sys.argv) > 1 and sys.argv[1] == "--control"
SIGMAS = [(0, 0), (0, 10), (10, 0), (10, 10)]
SI = {sg: i for i, sg in enumerate(SIGMAS)}
SL2 = [((1, 1), (0, 1)), ((1, 0), (1, 1)), ((0, -1), (1, 0)), ((2, 1), (1, 1)), ((1, 2), (0, 1)), ((1, 0), (2, 1)),
       ((3, 2), (1, 1)), ((2, 3), (1, 2)), ((1, -1), (0, 1)), ((-1, 0), (0, -1)), ((5, 2), (2, 1)), ((0, 1), (-1, 1))]


# ---------------- F_25 and the 64
def fmul(x, y, dd=2):
    return ((x[0] * y[0] + dd * x[1] * y[1]) % 5, (x[0] * y[1] + x[1] * y[0]) % 5)


def tr(x):
    return (2 * x[0]) % 5


ELEMS = [(a, b) for a in range(5) for b in range(5)]


def bases():
    out = []
    for v1 in ELEMS:
        for v2 in ELEMS:
            # independent over F_5: no c with v2 = c v1 and v1 != 0
            if v1 == (0, 0):
                continue
            if any(v2 == ((c * v1[0]) % 5, (c * v1[1]) % 5) for c in range(5)):
                continue
            out.append((v1, v2))
    return out


def lattice_data(v1, v2, dd=2):
    nz = [x for x in ELEMS if x != (0, 0)]
    pairs = []
    seen = set()
    for x in nz:
        if x in seen:
            continue
        mx = ((-x[0]) % 5, (-x[1]) % 5)
        seen.update([x, mx])
        pairs.append(x)
    def w(x):
        s = fmul(x, x, dd)
        return (tr(fmul((2 * v1[0] % 5, 2 * v1[1] % 5), s, dd)), tr(fmul((2 * v2[0] % 5, 2 * v2[1] % 5), s, dd)))
    weights = {x: w(x) for x in pairs}
    # planes: {+-x} with {+-2x}
    planes = []
    used = set()
    for x in pairs:
        if x in used:
            continue
        y = fmul((2, 0), x, dd)
        ycanon = y if y in weights else ((-y[0]) % 5, (-y[1]) % 5)
        used.update([x, ycanon])
        planes.append((x, ycanon))
    wl = list(weights.values())
    ok = len(pairs) == 12 and len(planes) == 6 and len(set(wl)) == 12 and (0, 0) not in wl and all(
        weights[b] == ((-weights[a][0]) % 5, (-weights[a][1]) % 5) for a, b in planes)
    hw = [tuple((4 * ((3 * c) % 5)) % 20 for c in weights[a]) for a, _ in planes]
    w64 = []
    for eps in itertools.product((1, -1), repeat=6):
        w64.append(tuple(sum(e * h[i] for e, h in zip(eps, hw)) % 20 for i in range(2)))
    # the 13: 0, and +-4w over the 6 planes (each plane's two pairs carry w and -w)
    w13 = [(0, 0)] + [tuple((4 * c) % 20 for c in weights[x]) for x in pairs]
    return ok, Counter(w64), w13


# ---------------- BD_5
Z20 = cmath.exp(2j * cmath.pi / 20)


def bd5(plant=None):
    rr = np.diag([Z20 ** 4, Z20 ** 16])
    jj = np.array([[0, 1], [1, 0]], dtype=complex) if plant == "G2" else np.array([[0, 1], [-1, 0]], dtype=complex)
    return rr, jj


def key(M):
    return tuple(int(round(v * 1e8)) for z in M.flatten() for v in (z.real, z.imag))


def closure(gens):
    e = np.eye(len(gens[0]), dtype=complex)
    seen = {key(e): e}
    frontier = [e]
    while frontier and len(seen) < 500:
        nxt = []
        for g in frontier:
            for h in gens:
                p = g @ h
                k = key(p)
                if k not in seen:
                    seen[k] = p
                    nxt.append(p)
        frontier = nxt
    return list(seen.values())


def phase20(z):
    return int(round(cmath.phase(z) * 20 / (2 * cmath.pi))) % 20


def joint_weights(A, B):
    """Simultaneous eigen-phases of two commuting unitaries."""
    M = A + 0.3719 * B + 0.1137 * (A @ B)
    _, V = np.linalg.eig(M)
    out = []
    for i in range(V.shape[1]):
        v = V[:, i] / np.linalg.norm(V[:, i])
        la, lb = np.vdot(v, A @ v), np.vdot(v, B @ v)
        assert np.linalg.norm(A @ v - la * v) < 1e-8 and np.linalg.norm(B @ v - lb * v) < 1e-8
        out.append((phase20(la), phase20(lb)))
    return out


PAULI = [np.array([[0, 1], [1, 0]], dtype=complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]],
                                                                                            dtype=complex)]


def adjoint(h):
    hi = np.linalg.inv(h)
    return np.array([[0.5 * np.trace(PAULI[i] @ h @ PAULI[j] @ hi) for j in range(3)] for i in range(3)])


def mpow(h, n, order):
    n %= order
    out = np.eye(2, dtype=complex)
    for _ in range(n):
        out = out @ h
    return out


def element_order(h):
    p = h.copy()
    for k in range(1, 50):
        if np.allclose(p, np.eye(2), atol=1e-9):
            return k
        p = p @ h
    return 0


def pair_data(plant=None):
    rr, jj = bd5(plant)
    G = closure([rr, jj])
    idx = {key(g): i for i, g in enumerate(G)}
    pairs = [(a, b) for a in range(len(G)) for b in range(len(G)) if np.allclose(G[a] @ G[b], G[b] @ G[a],
                                                                                atol=1e-9)]
    data = {}
    for (a, b) in pairs:
        h1, h2 = G[a], G[b]
        dbl = joint_weights(h1, h2)
        if plant == "G4":
            adj = dbl + [(0, 0)]
        else:
            adj = joint_weights(adjoint(h1), adjoint(h2))
        H = closure([h1, h2])
        order = len(H)
        cyclic = any(element_order(g) == order for g in H)
        beta = None
        if order == 4:
            beta = {c: int(element_order(mpow(h1, c[0], 20) @ mpow(h2, c[1], 20)) == 4)
                    for c in [(1, 0), (0, 1), (1, 1)]}
        data[(a, b)] = dict(dbl=dbl, adj=adj, order=order, cyclic=cyclic, beta=beta)
    rel = len(G) == 20 and np.allclose(mpow(rr, 5, 20), np.eye(2)) and np.allclose(jj @ jj, -np.eye(2)) and \
        np.allclose(jj @ rr @ np.linalg.inv(jj), np.linalg.inv(rr))
    return G, idx, pairs, data, rel


# ---------------- kernel counts
def k128(c64, dbl, alpha):
    out = {}
    for s in SIGMAS:
        tot = 0
        for w in dbl:
            ww = ((w[0] + alpha[0]) % 20, (w[1] + alpha[1]) % 20)
            tot += c64.get(((s[0] - ww[0]) % 20, (s[1] - ww[1]) % 20), 0)
        out[s] = tot
    return out


def k120(w16):
    cnt = Counter(w16)
    out = {}
    for s in SIGMAS:
        ordered = sum(c * cnt.get(((s[0] - u[0]) % 20, (s[1] - u[1]) % 20), 0) for u, c in cnt.items())
        diag = sum(c for u, c in cnt.items() if ((2 * u[0]) % 20, (2 * u[1]) % 20) == s)
        out[s] = (ordered - diag) // 2
    return out


ALPHAS = [(0, 10), (10, 0), (10, 10)]


def all_k(plant=None):
    B = bases()
    lat = {}
    g1_ok = len(B) == 480
    for (v1, v2) in B:
        ok, c64, w13 = lattice_data(v1, v2, dd=1 if plant == "G1" else 2)
        hist = Counter(c64.values())
        g1_ok = g1_ok and ok and hist == Counter({2: 12, 3: 12, 4: 1}) and c64.get((0, 0)) == 4
        lat[(v1, v2)] = (c64, w13)
    G, idx, pairs, pdata, rel = pair_data(plant if plant in ("G2", "G4") else None)
    K = {}
    for bi in B:
        c64, w13 = lat[bi]
        for p in pairs:
            d = pdata[p]
            kk120 = k120(w13 + d["adj"])
            for al in ALPHAS:
                kk128 = k128(c64, d["dbl"], (al[0] // 2, al[1] // 2) if plant == "G3" else al)
                K[(bi, p, al)] = tuple((kk120[s], kk128[s]) for s in SIGMAS)
    return B, lat, G, idx, pairs, pdata, rel, K, g1_ok


def check(plant=None, report=None):
    B, lat, G, idx, pairs, pdata, rel, K, g1 = all_k(plant)
    orders = Counter(pdata[p]["order"] for p in pairs)
    g2 = rel and len(pairs) == 160 and all(pdata[p]["cyclic"] for p in pairs) and set(orders) <= {1, 2, 4, 5, 10}
    g3 = True
    g4 = True
    n_c4 = 0
    for (bi, p, al), kk in K.items():
        o = pdata[p]["order"]
        K128 = sum(v[1] for v in kk)
        if o == 4:
            g3 = g3 and K128 == 0
        elif o in (1, 2):
            g3 = g3 and K128 == 8
        else:
            g3 = g3 and K128 in (4, 6)
        if o == 4:
            n_c4 += 1
            be = pdata[p]["beta"]
            lin = be[(1, 1)] == (be[(1, 0)] + be[(0, 1)]) % 2 and (be[(1, 0)], be[(0, 1)]) != (0, 0)
            bsig = (10 * be[(1, 0)], 10 * be[(0, 1)])
            v0 = [c for c in [(1, 0), (0, 1), (1, 1)] if be[c] == 0]
            anti = [s for s in SIGMAS if len(v0) == 1 and ((s[0] // 10) * v0[0][0] + (s[1] // 10) * v0[0][1]) % 2 == 1]
            others = [s for s in SIGMAS if s not in ((0, 0), bsig)]
            pattern = kk[SI[(0, 0)]][0] == 8 and kk[SI[bsig]][0] == 4 and all(kk[SI[s]][0] == 0 for s in others) \
                and sorted(anti) == sorted(others)
            zero128 = all(kk[SI[s]][1] == 0 for s in SIGMAS)
            vanish = all(sum(kk[SI[s]]) == 0 for s in [al] + anti)
            g4 = g4 and lin and len(v0) == 1 and pattern and zero128 and (vanish == (al != bsig))
    g5 = True
    bset = set(B)
    for (a, b), (c, d) in SL2:
        bmap = {}
        for (v1, v2) in B:
            nv = (tuple((a * v1[i] + b * v2[i]) % 5 for i in range(2)),
                  tuple((c * v1[i] + d * v2[i]) % 5 for i in range(2)))
            bmap[(v1, v2)] = nv if nv in bset else None
        pmap = {}
        for p in pairs:
            h1, h2 = G[p[0]], G[p[1]]
            if plant == "G5":
                n1 = mpow(h1, a, 20) @ mpow(h2, c, 20)
                n2 = mpow(h1, b, 20) @ mpow(h2, d, 20)
            else:
                n1 = mpow(h1, a, 20) @ mpow(h2, b, 20)
                n2 = mpow(h1, c, 20) @ mpow(h2, d, 20)
            np_ = (idx.get(key(n1)), idx.get(key(n2)))
            pmap[p] = np_ if np_ in pdata else None
        amap = {}
        for al in ALPHAS:
            s1, s2 = al[0] // 10, al[1] // 10
            amap[al] = (10 * ((a * s1 + b * s2) % 2), 10 * ((c * s1 + d * s2) % 2))
        smap = [SI[(10 * ((a * (sg[0] // 10) + b * (sg[1] // 10)) % 2), 10 * ((c * (sg[0] // 10) + d * (sg[1] // 10))
                                                                          % 2))] for sg in SIGMAS]
        if any(v is None for v in bmap.values()) or any(v is None for v in pmap.values()):
            g5 = False
            continue
        for p in pairs:
            np_ = pmap[p]
            if pdata[np_]["order"] != pdata[p]["order"]:
                g5 = False
            for al in ALPHAS:
                nal = amap[al]
                if pdata[p]["order"] == 4:
                    be, nb = pdata[p]["beta"], pdata[np_]["beta"]
                    if (al == (10 * be[(1, 0)], 10 * be[(0, 1)])) != (nal == (10 * nb[(1, 0)], 10 * nb[(0, 1)])):
                        g5 = False
                for bi in B:
                    old = K[(bi, p, al)]
                    new = K[(bmap[bi], np_, nal)]
                    if any(old[i] != new[smap[i]] for i in range(4)):
                        g5 = False
    if report is not None:
        report.update(orders=orders, n_c4=n_c4, n=len(K))
        # degenerate one-dimensional lattices
        deg = []
        for v1 in ELEMS:
            for v2 in ELEMS:
                if (v1, v2) in set(B) or (v1, v2) == ((0, 0), (0, 0)):
                    continue
                deg.append((v1, v2))
        triv = [p for p in pairs if pdata[p]["order"] == 1][0]
        vals, c4max = Counter(), 0
        for (v1, v2) in deg:
            _, c64, _ = lattice_data(v1, v2)
            for al in ALPHAS:
                vals[sum(k128(c64, pdata[triv]["dbl"], al).values())] += 1
                for p in pairs:
                    if pdata[p]["order"] == 4:
                        c4max = max(c4max, sum(k128(c64, pdata[p]["dbl"], al).values()))
        report.update(deg=len(deg), deg_vals=dict(vals), deg_c4max=c4max)
    return {"G1": g1, "G2": g2, "G3": g3, "G4": g4, "G5": g5}


def main():
    if PLANT:
        held = check(PLANT)[PLANT]
        print("DECISIVE: plant %s alone, its check holds: %s" % (PLANT, held))
        sys.exit(1 if not held else 0)
    if CONTROL:
        caught = {}
        for k in ("G1", "G2", "G3", "G4", "G5"):
            caught[k] = not check(k)[k]
        print("CONTROL: plants %s; each planted check fails: %s (%s)" % (sorted(caught), all(caught.values()), caught))
        sys.exit(1 if all(caught.values()) else 0)
    rep = {}
    v = check(None, rep)
    print("DECISIVE: G1 480 bases, pair weights distinct and planes opposite, histogram {2: 12, 3: 12, 4: 1} with "
          "(0, 0) four times on every basis: %s" % v["G1"])
    print("DECISIVE: G2 BD_5 of order 20 with its relations, 160 commuting pairs, H_per orders %s, all cyclic: %s"
          % (dict(sorted(rep["orders"].items())), v["G2"]))
    print("DECISIVE: G3 K_128 = 0 iff C_4, 8 on C_1 and C_2, 4 or 6 on C_5 and C_10, over %d (basis, pair, alpha): %s"
          % (rep["n"], v["G3"]))
    print("DECISIVE: G4 on the %d C_4 cases: beta_j linear, k_128 = 0, k_120 = (8, 4, 0, 0), k_248 vanishing on "
          "alpha_Z and both v_0-antiperiodic sigma iff alpha_Z != beta_j: %s" % (rep["n_c4"], v["G4"]))
    print("DECISIVE: G5 12 SL(2, Z) basis changes leave H_per's order, alpha_Z = beta_j and every (k_120, k_128) "
          "unchanged: %s" % v["G5"])
    print("  reading, not in the verdict: %d degenerate (v_1, v_2); the trivial pair's K_128 over them and the three "
          "alpha_Z %s; the largest K_128 under C_4 pairs %d" % (rep["deg"], rep["deg_vals"], rep["deg_c4max"]))
    print("VERDICT: G1 to G5 hold: %s" % all(v.values()))


if __name__ == "__main__":
    main()
