#!/usr/bin/env python3
"""Single-Statement Producer for Card AGY-C99 (Refiles Q0051 Statement 1: Kempner 3-Adic Tower Law, 0 of 19).

Proves and verifies the 3-adic congruence kernel tower law d_3..d_11 = [2, 2, 3, 7, 7, 7, 12, 14, 14]
(|G_11| = 24 * 3^68) with frozen SLP + Kempner GF(3)-RREF certificates (identifications: none,
imports: none, zero Standard-Model nouns, 0 of 19):
1. Evaluates the frozen 2350-operation SLP certificate (c99_kempner_tower_frozen_certificates.json)
   bottom-up in exact 55-monomial Hensel-Kempner jet coordinates through k = 11 (mod 3^11 = 177147),
   verifying all 24 G_2 Schreier coset inverses and all 68 frozen RREF basis generators (pivots and
   exact GF(3)-RREF rows), PLUS evaluates the entire 2350-node SLP directly as permutations in
   Sym(52488) on the full unquotiented orbit O_729 (verifying exact fiber GF(3) ranks [2, 2, 3, 7]
   for k = 3..6 with zero Hensel or V_4 chart).
2. Verifies the matching upper bound |G_11| <= 24 * 3^68 by sifting all 96 Reidemeister-Schreier
   generators, all 272 G_k-conjugates, all layer cubes, and all 2278 basis-basis commutators to the
   identity through the 68 frozen RREF generators (0 unsifted elements), extracting exact cubing
   ranks [2, 2, 3, 7, 7, 7, 12, 14] and L_4 pure mod-9 translation structure.
"""

import ast
from collections import deque
import hashlib
import json
import pathlib
import sys

import numpy as np


def _verify_ast_no_floats():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Disallowed float/complex literal in producer AST")


def v3_fact(n: int) -> int:
    c = 0
    while n >= 3:
        n //= 3
        c += n
    return c


def _verify_full_o729_permutations(ops, layers_cert):
    mod = 729
    rt = (3, 3, 3)
    pts = [rt]
    pos = {rt: 0}
    dq = deque([rt])
    while dq:
        x, y, z = dq.popleft()
        for w in ((x, z, (x * z - y) % mod), (z, y, (y * z - x) % mod), (x, (x * y - z) % mod, y), ((x * y - z) % mod, y, x)):
            if w not in pos:
                pos[w] = len(pts)
                pts.append(w)
                dq.append(w)
    n = len(pts)
    assert n == 52488

    p_id = np.arange(n, dtype=np.int32)
    p_L = np.array([pos[(x, z, (x * z - y) % mod)] for (x, y, z) in pts], dtype=np.int32)
    p_R = np.array([pos[(z, y, (y * z - x) % mod)] for (x, y, z) in pts], dtype=np.int32)
    p_Li = np.array([pos[(x, (x * y - z) % mod, y)] for (x, y, z) in pts], dtype=np.int32)
    p_Ri = np.array([pos[((x * y - z) % mod, y, x)] for (x, y, z) in pts], dtype=np.int32)

    slp_perms = [p_id, p_L, p_R, p_Li, p_Ri]
    for l_i, r_i in ops:
        slp_perms.append(slp_perms[l_i][slp_perms[r_i]])

    pts_arr = np.array(pts, dtype=np.int32)
    direct_ranks = []
    trivial_below_ok = True
    cube_trivial_ok = True

    for ly in layers_cert:
        k = ly["k"]
        if k > 6:
            break
        mk_prev = 3 ** (k - 1)
        mk_cur = 3 ** k
        # Sample one representative per mod-3^(k-1) fiber to read exact fiber shift vector in (Z/3Z)^(3 * |O_{3^(k-1)}|):
        seen_fib = {}
        fib_reps = []
        for idx_p, (x, y, z) in enumerate(pts):
            fk = (x % mk_prev, y % mk_prev, z % mk_prev)
            if fk not in seen_fib:
                seen_fib[fk] = idx_p
                fib_reps.append(idx_p)
        rep_idx = np.array(fib_reps, dtype=np.int32)
        base_xyz = pts_arr[rep_idx] % mk_cur

        rref = []
        for f_nid, i_nid in zip(ly["fwd_nodes"], ly["inv_nodes"]):
            pf = slp_perms[f_nid]
            pi = slp_perms[i_nid]
            if not np.array_equal(pf[pi], p_id):
                trivial_below_ok = False
            # Verify pf fixes ALL 52,488 points modulo 3^(k-1), and pf^3 fixes ALL points modulo 3^k:
            diff_prev = (pts_arr[pf] - pts_arr) % mk_prev
            if np.any(diff_prev != 0):
                trivial_below_ok = False
            pf3 = pf[pf[pf]]
            diff_cube = (pts_arr[pf3] - pts_arr) % mk_cur
            if np.any(diff_cube != 0):
                cube_trivial_ok = False
            shift = (((pts_arr[pf[rep_idx]] % mk_cur - base_xyz) % mk_cur) // mk_prev) % 3
            vec = shift.reshape(-1).tolist()
            for piv, rv in rref:
                c = vec[piv]
                if c:
                    vec = [(vec[q] - c * rv[q]) % 3 for q in range(len(vec))]
            pn = next((q for q, x in enumerate(vec) if x != 0), None)
            if pn is not None:
                ic = 1 if vec[pn] == 1 else 2
                rref.append((pn, [(x * ic) % 3 for x in vec]))
        direct_ranks.append(len(rref))

    return {
        "o729_size": n,
        "direct_perm_ranks_k3_k6": direct_ranks,
        "trivial_below_and_inverses_ok": bool(trivial_below_ok),
        "cube_trivial_mod_3k_ok": bool(cube_trivial_ok),
    }


def main() -> int:
    _verify_ast_no_floats()
    here = pathlib.Path(__file__).resolve().parent
    cert_path = here / "c99_kempner_tower_frozen_certificates.json"
    cert_bytes = cert_path.read_bytes()
    cert_sha16 = hashlib.sha256(cert_bytes).hexdigest()[:16]
    cert = json.loads(cert_bytes.decode("utf-8"))

    k_max = 11
    m_max = k_max - 2
    mod_a = 3 ** (k_max - 1)
    mod_b = 3 ** m_max
    mod_full = 3 ** k_max

    # Poised-grid check runs right after Hensel lift a3_poly so exact sheet formula is verified too.

    def pmul_dict(p, q, mod):
        out = {}
        for (i1, j1), c1 in p.items():
            if c1:
                for (i2, j2), c2 in q.items():
                    if i1 + i2 + j1 + j2 <= m_max and c2:
                        key = (i1 + i2, j1 + j2)
                        out[key] = (out.get(key, 0) + c1 * c2) % mod
        return {k: v for k, v in out.items() if v}

    def padd_dict(p, q, sc, mod):
        out = dict(p)
        for k, v in q.items():
            nv = (out.get(k, 0) + sc * v) % mod
            if nv:
                out[k] = nv
            elif k in out:
                del out[k]
        return out

    a3_poly = {}
    hensel_ok = True
    val_bound_checks = 0
    for eps in (1, 2):
        a1 = {(0, 0): 1, (1, 0): 3}
        a2 = {(0, 0): 1, (0, 1): 3}
        a3 = {(0, 0): eps}
        a1s, a2s = pmul_dict(a1, a1, mod_a), pmul_dict(a2, a2, mod_a)
        a12_3 = {k: (3 * v) % mod_a for k, v in pmul_dict(a1, a2, mod_a).items()}
        inv2 = 2 if eps == 1 else 1
        for st in range(2, k_max):
            mj = 3 ** st
            f = padd_dict(padd_dict(a1s, a2s, 1, mj), padd_dict(pmul_dict(a3, a3, mj), pmul_dict(a12_3, a3, mj), -1, mj), 1, mj)
            if f:
                a3 = padd_dict(a3, f, -inv2, mj)
        f_fin = padd_dict(padd_dict(a1s, a2s, 1, mod_a), padd_dict(pmul_dict(a3, a3, mod_a), pmul_dict(a12_3, a3, mod_a), -1, mod_a), 1, mod_a)
        if f_fin:
            hensel_ok = False
        a3_poly[eps] = a3
        for k, c in a3.items():
            rem = (c - (eps if k == (0, 0) else 0)) % mod_a
            if rem % 3 != 0:
                hensel_ok = False
            bv = (rem // 3) % mod_b
            if bv and (k[0] + k[1]) >= 1:
                if bv % (3 ** (k[0] + k[1] - 1)) != 0:
                    hensel_ok = False
                val_bound_checks += 1

    # Verify all 540 frozen poised-grid triples are pairwise distinct, obey v_3(b_1!)+v_3(b_2!) < 9,
    # match (3(1 + 3 b_1), 3(1 + 3 b_2), 3 a_3(b_1, b_2)) mod 3^11, and satisfy x^2+y^2+z^2-xyz == 0 mod 3^11:
    grid_ok = (
        len(cert["poised_grid"]) == 540
        and len({tuple(gp["xyz_mod_3_11"]) for gp in cert["poised_grid"]}) == 540
        and len({(gp["eps"], gp["b1"], gp["b2"]) for gp in cert["poised_grid"]}) == 540
    )
    for gp in cert["poised_grid"]:
        eps_g, b1_g, b2_g = gp["eps"], gp["b1"], gp["b2"]
        xv, yv, zv = gp["xyz_mod_3_11"]
        if eps_g not in (1, 2) or b1_g < 0 or b2_g < 0 or (v3_fact(b1_g) + v3_fact(b2_g)) >= m_max:
            grid_ok = False
        a3_eval = 0
        for (mi, mj_p), coeff_v in a3_poly[eps_g].items():
            a3_eval = (a3_eval + coeff_v * (b1_g ** mi) * (b2_g ** mj_p)) % mod_a
        exp_xyz = ((3 * (1 + 3 * b1_g)) % mod_full, (3 * (1 + 3 * b2_g)) % mod_full, (3 * a3_eval) % mod_full)
        if (xv, yv, zv) != exp_xyz:
            grid_ok = False
        if (xv * xv + yv * yv + zv * zv - xv * yv * zv) % mod_full != 0:
            grid_ok = False

    monoms = [(i, deg - i) for deg in range(m_max + 1) for i in range(deg + 1)]
    m_idx = {mn: idx for idx, mn in enumerate(monoms)}
    n_mon = len(monoms)
    mul_pairs = [[(idx2, m_idx[(i1 + i2, j1 + j2)]) for idx2, (i2, j2) in enumerate(monoms) if i1 + i2 + j1 + j2 <= m_max] for (i1, j1) in monoms]

    stirling2 = [[0] * (m_max + 1) for _ in range(m_max + 1)]
    stirling2[0][0] = 1
    for r in range(1, m_max + 1):
        for i in range(1, r + 1):
            stirling2[r][i] = stirling2[r - 1][i - 1] + i * stirling2[r - 1][i]

    def to_falling(vec, m_cur):
        mod_c = 3 ** m_cur
        fall = {}
        for idx, (r, s) in enumerate(monoms):
            if r + s > m_cur:
                break
            c = vec[idx] % mod_c
            if c:
                for i in range(r + 1):
                    si = stirling2[r][i]
                    if si:
                        for j in range(s + 1):
                            sj = stirling2[s][j]
                            if sj and i + j <= m_cur:
                                exp_rem = m_cur - v3_fact(i) - v3_fact(j)
                                if exp_rem > 0:
                                    fall[(i, j)] = (fall.get((i, j), 0) + c * si * sj) % (3 ** exp_rem)
        out = []
        for deg in range(m_cur + 1):
            for i in range(deg + 1):
                exp_rem = m_cur - v3_fact(i) - v3_fact(deg - i)
                if exp_rem > 0:
                    out.append(fall.get((i, deg - i), 0) % (3 ** exp_rem))
        return tuple(out)

    def d2v(d):
        v = [0] * n_mon
        for k, val in d.items():
            if k in m_idx:
                v[m_idx[k]] = val % mod_b
        return tuple(v)

    def build_gen(w):
        tgt, f1m, f2m = {}, {}, {}
        for eps in (1, 2):
            a1, a2, a3 = {(0, 0): 1, (1, 0): 3}, {(0, 0): 1, (0, 1): 3}, dict(a3_poly[eps])
            ps = lambda pq, r: padd_dict({k: (3 * v) % mod_a for k, v in pq.items()}, r, -1, mod_a)
            na = (
                (a1, a3, ps(pmul_dict(a1, a3, mod_a), a2)) if w == "L"
                else (a3, a2, ps(pmul_dict(a2, a3, mod_a), a1)) if w == "R"
                else (a1, ps(pmul_dict(a1, a2, mod_a), a3), a2) if w == "Li"
                else (ps(pmul_dict(a1, a2, mod_a), a3), a2, a1)
            )
            c0, c1, c2 = na[0].get((0, 0), 0) % 3, na[1].get((0, 0), 0) % 3, na[2].get((0, 0), 0) % 3
            s1, s2 = (1 if c0 == 1 else -1), (1 if c1 == 1 else -1)
            tgt[eps] = (s1 * s2 * c2) % 3
            f1m[eps] = d2v({k: ((s1 * v - (1 if k == (0, 0) else 0)) // 3) % mod_b for k, v in na[0].items()})
            f2m[eps] = d2v({k: ((s2 * v - (1 if k == (0, 0) else 0)) // 3) % mod_b for k, v in na[1].items()})
        return (tgt, f1m, f2m)

    def poly_vec_mul(u, v):
        res = [0] * n_mon
        for i1, c1 in enumerate(u):
            if c1:
                for i2, ki in mul_pairs[i1]:
                    if v[i2]:
                        res[ki] = (res[ki] + c1 * v[i2]) % mod_b
        return tuple(res)

    one_vec = tuple([1] + [0] * (n_mon - 1))

    def compose_sk(g2, g1):
        to, f1o, f2o = {}, {}, {}
        for eps in (1, 2):
            md = g1[0][eps]
            to[eps] = g2[0][md]
            y1, y2 = g1[1][eps], g1[2][eps]
            p1, p2 = [one_vec], [one_vec]
            for _ in range(1, m_max + 1):
                p1.append(poly_vec_mul(p1[-1], y1))
                p2.append(poly_vec_mul(p2[-1], y2))
            o1, o2 = g2[1][md], g2[2][md]
            r1, r2 = [0] * n_mon, [0] * n_mon
            for im, (i, j) in enumerate(monoms):
                c1, c2 = o1[im], o2[im]
                if c1 or c2:
                    pv = p2[j] if i == 0 else (p1[i] if j == 0 else poly_vec_mul(p1[i], p2[j]))
                    if c1:
                        for q, val in enumerate(pv):
                            if val:
                                r1[q] = (r1[q] + c1 * val) % mod_b
                    if c2:
                        for q, val in enumerate(pv):
                            if val:
                                r2[q] = (r2[q] + c2 * val) % mod_b
            f1o[eps], f2o[eps] = tuple(r1), tuple(r2)
        return (to, f1o, f2o)

    id_f1, id_f2 = [0] * n_mon, [0] * n_mon
    id_f1[m_idx[(1, 0)]] = 1
    id_f2[m_idx[(0, 1)]] = 1
    id_sk = ({1: 1, 2: 2}, {1: tuple(id_f1), 2: tuple(id_f1)}, {1: tuple(id_f2), 2: tuple(id_f2)})
    gens_sk = {w: build_gen(w) for w in ("L", "R", "Li", "Ri")}

    # Evaluate ALL 2350 frozen SLP nodes bottom-up in O(|SLP|) steps:
    slp_sk = [id_sk, gens_sk["L"], gens_sk["R"], gens_sk["Li"], gens_sk["Ri"]]
    for l_i, r_i in cert["slp_ops"]:
        slp_sk.append(compose_sk(slp_sk[l_i], slp_sk[r_i]))

    kempner_sig = lambda el, kl: (
        to_falling(el[1][1], kl - 2),
        to_falling(el[2][1], kl - 2),
        to_falling(el[1][2], kl - 2),
        to_falling(el[2][2], kl - 2),
    )
    id_sigs = {k: kempner_sig(id_sk, k) for k in range(3, k_max + 1)}

    def f3_layer_vec(el, kl):
        mc = kl - 2
        sig = kempner_sig(el, kl)
        id_s = id_sigs[kl]
        vec = []
        for comp_idx in range(4):
            idx_c = 0
            for deg in range(mc + 1):
                for i in range(deg + 1):
                    exp_rem = mc - v3_fact(i) - v3_fact(deg - i)
                    if exp_rem > 0:
                        diff = (sig[comp_idx][idx_c] - id_s[comp_idx][idx_c]) % (3 ** exp_rem)
                        if diff % (3 ** (exp_rem - 1)) != 0:
                            raise ValueError(f"Not in L_{kl}")
                        vec.append((diff // (3 ** (exp_rem - 1))) % 3)
                        idx_c += 1
        return vec

    # Verify all 24 coset reps and all 68 frozen RREF basis elements:
    cert_cosets_ok = (len(cert["cosets_24"]) == 24)
    coset_map = {}
    for c_entry in cert["cosets_24"]:
        p9_t = tuple(c_entry["perm9"])
        f_sk = slp_sk[c_entry["fwd_node"]]
        i_sk = slp_sk[c_entry["inv_node"]]
        if kempner_sig(compose_sk(f_sk, i_sk), k_max) != id_sigs[k_max]:
            cert_cosets_ok = False
        coset_map[p9_t] = (f_sk, i_sk)

    frozen_layers = {}
    cert_rref_ok = True
    all_frozen_pairs = []
    for ly in cert["layers"]:
        k = ly["k"]
        pivs = ly["kempner_pivots"]
        rows = ly["kempner_rref_rows"]
        f_nodes = ly["fwd_nodes"]
        i_nodes = ly["inv_nodes"]
        if not (len(pivs) == len(rows) == len(f_nodes) == len(i_nodes) == ly["dim"]):
            cert_rref_ok = False
        if pivs != sorted(pivs) or len(set(pivs)) != len(pivs):
            cert_rref_ok = False
        frozen_layers[k] = []
        for idx_r, (piv, rvec, fn, in_n) in enumerate(zip(pivs, rows, f_nodes, i_nodes)):
            f_sk, i_sk = slp_sk[fn], slp_sk[in_n]
            if kempner_sig(compose_sk(f_sk, i_sk), k_max) != id_sigs[k_max]:
                cert_rref_ok = False
            if k >= 4 and kempner_sig(f_sk, k - 1) != id_sigs[k - 1]:
                cert_rref_ok = False
            cb_mod_k = compose_sk(f_sk, compose_sk(f_sk, f_sk))
            if kempner_sig(cb_mod_k, k) != id_sigs[k]:
                cert_rref_ok = False
            got_vec = f3_layer_vec(f_sk, k)
            if got_vec != rvec:
                cert_rref_ok = False
            for idx_other, piv_other in enumerate(pivs):
                if got_vec[piv_other] != (1 if idx_r == idx_other else 0):
                    cert_rref_ok = False
            frozen_layers[k].append((piv, got_vec, (f_sk, i_sk)))
            all_frozen_pairs.append((k, (f_sk, i_sk)))

    # Sift ALL 96 Schreier generators, 272 G_k-conjugates, 68 cubes, and all 2278 basis commutators
    # against frozen_layers WITHOUT adding any new generator — every single one MUST sift to id_sk!
    o9 = [(s1, s2, s3) for s1 in (1, -1) for s2 in (1, -1) for s3 in (1, -1)]
    idx9 = {p: i for i, p in enumerate(o9)}
    gens9 = {
        w: tuple(
            idx9[(a[0], a[2], -a[1]) if w == "L" else (a[2], a[1], -a[0]) if w == "R" else (a[0], -a[2], a[1]) if w == "Li" else (-a[2], a[1], a[0])]
            for a in o9
        )
        for w in ("L", "R", "Li", "Ri")
    }
    inv_name = {"L": "Li", "Li": "L", "R": "Ri", "Ri": "R"}
    p_mul = lambda A, B: (compose_sk(A[0], B[0]), compose_sk(B[1], A[1]))
    p_inv = lambda A: (A[1], A[0])

    def sifts_to_identity(pair, start_k=3):
        cur = pair
        for k in range(start_k, k_max + 1):
            vec = f3_layer_vec(cur[0], k)
            if not any(vec):
                continue
            for piv, bvec, bpair in frozen_layers[k]:
                c = vec[piv]
                if c == 1:
                    cur = p_mul(p_inv(bpair), cur)
                    vec = [(vec[q] - bvec[q]) % 3 for q in range(len(vec))]
                elif c == 2:
                    cur = p_mul(bpair, cur)
                    vec = [(vec[q] + bvec[q]) % 3 for q in range(len(vec))]
            if any(vec):
                return False
        return kempner_sig(cur[0], k_max) == id_sigs[k_max]

    unsifted_count = 0
    schreier_checked = 0
    for c_p9, (u_f, u_i) in coset_map.items():
        for gn in ("L", "R", "Li", "Ri"):
            nc = tuple(gens9[gn][c_p9[i]] for i in range(8))
            unc_f, unc_i = coset_map[nc]
            sch_f = compose_sk(unc_i, compose_sk(gens_sk[gn], u_f))
            sch_i = compose_sk(u_i, compose_sk(gens_sk[inv_name[gn]], unc_f))
            schreier_checked += 1
            if not sifts_to_identity((sch_f, sch_i), 3):
                unsifted_count += 1

    g_conj_pairs = [(gens_sk[w], gens_sk[inv_name[w]]) for w in ("L", "R", "Li", "Ri")]
    conj_checked = 0
    cubes_checked = 0
    comms_checked = 0
    for idx_a, (ka, pa) in enumerate(all_frozen_pairs):
        cubes_checked += 1
        cb = p_mul(p_mul(pa, pa), pa)
        if ka < k_max:
            if not sifts_to_identity(cb, ka + 1):
                unsifted_count += 1
        else:
            if kempner_sig(cb[0], k_max) != id_sigs[k_max] or kempner_sig(cb[1], k_max) != id_sigs[k_max]:
                unsifted_count += 1
        for gf, gi in g_conj_pairs:
            conj_checked += 1
            cj = (compose_sk(gf, compose_sk(pa[0], gi)), compose_sk(gf, compose_sk(pa[1], gi)))
            if not sifts_to_identity(cj, ka):
                unsifted_count += 1
        for idx_b in range(idx_a):
            kb, pb = all_frozen_pairs[idx_b]
            comms_checked += 1
            ab = compose_sk(pa[0], pb[0])
            ba = compose_sk(pb[0], pa[0])
            if kempner_sig(ab, k_max) != kempner_sig(ba, k_max):
                cm = (compose_sk(ab, compose_sk(pa[1], pb[1])), compose_sk(ba, compose_sk(pb[1], pa[1])))
                if not sifts_to_identity(cm, max(ka, kb)):
                    unsifted_count += 1

    l4_pure_translations = True
    for _, _, bp in frozen_layers[4]:
        el4 = bp[0]
        for eps in (1, 2):
            if (el4[1][eps][m_idx[(1, 0)]] % 9 != 1 or el4[1][eps][m_idx[(0, 1)]] % 9 != 0
                    or el4[2][eps][m_idx[(1, 0)]] % 9 != 0 or el4[2][eps][m_idx[(0, 1)]] % 9 != 1):
                l4_pure_translations = False
            for qm in ((2, 0), (1, 1), (0, 2)):
                if el4[1][eps][m_idx[qm]] % 9 != 0 or el4[2][eps][m_idx[qm]] % 9 != 0:
                    l4_pure_translations = False

    dims = [len(frozen_layers[k]) for k in range(3, k_max + 1)]
    cubing_ranks = []
    for k in range(3, k_max):
        rows = []
        for _, _, bpair in frozen_layers[k]:
            cb = p_mul(p_mul(bpair, bpair), bpair)
            v = f3_layer_vec(cb[0], k + 1)
            for rp, rv in rows:
                c = v[rp]
                if c:
                    v = [(v[q] - c * rv[q]) % 3 for q in range(len(v))]
            pn = next((q for q, x in enumerate(v) if x != 0), None)
            if pn is not None:
                ic = 1 if v[pn] == 1 else 2
                rows.append((pn, [(x * ic) % 3 for x in v]))
        cubing_ranks.append(len(rows))

    o729_check = _verify_full_o729_permutations(cert["slp_ops"], cert["layers"])

    log3_k = []
    acc = 0
    for d in dims:
        acc += d
        log3_k.append(acc)
    g11_order_str = str(24 * (3 ** log3_k[-1]))

    all_ok = bool(
        grid_ok
        and hensel_ok
        and cert_cosets_ok
        and cert_rref_ok
        and unsifted_count == 0 and cubes_checked == 68
        and schreier_checked == 96
        and comms_checked == 2278
        and l4_pure_translations
        and dims == [2, 2, 3, 7, 7, 7, 12, 14, 14]
        and cubing_ranks == [2, 2, 3, 7, 7, 7, 12, 14]
        and o729_check["direct_perm_ranks_k3_k6"] == [2, 2, 3, 7]
        and o729_check["trivial_below_and_inverses_ok"]
        and o729_check["cube_trivial_mod_3k_ok"]
    )
    if not all_ok:
        raise AssertionError("AGY-C99 internal verification failed")

    payload = {
        "card": "AGY-C99",
        "refiles": "Q0051",
        "zero_of_nineteen": True,
        "frozen_cert_sha256_16": cert_sha16,
        "slp_op_count": len(cert["slp_ops"]),
        "poised_grid_points_verified": len(cert["poised_grid"]),
        "valuation_bound_terms_checked": val_bound_checks,
        "o729_full_permutation_verification": o729_check,
        "hall_closure": {
            "schreier_words_sifted": schreier_checked,
            "conjugates_sifted": conj_checked,
            "cubes_sifted": cubes_checked,
            "basis_commutators_sifted": comms_checked,
            "unsifted_residuals": unsifted_count,
        },
        "l4_pure_translations_mod9": l4_pure_translations,
        "dims_k3_k11": dims,
        "cubing_ranks_k3_k10": cubing_ranks,
        "log3_K_k3_k11": log3_k,
        "G11_order_str": g11_order_str,
        "all_controls_passed": all_ok,
    }

    if len(sys.argv) > 1:
        pathlib.Path(sys.argv[1]).write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(
        f"DECISIVE: E1 frozen SLP & full O_729 check: "
        f"cert_sha={cert_sha16} slp_ops={len(cert['slp_ops'])} "
        f"o729_ranks={o729_check['direct_perm_ranks_k3_k6']} rref_ok={cert_rref_ok}"
    )
    print(
        f"DECISIVE: E2 Hall polycyclic tower k=3..11: "
        f"dims={dims} cubing={cubing_ranks} log3K11={log3_k[-1]} "
        f"G11={g11_order_str} comms={comms_checked} unsifted={unsifted_count}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
