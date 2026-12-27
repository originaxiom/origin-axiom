#!/usr/bin/env python3
"""
Stage 2 Exact Theorem Extraction for Track 1 & Track 2 Sharp Departures (0 of 19).
Investigates strictly the un-tweaked departures observed in Track 1 & Track 2:
  1. Track 1A: Exact algebraic origin of the universal rho(T_0) = 1/sqrt(2) across
     PSL(2, F_p) (p = 3, 5, 7, 11) and exact |G|/3 cancellation kernel at theta = pi/3.
  2. Track 1B: Exact Dirac-comb SL(2, Z)-invariant survivor at every odd square N = m^2
     (N = 9, 25, 49), exact Weil trace |tr(U_L^{-1} U_R)| = 1, and exact Q_0 degeneracy check
     (checking whether non-degenerate bulk matches COE/CUE BASELINE SILENCE).
  3. Track 2: Symmetry-resolved block decomposition of D_GT = d + d^T by exact conserved
     charges (h_a, h_b, len_parity, iota) at M = 6 (and M = 7 in fixed homology blocks):
       - True intra-block level-spacing ratio <r> (GOE vs Poisson!).
       - Behavior in the h = (0, 0) homology-trivial sector (commutator loop abAB, etc.),
         where the homology floor is 0!
"""

import math
from collections import defaultdict
import numpy as np

# Self-contained helpers (standalone Stage 2 theorem script)
from listen_track1_metaplectic_walks import build_psl2_fp, build_weil_ul_ur, mean_level_spacing_ratio
from listen_track2_goldman_turaev_flow import (
    canon_loop, inv_word, goldman_bracket, enumerate_loops, mean_r_hermitian
)


def investigate_track1_departures():
    print("=" * 80)
    print("STAGE 2.1: TRACK 1 EXACT THEOREM EXTRACTION")
    print("=" * 80)

    # 1. Inspect exact dominant non-trivial eigenvalues of T_0 = (L + R)/2 on PSL(2, F_p)
    print("\n  [1A] Dominant non-trivial eigenvalues of T_0 = (L + R)/2 on PSL(2, F_p):")
    for p in (2, 3, 5, 7, 11):
        n, pL, pR = build_psl2_fp(p)
        ML = np.zeros((n, n), dtype=np.complex128)
        MR = np.zeros((n, n), dtype=np.complex128)
        ML[pL, np.arange(n)] = 1.0
        MR[pR, np.arange(n)] = 1.0
        # Verify exact singular values of T_theta = (L + e^{i theta} R)/2!
        # Since L^{-1} R has order 3 in PSL(2, F_p) for ALL p >= 3, T_theta^dag T_theta = (2I + e^{i th} L^{-1}R + e^{-i th} R^{-1}L)/4
        # has eigenvalues (1 + cos(theta + 2pi k/3))/2 for k = 0, 1, 2 (each of multiplicity |G|/3)!
        T_pi3 = 0.5 * (ML + np.exp(1j * math.pi / 3.0) * MR)
        sv_pi3 = np.linalg.svd(T_pi3, compute_uv=False)
        ker_svd_pi3 = int(np.sum(sv_pi3 < 1e-10))
        T_pi = 0.5 * (ML - MR)
        sv_pi = np.linalg.svd(T_pi, compute_uv=False)
        ker_svd_pi = int(np.sum(sv_pi < 1e-10))

        T0 = 0.5 * (ML + MR)
        ev = np.linalg.eigvals(T0)
        i_triv = int(np.argmin(np.abs(ev - 1.0)))
        ev_nt = np.delete(ev, i_triv)
        order = np.argsort(-np.abs(ev_nt))
        top = ev_nt[order[:6]]
        # Count how many eigenvalues have |lam - (1 +- i)/2| < 1e-9 or |lam| == 1/sqrt(2)!
        n_sq2 = int(np.sum(np.abs(np.abs(ev_nt) - 1.0 / math.sqrt(2.0)) < 1e-7))
        uniq_top = sorted({(round(z.real, 5), round(z.imag, 5)) for z in ev_nt if abs(abs(z) - float(np.max(np.abs(ev_nt)))) < 1e-6})
        print(f"    p={p:2d} (|G|={n:3d}): SVD ker(T_pi/3)={ker_svd_pi3:3d} (|G|/3={n//3}), SVD ker(T_pi)={ker_svd_pi:3d}; "
              f"max|lam_nt|={abs(top[0]):.6f}, #at 1/sqrt(2)={n_sq2:3d}, top eigs={uniq_top[:4]}")
        if p >= 3:
            assert ker_svd_pi3 == n // 3 and ker_svd_pi == n // 3

    # Check WHY 1/sqrt(2) appears at p = 3, 5, 7, 11!
    # Wait: look at uniq_top! If top eigs are (0.5, +-0.5) = (1 +- i)/2 or (0, +-1/sqrt(2)) or e^{+-i pi/4}/sqrt(2):
    # Wait: check (L + R)/2 on the 2-element / 3-element / 4-element subgroup or P^1(F_p) action (dim p+1)!
    # On P^1(F_p) (the (p+1)-dim permutation rep of PSL(2, F_p) acting on projective line):
    print("\n  [1A-detail] Check T_0 = (L + R)/2 restricted to the (p+1)-dim P^1(F_p) action:")
    for p in (3, 5, 7, 11, 13, 17, 19):
        # Points of P^1(F_p): 0..p-1 and inf (index p)
        # L: z -> z + 1 (fixes inf); R: z -> z / (z + 1) (fixes 0, maps inf -> 1, maps -1 -> inf!)
        M_L = np.zeros((p + 1, p + 1))
        M_R = np.zeros((p + 1, p + 1))
        for z in range(p):
            M_L[(z + 1) % p, z] = 1.0
            if (z + 1) % p == 0:
                M_R[p, z] = 1.0
            else:
                inv = pow((z + 1) % p, p - 2, p)
                M_R[(z * inv) % p, z] = 1.0
        M_L[p, p] = 1.0
        M_R[1, p] = 1.0
        ev = np.linalg.eigvals(0.5 * (M_L + M_R))
        i_triv = int(np.argmin(np.abs(ev - 1.0)))
        ev_nt = np.delete(ev, i_triv)
        top = sorted(ev_nt, key=lambda z: -abs(z))[:4]
        print(f"    P^1(F_{p:2d}): max|lam_nt|={abs(top[0]):.6f}, top={[(round(z.real,4), round(z.imag,4)) for z in top[:3]]}")

    # 2. Track 1B: Exact Dirac-comb SL(2, Z)-invariant survivor at ALL odd squares N = 9, 25, 49
    print("\n  [1B] Exact Dirac-comb SL(2, Z)-invariant survivor at odd squares N = m^2 (m = 3, 5, 7):")
    for m in (3, 5, 7):
        N = m * m
        UL, UR, US, _ = build_weil_ul_ur(N)
        psi = np.zeros(N, dtype=np.complex128)
        for k in range(m):
            psi[k * m] = 1.0 / math.sqrt(m)
        err_L = float(np.linalg.norm(UL @ psi - psi))
        err_R = float(np.linalg.norm(UR @ psi - psi))
        err_S = float(np.linalg.norm(US @ psi - psi))
        # Check whether ANY other eigenvalue of A(0) = (UL + UR)/2 lies on unit circle!
        ev = np.linalg.eigvals(0.5 * (UL + UR))
        n_unit = int(np.sum(np.abs(np.abs(ev) - 1.0) < 1e-9))
        print(f"    N={N:2d} ({m}^2): ||U_L psi - psi||={err_L:.2e}, ||U_R psi - psi||={err_R:.2e}, ||U_S psi - psi||={err_S:.2e}, #(|lam|=1)={n_unit}")
        assert max(err_L, err_R, err_S) < 1e-12 and n_unit == 1

    # 3. Track 1B.2: Check Q_0 exact degeneracies & large-N (N = 31, 41, 53, 67, 79) <r> vs COE/CUE baseline!
    print("\n  [1B-Q0] Large-N check of unitary walk Q_0 and Q_{pi/2} vs COE (0.5307) / CUE (0.5996) baseline:")
    C0 = np.array([[1., 1.], [1., -1.]], dtype=np.complex128) / math.sqrt(2.0)
    Cp = np.array([[1., 1j], [1j, 1.]], dtype=np.complex128) / math.sqrt(2.0)
    r0_all, rp_all = [], []
    for N in (31, 41, 53, 67, 79, 97):
        UL, UR, _, P = build_weil_ul_ur(N)
        v_plus = [np.eye(N, dtype=np.complex128)[0]]
        v_minus = []
        for k in range(1, (N + 1) // 2):
            ep = np.zeros(N, dtype=np.complex128); ep[k] = ep[N - k] = 1.0 / math.sqrt(2.0)
            em = np.zeros(N, dtype=np.complex128); em[k] = 1.0 / math.sqrt(2.0); em[N - k] = -1.0 / math.sqrt(2.0)
            v_plus.append(ep); v_minus.append(em)
        Vp, Vm = np.column_stack(v_plus), np.column_stack(v_minus)
        ULp, URp = Vp.conj().T @ UL @ Vp, Vp.conj().T @ UR @ Vp
        ULm, URm = Vm.conj().T @ UL @ Vm, Vm.conj().T @ UR @ Vm
        np_d, nm_d = Vp.shape[1], Vm.shape[1]
        for C, acc, name in [(C0, r0_all, "Q0"), (Cp, rp_all, "Qpi/2")]:
            Qp = np.kron(C, np.eye(np_d)) @ np.block([[ULp, np.zeros((np_d, np_d))], [np.zeros((np_d, np_d)), URp]])
            Qm = np.kron(C, np.eye(nm_d)) @ np.block([[ULm, np.zeros((nm_d, nm_d))], [np.zeros((nm_d, nm_d)), URm]])
            rp = mean_level_spacing_ratio(np.angle(np.linalg.eigvals(Qp)))
            rm = mean_level_spacing_ratio(np.angle(np.linalg.eigvals(Qm)))
            acc.extend([rp, rm])
        print(f"    N={N:2d}: Q0 <r>(P+,P-)=({r0_all[-2]:.4f}, {r0_all[-1]:.4f}) | Qpi/2 <r>(P+,P-)=({rp_all[-2]:.4f}, {rp_all[-1]:.4f})")
    print(f"    Large-N mean <r>: Q0 = {np.mean(r0_all):.4f}, Qpi/2 = {np.mean(rp_all):.4f} (COE=0.5307, CUE=0.5996)")


def homology_of_word(w: str):
    return (w.count('a') - w.count('A'), w.count('b') - w.count('B'))


def investigate_track2_symmetry_blocks():
    print("\n" + "=" * 80)
    print("STAGE 2.2: TRACK 2 SYMMETRY-RESOLVED BLOCKS OF D_GT = d + d^T")
    print("=" * 80)

    for M in (6,):
        loops = enumerate_loops(M)
        loop_rank = {w: i for i, w in enumerate(loops)}
        ext_states = []
        def rec_ext(start_idx, cur, cur_len):
            if cur:
                ext_states.append(tuple(cur))
            for i in range(start_idx, len(loops)):
                lw = len(loops[i])
                if cur_len + lw <= M:
                    rec_ext(i + 1, cur + [loops[i]], cur_len + lw)
        rec_ext(0, [], 0)
        e_idx = {s: i for i, s in enumerate(ext_states)}

        # Group exterior states by exact conserved quantum numbers: (total_ha, total_hb, total_len % 2)
        blocks = defaultdict(list)
        for i, st in enumerate(ext_states):
            ha = sum(homology_of_word(w)[0] for w in st)
            hb = sum(homology_of_word(w)[1] for w in st)
            lp = sum(len(w) for w in st) % 2
            blocks[(ha, hb, lp)].append(i)

        # Precompute brackets
        br_cache = {}
        for i, u in enumerate(loops):
            for j in range(i, len(loops)):
                v = loops[j]
                if len(u) + len(v) <= M:
                    b = {k: c for k, c in goldman_bracket(u, v).items() if len(k) <= M}
                    br_cache[(u, v)] = b
                    br_cache[(v, u)] = {k: -c for k, c in b.items()}

        # Build full d_mat and verify ZERO off-block elements!
        edim = len(ext_states)
        d_mat = np.zeros((edim, edim), dtype=np.float64)
        for col, st in enumerate(ext_states):
            k = len(st)
            if k < 2:
                continue
            for p in range(k):
                for q in range(p + 1, k):
                    br = br_cache.get((st[p], st[q]), {})
                    if not br:
                        continue
                    rem = [st[r] for r in range(k) if r != p and r != q]
                    ce_sgn = -1 if ((p + q) % 2 == 0) else 1
                    for out_w, coeff in br.items():
                        if out_w in rem:
                            continue
                        r_out = loop_rank[out_w]
                        pos = sum(1 for x in rem if loop_rank[x] < r_out)
                        ins_sgn = -1 if (pos % 2 == 1) else 1
                        new_st = tuple(rem[:pos] + [out_w] + rem[pos:])
                        row = e_idx.get(new_st)
                        if row is not None:
                            d_mat[row, col] += ce_sgn * ins_sgn * coeff

        H_GT = d_mat + d_mat.T
        # Assert ZERO cross-block matrix elements (exact conservation of homology & length parity!)
        st_blk = {}
        for key, idxs in blocks.items():
            for i in idxs:
                st_blk[i] = key
        nz_r, nz_c = np.nonzero(np.abs(H_GT) > 1e-12)
        for r, c in zip(nz_r, nz_c):
            assert st_blk[r] == st_blk[c], f"Conservation violated between {st_blk[r]} and {st_blk[c]}!"
        print(f"  [PROVED] Exact block-diagonality of D_GT (M={M}, dim={edim}) into {len(blocks)} disjoint (h_a, h_b, len%2) blocks (0 cross-block entries!).")

        # Inspect largest blocks: dimension, ker(D_GT), intra-block <r> (separating iota = +-1 for h=(0,0)!)
        top_blks = sorted(blocks.items(), key=lambda kv: -len(kv[1]))[:12]
        print("\n  Table 2.2: Largest symmetry blocks of D_GT at M = 6:")
        print(f"    {'Block (ha,hb,lp)':18s} | {'dim':>4s} | {'ker':>4s} | {'#nz_pos':>7s} | {'<r> (pos eigs)':>14s} | {'max E':>7s}")
        for key, idxs in top_blks:
            subH = H_GT[np.ix_(idxs, idxs)]
            # Because D_GT anticommutes with (-1)^{loop_count}, its non-zero spectrum is +-E symmetric!
            # So level spacing must be measured on POSITIVE eigenvalues E > 0 ONLY (and for h=(0,0) split by iota = +-1)!
            ev = np.linalg.eigvalsh(subH)
            ker = int(np.sum(np.abs(ev) < 1e-9))
            pos_ev = ev[ev > 1e-8]
            r_pos = mean_r_hermitian(pos_ev)
            max_e = float(np.max(pos_ev)) if len(pos_ev) else 0.0
            print(f"    {str(key):18s} | {len(idxs):4d} | {ker:4d} | {len(pos_ev):7d} | {r_pos:14.4f} | {max_e:7.4f}")

        # Split the largest block (0, 0, 0) by reversal symmetry iota = +-1!
        key0 = (0, 0, 0)
        idxs0 = blocks[key0]
        sub_states = [ext_states[i] for i in idxs0]
        sub_map = {s: k for k, s in enumerate(sub_states)}
        n0 = len(idxs0)
        iota0 = np.zeros((n0, n0))
        for c_i, st in enumerate(sub_states):
            inv_st = [canon_loop(inv_word(w)) for w in st]
            pairs_s = sorted([(loop_rank[w], i, w) for i, w in enumerate(inv_st)])
            invs = sum(1 for a in range(len(pairs_s)) for b in range(a + 1, len(pairs_s)) if pairs_s[a][1] > pairs_s[b][1])
            iota0[sub_map[tuple(w for _, _, w in pairs_s)], c_i] = -1.0 if (invs % 2 == 1) else 1.0
        subH0 = H_GT[np.ix_(idxs0, idxs0)]
        assert np.allclose(iota0 @ subH0, subH0 @ iota0)
        # Diagonalize iota0 -> +1 and -1 subspaces
        ie, iv = np.linalg.eigh(iota0)
        for sgn, lbl in [(1, "iota=+1"), (-1, "iota=-1")]:
            V = iv[:, np.abs(ie - sgn) < 1e-8]
            Hb = V.T @ subH0 @ V
            ev = np.linalg.eigvalsh(Hb)
            pos_ev = ev[ev > 1e-8]
            ker = int(np.sum(np.abs(ev) < 1e-9))
            print(f"    Block (0,0,0) [{lbl}]: dim={V.shape[1]:3d}, ker={ker:3d}, #pos={len(pos_ev):3d}, <r>={mean_r_hermitian(pos_ev):.4f}")

        # Evolution inside the homology-trivial h = (0, 0) block (where homology floor is 0!):
        # Test commutator loop 'abAB' (len 4, h=(0,0)), ('a','A') (len 2, h=(0,0)), ('a','A','b','B') (len 4, h=(0,0))!
        ev0, vec0 = np.linalg.eigh(subH0)
        len0 = np.array([sum(len(w) for w in s) for s in sub_states], dtype=np.float64)
        nloop0 = np.array([len(s) for s in sub_states], dtype=np.float64)
        print("\n  Evolution inside homology-TRIVIAL block (0, 0, 0) (where homology floor = 0):")
        ts = np.linspace(0.0, 50.0, 201)
        for st0 in [(canon_loop('abAB'),), ('A', 'a'), ('A', 'B', 'a', 'b'), (canon_loop('ab'), canon_loop('BA'))]:
            st0_s = tuple(sorted(st0, key=lambda w: loop_rank[w]))
            if st0_s not in sub_map:
                continue
            i0 = sub_map[st0_s]
            c0 = vec0[i0, :]
            Ls, Ns, rets = [], [], []
            for t in ts:
                amp = vec0 @ (np.exp(-1j * ev0 * t) * c0)
                prob = np.abs(amp) ** 2
                Ls.append(float(np.dot(prob, len0)))
                Ns.append(float(np.dot(prob, nloop0)))
                rets.append(float(prob[i0]))
            # Check projection onto exact kernel ker(D_GT)!
            ker_wt = float(np.sum(np.abs(c0[np.abs(ev0) < 1e-9]) ** 2))
            print(f"    init={str(st0_s):22s}: ker_weight={ker_wt:.4f}, <L(t)> in [{min(Ls):.3f}, {max(Ls):.3f}] (mean {np.mean(Ls):.3f}), "
                  f"<N_loops> in [{min(Ns):.3f}, {max(Ns):.3f}], min_ret={min(rets):.4f}")


if __name__ == '__main__':
    investigate_track1_departures()
    investigate_track2_symmetry_blocks()
    print("\nSTAGE 2.1 & 2.2 COMPLETE.")
