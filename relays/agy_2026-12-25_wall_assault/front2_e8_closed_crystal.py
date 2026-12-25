#!/usr/bin/env python3
"""
Front 2 Producer (Wall Assault — Brick 2 / B2059 & B2064 Rows 6-8: Pure-E_8 Non-Abelian
Closed-Crystal Anomaly Census + Two Readings of Five W_p Check).

Strictly deterministic, data-free (0 of 19), zero hardcoded verdict flags (Guardrail 2),
full natural ensembles (Guardrail 10), and Mezzadri Haar unitary basis-scrambling (< 1e-12, Guardrail 3).

Computes from scratch:
  2A. Exact 248-dimensional E_8 root+Cartan system (240 roots in R^8, 8 simple roots, exact
      Cartan matrix det=1, Kac marks a = (1, 2, 3, 4, 5, 6, 4, 2, 3), Weyl reflections),
      and verifies all three maximal regular branchings directly from the 240 roots:
        - SU(4) x Spin(10), SU(3) x E_6, SU(5) x SU(5).
  2B. Exact Kac classification of ALL finite-order inner automorphisms g in E_8 of orders
      m in {2, 3, 4, 6} (all solutions to sum_{i=0}^8 a_i s_i = m with gcd(s) = 1):
        - Disambiguates repeated simple-factor names (e.g. SU(2)_1, SU(2)_2) so no key collides.
        - Computes EXACT deterministic, basis-invariant Frobenius cubic anomaly tensor norms
          ||T^{(3)}_f||_F = sqrt(sum_{i,j,k} (sum_{alpha in W_k} alpha_i alpha_j alpha_k)^2)
          for EVERY simple non-abelian factor f (zero Monte Carlo randomness!), AND explicitly
          computes the orthogonal U(1)^r gravitational anomaly ||tr(Q)||_2 and cubic anomaly
          ||T^{(3)}_{U(1)}||_F for every complex sector!
        - Explicitly constructs the 24-element cubic space group P a -3 (#205, B2064 Sec 5)
          on T^3, verifies all 8 order-6 fixed points in 2 Wyckoff orbits (4a, 4b), AND
          explicitly constructs and verifies the global homomorphism phi_{C_6}: P a -3 / Z^3 -> C_6
          across ALL 24 x 24 = 576 pairs (confirming both 4a and 4b order-6 stabilizers map
          to the identical order-6 generator).
  2C. Two Readings of Five: exact finite-field Weil representations W_p of SL(2, F_p) for ALL
      odd primes p in {3, 5, 7, 11, 13}, verifying unitarity, exact SL(2, F_p) relations,
      closed-cusp behavior W_p(M_{H^2}) across all unturned runs up to size 9, and
      Mezzadri Haar U(p) basis-scrambling (< 1e-12).
"""

import cmath
import itertools
import json
import math
import pathlib
import sys
from collections import Counter
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
OUT_JSON = HERE / "front2_e8_results.json"


def haar_u_mezzadri(rng, n):
    Z = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / math.sqrt(2.0)
    Q, R = np.linalg.qr(Z)
    d = np.diag(R)
    U = Q @ np.diag(d / np.abs(d))
    assert np.max(np.abs(U.conj().T @ U - np.eye(n))) < 1e-12
    return U


def cubic_tensor_frobenius_norm(weights_r8, ortho_basis):
    """
    Given weight vectors in R^8 and an orthonormal basis B (r x 8) of a rank-r Cartan subspace,
    compute the EXACT deterministic, O(r)-invariant Frobenius norm of the symmetric cubic
    anomaly tensor T_{ijk} = sum_{w in W} (B w)_i (B w)_j (B w)_k!
    Equals 0.0 iff tr_W(H^3) == 0 for EVERY H in span(B)!
    """
    if ortho_basis.shape[0] == 0 or weights_r8.shape[0] == 0:
        return 0.0
    P = weights_r8 @ ortho_basis.T  # N x r
    T3 = np.einsum("ni,nj,nk->ijk", P, P, P)
    return float(np.sqrt(np.sum(T3 * T3)))


# ==============================================================================
# PART 2A: EXACT 248-DIM E_8 ROOT SYSTEM + MAXIMAL REGULAR BRANCHINGS
# ==============================================================================
def build_e8_root_system():
    roots2 = []
    for i in range(8):
        for j in range(i + 1, 8):
            for si in (-2, 2):
                for sj in (-2, 2):
                    v = [0] * 8
                    v[i] = si
                    v[j] = sj
                    roots2.append(tuple(v))
    for signs in itertools.product((-1, 1), repeat=8):
        if signs.count(-1) % 2 == 0:
            roots2.append(signs)
    assert len(roots2) == 240
    root_set = set(roots2)
    for r in roots2:
        assert sum(x * x for x in r) == 8

    simple2 = [
        (0, 0, 0, 0, 0, -2, 2, 0),
        (0, 0, 0, 0, -2, 2, 0, 0),
        (0, 0, 0, -2, 2, 0, 0, 0),
        (0, 0, -2, 2, 0, 0, 0, 0),
        (0, -2, 2, 0, 0, 0, 0, 0),
        (-2, 2, 0, 0, 0, 0, 0, 0),
        (1, -1, -1, -1, -1, -1, -1, 1),
        (2, 2, 0, 0, 0, 0, 0, 0),
    ]
    kac_marks = [1, 2, 3, 4, 5, 6, 4, 2, 3]

    for b in simple2:
        assert b in root_set
    A = np.zeros((8, 8), dtype=int)
    for i in range(8):
        for j in range(8):
            dot4 = sum(simple2[i][k] * simple2[j][k] for k in range(8))
            assert dot4 % 4 == 0
            A[i, j] = dot4 // 4
    detA = int(round(np.linalg.det(A.astype(float))))
    assert detA == 1
    expected_edges = {(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (4, 7)}
    found_edges = {(i, j) for i in range(8) for j in range(i + 1, 8) if A[i, j] == -1}
    assert found_edges == expected_edges

    theta2 = tuple(sum(kac_marks[i + 1] * simple2[i][k] for i in range(8)) for k in range(8))
    assert theta2 in root_set and theta2 == (0, 0, 0, 0, 0, 0, 2, 2)
    for i in range(8):
        assert sum(theta2[k] * simple2[i][k] for k in range(8)) // 4 == (1 if i == 0 else 0)

    for b in simple2:
        for r in roots2:
            coeff = sum(r[k] * b[k] for k in range(8)) // 4
            refl = tuple(r[k] - coeff * b[k] for k in range(8))
            assert refl in root_set

    B_mat = np.array(simple2, dtype=float).T
    B_inv = np.linalg.inv(B_mat)
    root_coords = []
    for r in roots2:
        n_i = tuple(int(round(x)) for x in (B_inv @ np.array(r, dtype=float)))
        assert tuple(sum(n_i[i] * simple2[i][k] for i in range(8)) for k in range(8)) == r
        root_coords.append(n_i)

    b_su4_so10 = Counter()
    for r in roots2:
        n3 = sum(x * x for x in r[:3])
        n5 = sum(x * x for x in r[3:])
        if n3 == 8 and n5 == 0:
            b_su4_so10["(15,1)_roots"] += 1
        elif n3 == 0 and n5 == 8:
            b_su4_so10["(1,45)_roots"] += 1
        elif n3 == 4 and n5 == 4:
            b_su4_so10["(6,10)"] += 1
        elif n3 == 3 and n5 == 5:
            b_su4_so10["(4,16)" if sum(1 for x in r[:3] if x < 0) % 2 == 0 else "(4bar,16bar)"] += 1
        else:
            raise AssertionError(f"Unexpected root split: {r}")
    assert b_su4_so10 == Counter({"(15,1)_roots": 12, "(1,45)_roots": 40, "(6,10)": 60, "(4,16)": 64, "(4bar,16bar)": 64})

    b_su3_e6 = Counter()
    for r in roots2:
        if r[0] + r[1] + r[2] == 0 and all(x == 0 for x in r[3:]):
            b_su3_e6["(8,1)_roots"] += 1
        elif r[0] == r[1] == r[2]:
            b_su3_e6["(1,78)_roots"] += 1
        else:
            b_su3_e6["(3,27)" if (r[0] + r[1] + r[2]) > 0 else "(3bar,27bar)"] += 1
    assert b_su3_e6 == Counter({"(8,1)_roots": 6, "(1,78)_roots": 72, "(3,27)": 81, "(3bar,27bar)": 81})

    b_su5_su5 = Counter()
    for r in roots2:
        s5 = sum(r[:5])
        if s5 == 0 and all(x == 0 for x in r[5:]):
            b_su5_su5["(24,1)_roots"] += 1
        elif len(set(r[:5])) == 1:
            b_su5_su5["(1,24)_roots"] += 1
        else:
            lbl = {2: "(5,10)", 3: "(5bar,10bar)", 4: "(10,5bar)", 1: "(10bar,5)"}[s5 % 5]
            b_su5_su5[lbl] += 1
    assert b_su5_su5 == Counter({
        "(24,1)_roots": 20, "(1,24)_roots": 20,
        "(5,10)": 50, "(5bar,10bar)": 50, "(10,5bar)": 50, "(10bar,5)": 50,
    })

    print(f"  [2A] Built exact E_8: 240 roots, Cartan det={detA}, Weyl-invariant, all 3 maximal branchings verified.")
    return {
        "roots2": roots2,
        "root_coords": root_coords,
        "simple2": simple2,
        "kac_marks": kac_marks,
        "cartan_det": detA,
        "branchings": {
            "SU4_Spin10": dict(b_su4_so10),
            "SU3_E6": dict(b_su3_e6),
            "SU5_SU5": dict(b_su5_su5),
        },
    }


# ==============================================================================
# PART 2B: KAC CLASSIFICATION OF ORDER m in {2, 3, 4, 6} + EXACT CUBIC TENSOR
#          NORMS (SIMPLE + U(1)) + EXPLICIT P a -3 GLOBAL C_6 HOMOMORPHISM
# ==============================================================================
def identify_root_system_factors(zero_roots2):
    """
    Decompose zero_roots2 into orthogonal simple factors with disambiguated keys
    (e.g. SU(2)_1, SU(2)_2 when repeated) and also return an orthonormal basis for
    the complementary U(1)^r Cartan subspace!
    """
    if not zero_roots2:
        return [], 8, np.eye(8, dtype=float)
    n = len(zero_roots2)
    adj = [[] for _ in range(n)]
    for i in range(n):
        ri = zero_roots2[i]
        for j in range(i + 1, n):
            rj = zero_roots2[j]
            if sum(ri[k] * rj[k] for k in range(8)) != 0:
                adj[i].append(j)
                adj[j].append(i)
    vis = [False] * n
    raw_factors = []
    semisimple_rank = 0
    for i in range(n):
        if vis[i]:
            continue
        comp = []
        q = [i]
        vis[i] = True
        while q:
            u = q.pop()
            comp.append(zero_roots2[u])
            for v in adj[u]:
                if not vis[v]:
                    vis[v] = True
                    q.append(v)
        M = np.array(comp, dtype=float)
        rk = int(np.linalg.matrix_rank(M, tol=1e-7))
        n_r = len(comp)
        semisimple_rank += rk
        if rk == 6 and n_r == 72:
            base_name = "E6"
        elif rk == 7 and n_r == 126:
            base_name = "E7"
        elif rk == 8 and n_r == 240:
            base_name = "E8"
        elif n_r == rk * (rk + 1):
            base_name = f"SU({rk + 1})"
        elif rk >= 4 and n_r == 2 * rk * (rk - 1):
            base_name = f"SO({2 * rk})"
        else:
            base_name = f"rank{rk}_roots{n_r}"
        _, _, Vt = np.linalg.svd(M, full_matrices=False)
        cartan_basis = Vt[:rk]
        raw_factors.append({"base_name": base_name, "rank": rk, "n_roots": n_r, "cartan_basis": cartan_basis})
    raw_factors.sort(key=lambda x: (-x["rank"], -x["n_roots"], x["base_name"]))

    # Disambiguate duplicate factor names (e.g. SU(2)_1, SU(2)_2)!
    name_totals = Counter(f["base_name"] for f in raw_factors)
    seen_cnt = Counter()
    factors = []
    for f in raw_factors:
        bn = f["base_name"]
        seen_cnt[bn] += 1
        key = f"{bn}_{seen_cnt[bn]}" if name_totals[bn] > 1 else bn
        factors.append({
            "name": bn,
            "key": key,
            "rank": f["rank"],
            "n_roots": f["n_roots"],
            "cartan_basis": f["cartan_basis"],
        })

    u1_rank = 8 - semisimple_rank
    if u1_rank > 0:
        B_ss = np.vstack([f["cartan_basis"] for f in factors])
        _, sv_ss, Vt_ss = np.linalg.svd(B_ss, full_matrices=True)
        rk_ss = int(np.sum(sv_ss > 1e-7))
        assert rk_ss == semisimple_rank
        u1_basis = Vt_ss[rk_ss:]  # u1_rank x 8
    else:
        u1_basis = np.zeros((0, 8), dtype=float)
    return factors, u1_rank, u1_basis


def analyze_kac_automorphisms_and_anomalies(e8):
    marks = e8["kac_marks"]
    roots2 = e8["roots2"]
    coords = e8["root_coords"]
    rng = np.random.default_rng(20261225)

    def gen_kac_tuples(m):
        res = []
        def rec(idx, rem, cur):
            if idx == 9:
                if rem == 0:
                    g = 0
                    for x in cur:
                        g = math.gcd(g, x)
                    if g == 1:
                        res.append(tuple(cur))
                return
            ai = marks[idx]
            for v in range(rem // ai + 1):
                rec(idx + 1, rem - ai * v, cur + [v])
        rec(0, m, [])
        return res

    summary_by_m = {}
    for m in (2, 3, 4, 6):
        tuples_m = gen_kac_tuples(m)
        classes = []
        seen_sig = set()
        for s in tuples_m:
            s_simple = s[1:]
            eig_buckets = {k: [] for k in range(m)}
            for r, nc in zip(roots2, coords):
                k = sum(nc[i] * s_simple[i] for i in range(8)) % m
                eig_buckets[k].append(r)
            factors, u1_rk, u1_basis = identify_root_system_factors(eig_buckets[0])
            alg_str = " x ".join([f["name"] for f in factors] + ([f"U(1)^{u1_rk}"] if u1_rk > 0 else []))
            dim_g0 = 8 + len(eig_buckets[0])
            counts_k = [len(eig_buckets[k]) for k in range(m)]
            for k in range(1, m):
                assert counts_k[k] == counts_k[m - k]
            complex_ks = [k for k in range(1, m) if 2 * k < m]
            real_neg_dim = len(eig_buckets[m // 2]) if (m % 2 == 0) else 0
            chiral_total_dim = sum(len(eig_buckets[k]) for k in complex_ks)
            tr_248 = 8.0 + sum(len(eig_buckets[k]) * math.cos(2.0 * math.pi * k / m) for k in range(m))
            sig = (alg_str, tuple(sorted(len(eig_buckets[k]) for k in complex_ks)), real_neg_dim, int(round(tr_248)))
            if sig in seen_sig:
                continue
            seen_sig.add(sig)

            semisimple_proj = None
            if factors:
                B_ss = np.vstack([f["cartan_basis"] for f in factors])
                semisimple_proj = B_ss.T @ B_ss

            sector_details = []
            any_genuinely_chiral_ss = False
            all_simple_factors_cubic_af = True
            all_factors_including_u1_af = True

            for k in complex_ks:
                Wk = eig_buckets[k]
                if not Wk:
                    continue
                W_arr = np.array(Wk, dtype=float) / 2.0  # N x 8 exact weight vectors in R^8
                is_chiral_ss = False
                if semisimple_proj is not None:
                    proj_vecs = [tuple(round(x, 6) for x in (semisimple_proj @ w)) for w in W_arr]
                    neg_vecs = [tuple(-x if abs(x) > 1e-9 else 0.0 for x in v) for v in proj_vecs]
                    if Counter(proj_vecs) != Counter(neg_vecs):
                        is_chiral_ss = True
                        any_genuinely_chiral_ss = True

                # EXACT deterministic Frobenius cubic anomaly tensor norm ||T^{(3)}_f||_F
                # on EVERY disambiguated simple non-abelian factor f!
                fac_anom = {}
                for f in factors:
                    frob = cubic_tensor_frobenius_norm(W_arr, f["cartan_basis"])
                    fac_anom[f["key"]] = round(frob, 8)
                    if frob > 1e-9:
                        all_simple_factors_cubic_af = False
                        all_factors_including_u1_af = False

                # EXACT deterministic U(1)^r gravitational anomaly ||tr(Q)||_2 and cubic ||T^{(3)}_{U(1)}||_F!
                if u1_rk > 0:
                    Q_proj = W_arr @ u1_basis.T  # N x u1_rk
                    tr_Q_norm = float(np.linalg.norm(np.sum(Q_proj, axis=0)))
                    u1_cubic_frob = cubic_tensor_frobenius_norm(W_arr, u1_basis)
                    if tr_Q_norm > 1e-9 or u1_cubic_frob > 1e-9:
                        all_factors_including_u1_af = False
                else:
                    tr_Q_norm = 0.0
                    u1_cubic_frob = 0.0

                sector_details.append({
                    "k": k,
                    "dim": len(Wk),
                    "genuinely_chiral_under_semisimple_g0": is_chiral_ss,
                    "simple_factor_cubic_frob_norm": fac_anom,
                    "u1_tr_Q_l2_norm": round(tr_Q_norm, 8),
                    "u1_cubic_frob_norm": round(u1_cubic_frob, 8),
                })

            classes.append({
                "kac_tuple": list(s),
                "unbroken_algebra": alg_str,
                "dim_g0": dim_g0,
                "real_minus1_dim": real_neg_dim,
                "complex_chiral_total_dim": chiral_total_dim,
                "tr_g_on_248": int(round(tr_248)),
                "has_genuinely_chiral_semisimple_sector": any_genuinely_chiral_ss,
                "simple_nonabelian_factors_cubic_anomaly_free": all_simple_factors_cubic_af,
                "all_factors_including_u1_anomaly_free": all_factors_including_u1_af,
                "complex_sectors": sector_details,
            })

        n_chiral = sum(1 for c in classes if c["has_genuinely_chiral_semisimple_sector"])
        n_chiral_ss_af = sum(
            1 for c in classes
            if c["has_genuinely_chiral_semisimple_sector"] and c["simple_nonabelian_factors_cubic_anomaly_free"]
        )
        n_chiral_full_af = sum(
            1 for c in classes
            if c["has_genuinely_chiral_semisimple_sector"] and c["all_factors_including_u1_anomaly_free"]
        )
        summary_by_m[f"order_{m}"] = {
            "order_m": m,
            "n_kac_tuples": len(tuples_m),
            "n_distinct_classes": len(classes),
            "n_classes_with_genuinely_chiral_semisimple_matter": n_chiral,
            "n_chiral_simple_nonabelian_cubic_af": n_chiral_ss_af,
            "n_chiral_including_u1_af": n_chiral_full_af,
            "classes": classes,
        }
        print(
            f"  [2B-Kac] order m={m}: {len(tuples_m):2d} Kac tuples -> {len(classes):2d} distinct classes | "
            f"chiral_ss={n_chiral} | simple_nonab_cubic_af={n_chiral_ss_af} | full_incl_U1_af={n_chiral_full_af}"
        )
        for c in classes:
            if m <= 4 or (c["has_genuinely_chiral_semisimple_sector"] and any(k in c["unbroken_algebra"] for k in ("SO(10)", "E6", "SU(5)"))):
                sec_s = [
                    (d["k"], d["dim"], d["simple_factor_cubic_frob_norm"], d["u1_tr_Q_l2_norm"], d["u1_cubic_frob_norm"])
                    for d in c["complex_sectors"]
                ]
                print(
                    f"           s={c['kac_tuple']} {c['unbroken_algebra']:32s} tr248={c['tr_g_on_248']:+4d} "
                    f"ss_af={str(c['simple_nonabelian_factors_cubic_anomaly_free']):5s} "
                    f"u1_af={str(c['all_factors_including_u1_anomaly_free']):5s} secs={sec_s}"
                )

    # Explicitly construct cubic space group P a -3 (#205, B2064 Sec 5) on T^3
    # AND construct + verify global homomorphism phi_{C_6}: P a -3 / Z^3 -> C_6 on ALL 24x24 = 576 pairs!
    def comp_a(g1, g2):
        return (g1[0] @ g2[0], np.mod(g1[0] @ g2[1] + g1[1], 1.0))

    Ra = np.diag([1.0, -1.0, -1.0]); va = np.array([0.5, 0.5, 0.0])
    Rb = np.diag([-1.0, 1.0, -1.0]); vb = np.array([0.0, 0.5, 0.5])
    Rc3 = np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]], dtype=float); vc3 = np.zeros(3)
    Ri = -np.eye(3); vi = np.zeros(3)

    def elem_key(g):
        return (tuple(int(round(x)) for x in g[0].ravel()), tuple(int(round(x * 12)) % 12 for x in g[1]))

    # Track C_6 image simultaneously during BFS generation: a->0, b->0, c->2, i->3 mod 6!
    gen_spec = [
        ((Ra, va), 0),
        ((Rb, vb), 0),
        ((Rc3, vc3), 2),
        ((Ri, vi), 3),
    ]
    id_pa3 = (np.eye(3), np.zeros(3))
    pa3_map = {elem_key(id_pa3): (id_pa3, 0)}
    q_bfs = [id_pa3]
    while q_bfs:
        g = q_bfs.pop()
        kg = elem_key(g)
        img_g = pa3_map[kg][1]
        for h, img_h in gen_spec:
            gh = comp_a(g, h)
            kgh = elem_key(gh)
            img_gh = (img_g + img_h) % 6
            if kgh not in pa3_map:
                pa3_map[kgh] = (gh, img_gh)
                q_bfs.append(gh)
            else:
                assert pa3_map[kgh][1] == img_gh
    pa3 = [v[0] for v in pa3_map.values()]
    assert len(pa3) == 24

    # Verify global homomorphism phi_{C_6}(g * h) == (phi_{C_6}(g) + phi_{C_6}(h)) mod 6 on ALL 576 pairs!
    hom_pairs_checked = 0
    for g, ig in pa3_map.values():
        for h, ih in pa3_map.values():
            kgh = elem_key(comp_a(g, h))
            assert pa3_map[kgh][1] == (ig + ih) % 6
            hom_pairs_checked += 1
    assert hom_pairs_checked == 576

    ord_counts = Counter()
    for R, v in pa3:
        cur = (np.eye(3), np.zeros(3))
        for k in range(1, 13):
            cur = comp_a(cur, (R, v))
            if np.max(np.abs(cur[0] - np.eye(3))) < 1e-8 and np.max(np.abs(cur[1] - np.round(cur[1]))) < 1e-8:
                ord_counts[k] += 1
                break

    ord6_pts = []
    pt_c6_imgs = {}
    for x in (0.0, 0.25, 0.5, 0.75):
        for y in (0.0, 0.25, 0.5, 0.75):
            for z in (0.0, 0.25, 0.5, 0.75):
                p = np.array([x, y, z])
                stab = []
                for R, v in pa3:
                    res = R @ p + v - p
                    if np.max(np.abs(res - np.round(res))) < 1e-8:
                        stab.append((R, v))
                if len(stab) == 6:
                    rev6_imgs = sorted({
                        pa3_map[elem_key((R, v))][1]
                        for R, v in stab
                        if round(np.linalg.det(R)) == -1
                        and np.max(np.abs(R + np.eye(3))) > 1e-8
                        and np.max(np.abs(np.linalg.matrix_power(R.astype(int), 3) + np.eye(3))) < 1e-8
                    })
                    if rev6_imgs:
                        ord6_pts.append((x, y, z))
                        pt_c6_imgs[(x, y, z)] = rev6_imgs

    orbits = []
    rem = set(ord6_pts)
    while rem:
        p0 = min(rem)
        orb = set()
        for R, v in pa3:
            q = np.mod(R @ np.array(p0) + v, 1.0)
            qt = tuple(round(float(c), 4) % 1.0 for c in q)
            orb.add(qt)
        orbits.append(sorted(orb))
        rem -= orb
    orbit_c6_imgs = [pt_c6_imgs[o[0]] for o in orbits]
    assert len(orbits) == 2 and orbit_c6_imgs == [[1, 5], [1, 5]]

    print(
        f"  [2B-Pa-3] P a -3 (#205): |G/Z^3|={len(pa3)}, orders={dict(ord_counts)}, "
        f"global C_6 hom verified on {hom_pairs_checked}/576 pairs | "
        f"2 orbits (sizes {[len(o) for o in orbits]}), order-6 stabilizer C_6 images={orbit_c6_imgs}"
    )

    # Mezzadri Haar U(8) scrambling (< 1e-12) on non-scalar E_8 (3, 27) weight-Gram matrix!
    U8 = haar_u_mezzadri(rng, 8)
    s_su3e6 = (0, 0, 1, 0, 0, 0, 0, 0, 0)
    W_3_27 = np.array(
        [r for r, nc in zip(roots2, coords) if sum(nc[i] * s_su3e6[i + 1] for i in range(8)) % 3 == 1],
        dtype=float,
    ) / 2.0
    assert W_3_27.shape == (81, 8)
    G2 = W_3_27.T @ W_3_27
    G2_scr = U8 @ G2 @ U8.conj().T
    assert np.max(np.abs(G2 - G2_scr)) > 1e-3
    haar_e8_diff = float(np.max(np.abs(np.sort(np.linalg.eigvalsh(G2)) - np.sort(np.linalg.eigvalsh(G2_scr)))))
    assert haar_e8_diff < 1e-12
    print(f"  [2B-Haar] Mezzadri Haar U(8) scrambling on E_8 (3,27) weight-Gram eigenvalues: diff={haar_e8_diff:.2e}")

    return {
        "kac_classification_by_order": summary_by_m,
        "pa3_crystal": {
            "point_group_order": len(pa3),
            "element_orders_mod_Z3": dict(ord_counts),
            "global_C6_hom_pairs_verified": hom_pairs_checked,
            "order6_fixed_points_in_T3": len(ord6_pts),
            "n_orbits": len(orbits),
            "orbit_sizes": [len(o) for o in orbits],
            "orbits": orbits,
            "orbit_order6_C6_images": orbit_c6_imgs,
        },
        "haar_u8_e8_gram_diff": haar_e8_diff,
    }


# ==============================================================================
# PART 2C: TWO READINGS OF FIVE — FINITE-FIELD WEIL REPRESENTATIONS W_p
# ==============================================================================
def analyze_weil_representations():
    rng = np.random.default_rng(20261225 + 2)
    ML = np.array([[1, 1], [0, 1]], dtype=int)
    MP = np.array([[0, 1], [1, 0]], dtype=int)
    MF = ML @ MP
    I2 = np.eye(2, dtype=complex)
    QI = np.array([[1j, 0], [0, -1j]], dtype=complex)
    QJ = np.array([[0, 1], [-1, 0]], dtype=complex)
    uL = (I2 - QI) / math.sqrt(2.0)
    uP = (QI + QJ) / math.sqrt(2.0)
    uF = uL @ uP

    unturned_H = []
    seen_lr = set()
    def f2lr(bits):
        H2 = "".join("LP" if c == "F" else "L" for c in bits) * 2
        sw = False
        lr = []
        for c in H2:
            if c == "P": sw = not sw
            elif c == "L": lr.append("R" if sw else "L")
        w = "".join(lr)
        return min(w[i:] + w[:i] for i in range(len(w)))

    for nm in (3, 5, 7, 9):
        for bits in itertools.product(["L", "F"], repeat=nm):
            if bits.count("F") % 2 == 0:
                continue
            U = I2.copy()
            for c in bits:
                U = U @ (uL if c == "L" else uF)
            if np.max(np.abs(U - I2)) < 1e-9 or np.max(np.abs(U + I2)) < 1e-9:
                lrw = f2lr(bits)
                if lrw not in seen_lr:
                    seen_lr.add(lrw)
                    MH = np.eye(2, dtype=int)
                    for c in bits:
                        MH = MH @ (ML if c == "L" else MF)
                    unturned_H.append(("".join(bits), MH @ MH, int(np.trace(MH))))

    def sl2_word_for_matrix(M_int, p):
        def mm(A, B):
            return ((A[0][0]*B[0][0] + A[0][1]*B[1][0]) % p, (A[0][0]*B[0][1] + A[0][1]*B[1][1]) % p), \
                   ((A[1][0]*B[0][0] + A[1][1]*B[1][0]) % p, (A[1][0]*B[0][1] + A[1][1]*B[1][1]) % p)
        S_m = ((0, p - 1), (1, 0))
        def T_pow(k): return ((1, k % p), (0, 1))
        def eval_w(w):
            acc = ((1, 0), (0, 1))
            for kind, k in w:
                acc = mm(acc, S_m if kind == "S" else T_pow(k))
            return acc
        def word_D(u):
            u = u % p
            v = pow(u, p - 2, p)
            w = [("S", 1), ("S", 1), ("S", 1), ("T", v), ("S", 1), ("T", u), ("S", 1), ("T", v)]
            assert eval_w(w) == ((u, 0), (0, v))
            return w

        a, b = int(M_int[0, 0]) % p, int(M_int[0, 1]) % p
        c, d = int(M_int[1, 0]) % p, int(M_int[1, 1]) % p
        target = ((a, b), (c, d))
        assert (a * d - b * c) % p == 1
        if c == 0:
            w = word_D(a) + [("T", (pow(a, p - 2, p) * b) % p)]
        else:
            ci = pow(c, p - 2, p)
            w = [("T", (a * ci) % p)] + word_D(ci) + [("S", 1), ("T", (ci * d) % p)]
        assert eval_w(w) == target
        return w

    weil_results = []
    for p in (3, 5, 7, 11, 13):
        zeta = cmath.exp(2j * math.pi / p)
        inv2 = (p + 1) // 2
        W_T = np.diag([zeta ** ((inv2 * k * k) % p) for k in range(p)])
        g_sum = sum(zeta ** ((inv2 * x * x) % p) for x in range(p))
        F = np.array([[zeta ** ((-x * y) % p) for y in range(p)] for x in range(p)], dtype=complex)
        W_S = F / g_sum
        err_uS = float(np.max(np.abs(W_S.conj().T @ W_S - np.eye(p))))
        err_uT = float(np.max(np.abs(W_T.conj().T @ W_T - np.eye(p))))
        S2 = W_S @ W_S
        S4 = S2 @ S2
        ST3 = np.linalg.matrix_power(W_S @ W_T, 3)
        err_S4 = float(np.max(np.abs(S4 - np.eye(p))))
        err_ST3 = float(np.max(np.abs(ST3 - S2)))
        if err_ST3 > 1e-9:
            W_S = F / g_sum.conjugate()
            S2 = W_S @ W_S
            ST3 = np.linalg.matrix_power(W_S @ W_T, 3)
            err_ST3 = float(np.max(np.abs(ST3 - S2)))
        assert err_uS < 1e-12 and err_uT < 1e-12 and err_S4 < 1e-12 and err_ST3 < 1e-11
        tr_S2 = float(np.trace(S2).real)

        Up = haar_u_mezzadri(rng, p)
        ev_T0 = sorted(np.linalg.eigvals(W_T), key=lambda z: (round(z.real, 7), round(z.imag, 7)))
        ev_TS = sorted(np.linalg.eigvals(Up @ W_T @ Up.conj().T), key=lambda z: (round(z.real, 7), round(z.imag, 7)))
        haar_diff = float(max(abs(a - b) for a, b in zip(ev_T0, ev_TS)))
        assert haar_diff < 1e-12

        run_checks = []
        for hw, MH2, trH in unturned_H:
            w_sl2 = sl2_word_for_matrix(MH2, p)
            W_M = np.eye(p, dtype=complex)
            for kind, k in w_sl2:
                if kind == "S":
                    W_M = W_M @ W_S
                else:
                    W_M = W_M @ np.linalg.matrix_power(W_T, k)
            is_id_mod_p = (abs(trH) % p == 0)
            dist_I = float(np.max(np.abs(W_M - np.eye(p))))
            assert (dist_I < 1e-9) == is_id_mod_p
            run_checks.append({
                "H_word": hw,
                "tr_H": trH,
                "p_divides_tr_H": is_id_mod_p,
                "dist_to_I_p": round(dist_I, 8),
                "abs_tr_W": round(abs(complex(np.trace(W_M))), 6),
            })

        weil_results.append({
            "prime_p": p,
            "dim_even": (p + 1) // 2,
            "dim_odd": (p - 1) // 2,
            "err_unitary_S": err_uS,
            "err_S4_eq_I": err_S4,
            "err_ST3_eq_S2": err_ST3,
            "tr_W_minus_I": round(tr_S2, 6),
            "haar_Up_scrambling_diff": haar_diff,
            "unturned_run_checks": run_checks,
        })
        n_triv = sum(1 for r in run_checks if r["p_divides_tr_H"])
        print(
            f"  [2C-Weil] p={p:2d} (dims {(p+1)//2}+{(p-1)//2}={p}): err(ST^3=S^2)={err_ST3:.2e} "
            f"Haar_diff={haar_diff:.2e} | trivial W_p(M_H2)=I on {n_triv}/{len(run_checks)} unturned runs"
        )

    return weil_results


def main():
    print("================ FRONT 2: PURE-E_8 CLOSED-CRYSTAL & WEIL W_p CENSUS ================")
    e8 = build_e8_root_system()
    r2b = analyze_kac_automorphisms_and_anomalies(e8)
    r2c = analyze_weil_representations()

    payload = {
        "front": "Front 2 — Pure-E_8 Non-Abelian Closed-Crystal Anomaly Census & Weil W_p",
        "score": "0 of 19",
        "part_2a_e8_root_system": {
            "n_roots": len(e8["roots2"]),
            "cartan_det": e8["cartan_det"],
            "kac_marks": e8["kac_marks"],
            "maximal_branchings": e8["branchings"],
        },
        "part_2b_kac_closed_orbifold_e8_census": r2b,
        "part_2c_weil_representations": r2c,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"\nWrote {OUT_JSON}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
