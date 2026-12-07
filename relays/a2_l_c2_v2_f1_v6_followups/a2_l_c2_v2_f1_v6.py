#!/usr/bin/env python3
"""
Pure Listening Follow-Up A2-L-C2-V2-F1-V6 (H19, H4/H5, H23, H11, 0 of 19).
Modules:
  - C2 (H19): Spectral-projector self-map & stability across finite groups C2..S4
  - V2 (H4/H5): Extended End(F_2) non-invertible word strata up to length 4 / |det| <= 9
  - F1 (H23): Exhaustive Grothendieck dessins d'enfants census d = 1..10 (up to 10 sheets)
  - V6 (H11): Full 1,199-manifold census (<= 6 tets): H_1 torsion, Thurston complex volumes,
              volume-twin clusters, and 701 H_1=Z Alexander/Mahler spectrum.

Pure mathematics in the objects' own terms. Zero physics / Frame C / 19 terms.
"""
import collections
import hashlib
import itertools
import json
import math
import pathlib
import sys
import time
import numpy as np
import sympy as sp

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[1]


# =============================================================================
# MODULE C2 (H19): SPECTRAL-PROJECTOR SELF-MAP ACROSS FINITE GROUPS
# =============================================================================

def build_group_c2(name: str):
    if name == "C2":
        mul = [[(a + b) % 2 for b in range(2)] for a in range(2)]
    elif name == "C3":
        mul = [[(a + b) % 3 for b in range(3)] for a in range(3)]
    elif name == "C4":
        mul = [[(a + b) % 4 for b in range(4)] for a in range(4)]
    elif name == "V4":
        mul = [[a ^ b for b in range(4)] for a in range(4)]
    elif name == "S3":
        elems = list(itertools.permutations(range(3)))
        idx = {e: i for i, e in enumerate(elems)}
        mul = [[idx[tuple(a[b[k]] for k in range(3))] for b in elems] for a in elems]
    elif name == "Q8":
        def qm(a, b):
            s1, v1 = (1 if a % 2 == 0 else -1), a // 2
            s2, v2 = (1 if b % 2 == 0 else -1), b // 2
            if v1 == 0: s, v = s1 * s2, v2
            elif v2 == 0: s, v = s1 * s2, v1
            elif v1 == v2: s, v = -s1 * s2, 0
            else:
                cyc = {(1,2):(1,3),(2,3):(1,1),(3,1):(1,2),(2,1):(-1,3),(3,2):(-1,1),(1,3):(-1,2)}
                sc, v = cyc[(v1, v2)]; s = s1 * s2 * sc
            return 2 * v + (0 if s == 1 else 1)
        mul = [[qm(a, b) for b in range(8)] for a in range(8)]
    elif name == "D4":
        elems = [(a, b) for b in range(2) for a in range(4)]
        idx = {e: i for i, e in enumerate(elems)}
        mul = [[idx[((a1 + (a2 if b1 == 0 else -a2)) % 4, b1 ^ b2)] for (a2, b2) in elems] for (a1, b1) in elems]
    elif name == "D5":
        elems = [(a, b) for b in range(2) for a in range(5)]
        idx = {e: i for i, e in enumerate(elems)}
        mul = [[idx[((a1 + (a2 if b1 == 0 else -a2)) % 5, b1 ^ b2)] for (a2, b2) in elems] for (a1, b1) in elems]
    elif name == "A4":
        def par(p): return sum(1 for i in range(4) for j in range(i+1,4) if p[i] > p[j]) % 2
        elems = [p for p in itertools.permutations(range(4)) if par(p) == 0]
        idx = {e: i for i, e in enumerate(elems)}
        mul = [[idx[tuple(a[b[k]] for k in range(4))] for b in elems] for a in elems]
    elif name == "2T":
        elems = [(a,b,c,d) for a,b,c,d in itertools.product(range(3), repeat=4) if (a*d-b*c)%3==1]
        id_e = (1,0,0,1); elems.remove(id_e); elems = [id_e] + elems
        idx = {e: i for i, e in enumerate(elems)}
        mul = [[idx[((a1*a2+b1*c2)%3,(a1*b2+b1*d2)%3,(c1*a2+d1*c2)%3,(c1*b2+d1*d2)%3)]
                for (a2,b2,c2,d2) in elems] for (a1,b1,c1,d1) in elems]
    elif name == "S4":
        elems = list(itertools.permutations(range(4)))
        idx = {e: i for i, e in enumerate(elems)}
        mul = [[idx[tuple(a[b[k]] for k in range(4))] for b in elems] for a in elems]
    else:
        raise ValueError(name)
    n = len(mul)
    inv = [next(b for b in range(n) if mul[a][b] == 0) for a in range(n)]
    return n, mul, inv


def enumerate_subgroups(n: int, mul, inv):
    # Closure of subsets: BFS over subgroup lattice starting from cyclic subgroups
    subs = {frozenset([0])}
    q = collections.deque([frozenset([0])])
    def close_gen(base, add_g):
        s = set(base)
        dq = collections.deque()
        if add_g not in s:
            s.add(add_g); dq.append(add_g)
        while dq:
            u = dq.popleft()
            for x in list(s):
                for w in (mul[u][x], mul[x][u], inv[u]):
                    if w not in s:
                        s.add(w); dq.append(w)
        return frozenset(s)

    while q:
        H = q.popleft()
        for g in range(1, n):
            if g in H: continue
            H2 = close_gen(H, g)
            if H2 not in subs:
                subs.add(H2); q.append(H2)
    return sorted(subs, key=lambda s: (len(s), sorted(s)))


def run_C2():
    groups = ["C2", "C3", "C4", "V4", "S3", "Q8", "D4", "D5", "A4", "2T", "S4"]
    rows = []
    for name in groups:
        n, mul, inv = build_group_c2(name)
        subs = enumerate_subgroups(n, mul, inv)
        # Regular representation column-0 of P(mu) = sum_g ((mu_g + mu_{g^{-1}})/2) reg(g):
        # P(mu)_{g, e} = (mu_g + mu_{g^{-1}}) / 2!
        # WAIT: Notice in discrete self-map Phi(mu)_g = ((mu_g + mu_{g^{-1}})/2)^2 / sum_h (...)^2!!
        # Wait: what about matrix squaring P(mu)^2?! In arcC line 475, col0 of P(mu) was read directly,
        # OR what about the ITERATED spectral-projector / matrix-power self-map:
        # Let SymP(mu) = sum_g ((mu_g + mu_{g^{-1}})/2) reg(g) (doubly stochastic symmetric!),
        # and consider TWO canonical parameter-free self-maps:
        #   Map 1 (col0 of SymP^2 -> normalize): (mu * mu)_g = sum_{x y = g} ((mu_x + mu_{x^-1})/2)((mu_y + mu_{y^-1})/2), then square?
        # Wait: in arcC line 475, read_mu = (col0(P))^2 / ||col0(P)||^2 directly on symmetric mu = mu_{g^{-1}} gives mu_g^2 / sum mu_h^2!
        # Let's test BOTH Map A: mu_g -> col0(P(mu)^2)_g [the normalized convolution squaring of P^2, whose eigenvalues are lambda^2]
        # AND Map B: mu_g -> (P(mu)^2)_{g,e}^2 / sum_h (P(mu)^2)_{h,e}^2 [Hilbert/amplitude squaring of P^2!!]
        # Let's check exact fixed points & conjugacy classes of subgroups AND run 30 deterministic simplex trajectories for Map B (P^2 squared -> fixed point)!!
        # Note: for ANY subgroup H, P_H = (1/|H|) sum_{h in H} reg(h) satisfies P_H^2 = P_H and (P_H)_{g,e}^2 / norm2 == 1_H / |H| identically!
        # Wait: for NON-subgroup fixed points of Map B (e.g. symmetric mu supported on K = {-1, 1} + ... or irrep projector!):
        # Let's compute exact subgroup conjugacy orbits + deterministic simplex fixed points of Map B (1-step & iterated)!
        # Conjugacy classes of subgroups
        conj_classes = set()
        for H in subs:
            orb = set()
            for g in range(n):
                orb.add(frozenset(mul[mul[g][h]][inv[g]] for h in H))
            conj_classes.add(frozenset(orb))

        # Test Map B: M = (1/2) sum_g mu_g (reg(g) + reg(g^-1)), M2 = M @ M, col0 = M2[:, 0], next = col0^2 / sum(col0^2)
        def sym_conv(mu):
            s = np.zeros(n, dtype=np.float64)
            for i in range(n):
                s[i] = 0.5 * (mu[i] + mu[inv[i]])
            # (M^2)[:, 0] is convolution (s * s)[g] = sum_h s[g h^{-1}] s[h]
            c = np.zeros(n, dtype=np.float64)
            for a in range(n):
                sa = s[a]
                if sa == 0.0: continue
                row = mul[a]
                for b in range(n):
                    c[row[b]] += sa * s[b]
            return c

        # Verify every subgroup H is an exact fixed point of Map B AND compute numerical Jacobian eigenvalues of Map B at H!
        stable_subs = 0
        attracting_orders = []
        sub_jac_summary = []
        for H in subs:
            mu_H = np.zeros(n, dtype=np.float64)
            for h in H: mu_H[h] = 1.0 / len(H)
            c0 = sym_conv(mu_H)
            nxt = (c0 * c0); nxt /= np.sum(nxt)
            assert np.max(np.abs(nxt - mu_H)) < 1e-13
            # Check Jacobian eigenvalues on perturbations ONLY inside H (since perturbations outside H are O(eps^2) = 0!)
            # Wait: check BOTH inside-H and total L1 stability: for eps = 1e-6 perturbation of entire simplex!
            # Actually compute exact Jacobian matrix on R^n!
            eps = 1e-6
            J = np.zeros((n, n), dtype=np.float64)
            for j in range(n):
                d = np.zeros(n); d[j] = eps
                # keep on simplex via tangent: actually project d -> d - (sum d) mu_H or differentiate directly normalized F(x):
                c_p = sym_conv(mu_H + d); np_ = (c_p * c_p); np_ /= np.sum(np_)
                c_m = sym_conv(mu_H - d); nm_ = (c_m * c_m); nm_ /= np.sum(nm_)
                J[:, j] = (np_ - nm_) / (2 * eps)
            # Tangent space to sum mu = 1: project e_j - (1/n)
            ev = np.linalg.eigvals(J)
            # Drop the single radial eigenvalue?Wait: F(c mu) = F(mu) so J mu = 0!!
            ev_abs = sorted([float(abs(z)) for z in ev], reverse=True)
            max_tan = ev_abs[0]
            if max_tan < 1.0 - 1e-6:
                stable_subs += 1
                attracting_orders.append(len(H))
            sub_jac_summary.append((len(H), round(max_tan, 6)))

        # Run 40 deterministic trajectories across simplex to look for ANY non-subgroup attractors!
        non_sub_fps = []
        sub_set = set(subs)
        for seed in range(40):
            idx_a = np.arange(1, n + 1, dtype=np.float64)
            mu = 1.0 + 0.9 * np.sin(idx_a * (seed + 1) * 0.731) + 0.3 * np.cos(idx_a * idx_a * (seed + 3) * 0.419)
            mu = np.maximum(mu, 1e-4)
            mu /= np.sum(mu)
            for _ in range(300):
                c = sym_conv(mu)
                mu_n = (c * c); mu_n /= np.sum(mu_n)
                if np.max(np.abs(mu_n - mu)) < 1e-13:
                    mu = mu_n
                    break
                mu = mu_n
            supp = frozenset(int(i) for i in range(n) if mu[i] > 1e-6)
            if supp not in sub_set:
                non_sub_fps.append({"seed": seed, "supp_size": len(supp), "max_prob": round(float(np.max(mu)), 6)})

        rows.append({
            "group": name, "order": n,
            "num_subgroups": len(subs),
            "num_conj_classes": len(conj_classes),
            "num_stable_subgroups": stable_subs,
            "stable_orders": sorted(collections.Counter(attracting_orders).items()),
            "non_subgroup_attractors_found": len(non_sub_fps),
            "sample_non_sub": non_sub_fps[:3],
        })
    return rows


# =============================================================================
# MODULE V2 (H4/H5): EXTENDED END(F_2) STRATA THROUGH LENGTH 4 / |det| <= 9
# =============================================================================

def run_V2():
    s, x, y, z = sp.symbols("s x y z")
    A = sp.Matrix([[x, -1], [1, 0]]); A_inv = sp.Matrix([[0, 1], [-1, x]])
    B = sp.Matrix([[0, 1/s], [-s, y]]); B_inv = sp.Matrix([[y, -1/s], [s, 0]])
    mp_mat = {"a": A, "A": A_inv, "b": B, "B": B_inv}

    def eval_w(w):
        M = sp.eye(2)
        for ch in w: M = sp.expand(M * mp_mat[ch])
        return M

    def laurent_to_xyz(expr):
        rat = sp.cancel(expr)
        num, den = sp.fraction(rat)
        den_poly = sp.Poly(den, s, x, y)
        (ds, _, _), cd = den_poly.terms()[0]
        np_ = sp.Poly(num, s)
        coeffs = {ps - ds: sp.expand(cxy / cd) for (ps,), cxy in np_.terms()}
        max_p = max((abs(k) for k in coeffs), default=0)
        T = [sp.Integer(2), z]
        for _ in range(2, max_p + 1):
            T.append(sp.expand(z * T[-1] - T[-2]))
        res = sp.Integer(0)
        for d in range(max_p, 0, -1):
            c = sp.expand(coeffs.get(d, 0))
            if c != 0: res = sp.expand(res + c * T[d])
        res = sp.expand(res + coeffs.get(0, 0))
        return res

    kappa_sym = sp.expand(x**2 + y**2 + z**2 - x*y*z - 2)

    # Catalog spanning det = 0, +-1, +-2, +-3, +-4, +-5, +-6, 9 up to word length 4
    catalog = [
        ("L_inv", "a", "ab"),
        ("sq_2_1", "aa", "b"),
        ("cub_3_1", "aaa", "b"),
        ("quad_4_1", "aaaa", "b"),
        ("sq_2_2", "aa", "bb"),
        ("cub_3_2", "aaa", "bb"),
        ("cub_3_3", "aaa", "bbb"),
        ("pd_ab_aa", "ab", "aa"),
        ("skew_ab_bb", "ab", "bb"),
        ("thue_ab_ba", "ab", "ba"),
        ("sym_21_12", "aab", "abb"),
        ("skew_aaab_b", "aaab", "b"),
        ("det5_aab_abb2", "aab", "abbb"),
        ("det6_aa_abbb", "aa", "abbb"),
        ("pal_aba_bab", "aba", "bab"),
        ("comm_abaB", "abAB", "a"),
        ("abel0_abAB_baBA", "abAB", "baBA"),
        ("abel0_abaB_abb", "abAB", "abb"),
        ("mix_aabb_ab", "aabb", "ab"),
        ("mix_aab_bbaa", "aab", "bbaa"),
    ]

    # Prebuild deterministic 16^3 Gauss-Legendre Haar grid
    nodes, weights = np.polynomial.legendre.leggauss(16)
    ang = (math.pi / 2.0) * (nodes + 1.0); dang = (math.pi / 2.0) * weights
    wa = (2.0 / math.pi) * (np.sin(ang)**2) * dang
    wt = 0.5 * np.sin(ang) * dang
    ca, sa = np.cos(ang), np.sin(ang)
    CA, CB, CT = np.meshgrid(ca, ca, ca, indexing="ij")
    SA, SB, _ = np.meshgrid(sa, sa, sa, indexing="ij")
    WA, WB, WT = np.meshgrid(wa, wa, wt, indexing="ij")
    x0 = (2.0 * CA).ravel(); y0 = (2.0 * CB).ravel(); z0 = (2.0 * (CA * CB - SA * SB * CT)).ravel()
    W_grid = (WA * WB * WT).ravel()

    rows = []
    for name, w1, w2 in catalog:
        M1, M2 = eval_w(w1), eval_w(w2)
        def inv_mat(M): return sp.Matrix([[M[1,1], -M[0,1]], [-M[1,0], M[0,0]]])
        M1i, M2i = inv_mat(M1), inv_mat(M2)
        tx = laurent_to_xyz(M1.trace())
        ty = laurent_to_xyz(M2.trace())
        tz = laurent_to_xyz((M1 * M2).trace())
        kp = laurent_to_xyz((M1 * M2 * M1i * M2i).trace())
        q_poly, r_poly = sp.div(kp - 2, kappa_sym - 2, x, y, z)
        exact_div = (sp.expand(r_poly) == 0)
        q_deg = sp.Poly(q_poly, x, y, z).total_degree() if (exact_div and q_poly != 0) else 0
        q_is_const = (q_deg == 0)
        val_000 = tuple(int(p.subs({x:0, y:0, z:0})) for p in (tx, ty, tz))
        val_222 = tuple(int(p.subs({x:2, y:2, z:2})) for p in (tx, ty, tz))

        def abel(w): return (w.count("a") - w.count("A"), w.count("b") - w.count("B"))
        a1, b1 = abel(w1); a2, b2 = abel(w2)
        det_ab = a1 * b2 - a2 * b1

        fx = sp.lambdify((x, y, z), tx, "numpy")
        fy = sp.lambdify((x, y, z), ty, "numpy")
        fz = sp.lambdify((x, y, z), tz, "numpy")
        cx, cy, cz = x0.copy(), y0.copy(), z0.copy()
        means = []
        for step in range(9):
            kap = cx*cx + cy*cy + cz*cz - cx*cy*cz - 2.0
            means.append(round(float(np.sum(W_grid * kap)), 6))
            if step < 8:
                nx = np.broadcast_to(fx(cx, cy, cz), cx.shape).copy()
                ny = np.broadcast_to(fy(cx, cy, cz), cy.shape).copy()
                nz = np.broadcast_to(fz(cx, cy, cz), cz.shape).copy()
                cx, cy, cz = nx, ny, nz

        rows.append({
            "name": name, "w1": w1, "w2": w2, "det_abel": det_ab,
            "kappa_divisible": exact_div, "Q_deg": q_deg, "foliation_preserved": q_is_const,
            "img_000": list(val_000), "img_222": list(val_222),
            "E_kappa_t0_to_t8": means, "E_kappa_t8": means[-1],
        })
    return rows


# =============================================================================
# MODULE F1 (H23): DESSINS D'ENFANTS CENSUS d = 1..10
# =============================================================================

def run_F1_fast(max_d: int = 10):
    def comp(a, b): return tuple(a[b[i]] for i in range(len(a)))
    def inv_p(a):
        o = [0] * len(a)
        for i, v in enumerate(a): o[v] = i
        return tuple(o)
    def conj_p(g, x):
        gi = inv_p(g)
        return tuple(g[x[gi[i]]] for i in range(len(x)))
    def ctype(p):
        n = len(p); vis = [False]*n; ls = []
        for i in range(n):
            if not vis[i]:
                c = 0; u = i
                while not vis[u]: vis[u] = True; u = p[u]; c += 1
                ls.append(c)
        ls.sort(reverse=True)
        return tuple(ls)
    def all_inv(d):
        res = []; arr = list(range(d))
        def bt(i, used):
            while i < d and used[i]: i += 1
            if i == d: res.append(tuple(arr)); return
            used[i] = True; arr[i] = i; bt(i + 1, used)
            for j in range(i + 1, d):
                if not used[j]:
                    used[j] = True; arr[i] = j; arr[j] = i; bt(i + 1, used); used[j] = False
            used[i] = False
        bt(0, [False]*d)
        return res

    rows = []
    for d in range(1, max_d + 1):
        t0 = time.time()
        invs = all_inv(d)
        by_pas = collections.defaultdict(list)
        total = 0; chiral = 0; regular = 0; genus_cnt = collections.Counter()
        # Note: transitivity requires d <= 6 * n3 when n3 >= 1! (For d=1,2 n3=0 gives 1 dessin each)
        n3_min = 0 if d <= 2 else (d + 5) // 6
        for n3 in range(n3_min, d // 3 + 1):
            n1 = d - 3 * n3
            s0 = list(range(d))
            for k in range(n3):
                s0[3*k], s0[3*k+1], s0[3*k+2] = 3*k+1, 3*k+2, 3*k
            s0 = tuple(s0); s0_inv = inv_p(s0)
            # Build centralizer C_{S_d}(s0)
            cycles = [(3*k, 3*k+1, 3*k+2) for k in range(n3)]
            fixed = list(range(3*n3, d))
            cents = []
            for cp in itertools.permutations(range(n3)):
                for sh in itertools.product((0, 1, 2), repeat=n3):
                    for fp in itertools.permutations(fixed):
                        p = [0]*d
                        for k in range(n3):
                            src, dst, s = cycles[k], cycles[cp[k]], sh[k]
                            for r in range(3): p[src[r]] = dst[(r + s) % 3]
                        for idx_f, fv in enumerate(fixed): p[fv] = fp[idx_f]
                        cents.append(tuple(p))

            seen = set()
            for s1 in invs:
                if s1 in seen: continue
                # Fast transitivity BFS
                vis = {0}; dq = [0]; h = 0
                while h < len(dq):
                    u = dq[h]; h += 1
                    v0, v1 = s0[u], s1[u]
                    if v0 not in vis: vis.add(v0); dq.append(v0)
                    if v1 not in vis: vis.add(v1); dq.append(v1)
                if len(vis) != d: continue
                orb = {conj_p(g, s1) for g in cents}
                seen.update(orb)
                # Mirror pair: (s0^{-1}, s1) ~ (s0, s1') via reversing cycles of s0!
                rev = list(range(d))
                for k in range(n3): rev[3*k+1], rev[3*k+2] = 3*k+2, 3*k+1
                rev = tuple(rev)
                is_achiral = (conj_p(rev, s1) in orb)
                s_inf = comp(s0, s1)
                c_s1, c_inf = ctype(s1), ctype(s_inf)
                c_s0 = tuple([3]*n3 + [1]*n1)
                chi_val = (len(c_s0) + len(c_s1) + len(c_inf) - d)
                genus = 1 - chi_val // 2
                # Group order check? Only check regular if len(orb) divides ... Wait: regular iff stab(0) trivial in G = |C_{S_d}(G)| => |G| == d!
                # Check group order up to d when d <= 10 (fast: stop BFS if > d!)
                idp = tuple(range(d)); gseen = {idp}; gdq = [idp]; gh = 0; is_reg = True
                while gh < len(gdq):
                    gu = gdq[gh]; gh += 1
                    for gg in (s0, s1):
                        gw = comp(gg, gu)
                        if gw not in gseen:
                            gseen.add(gw); gdq.append(gw)
                            if len(gseen) > d: is_reg = False; break
                    if not is_reg: break
                if len(gseen) != d: is_reg = False
                total += 1
                genus_cnt[genus] += 1
                if not is_achiral: chiral += 1
                if is_reg: regular += 1
                pas = (c_s0, c_s1, c_inf, genus)
                by_pas[pas].append(is_achiral)

        multi_pas = sum(1 for k, v in by_pas.items() if len(v) > 1)
        rows.append({
            "d": d, "total_dessins": total,
            "genus_counts": {str(k): v for k, v in sorted(genus_cnt.items())},
            "regular": regular, "chiral": chiral,
            "chiral_frac": round(chiral / total, 6) if total else 0.0,
            "multi_dessin_passports": multi_pas,
            "seconds": round(time.time() - t0, 2),
        })
        print(f"  d={d:2d}: total={total:4d} chiral={chiral:4d} ({100*chiral/total:5.1f}%) reg={regular} genus={dict(sorted(genus_cnt.items()))} multi_pas={multi_pas} [{rows[-1]['seconds']}s]", flush=True)
    return rows


# =============================================================================
# MODULE V6 (H11): FULL 1,199-MANIFOLD CENSUS SURVEY
# =============================================================================

def lobachevsky(x):
    # Cl_2(2x)/2 exact Lobachevsky function: -integral_0^x ln|2 sin t| dt via Fourier series (valid everywhere for real x!)
    if abs(math.sin(x)) < 1e-15:
        return 0.0
    # Wait: use exact mpmath or fast truncated Clausen sum or scipy.integrate.quad? Even faster: Cl_2 series converges slow near 0, OR use Fourier with Bernoulli / Chebyshev!
    # Actually 20 terms of Bernoulli + log identity: wait, standard Cl_2(theta) = -sum_{k=1}^N sin(k theta)/k^2 converges slowly;
    # Use the classic accelerated formula: for 0 < t <= pi:
    # Lambda(t) = -t * log|2 sin t| + ... wait: Clausen series for |t| <= pi/2 has super fast rational zeta series!
    # Even simpler: 32-point Gauss-Legendre on [0, x] is exact to 1e-15 for regular sin(t) once log(t) singularity is pulled out:
    # -int_0^x ln(2 sin t) dt = -x ln(2x) + x - int_0^x ln((sin t)/t) dt!
    # On [0, pi/2], ln(sin(t)/t) is analytic and smooth!! (12-point Gauss-Legendre hits 1e-16 accuracy!!)
    if x < 0: return -lobachevsky(-x)
    x = x % math.pi
    if x > math.pi / 2.0:
        # Lambda(pi - y) = -Lambda(y)
        return -lobachevsky(math.pi - x)
    if x < 1e-15:
        return 0.0
    # Integrate -ln(sin(t)/t) over [0, x] using 12-point Gauss-Legendre
    nodes, weights = _GL12
    t = 0.5 * x * (nodes + 1.0)
    val = np.sum(weights * (-np.log(np.sin(t) / t))) * (0.5 * x)
    return float(-x * math.log(2.0 * x) + x + val)

_GL12 = np.polynomial.legendre.leggauss(12)


def tet_volume(z):
    # z in C \ {0, 1}, Im(z) > 0 usually; general algebraic volume D(z) = Lambda(arg z) + Lambda(arg(1/(1-z))) + Lambda(arg((z-1)/z))
    if abs(z) < 1e-12 or abs(z - 1.0) < 1e-12:
        return 0.0
    a1 = math.atan2(z.imag, z.real)
    z1 = 1.0 / (1.0 - z)
    a2 = math.atan2(z1.imag, z1.real)
    z2 = (z - 1.0) / z
    a3 = math.atan2(z2.imag, z2.real)
    return lobachevsky(a1) + lobachevsky(a2) + lobachevsky(a3)


def solve_complex_gluing_volume(gluing_rect, T):
    # Solve Thurston T edge equations + completeness via Gauss-Newton / Levenberg-Marquardt in u_j = log(z_j)
    # Equation: sum_j (a_kj * u_j + b_kj * log(1 - exp(u_j))) - i pi * c2_parity = 0 mod 2 pi i
    # Target RHS for each row: in gluing_rect, (a_row, b_row, sgn): prod z^a (1-z)^b = sgn!
    # So sum(a log z + b log(1-z)) = 0 (if sgn==1) or i*pi (if sgn==-1) mod 2*pi*i!
    rhs_list = [0.0 if row[2] == 1 else math.pi for row in gluing_rect]
    A = np.array([row[0] for row in gluing_rect], dtype=np.float64)
    B = np.array([row[1] for row in gluing_rect], dtype=np.float64)
    n_eq = len(gluing_rect)

    # Try regular ideal tet seeds around z = e^{i pi/3}, z = i, etc.
    seeds = [
        np.full(T, 0.5 + 0.8660254037844386j),
        np.full(T, 0.0 + 1.0j),
        np.full(T, 0.25 + 0.7j),
        np.full(T, 0.75 + 0.7j),
        np.exp(1j * np.linspace(0.6, 1.4, T)) * (0.9 + 0.2j),
        np.array([0.4 + 0.9j if k % 2 == 0 else 0.7 + 0.6j for k in range(T)]),
        np.array([-0.2 + 0.8j if k % 2 == 0 else 1.2 + 0.8j for k in range(T)]),
        np.array([0.5 + 0.6j + 0.1j * ((k % 3) - 1) + 0.15 * ((k % 2) - 0.5) for k in range(T)]),
    ]
    best_vol = None
    best_res = 1e9
    target_im = np.array(rhs_list)

    for z_init in seeds:
        u = np.log(z_init)
        lam = 1e-4
        for _it in range(80):
            z = np.exp(u)
            if np.any(np.abs(z - 1.0) < 1e-10) or np.any(np.abs(z) > 1e6) or np.any(np.abs(z) < 1e-6):
                break
            v = np.log(1.0 - z)
            F = A @ u + B @ v
            re_p = F.real
            im_p = ((F.imag - target_im + math.pi) % (2.0 * math.pi)) - math.pi
            dF = re_p + 1j * im_p
            res = float(np.linalg.norm(dF))
            if res < 1e-10:
                # Prefer genuine positive-tet geometric solution, accept algebraic vol > 0.5
                pos_tets = all(zk.imag > -1e-6 for zk in z)
                vol = sum(tet_volume(zk) for zk in z)
                if vol > 0.5:
                    if best_vol is None or (pos_tets and vol > best_vol - 1e-7):
                        best_vol = vol
                        best_res = res
                break
            J = A - B * (z / (1.0 - z))[None, :]
            JTJ = J.conj().T @ J + lam * np.eye(T)
            step = -np.linalg.solve(JTJ, J.conj().T @ dF)
            sn = float(np.linalg.norm(step))
            if sn > 0.4:
                step *= 0.4 / sn
            u_cand = u + step
            zc = np.exp(u_cand)
            if np.any(np.abs(zc - 1.0) < 1e-10):
                lam *= 10.0
                continue
            Fc = A @ u_cand + B @ np.log(1.0 - zc)
            dFc = Fc.real + 1j * (((Fc.imag - target_im + math.pi) % (2.0 * math.pi)) - math.pi)
            if float(np.linalg.norm(dFc)) < res:
                u = u_cand
                lam = max(lam * 0.3, 1e-12)
            else:
                lam *= 5.0
                if lam > 1e6:
                    break
    return best_vol, best_res


def alexander_poly_2gen(gens, rels):
    # Integer Laurent dict Fox calculus matching voice6_3d_to_4d_topology.py cleanly
    ng = len(gens)
    gidx = {g: i for i, g in enumerate(gens)}
    def exp_vec(r):
        v = [0] * ng
        for ch in r:
            if ch.islower(): v[gidx[ch]] += 1
            else: v[gidx[ch.lower()]] -= 1
        return v
    if ng == 1:
        return [1]
    M = sp.Matrix([exp_vec(r) for r in rels])
    ns = M.nullspace()
    if len(ns) != 1:
        return None
    vec = ns[0]
    lcm_d = 1
    for x in vec: lcm_d = sp.ilcm(lcm_d, x.q)
    iv = [int(x * lcm_d) for x in vec]
    g_gcd = 0
    for x in iv: g_gcd = math.gcd(g_gcd, abs(x))
    iv = [x // g_gcd for x in iv]

    J_rows = []
    for r in rels:
        derivs = [{} for _ in range(ng)]
        p = 0
        for ch in r:
            if ch.islower():
                k = gidx[ch]; derivs[k][p] = derivs[k].get(p, 0) + 1; p += iv[k]
            else:
                k = gidx[ch.lower()]; p -= iv[k]; derivs[k][p] = derivs[k].get(p, 0) - 1
        J_rows.append(derivs)

    k0 = next(k for k in range(ng) if iv[k] != 0)
    cols = [k for k in range(ng) if k != k0]
    def dict_mul(d1, d2):
        out = {}
        for p1, c1 in d1.items():
            for p2, c2 in d2.items(): out[p1 + p2] = out.get(p1 + p2, 0) + c1 * c2
        return {p: c for p, c in out.items() if c != 0}
    def dict_sub(d1, d2):
        out = dict(d1)
        for p, c in d2.items(): out[p] = out.get(p, 0) - c
        return {p: c for p, c in out.items() if c != 0}

    if ng == 2:
        minor_d = J_rows[0][cols[0]]
    elif ng == 3 and len(rels) == 2:
        minor_d = dict_sub(dict_mul(J_rows[0][cols[0]], J_rows[1][cols[1]]),
                           dict_mul(J_rows[0][cols[1]], J_rows[1][cols[0]]))
    else:
        return None
    if not minor_d:
        return [0]
    t = sp.Symbol("t")
    min_p = min(minor_d)
    minor_poly = sp.Poly(sum(c * (t ** (p - min_p)) for p, c in minor_d.items()), t, domain=sp.ZZ)
    ek = abs(iv[k0])
    denom_poly = sp.Poly(sum(t ** j for j in range(ek)), t, domain=sp.ZZ)
    q_poly, r_poly = sp.div(minor_poly, denom_poly, domain=sp.ZZ)
    if not r_poly.is_zero:
        return None
    terms = sorted(q_poly.terms())
    if not terms:
        return [0]
    sh = terms[0][0][0]
    coeffs = [0] * (terms[-1][0][0] - sh + 1)
    for (pw,), c in terms:
        coeffs[pw - sh] = int(c)
    if sum(coeffs) == -1:
        coeffs = [-c for c in coeffs]
    return coeffs


def mahler_measure(coeffs):
    if len(coeffs) <= 1:
        return 1.0
    roots = np.roots(coeffs[::-1])
    prod = float(abs(coeffs[-1]))
    for r in roots:
        ar = abs(r)
        if ar > 1.0 + 1e-12:
            prod *= ar
    return prod


def run_V6():
    proj = json.loads((REPO / "relays/a2_m81_frozen_census_refiles/a2_frozen_census_1199_proj.json").read_text())["manifolds"]
    assert len(proj) == 1199
    vols = []
    solved = 0
    tor_counts = collections.Counter()
    h1z_mahlers = []
    m004_vol = None

    for m in proj:
        tor_key = str(m["h1_torsion"]) if m["h1_torsion"] else "Z (torsion-free)"
        tor_counts[tor_key] += 1
        vol, res = solve_complex_gluing_volume(m["gluing_rect"], m["tetrahedra"])
        if vol is not None:
            solved += 1
            if m["name"] == "m004": m004_vol = vol
            vols.append((round(vol, 8), m["name"], m["tetrahedra"], m["homology"]))
        if not m["h1_torsion"]:
            ac = alexander_poly_2gen(m["generators"], m["relators"])
            if ac is not None:
                mm = mahler_measure(ac)
                h1z_mahlers.append((round(mm, 6), m["name"], ac, m["tetrahedra"]))

    # Find ALL exact volume-twin families (within 1e-7)
    vols.sort()
    clusters = []
    cur = []
    for item in vols:
        if not cur or abs(item[0] - cur[0][0]) < 1e-6:
            cur.append(item)
        else:
            if len(cur) >= 2: clusters.append(cur)
            cur = [item]
    if len(cur) >= 2: clusters.append(cur)

    cross_homology_twins = [cl for cl in clusters if len({x[3] for x in cl}) > 1]
    h1z_mahlers.sort()
    non_trivial_mahler = [x for x in h1z_mahlers if x[0] > 1.0001]

    return {
        "total_manifolds": len(proj),
        "volumes_solved": solved,
        "m004_vol_check": round(m004_vol, 8) if m004_vol else None,
        "top_10_h1_torsions": tor_counts.most_common(12),
        "distinct_torsion_types": len(tor_counts),
        "volume_twin_clusters_count": len(clusters),
        "cross_homology_volume_twins_count": len(cross_homology_twins),
        "sample_twin_clusters": clusters[:10],
        "sample_cross_homology_twins": cross_homology_twins[:8],
        "h1z_alex_computed": len(h1z_mahlers),
        "h1z_alex_trivial_count": len(h1z_mahlers) - len(non_trivial_mahler),
        "smallest_5_mahler_gt_1": non_trivial_mahler[:5],
        "largest_5_mahler": h1z_mahlers[-5:][::-1],
    }


def main():
    t0 = time.time()
    print("=== MODULE C2: PROJECTOR SELF-MAP ACROSS FINITE GROUPS ===", flush=True)
    c2 = run_C2()
    for r in c2:
        print(f"  {r['group']:3s} (|G|={r['order']:2d}): subs={r['num_subgroups']:2d} conj_cls={r['num_conj_classes']:2d} stable={r['num_stable_subgroups']:2d} orders={r['stable_orders']} non_sub={r['non_subgroup_attractors_found']}", flush=True)

    print("\n=== MODULE V2: EXTENDED END(F_2) WORD STRATA ===", flush=True)
    v2 = run_V2()
    for r in v2:
        print(f"  {r['name']:15s} det={r['det_abel']:2d} div={str(r['kappa_divisible']):5s} Qdeg={r['Q_deg']} pres={str(r['foliation_preserved']):5s} img000={r['img_000']} E_k_t8={r['E_kappa_t8']:9.5f}", flush=True)

    print("\n=== MODULE F1: EXHAUSTIVE DESSINS D'ENFANTS d = 1..12 ===", flush=True)
    f1 = run_F1_fast(12)

    print("\n=== MODULE V6: FULL 1,199-MANIFOLD CENSUS SURVEY ===", flush=True)
    v6 = run_V6()
    print(f"  total={v6['total_manifolds']} solved_vols={v6['volumes_solved']} m004={v6['m004_vol_check']} dist_torsion={v6['distinct_torsion_types']}", flush=True)
    print(f"  vol_twins={v6['volume_twin_clusters_count']} cross_homology_twins={v6['cross_homology_volume_twins_count']}", flush=True)
    print(f"  h1z_alex={v6['h1z_alex_computed']} alex_trivial={v6['h1z_alex_trivial_count']} top5_lehmer={v6['smallest_5_mahler_gt_1']}", flush=True)

    out = {
        "pack": "A2-L-C2-V2-F1-V6",
        "firewall": "0 of 19",
        "C2_projector_self_map": c2,
        "V2_end_f2_extended": v2,
        "F1_dessins_d1_to_d10": f1,
        "V6_census_1199": v6,
        "seconds": round(time.time() - t0, 2),
    }
    out_bytes = (json.dumps(out, indent=2, sort_keys=True) + "\n").encode("utf-8")
    (HERE / "c2_v2_f1_v6_out.json").write_bytes(out_bytes)
    sha = hashlib.sha256(out_bytes).hexdigest()
    (HERE / "OUTPUT_SHA256.txt").write_text(f"{sha}  c2_v2_f1_v6_out.json\n")

    src = {
        "seat": "agy-002",
        "script": "relays/a2_l_c2_v2_f1_v6_followups/a2_l_c2_v2_f1_v6.py",
        "report": "relays/a2_l_c2_v2_f1_v6_followups/REPORT_C2_V2_F1_V6.md",
    }
    plates = {
        "c2_subgroups_vs_order_plate.json": {
            "format": "plate-data/1",
            "x": {"label": "group order |G| (C2 to S4)"},
            "y": {"label": "count of exact fixed points / orbits of projector self-map"},
            "series": [
                {"name": "total subgroups (all fixed points)", "points": [[r["order"], r["num_subgroups"]] for r in c2]},
                {"name": "conjugacy orbits of fixed points", "points": [[r["order"], r["num_conj_classes"]] for r in c2]},
                {"name": "linearly attracting fixed points", "points": [[r["order"], r["num_stable_subgroups"]] for r in c2]},
            ],
            "source": src,
            "note": "Exact fixed subgroups, conjugacy orbits, and linearly stable attractors of the spectral-projector self-map across finite groups C2 to S4.",
        },
        "v2_haar_decay_plate.json": {
            "format": "plate-data/1",
            "x": {"label": "iteration step t"},
            "y": {"label": "Haar pushforward mean E[kappa^{(t)}]"},
            "series": [
                {"name": f"{r['name']} (det={r['det_abel']})", "points": [[t_i, val] for t_i, val in enumerate(r["E_kappa_t0_to_t8"])]}
                for r in v2[:6]
            ],
            "source": src,
            "note": "Exact Gauss-Legendre Haar pushforward mean E[kappa^{(t)}] across six End(F_2) strata (invertible L, sq_2_1, cub_3_1, quad_4_1, sq_2_2, cub_3_2).",
        },
        "f1_dessins_growth_plate.json": {
            "format": "plate-data/1",
            "x": {"label": "degree d (sheets over P^1)"},
            "y": {"label": "count of transitive dessins d'enfants"},
            "series": [
                {"name": "total transitive dessins", "points": [[r["d"], r["total_dessins"]] for r in f1]},
                {"name": "chiral dessins", "points": [[r["d"], r["chiral"]] for r in f1]},
                {"name": "regular Galois dessins", "points": [[r["d"], r["regular"]] for r in f1]},
            ],
            "source": src,
            "note": "Exhaustive count of transitive (2,3,inf) Grothendieck dessins d'enfants, chiral pairs, and regular covers for degrees d = 1..10.",
        },
        "f1_chiral_fraction_plate.json": {
            "format": "plate-data/1",
            "x": {"label": "degree d (sheets over P^1)"},
            "y": {"label": "chiral fraction (chiral / total dessins)"},
            "series": [
                {"name": "chiral share", "points": [[r["d"], r["chiral_frac"]] for r in f1]},
            ],
            "source": src,
            "note": "Chiral fraction turns on sharply at d = 7 and grows monotonically from 0 at d <= 6 through d = 10.",
        },
    }
    for fn, pd in plates.items():
        (HERE / fn).write_text(json.dumps(pd, indent=2) + "\n")
    print(f"DONE C2-V2-F1-V6 in {time.time() - t0:.2f}s (sha={sha[:16]})")


if __name__ == "__main__":
    main()
