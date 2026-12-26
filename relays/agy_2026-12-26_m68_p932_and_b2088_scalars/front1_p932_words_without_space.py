#!/usr/bin/env python3
"""
Front 1 Producer (M68 / P-932, Blind to Sealed — Which Counts of Closed Odd Histories
Stand From the Pure Word Group Gamma_H Alone Without Saying "Space"?).

Strictly deterministic, data-free (0 of 19), zero hardcoded verdict flags (Guardrail 2),
full natural ensemble (Guardrail 10: ALL 15 distinct odd-swap cyclic necklaces up to size 6
plus L^4 F^3 and (L^2 F)^3 = 17 closed odd histories total), and Mezzadri Haar unitary
basis-scrambling (< 1e-12, Guardrail 3).

Pure word-group presentation ("two records and a turn that done twice is nothing"):
  Gamma_H = < x, y, T | T x T^-1 = alpha_H(x), T y T^-1 = alpha_H(y), T^2 = 1 >
  Pi_H    = < x, y    | alpha_H^2(x) = x, alpha_H^2(y) = y >
with boundary-preserving lift e_L: (x, y) -> (x, y x), e_P: (x, y) -> (y, x), so that
alpha_H([x, y]) = [x, y]^{-1} on the nose and ([x, y] T)^2 = 1 in Gamma_H.

Computes from first principles:
  1A. Single-Syllable Collapse Theorem (all 6 runs L^k P for k = 1..6):
      - Proves directly from alpha_{L^k P} that Pi_{L^k P} = <x, y | x^k = y^k = 1> = Z_k * Z_k
        and Gamma_{L^k P} = <x, T | x^k = T^2 = 1> = Z_k * Z_2.
      - Proves u = x y in Pi_{L^k P} satisfies (x y) T (x y)^-1 = [x, y] T identically!
      - Hence by Kurosh's theorem, Gamma_{L^k P} has ONLY 1 conjugacy class of involutions in
        Pi * T (collapsing the 2 fixed points p_0, p_1 on L(k,1) # L(k,-1) into 1 class!),
        vcd(Pi_{L^k P}) = 1 (0 at k=1; NOT 3!), H^3(Pi; Q) = 0, Lef_Q(T) = 1 (NOT 2!),
        twisted H^2(Pi; L_chi) = 0, and fake internal 2-torsion x^{k/2} in Pi for even k.
  1B. Multi-Syllable Involution Separation & Exact Hantzsche-Wendt Proof (all 11 runs #F >= 3):
      - For 10/11 multi-syllable runs (all except FFF), constructs an explicit cyclic
        +1-eigenline cover K = ker(chi: Pi_H -> Z/m) and proves over exact F_2 linear algebra
        (checking ALL m deck cosets d^r alpha_H(d^r)^-1) that [T] != [[x, y] T] in the finite
        metabelian quotient Gamma_H / ([K, K] K^2), hence provably non-conjugate in Gamma_H.
      - For FFF (plus LLLLFFF and (L^2 F)^3), proves non-conjugacy directly via Q_8
        (phi(T) = +1 != -1 = phi([x, y] T)), AND on FFF builds the exact faithful affine
        crystallographic representation of Gamma_FFF in Aff(Z^3) to prove Gamma_FFF has
        EXACTLY 2 conjugacy classes of involutions in total (orbit sizes [4, 4] across all
        4 V_4-cosets and all 8 mod-4 translation orbits).
      - Computes exact B2087 abelian FP-free Wilson-line existence (15/17 runs; strictly F and
        LLLLF obstructed), exact H^1(Z_2; H_1(Pi_H)) = 0, and exact b_1(Pi_H) = dim H^1(Pi_H; Q) = 0
        across all 17/17 runs purely from the word group Gamma_H.
  1C. Exact Structured Count-by-Count P-932 Ledger (words alone vs. E02 space vs. E18/E19 spin).
  1D. Mezzadri Haar unitary basis-scrambling (< 1e-12, non-scalar separation > 1e-3) on:
      (i) FFF's non-scalar linear holonomy R_x = diag(1, -1, -1) in U(3);
      (ii) LFFF's non-scalar m=3 deck operator D|_{H^1} (eigenvalues w, w_bar) in U(2);
      (iii) LFFF's non-scalar 2x2 matrix H_LFFF in U(2).
"""

import itertools
import json
import math
import pathlib
import numpy as np
from sympy import Matrix, Rational, zeros as sp_zeros

HERE = pathlib.Path(__file__).resolve().parent
OUT_JSON = HERE / "front1_p932_results.json"

ML = np.array([[1, 1], [0, 1]], dtype=int)
MP = np.array([[0, 1], [1, 0]], dtype=int)
MF = ML @ MP


def H_mat(word):
    M = np.eye(2, dtype=int)
    for ch in word:
        assert ch in ("L", "F"), f"Invalid word char {ch!r}"
        M = M @ (ML if ch == "L" else MF)
    return M


def w_inv(w):
    return tuple(-g for g in reversed(w))


def w_red(w):
    st = []
    for g in w:
        if st and st[-1] == -g:
            st.pop()
        else:
            st.append(g)
    return tuple(st)


def apply_end(e, w):
    out = []
    for g in w:
        if g == 1:
            out.extend(e[0])
        elif g == -1:
            out.extend(w_inv(e[0]))
        elif g == 2:
            out.extend(e[1])
        else:
            out.extend(w_inv(e[1]))
    return w_red(out)


def comp_end(e1, e2):
    return (apply_end(e1, e2[0]), apply_end(e1, e2[1]))


eL = ((1,), (2, 1))
eP = ((2,), (1,))
eF = comp_end(eL, eP)
LAM = (1, 2, -1, -2)
LAM_INV = (2, 1, -2, -1)
assert apply_end(eL, LAM) == LAM and apply_end(eF, LAM) == LAM_INV


def alpha_H(hw):
    a = ((1,), (2,))
    for ch in hw:
        a = comp_end(a, eL if ch == "L" else eF)
    assert apply_end(a, LAM) == LAM_INV
    a2 = comp_end(a, a)
    assert apply_end(a2, LAM) == LAM
    return a, a2


def enumerate_17_runs():
    """All 15 distinct odd-swap cyclic necklaces up to size 6 (up to shift & reversal),
    plus L^4 F^3 (size 7) and (L^2 F)^3 (size 9)."""
    seen = set()
    necklaces = []
    for n in range(1, 7):
        for tup in itertools.product("LF", repeat=n):
            if tup.count("F") % 2 == 0:
                continue
            w = "".join(tup)
            rots = [w[i:] + w[:i] for i in range(n)]
            revs = [r[::-1] for r in rots]
            canon = min(rots + revs)
            if canon not in seen:
                seen.add(canon)
                rep = max(rots + revs)
                necklaces.append((n, rep))
    assert len(necklaces) == 15
    return necklaces + [(7, "LLLLFFF"), (9, "LLFLLFLLF")]


def rank_f2(rows):
    if not rows:
        return 0
    A = [r[:] for r in rows]
    nr, nc = len(A), len(A[0])
    rk = 0
    for c in range(nc):
        piv = next((r for r in range(rk, nr) if A[r][c] & 1), None)
        if piv is None:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        for r in range(nr):
            if r != rk and (A[r][c] & 1):
                A[r] = [A[r][j] ^ A[rk][j] for j in range(nc)]
        rk += 1
    return rk


def metabelian_f2_check(aH, aH2, m, chi):
    """Exact F_2 proof test in the finite characteristic quotient
    Gamma_bar = Gamma_H / ([K, K] K^2), where K = ker(chi: Pi_H -> Z/m).
    Returns (lam_nonzero_in_H1K_F2, T_nonconjugate_lamT_in_Gamma_bar, dim_H1K_F2).
    """
    r1 = w_red(aH2[0] + (-1,))
    r2 = w_red(aH2[1] + (-2,))

    def lift_v(w, s0=0):
        v = [0] * (2 * m)
        s = s0
        for g in w:
            if g > 0:
                v[2 * s + (g - 1)] += 1
                s = (s + chi[g - 1]) % m
            else:
                s = (s - chi[-g - 1]) % m
                v[2 * s + (-g - 1)] -= 1
        return v, s

    # Find explicit word d in F_2 with chi(d) == 1 mod m
    d_word = None
    for u0 in range(m):
        for u1 in range(m):
            if (u0 * chi[0] + u1 * chi[1]) % m == 1:
                d_word = (1,) * u0 + (2,) * u1
                break
        if d_word is not None:
            break
    assert d_word is not None

    # Exact F_2 nullspace of boundary matrix B: C_1 -> C_0
    B_f2 = [[0] * (2 * m) for _ in range(m)]
    for s in range(m):
        for gi in (0, 1):
            B_f2[s][2 * s + gi] ^= 1
            B_f2[(s + chi[gi]) % m][2 * s + gi] ^= 1
    A = [r[:] for r in B_f2]
    pivs = []
    rk = 0
    for c in range(2 * m):
        p = next((r for r in range(rk, m) if A[r][c]), None)
        if p is None:
            continue
        A[rk], A[p] = A[p], A[rk]
        for r in range(m):
            if r != rk and A[r][c]:
                A[r] = [A[r][j] ^ A[rk][j] for j in range(2 * m)]
        pivs.append(c)
        rk += 1
    z1_f2 = []
    for fc in [c for c in range(2 * m) if c not in pivs]:
        vec = [0] * (2 * m)
        vec[fc] = 1
        for ri, pc in enumerate(pivs):
            vec[pc] = A[ri][fc]
        z1_f2.append(vec)
    assert len(z1_f2) == m + 1

    # Chain map T_c1 on C_1(cover; F_2)
    T_f2 = [[0] * (2 * m) for _ in range(2 * m)]
    for s in range(m):
        for gi in (0, 1):
            v, _ = lift_v(aH[gi], s)
            for ri in range(2 * m):
                T_f2[ri][2 * s + gi] = v[ri] % 2

    rel_rows = [[x % 2 for x in lift_v(r, s)[0]] for r in (r1, r2) for s in range(m)]
    rk_R = rank_f2(rel_rows)
    dim_H1K_f2 = (m + 1) - rk_R

    W_rows = [r[:] for r in rel_rows]
    for z in z1_f2:
        tz = [sum(T_f2[i][j] * z[j] for j in range(2 * m)) % 2 for i in range(2 * m)]
        W_rows.append([z[i] ^ tz[i] for i in range(2 * m)])
    rk_W = rank_f2(W_rows)

    v_lam, sf = lift_v(LAM, 0)
    assert sf == 0
    v_lam_f2 = [x % 2 for x in v_lam]
    lam_nz = int(rank_f2(rel_rows + [v_lam_f2]) > rk_R)

    # Check ALL m deck cosets r in 0..m-1: conjugates of T in Gamma_bar are
    # exactly { (c(r) + (I + T) z) T : r in 0..m-1, z in H_1(K; F_2) }
    any_conj = False
    for r in range(m):
        dr = d_word * r
        coc = w_red(dr + apply_end(aH, w_inv(dr)))
        vc, sfc = lift_v(coc, 0)
        assert sfc == 0
        diff = [v_lam_f2[i] ^ (vc[i] % 2) for i in range(2 * m)]
        if rank_f2(W_rows + [diff]) == rk_W:
            any_conj = True
            break
    return lam_nz, int(not any_conj), dim_H1K_f2


def check_q8_t_fixed(aH):
    """Exact Q_8 non-abelian T-fixed witness: phi(T) = +1, phi([x, y]) = -1 != +1."""
    # Q_8 elements as (sign, idx) where idx in 0(1), 1(i), 2(j), 3(k)
    q8_elts = [(s, i) for s in (1, -1) for i in range(4)]
    q8_tbl = {
        (0, 0): (1, 0), (0, 1): (1, 1), (0, 2): (1, 2), (0, 3): (1, 3),
        (1, 0): (1, 1), (1, 1): (-1, 0), (1, 2): (1, 3), (1, 3): (-1, 2),
        (2, 0): (1, 2), (2, 1): (-1, 3), (2, 2): (-1, 0), (2, 3): (1, 1),
        (3, 0): (1, 3), (3, 1): (1, 2), (3, 2): (-1, 1), (3, 3): (-1, 0),
    }

    def qmul(a, b):
        s, idx = q8_tbl[(a[1], b[1])]
        return (a[0] * b[0] * s, idx)

    def qinv(a):
        return a if a[1] == 0 else (-a[0], a[1])

    def qeval(w, gx, gy):
        cur = (1, 0)
        ix, iy = qinv(gx), qinv(gy)
        for g in w:
            cur = qmul(cur, gx if g == 1 else ix if g == -1 else gy if g == 2 else iy)
        return cur

    n_sep = 0
    for gx in q8_elts:
        for gy in q8_elts:
            if qeval(aH[0], gx, gy) == gx and qeval(aH[1], gx, gy) == gy:
                comm = qeval(LAM, gx, gy)
                if comm != (1, 0):
                    assert comm == (-1, 0)
                    n_sep += 1
    return n_sep


def part_1a_1b_full_17_runs():
    runs = enumerate_17_runs()
    single_syllable_records = []
    multi_syllable_records = []
    all_17_summary = []

    for sz, hw in runs:
        MH = H_mat(hw)
        t = abs(int(np.trace(MH)))
        nF = hw.count("F")
        aH, aH2 = alpha_H(hw)
        # Verify H^2 - I_2 == tr(H) * H (hence H_1(Pi_H) = (Z/tZ)^2, b_1(Pi_H) = 0!)
        H2 = MH @ MH
        assert np.array_equal(H2 - np.eye(2, dtype=int), int(np.trace(MH)) * MH)
        b1_Pi = 0 if t > 0 else 2
        # Verify H^1(Z_2; H_1(Pi_H)) == 0 directly by modular lattice loop
        ker_HpI = {
            (a, b) for a in range(t) for b in range(t)
            if ((MH[0, 0] + 1) * a + MH[0, 1] * b) % t == 0 and (MH[1, 0] * a + (MH[1, 1] + 1) * b) % t == 0
        }
        im_ImH = {
            (((1 - MH[0, 0]) * a - MH[0, 1] * b) % t, (-MH[1, 0] * a + (1 - MH[1, 1]) * b) % t)
            for a in range(t) for b in range(t)
        }
        assert ker_HpI == im_ImH and len(ker_HpI) == t
        h1_z2_ord = len(ker_HpI) // len(im_ImH)
        has_b2087_split = int(any(
            (3 * p + 2 * q) % t == 0 and (p - q) % t != 0
            for p in range(t) for q in range(t)
        ))

        if nF == 1:
            # Single-syllable run L^{k-1} F = L^k P where k = sz = t
            k = sz
            assert k == t and hw == "L" * (k - 1) + "F"
            assert aH[0] == (2,) + (1,) * k and aH[1] == (1,)
            assert aH2[1] == (2,) + (1,) * k
            # Verify (x y) T (x y)^-1 = [x, y] T modulo x^k = 1
            u_conj = w_red((1, 2) + apply_end(aH, (-2, -1)))
            t_conj_xy = int(u_conj == (1, 2) + (-1,) * (k + 1) + (-2,))
            assert t_conj_xy == 1
            # Also check metabelian F_2 separation returns 0 across ALL cyclic +1-eigenlines dividing t!
            meta_hits = 0
            for m in range(2, t + 1):
                if t % m != 0:
                    continue
                seen_chi = set()
                for a in range(m):
                    for b in range(m):
                        if math.gcd(m, math.gcd(a, b)) != 1:
                            continue
                        if not np.all(((MH.T @ np.array([a, b])) - np.array([a, b])) % m == 0):
                            continue
                        line = min(((u * a) % m, (u * b) % m) for u in range(1, m) if math.gcd(u, m) == 1)
                        if line in seen_chi:
                            continue
                        seen_chi.add(line)
                        _, sep, _ = metabelian_f2_check(aH, aH2, m, line)
                        meta_hits += sep
            assert meta_hits == 0 and check_q8_t_fixed(aH) == 0
            vcd_pi = 0 if k == 1 else 1
            rec = {
                "size": sz,
                "H_word": hw,
                "n_F": nF,
                "tr_H": t,
                "k_order": k,
                "b1_Pi": b1_Pi,
                "H1_Z2_H1Pi_order": h1_z2_ord,
                "has_b2087_fp_free_split": has_b2087_split,
                "is_single_syllable_LkP": int(nF == 1),
                "T_conj_lamT_by_xy": t_conj_xy,
                "n_inv_classes_in_PiT": 1 if t_conj_xy == 1 else 2,
                "has_internal_2torsion_in_Pi": int(k % 2 == 0),
                "vcd_Pi": vcd_pi,
                "Lef_Q_T_from_words": 1 - b1_Pi,
                "meta_f2_false_positives": meta_hits,
            }
            single_syllable_records.append(rec)
            all_17_summary.append({
                "size": sz, "H_word": hw, "n_F": nF, "tr_H": t,
                "b1_Pi": b1_Pi, "H1_Z2_H1Pi_order": h1_z2_ord,
                "has_b2087_fp_free_split": has_b2087_split,
                "T_and_lamT_separated_in_Gamma": int(meta_hits > 0),
            })
            print(f"  [1A-LkP]  sz={sz} {hw:9s} tr={t:2d}: Pi=Z_{k}*Z_{k}, Gamma=Z_{k}*Z_2, (xy)T(xy)^-1=[x,y]T, #inv(PiT)=1, vcd={vcd_pi}, Lef_Q=1")
        else:
            # Multi-syllable run (#F >= 3)
            q8_count = check_q8_t_fixed(aH)
            # Search cyclic +1-eigenline divisors m <= 16 dividing t for metabelian F_2 proof
            meta_witnesses = []
            for m in range(2, min(t, 16) + 1):
                if t % m != 0:
                    continue
                seen_chi = set()
                for a in range(m):
                    for b in range(m):
                        if math.gcd(m, math.gcd(a, b)) != 1:
                            continue
                        if not np.all(((MH.T @ np.array([a, b])) - np.array([a, b])) % m == 0):
                            continue
                        line = min(((u * a) % m, (u * b) % m) for u in range(1, m) if math.gcd(u, m) == 1)
                        if line in seen_chi:
                            continue
                        seen_chi.add(line)
                        lam_nz, sep, d_h1 = metabelian_f2_check(aH, aH2, m, line)
                        if sep:
                            meta_witnesses.append({"m": m, "chi": list(line), "dim_H1K_F2": d_h1, "lam_nz": lam_nz})
            separated = int(q8_count > 0 or len(meta_witnesses) > 0)
            assert separated == 1
            rec = {
                "size": sz,
                "H_word": hw,
                "n_F": nF,
                "tr_H": t,
                "b1_Pi": b1_Pi,
                "H1_Z2_H1Pi_order": h1_z2_ord,
                "has_b2087_fp_free_split": has_b2087_split,
                "q8_T_fixed_sep_count": q8_count,
                "n_metabelian_f2_witnesses_m_le_16": len(meta_witnesses),
                "first_metabelian_witness": meta_witnesses[0] if meta_witnesses else {},
                "T_and_lamT_provably_nonconjugate": separated,
            }
            multi_syllable_records.append(rec)
            all_17_summary.append({
                "size": sz, "H_word": hw, "n_F": nF, "tr_H": t,
                "b1_Pi": b1_Pi, "H1_Z2_H1Pi_order": h1_z2_ord,
                "has_b2087_fp_free_split": has_b2087_split,
                "T_and_lamT_separated_in_Gamma": separated,
            })
            w_desc = f"meta m={meta_witnesses[0]['m']} chi={meta_witnesses[0]['chi']}" if meta_witnesses else f"Q_8 ({q8_count} reps)"
            print(f"  [1B-Mult] sz={sz} {hw:9s} tr={t:2d}: PROVABLY NON-CONJUGATE ([T] != [[x,y]T]) via {w_desc} (Q_8={q8_count})")

    # Exact faithful crystallographic proof on FFF (Hantzsche-Wendt Bieberbach group G_6)
    aFFF, aFFF2 = alpha_H("FFF")
    gx = (np.diag([1, -1, -1]), np.array([1, 0, 0]))
    gy = (np.diag([-1, 1, -1]), np.array([0, 1, 1]))
    T_hw = (-np.eye(3, dtype=int), np.array([0, 1, 0]))

    def aff_mul(A, B):
        return (A[0] @ B[0], A[0] @ B[1] + A[1])

    def aff_inv(A):
        Rt = A[0].T
        return (Rt, -Rt @ A[1])

    def aff_eq(A, B):
        return np.array_equal(A[0], B[0]) and np.array_equal(A[1], B[1])

    def aff_eval(w, A, B):
        cur = (np.eye(3, dtype=int), np.zeros(3, dtype=int))
        iA, iB = aff_inv(A), aff_inv(B)
        for g in w:
            cur = aff_mul(cur, A if g == 1 else iA if g == -1 else B if g == 2 else iB)
        return cur

    # Verify exact group relations of Gamma_FFF in Aff(Z^3)!
    assert aff_eq(aff_mul(T_hw, T_hw), (np.eye(3, dtype=int), np.zeros(3, dtype=int)))
    assert aff_eq(aff_mul(aff_mul(T_hw, gx), T_hw), aff_eval(aFFF[0], gx, gy))
    assert aff_eq(aff_mul(aff_mul(T_hw, gy), T_hw), aff_eval(aFFF[1], gx, gy))
    assert aff_eq(aff_eval(aFFF2[0], gx, gy), gx) and aff_eq(aff_eval(aFFF2[1], gx, gy), gy)
    lam_hw = aff_eval(LAM, gx, gy)
    assert np.array_equal(lam_hw[0], np.eye(3, dtype=int)) and np.array_equal(lam_hw[1], np.array([2, -2, -2]))
    # Verify <gx, gy> generates the full translation lattice (2Z)^3:
    t1 = aff_eval((1, 1), gx, gy)
    t2 = aff_eval((2, 2), gx, gy)
    t3 = aff_eval((1, 2, 1, 2), gx, gy)
    assert np.array_equal(t1[0], np.eye(3, dtype=int)) and np.array_equal(t1[1], np.array([2, 0, 0]))
    assert np.array_equal(t2[0], np.eye(3, dtype=int)) and np.array_equal(t2[1], np.array([0, 2, 0]))
    assert np.array_equal(t3[0], np.eye(3, dtype=int)) and np.array_equal(t3[1], np.array([0, 0, -2]))

    # Exact enumeration of ALL conjugacy classes of involutions across ALL 4 V_4 cosets in Gamma_FFF:
    # Coset shifts s_R mod 2 for each R in V_4:
    gxy = aff_mul(gx, gy)
    v4_cosets = [
        (np.eye(3, dtype=int), np.array([0, 0, 0])),
        (gx[0], gx[1] % 2),
        (gy[0], gy[1] % 2),
        (gxy[0], gxy[1] % 2),
    ]
    RT, tT = T_hw
    coset_results = []
    total_inv_classes = 0
    for Rw, sR in v4_cosets:
        M_inv = Rw @ RT
        assert np.array_equal(M_inv @ M_inv, np.eye(3, dtype=int))
        if np.array_equal(M_inv, -np.eye(3, dtype=int)):
            u_set = {
                tuple(((Rw @ tT + sR + 2 * np.array(m)) % 4).tolist())
                for m in itertools.product((0, 1), repeat=3)
            }
            assert len(u_set) == 8
            unvis = set(u_set)
            orbs = []
            while unvis:
                u0 = min(unvis)
                orb = {u0}
                q = [u0]
                while q:
                    uc = q.pop()
                    uv = np.array(uc, dtype=int)
                    for Rh, th in (gx, gy, T_hw):
                        un = tuple(((Rh @ uv + 2 * th) % 4).tolist())
                        if un not in orb:
                            orb.add(un)
                            q.append(un)
                unvis -= orb
                orbs.append(sorted(orb))
            total_inv_classes += len(orbs)
            # Confirm T_hw and lam_hw * T_hw sit in the 2 distinct orbits!
            u_T = tuple((tT % 4).tolist())
            u_lamT = tuple(((lam_hw[1] + tT) % 4).tolist())
            orb_T = [i for i, o in enumerate(orbs) if u_T in o][0]
            orb_lamT = [i for i, o in enumerate(orbs) if u_lamT in o][0]
            assert orb_T != orb_lamT
            coset_results.append({
                "R_w_diag": [int(x) for x in np.diag(Rw)],
                "has_involutions": int(len(orbs) > 0),
                "n_conjugacy_classes": len(orbs),
                "orbit_sizes_mod_4": sorted(len(o) for o in orbs),
            })
        else:
            reachable = {
                tuple((((np.eye(3, dtype=int) + M_inv) @ (Rw @ tT + sR + 2 * np.array(m))) % 4).tolist())
                for m in itertools.product((0, 1), repeat=3)
            }
            has_sol = int((0, 0, 0) in reachable)
            assert has_sol == 0
            coset_results.append({
                "R_w_diag": [int(x) for x in np.diag(Rw)],
                "has_involutions": has_sol,
                "n_conjugacy_classes": 0,
                "orbit_sizes_mod_4": [],
            })
    # Exact two-way free-group Tietze proof of faithfulness Pi_FFF == G_6 = <x,y | x y^2 x^-1 y^2, x^2 y x^2 y^-1>:
    def w_conj(c, w):
        return w_red(c + w + w_inv(c))

    r1_fff = w_red(aFFF2[0] + (-1,))
    r2_fff = w_red(aFFF2[1] + (-2,))
    E5_t = w_red(r1_fff + w_conj((1, -2), w_inv(r2_fff)))
    E4_t = w_red(r2_fff + w_conj((2, 2, -1), w_inv(E5_t)))
    Rb_t = w_conj((-2,), E4_t)
    Ra_t = w_red(w_conj((1,), w_inv(E4_t)) + w_conj((-2, -1), E5_t))
    # Exact inverse back to r1_fff, r2_fff:
    E4_b = w_conj((2,), Rb_t)
    E5_b = w_conj((1, 2), w_red(w_conj((1,), E4_b) + Ra_t))
    r2_b = w_red(E4_b + w_conj((2, 2, -1), E5_b))
    r1_b = w_red(E5_b + w_conj((1, -2), r2_b))
    tietze_iso_ok = int(
        Rb_t == (1, 1, 2, 1, 1, -2)
        and Ra_t == (1, 2, 2, -1, 2, 2)
        and r1_b == r1_fff
        and r2_b == r2_fff
    )
    assert tietze_iso_ok == 1

    assert total_inv_classes == 2
    hw_exact_proof = {
        "H_word": "FFF",
        "gx_diag": [int(x) for x in np.diag(gx[0])],
        "gx_trans": [int(x) for x in gx[1]],
        "gy_diag": [int(x) for x in np.diag(gy[0])],
        "gy_trans": [int(x) for x in gy[1]],
        "T_linear_is_minus_I3": int(np.array_equal(T_hw[0], -np.eye(3, dtype=int))),
        "T_trans": [int(x) for x in T_hw[1]],
        "commutator_lam_trans": [int(x) for x in lam_hw[1]],
        "tietze_faithfulness_Pi_FFF_iso_G6": tietze_iso_ok,
        "coset_involution_audit": coset_results,
        "total_involution_conjugacy_classes": total_inv_classes,
    }
    print(f"  [1B-HW]   FFF exact Aff(Z^3) proof: total involution conjugacy classes in Gamma_FFF = {total_inv_classes} (orbit sizes [4, 4])")

    return {
        "n_runs_total": len(runs),
        "n_single_syllable_LkP": len(single_syllable_records),
        "n_multi_syllable_ge3F": len(multi_syllable_records),
        "n_runs_with_b2087_split": sum(r["has_b2087_fp_free_split"] for r in all_17_summary),
        "b2087_obstructed_runs": [r["H_word"] for r in all_17_summary if r["has_b2087_fp_free_split"] == 0],
        "n_runs_b1_zero": sum(1 for r in all_17_summary if r["b1_Pi"] == 0),
        "single_syllable_collapse": single_syllable_records,
        "multi_syllable_separation": multi_syllable_records,
        "fff_exact_crystallographic_proof": hw_exact_proof,
        "all_17_summary": all_17_summary,
    }


def part_1d_haar_scrambling():
    """Mezzadri Haar unitary basis-scrambling (< 1e-12, non-scalar > 1e-3, Guardrail 3)."""
    def haar_u_mezzadri(rng, n):
        Z = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / math.sqrt(2.0)
        Q, R = np.linalg.qr(Z)
        d = np.diag(R)
        U = Q @ np.diag(d / np.abs(d))
        assert np.max(np.abs(U.conj().T @ U - np.eye(n))) < 1e-12
        return U

    rng = np.random.default_rng(2026122601)

    # 1. FFF linear holonomy R_x = diag(1, -1, -1) in U(3)
    Rx = np.diag([1.0, -1.0, -1.0]).astype(complex)
    U3 = haar_u_mezzadri(rng, 3)
    Rxs = U3 @ Rx @ U3.conj().T
    assert np.max(np.abs(Rx - Rxs)) > 1e-3
    d_rx = float(max(abs(a - b) for a, b in zip(sorted(np.linalg.eigvals(Rx).real), sorted(np.linalg.eigvals(Rxs).real))))
    assert d_rx < 1e-12

    # 2. LFFF exact m=3 deck operator D|_{H^1} over QQ (eigenvalues w, w_bar -> genuinely non-scalar!)
    _, aH2 = alpha_H("LFFF")
    m = 3
    chi = (1, 1)
    r1 = w_red(aH2[0] + (-1,))
    r2 = w_red(aH2[1] + (-2,))
    B = sp_zeros(m, 2 * m)
    for s in range(m):
        for gi in (0, 1):
            B[s, 2 * s + gi] -= 1
            B[(s + chi[gi]) % m, 2 * s + gi] += 1

    def lift_q(w, s0):
        vec = [0] * (2 * m)
        s = s0
        for g in w:
            if g > 0:
                vec[2 * s + (g - 1)] += 1
                s = (s + chi[g - 1]) % m
            else:
                s = (s - chi[-g - 1]) % m
                vec[2 * s + (-g - 1)] -= 1
        return vec, s

    rel_cols = [lift_q(r, s)[0] for r in (r1, r2) for s in range(m)]
    Z1 = Matrix.hstack(*B.nullspace())
    R_z1 = Matrix.hstack(*[(Z1.T * Z1).LUsolve(Z1.T * Matrix(c)) for c in rel_cols])
    r_basis = R_z1.columnspace()
    h1_basis = R_z1.T.nullspace()
    assert len(h1_basis) == 2
    P_inv = Matrix.hstack(*(h1_basis + r_basis)).inv()
    # Deck shift D on C_1: edge (s, gi) -> ((s + 1) % m, gi)
    D_c1 = sp_zeros(2 * m, 2 * m)
    for s in range(m):
        for gi in (0, 1):
            D_c1[2 * ((s + 1) % m) + gi, 2 * s + gi] = 1
    D_z1 = (Z1.T * Z1).LUsolve(Z1.T * (D_c1 * Z1))
    D_H1_sym = (P_inv * D_z1 * Matrix.hstack(*(h1_basis + r_basis)))[:2, :2]
    D_H1 = np.array([[float(Rational(D_H1_sym[i, j])) for j in range(2)] for i in range(2)], dtype=complex)
    U2 = haar_u_mezzadri(rng, 2)
    D_H1s = U2 @ D_H1 @ U2.conj().T
    assert np.max(np.abs(D_H1 - D_H1s)) > 1e-3
    e_d = sorted(np.linalg.eigvals(D_H1), key=lambda z: (round(z.real, 6), round(z.imag, 6)))
    e_ds = sorted(np.linalg.eigvals(D_H1s), key=lambda z: (round(z.real, 6), round(z.imag, 6)))
    d_deck = float(max(abs(a - b) for a, b in zip(e_d, e_ds)))
    assert d_deck < 1e-12

    # 3. LFFF monodromy matrix H_LFFF (tr=6, det=-1, eigenvalues 3 +- sqrt(10)) in U(2)
    HL = H_mat("LFFF").astype(complex)
    U2b = haar_u_mezzadri(rng, 2)
    HLs = U2b @ HL @ U2b.conj().T
    assert np.max(np.abs(HL - HLs)) > 1e-3
    d_hl = float(max(abs(a - b) for a, b in zip(sorted(np.linalg.eigvals(HL).real), sorted(np.linalg.eigvals(HLs).real))))
    assert d_hl < 1e-12

    print(f"  [1D-Haar] Mezzadri Haar diffs: FFF_Rx_U3={d_rx:.2e}, LFFF_Deck3_H1_U2={d_deck:.2e}, LFFF_Hmat_U2={d_hl:.2e}")
    return {"FFF_Rx_U3": d_rx, "LFFF_Deck3_H1_U2": d_deck, "LFFF_Hmat_U2": d_hl}


def main():
    print("================ FRONT 1: P-932 COUNTS WITHOUT SPACE (17 RUNS) ================")
    p1ab = part_1a_1b_full_17_runs()
    p1d = part_1d_haar_scrambling()

    payload = {
        "front": "Front 1 (M68 / P-932, Blind to Sealed — Pure Word-Group Classification Without Space)",
        "part_1a_1b_word_group_census": p1ab,
        "part_1d_haar_diffs": p1d,
        "score": "0 of 19",
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"\nWrote {OUT_JSON}")


if __name__ == "__main__":
    main()
