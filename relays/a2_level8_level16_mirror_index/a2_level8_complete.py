#!/usr/bin/env python3
"""Complete Exact Clifford-Theory Irrep & Mirror-Index Census at Level 8 (|H_8| = 20,480).

Independently constructs ALL irreducible representations of H_8 = <a, b0> mod 8
(verifying sum d_i^2 == 20,480 exactly!), finds all mirror-invariant bundles of 2T x H_8,
and computes the exact cusp-sign sum S and protected-wave lower bound |S|/2 across every
open bundle (n_zero == 0). Pure group theory, zero solver, 0 of 19.
"""
import cmath
import math
import os
import sys
import time
from collections import Counter
from itertools import product
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "a2_w1_dirac_derivations"))
sys.path.insert(0, os.path.join(HERE, "..", "m107_mirrors_index_audit"))
import a2_w1_b2041 as B
import m107_solver_check as M


def build_all_h8_irreps():
    """Construct ALL irreps of H_8 (|H_8| = 20,480) via Clifford theory on K_{4->8} (order 64)."""
    a_g = ((1, 0), (1, 0), (0, 0), (1, 0))
    b_g = ((1, 0), (0, 0), (1, 1), (1, 0))
    id8 = ((1, 0), (0, 0), (0, 0), (1, 0))
    mul8 = lambda X, Y: B.mat_mul_mod(X, Y, 8)
    inv8 = lambda X: B.mat_inv_mod(X, 8)
    ai_g, bi_g = inv8(a_g), inv8(b_g)

    seen = {id8: 0}
    elems = [id8]
    for x in elems:
        for g in (a_g, b_g, ai_g, bi_g):
            y = mul8(x, g)
            if y not in seen:
                seen[y] = len(elems)
                elems.append(y)
    assert len(elems) == 20480

    K = [x for x in elems if all(x[i][0] % 4 == id8[i][0] and x[i][1] % 4 == id8[i][1] for i in range(4))]
    assert len(K) == 64

    def bits(x):
        return (((x[0][0] - 1) // 4) % 2, (x[0][1] // 4) % 2,
                (x[1][0] // 4) % 2, (x[1][1] // 4) % 2,
                (x[2][0] // 4) % 2, (x[2][1] // 4) % 2)

    K_bits = [bits(x) for x in K]
    basis_idx = [K_bits.index(tuple(1 if j == i else 0 for j in range(6))) for i in range(6)]
    pAi = [K_bits.index(bits(mul8(mul8(ai_g, x), a_g))) for x in K]
    pBi = [K_bits.index(bits(mul8(mul8(bi_g, x), b_g))) for x in K]
    MA = [[K_bits[pAi[basis_idx[j]]][i] for j in range(6)] for i in range(6)]
    MB = [[K_bits[pBi[basis_idx[j]]][i] for j in range(6)] for i in range(6)]

    def dual_act(Mat, v):
        return tuple(sum(Mat[i][j] * v[i] for i in range(6)) % 2 for j in range(6))

    unvis = set(product([0, 1], repeat=6))
    orbits = []
    while unvis:
        v0 = min(unvis)
        orb = {v0}
        qq = [v0]
        for v in qq:
            for Mat in (MA, MB):
                u = dual_act(Mat, v)
                if u not in orb:
                    orb.add(u)
                    qq.append(u)
        unvis -= orb
        orbits.append(sorted(orb))

    all_irreps = []  # (tag, level_flag, ra, rb)

    # 1. Trivial orbit -> H_4 (order 320)
    a4 = ((1, 0), (1, 0), (0, 0), (1, 0))
    b4 = ((1, 0), (0, 0), (1, 1), (1, 0))
    id4 = ((1, 0), (0, 0), (0, 0), (1, 0))
    e4, s4, m4, i4 = B.build_group(
        [a4, b4, B.mat_inv_mod(a4, 4), B.mat_inv_mod(b4, 4)],
        lambda X, Y: B.mat_mul_mod(X, Y, 4), id4
    )
    h4_irreps = M.fast_decompose_irreps(len(e4), m4, i4, seed=2041)
    for j, rho in enumerate(h4_irreps):
        all_irreps.append((f"H4[{j}]", 4, rho[s4[a4]], rho[s4[b4]]))

    # 2. Non-trivial orbits (3 of size 1, 12 of size 5)
    for o_idx, orb in enumerate(orbits):
        v0 = orb[0]
        if sum(v0) == 0:
            continue
        ker_v0 = [x for x, b in zip(K, K_bits) if (sum(v0[i] * b[i] for i in range(6)) % 2) == 0]
        z_k = next(x for x, b in zip(K, K_bits) if (sum(v0[i] * b[i] for i in range(6)) % 2) == 1)
        rep_cache = {}
        def canon(x):
            if x not in rep_cache:
                coset = [mul8(x, k) for k in ker_v0]
                r = min(coset)
                for c in coset:
                    rep_cache[c] = r
            return rep_cache[x]

        if len(orb) == 1:
            c_id, c_a, c_b, c_ai, c_bi = canon(id8), canon(a_g), canon(b_g), canon(ai_g), canon(bi_g)
            qe, qs, qm, qi = B.build_group([c_a, c_b, c_ai, c_bi], lambda X, Y: canon(mul8(X, Y)), c_id)
            assert len(qe) == 640
            idx_zk = qs[canon(z_k)]
            q_irreps = M.fast_decompose_irreps(len(qe), qm, qi, seed=800 + o_idx)
            for j, rho in enumerate(q_irreps):
                d = rho.shape[1]
                if np.max(np.abs(rho[idx_zk] + np.eye(d))) < 1e-6:
                    all_irreps.append((f"H8s1_{o_idx}_{j}", 8, rho[qs[c_a]], rho[qs[c_b]]))
        else:
            assert len(orb) == 5
            reps = {v0: id8}
            qq = [v0]
            while qq:
                vc = qq.pop(0)
                tc = reps[vc]
                for Mat, g in ((MA, a_g), (MB, b_g)):
                    vn = dual_act(Mat, vc)
                    if vn not in reps:
                        reps[vn] = mul8(g, tc)
                        qq.append(vn)
            rep_list = [reps[v] for v in orb]
            rep_inv = [inv8(t) for t in rep_list]
            schreier = []
            for i, vi in enumerate(orb):
                for Mat, g in ((MA, a_g), (MB, b_g)):
                    j = orb.index(dual_act(Mat, vi))
                    schreier.append(mul8(rep_inv[j], mul8(g, rep_list[i])))
            c_id = canon(id8)
            c_gens = list({canon(g) for g in schreier} | {canon(inv8(g)) for g in schreier})
            qe, qs, qm, qi = B.build_group(c_gens, lambda X, Y: canon(mul8(X, Y)), c_id)
            assert len(qe) == 128
            idx_zk = qs[canon(z_k)]
            q_irreps = M.fast_decompose_irreps(len(qe), qm, qi, seed=900 + o_idx)
            for r_idx, qrho in enumerate(q_irreps):
                dq = qrho.shape[1]
                if np.max(np.abs(qrho[idx_zk] + np.eye(dq))) > 1e-6:
                    continue
                D_ind = 5 * dq
                def ind_mat(g, Mat):
                    mat = np.zeros((D_ind, D_ind), dtype=np.complex128)
                    for i, vi in enumerate(orb):
                        j = orb.index(dual_act(Mat, vi))
                        s_el = mul8(rep_inv[j], mul8(g, rep_list[i]))
                        mat[j*dq:(j+1)*dq, i*dq:(i+1)*dq] = qrho[qs[canon(s_el)]]
                    return mat
                ra = ind_mat(a_g, MA)
                rb = ind_mat(b_g, MB)
                # Verify Riley relation
                w2 = ra @ rb.conj().T @ ra.conj().T @ rb
                assert np.max(np.abs(w2 @ ra - rb @ w2)) < 1e-10
                all_irreps.append((f"H8s5_{o_idx}_{r_idx}", 8, ra, rb))

    sum_d2 = sum(ra.shape[0] ** 2 for _, _, ra, _ in all_irreps)
    assert sum_d2 == 20480, f"Completeness failed: sum d^2 = {sum_d2} != 20480"
    return all_irreps


def main():
    t0 = time.time()
    print("=" * 80)
    print("COMPLETE EXACT LEVEL-8 IRREP & MIRROR-INDEX CENSUS (|H_8| = 20,480)")
    print("=" * 80)

    # Build 2T (7 irreps)
    a3, b3 = (1, 1, 0, 1), (1, 0, 2, 1)
    e2t, s2t, m2t, i2t = B.build_group([a3, b3, B.mat_inv_3(a3), B.mat_inv_3(b3)], B.mat_mul_3, (1, 0, 0, 1))
    irreps_2t = M.fast_decompose_irreps(len(e2t), m2t, i2t, seed=2041)
    ia2t, ib2t = s2t[a3], s2t[b3]
    t2_labels = []
    for r in irreps_2t:
        d = r.shape[1]
        tr_a = np.trace(r[ia2t])
        if d == 1:
            lbl = "1" if abs(tr_a - 1) < 1e-6 else ("1'" if tr_a.imag > 0 else "1''")
        elif d == 2:
            lbl = "2" if abs(tr_a + 1) < 1e-6 else ("2'" if tr_a.imag < 0 else "2''")
        else:
            lbl = "3"
        t2_labels.append(lbl)
    mir_2t = [(t2_labels[i], r[ia2t], r[ib2t], M.find_mirror_X(r[ia2t], r[ib2t])) for i, r in enumerate(irreps_2t)]

    # Build ALL H_8 irreps
    h8_all = build_all_h8_irreps()
    dim_counts = Counter(ra.shape[0] for _, _, ra, _ in h8_all)
    print(f"Total H_8 irreps: {len(h8_all)} (sum d^2 = {sum(ra.shape[0]**2 for _,_,ra,_ in h8_all)} == 20480)")
    print(f"H_8 dimension spectrum: {dict(sorted(dim_counts.items()))}")

    mir_h8 = []
    for tag, lvl, ra, rb in h8_all:
        X = M.find_mirror_X(ra, rb)
        if X is not None:
            mir_h8.append((tag, lvl, ra, rb, X))
    print(f"Mirror-invariant H_8 irreps: {len(mir_h8)}/{len(h8_all)} (dims: {dict(sorted(Counter(x[2].shape[0] for x in mir_h8).items()))})")
    print(f"Total mirror-invariant bundles in 2T x H_8: {len(mir_2t)} x {len(mir_h8)} = {len(mir_2t)*len(mir_h8)}")

    # Compute cusp_signs S and n_zero for ALL mirror-invariant bundles
    open_bundles = []
    wall_bundles = []
    for lbl2, a2, b2, X2 in mir_2t:
        for tag, lvl, a8, b8, X8 in mir_h8:
            ra = np.kron(a2, a8)
            rb = np.kron(b2, b8)
            X = np.kron(X2, X8)
            S, n_lines, n_zero = M.cusp_signs_and_zeros(ra, rb, X)
            rec = (lbl2, tag, lvl, ra.shape[0], S, n_lines, n_zero)
            if n_zero > 0:
                wall_bundles.append(rec)
            else:
                open_bundles.append(rec)

    prot = [r for r in open_bundles if r[4] != 0]
    prot_l4 = [r for r in prot if r[2] == 4]
    prot_l8 = [r for r in prot if r[2] == 8]
    print(f"\nOpen bundles (n_zero == 0): {len(open_bundles)} | Wall bundles (n_zero > 0): {len(wall_bundles)}")
    print(f"Protected bundles (S != 0): {len(prot)} total ({len(prot_l4)} from L<=4, {len(prot_l8)} NEW at L=8)")
    print(f"Total protected zero modes sum(|S|/2): {sum(abs(r[4])//2 for r in prot)} "
          f"({sum(abs(r[4])//2 for r in prot_l4)} from L<=4, {sum(abs(r[4])//2 for r in prot_l8)} NEW at L=8)")
    print(f"By 2T family (all L<=8): {dict(sorted(Counter(r[0] for r in prot).items()))}")
    print(f"By H_8 dim (all L<=8):   {dict(sorted(Counter(r[3]//(1 if r[0].startswith('1') else (2 if r[0].startswith('2') else 3)) for r in prot).items()))}")
    print(f"Distribution of |S|/2:   {dict(sorted(Counter(abs(r[4])//2 for r in prot).items()))}")
    print(f"Elapsed: {time.time() - t0:.2f}s")


if __name__ == "__main__":
    main()
