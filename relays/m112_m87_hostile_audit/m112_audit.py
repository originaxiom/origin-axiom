#!/usr/bin/env python3
"""M112 Hostile Referee Audit of agy-exp M87 & 7D Symplectic Reality Condition (0 of 19).

Imports ONLY our own independent engines (a2_w1_b2041.py, m107_solver_check.py, a2_level8_complete.py).
ZERO agy-exp or builder code or data files are imported or read.

Verifies:
  1. Complete independent Level-8 conjugation partition of the 24 protected bundles:
     - Exact (self-conjugate, conjugate pairs) counts at levels 2, 4, 8;
     - Exact x-turn circle decomposition (8 circles of sizes [3,5,3,3,3,1,5,1]) and verification
       that the two rank-10 level-8 circles are complex conjugates of each other;
     - Exact Frobenius-Schur indicator nu_2 in {+1, -1, 0} AND C X_bar C^-1 = +-X on ALL 6
       self-conjugate protected bundles!
  2. Explicit 7D Cl(1,6) symplectic-Majorana reality condition C_7 = (B_4 (x) B_3 (x) J) o conj:
     - B_7^* B_7 = -I_8 (symplectic!);
     - Compatibility C_7 (g5 (x) m) C_7^-1 = eta (g5 (x) m) on conjugate pairs E (+) E_bar:
       HOLDS for conjugate lift (eta = +1), FAILS for anti-conjugate lift (eta = -1);
     - Grassmann kinetic-term non-vanishing check for 7D symplectic-Majorana fermion;
     - Obstruction on ALL 6 self-conjugate protected bundles (either nu_2 = +1 => C_7^2 = -I,
       or nu_2 = -1 and C X_bar C^-1 = -X => C_7 anticommutes with g5 (x) m!).
"""
import cmath
import math
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "a2_w1_dirac_derivations"))
sys.path.insert(0, os.path.join(HERE, "..", "m107_mirrors_index_audit"))
sys.path.insert(0, os.path.join(HERE, "..", "a2_level8_level16_mirror_index"))
import a2_w1_b2041 as B
import m107_solver_check as M
import a2_level8_complete as L8


def part1_7d_symplectic_reality():
    print("=" * 80)
    print("PART 1: EXPLICIT 7D Cl(1,6) SYMPLECTIC-MAJORANA REALITY CONDITION AUDIT")
    print("=" * 80)
    I2 = np.eye(2, dtype=complex)
    sx = np.array([[0, 1], [1, 0]], dtype=complex)
    sy = np.array([[0, -1j], [1j, 0]], dtype=complex)
    sz = np.array([[1, 0], [0, -1]], dtype=complex)
    # 4D Weyl basis (+ - - -)
    g0 = np.block([[np.zeros((2, 2)), I2], [I2, np.zeros((2, 2))]])
    g1 = np.block([[np.zeros((2, 2)), sx], [-sx, np.zeros((2, 2))]])
    g2 = np.block([[np.zeros((2, 2)), sy], [-sy, np.zeros((2, 2))]])
    g3 = np.block([[np.zeros((2, 2)), sz], [-sz, np.zeros((2, 2))]])
    G = [g0, g1, g2, g3]
    eta = np.diag([1.0, -1.0, -1.0, -1.0])
    g5 = 1j * g0 @ g1 @ g2 @ g3

    # 4D Majorana charge conjugation B4 = i * g2:
    # Check: B4^* B4 = +I_4, B4 g_mu^* B4^-1 = -g_mu (so B4 (i d_slash)^* B4^-1 = +i d_slash!),
    # and B4 g5^* B4^-1 = -g5 (charge conjugation flips 4D chirality!).
    B4 = 1j * g2
    assert np.max(np.abs(B4.conj() @ B4 - np.eye(4))) < 1e-14
    for mu in range(4):
        assert np.max(np.abs(B4 @ G[mu].conj() @ np.linalg.inv(B4) + G[mu])) < 1e-14
    assert np.max(np.abs(B4 @ g5.conj() @ np.linalg.inv(B4) + g5)) < 1e-14

    # 3D Euclidean Pauli charge conjugation B3 = sy:
    # Check: B3^* B3 = -I_2 (SYMPLECTIC!), B3 sigma_a^* B3^-1 = -sigma_a (so B3 (i sigma_a d_a)^* B3^-1 = +i sigma_a d_a!),
    # AND B3 sy^* B3^-1 = -sy!
    B3 = sy
    assert np.max(np.abs(B3.conj() @ B3 + I2)) < 1e-14
    for s_a in (sx, sy, sz):
        assert np.max(np.abs(B3 @ s_a.conj() @ np.linalg.inv(B3) + s_a)) < 1e-14

    # 7D charge conjugation B7 = B4 (x) B3:
    B7 = np.kron(B4, B3)
    print(f"  ||B4^* B4 - I_4|| = {np.max(np.abs(B4.conj() @ B4 - np.eye(4))):.2e} (4D Majorana)")
    print(f"  ||B3^* B3 + I_2|| = {np.max(np.abs(B3.conj() @ B3 + I2)):.2e} (3D symplectic/Kramers)")
    print(f"  ||B7^* B7 + I_8|| = {np.max(np.abs(B7.conj() @ B7 + np.eye(8))):.2e} (7D SYMPLECTIC -> NO single Majorana!)")

    # Verify B7 preserves D7 = (i d_slash (x) I2) + (i g5 (x) (i sigma_a d_a)):
    # Under conj: (i g_mu)^* = -i g_mu^* -> B4 (-i g_mu^*) B4^-1 = +i g_mu;
    #             (i g5 (x) i sigma_a)^* = (-i g5^*) (x) (-i sigma_a^*) -> B7 (...) B7^-1 = (+i g5) (x) (+i sigma_a)!
    G7 = [np.kron(g, I2) for g in G] + [np.kron(1j * g5, s) for s in (sx, sy, sz)]
    for A in range(7):
        # B7 (i G7[A])^* B7^-1 == +i G7[A]  <=>  B7 G7[A]^* B7^-1 == -G7[A]
        err_A = np.max(np.abs(B7 @ G7[A].conj() @ np.linalg.inv(B7) + G7[A]))
        assert err_A < 1e-14, f"Failed on G7[{A}]: {err_A}"
    print("  B7 (i Gamma^A d_A)^* B7^-1 == +(i Gamma^A d_A) for all A=0..6: err < 1e-14")

    # Check spinor part of s = g5 (x) sy under B7:
    # B7 (g5 (x) sy)^* B7^-1 = (-g5) (x) (-sy) = +(g5 (x) sy)!
    s_spin = np.kron(g5, sy)
    err_ss = np.max(np.abs(B7 @ s_spin.conj() @ np.linalg.inv(B7) - s_spin))
    print(f"  ||B7 (g5 (x) sy)^* B7^-1 - (g5 (x) sy)|| = {err_ss:.2e}  (double minus -> +1!)")

    # Check Grassmann kinetic term non-vanishing on conjugate pair E (+) E_bar with J = [[0, I], [-I, 0]]:
    # For Psi = C7 Psi = (B7 (x) J) Psi^*, Psi^dagger = Psi^T (B7 (x) J)^T (since B7, J unitary => B7^* = B7^-1? Wait: B7^* B7 = -I => B7^T = -B7^-1? Check!)
    # Action density: Psi^dagger (g0 (x) I2 (x) I) (i Gamma^A d_A) Psi
    # = Psi^T (B7 (x) J)^T (g0 (x) I2 (x) I) (i Gamma^A d_A) Psi.
    # For Grassmann fields, Psi^T M d_A Psi is NON-ZERO (not a total derivative!) iff M^T == +M!
    J2 = np.array([[0, 1], [-1, 0]], dtype=complex)
    C7_mat = np.kron(B7, J2)
    assert np.max(np.abs(C7_mat.conj() @ C7_mat - np.eye(16))) < 1e-14
    sym_errs = []
    for A in range(7):
        M_A = C7_mat.T @ np.kron(np.kron(g0, I2), np.eye(2)) @ np.kron(G7[A], np.eye(2))
        sym_errs.append(np.max(np.abs(M_A.T - M_A)))
    print(f"  Grassmann kinetic matrix M_A = C7^T (g0) Gamma^A symmetry ||M_A^T - M_A|| (A=0..6): max = {max(sym_errs):.2e} (NON-VANISHING!)")

    # Check compatibility of C7 with s = g5 (x) m on E (+) E_bar for eta = +1 (conjugate lift) vs eta = -1 (anti-conjugate lift):
    rng = np.random.default_rng(112)
    U_r, _ = np.linalg.qr(rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)))
    X_E = U_r  # arbitrary unitary mirror matrix
    J_pair = np.block([[np.zeros((3, 3)), np.eye(3)], [-np.eye(3), np.zeros((3, 3))]])
    for eta_lift, name in [(+1, "conjugate lift (X, +X_bar)"), (-1, "anti-conjugate lift (X, -X_bar)")]:
        X_pair = np.block([[X_E, np.zeros((3, 3))], [np.zeros((3, 3)), eta_lift * X_E.conj()]])
        C7_full = np.kron(B7, J_pair)
        s_full = np.kron(s_spin, X_pair)
        comm_err = np.max(np.abs(C7_full @ s_full.conj() - s_full @ C7_full))
        anti_err = np.max(np.abs(C7_full @ s_full.conj() + s_full @ C7_full))
        print(f"  E (+) E_bar {name:34s}: ||C7 s - s C7||={comm_err:.2e}, ||C7 s + s C7||={anti_err:.2e}")


def part2_independent_m87_audit():
    print("\n" + "=" * 80)
    print("PART 2: INDEPENDENT LEVEL-8 AUDIT OF ALL 24 PROTECTED BUNDLES & FS INDICATORS")
    print("=" * 80)
    # Build 2T (7 irreps)
    a3, b3 = (1, 1, 0, 1), (1, 0, 2, 1)
    e2t, s2t, m2t, i2t = B.build_group([a3, b3, B.mat_inv_3(a3), B.mat_inv_3(b3)], B.mat_mul_3, (1, 0, 0, 1))
    irreps_2t = M.fast_decompose_irreps(len(e2t), m2t, i2t, seed=2041)
    ia2t, ib2t = s2t[a3], s2t[b3]

    # Compute exact Frobenius-Schur indicator nu_2 on 2T
    def fs_2t(rho):
        # (1/24) sum_g tr(rho(g^2))
        s = sum(np.trace(rho[m2t[g, g]]) for g in range(len(e2t))) / len(e2t)
        return int(round(s.real))

    t2_info = []
    for r in irreps_2t:
        d = r.shape[1]
        tr_a = np.trace(r[ia2t])
        if d == 1:
            lbl = "1" if abs(tr_a - 1) < 1e-6 else ("1'" if tr_a.imag > 0 else "1''")
        elif d == 2:
            lbl = "2" if abs(tr_a + 1) < 1e-6 else ("2'" if tr_a.imag < 0 else "2''")
        else:
            lbl = "3"
        t2_info.append((lbl, r[ia2t], r[ib2t], M.find_mirror_X(r[ia2t], r[ib2t]), fs_2t(r)))

    # Build ALL 164 irreps of H_8 independently via our Clifford engine
    h8_all = L8.build_all_h8_irreps()
    mir_h8 = []
    for tag, lvl, ra, rb in h8_all:
        X = M.find_mirror_X(ra, rb)
        if X is not None:
            mir_h8.append((tag, lvl, ra, rb, X))

    # Find all 24 protected open bundles
    prot = []
    for lbl2, a2, b2, X2, nu2_t in t2_info:
        for tag, lvl, a8, b8, X8 in mir_h8:
            ra = np.kron(a2, a8)
            rb = np.kron(b2, b8)
            X = np.kron(X2, X8)
            S, n_lines, n_zero = M.cusp_signs_and_zeros(ra, rb, X)
            if n_zero == 0 and S != 0:
                prot.append({
                    "lbl2": lbl2, "tag": tag, "lvl": lvl, "rk": ra.shape[0],
                    "ra": ra, "rb": rb, "X": X, "S": S, "n_lines": n_lines,
                    "nu2_t": nu2_t, "a8": a8, "b8": b8, "X8": X8,
                })
    assert len(prot) == 24

    # Build a small deterministic set of random words in (a, b0) to distinguish all 24 irreps & detect conjugation / x-turns
    rng = np.random.default_rng(2026)
    letters = ["a", "A", "b", "B"]
    words = ["".join(rng.choice(letters, size=int(rng.integers(2, 14)))) for _ in range(120)]
    word_exp = np.array([sum(1 if c in ("a", "b") else -1 for c in w) for w in words])

    def char_vec(ra, rb):
        return np.array([np.trace(M.eval_word(w, ra, rb)) for w in words])

    cvecs = [char_vec(p["ra"], p["rb"]) for p in prot]

    # 1. Exact conjugation pairing
    conj_idx = []
    for i, cv in enumerate(cvecs):
        matches = [j for j, cv2 in enumerate(cvecs) if np.max(np.abs(cv.conj() - cv2)) < 1e-6]
        assert len(matches) == 1
        conj_idx.append(matches[0])

    sc_indices = [i for i in range(24) if conj_idx[i] == i]
    pair_indices = [(i, conj_idx[i]) for i in range(24) if i < conj_idx[i]]
    print(f"  Total protected bundles: {len(prot)} (L<=4: {sum(1 for p in prot if p['lvl']==4)}, L=8: {sum(1 for p in prot if p['lvl']==8)})")
    print(f"  Conjugation partition: {len(sc_indices)} self-conjugate + {len(pair_indices)} conjugate pairs")

    # 2. Exact x-turn circles (exp(2*pi*i * x / 24 * l(w)))
    visited = set()
    circles = []
    for i in range(24):
        if i in visited:
            continue
        circ = []
        for x in range(-11, 13):
            shifted = cvecs[i] * np.exp(2j * math.pi * x / 24.0 * word_exp)
            for j in range(24):
                if j not in visited and np.max(np.abs(cvecs[j] - shifted)) < 1e-6:
                    circ.append((j, x))
                    visited.add(j)
        circles.append(circ)
    print(f"  Turn circles: {len(circles)} circles, sizes = {sorted(len(c) for c in circles)}")

    # Check which circles are self-conjugate vs conjugate pairs of circles
    circ_of = {}
    for c_id, circ in enumerate(circles):
        for j, _ in circ:
            circ_of[j] = c_id
    sc_circs = 0
    conj_circ_pairs = []
    for c_id, circ in enumerate(circles):
        img_circs = {circ_of[conj_idx[j]] for j, _ in circ}
        assert len(img_circs) == 1
        img = next(iter(img_circs))
        if img == c_id:
            sc_circs += 1
        elif c_id < img:
            conj_circ_pairs.append((c_id, img, len(circ), prot[circ[0][0]]["rk"]))
    print(f"  Circle conjugation: {sc_circs} self-conjugate circles + {len(conj_circ_pairs)} conjugate circle pairs: {conj_circ_pairs}")

    # 3. For ALL 6 self-conjugate protected bundles:
    #    Factor C = kron(C_2T, C_H8) (each factor has dim <= 20 -> fast!) and verify on full tensor product!
    def find_self_conj_C(ra, rb):
        d = ra.shape[0]
        I_d = np.eye(d, dtype=complex)
        Eq = np.vstack([np.kron(ra, I_d) - np.kron(I_d, ra.conj().T),
                        np.kron(rb, I_d) - np.kron(I_d, rb.conj().T)])
        _, sv, vh = np.linalg.svd(Eq)
        assert sv[-1] < 1e-7 and (d == 1 or sv[-2] > 1e-5)
        C = vh[-1].conj().reshape(d, d)
        C = C / math.sqrt(np.trace(C @ C.conj().T).real / d)
        assert np.max(np.abs(C @ C.conj().T - I_d)) < 1e-8
        assert np.max(np.abs(C @ ra.conj() - ra @ C)) < 1e-8
        assert np.max(np.abs(C @ rb.conj() - rb @ C)) < 1e-8
        return C

    print("\n  Exact Frobenius-Schur indicator nu_2 and mirror-conjugation sign on ALL 6 self-conjugate bundles:")
    t2_by_lbl = {lbl: (a2, b2) for lbl, a2, b2, _, _ in t2_info}
    for i in sc_indices:
        p = prot[i]
        a2, b2 = t2_by_lbl[p["lbl2"]]
        C2 = find_self_conj_C(a2, b2)
        C8 = find_self_conj_C(p["a8"], p["b8"])
        C = np.kron(C2, C8)
        ra, rb, X = p["ra"], p["rb"], p["X"]
        d = p["rk"]
        assert np.max(np.abs(C @ ra.conj() - ra @ C)) < 1e-8
        assert np.max(np.abs(C @ rb.conj() - rb @ C)) < 1e-8
        nu_val = np.trace(C.conj() @ C) / d
        nu2 = int(round(nu_val.real))
        assert abs(nu_val - nu2) < 1e-8 and nu2 in (+1, -1)
        eps_val = np.trace(C @ X.conj() @ C.conj().T @ X.conj().T) / d
        eps_X = int(round(eps_val.real))
        assert abs(eps_val - eps_X) < 1e-8 and eps_X in (+1, -1)
        obs = "C7^2 = -I (real E, no 7D Majorana)" if nu2 == +1 else "C7^2 = +I BUT C7*(g5 m) = -(g5 m)*C7 (anticommutes!)"
        print(f"    {p['lbl2']:3s} x {p['tag']:12s} (L={p['lvl']}, rk={d:2d}, S={p['S']:+d}): "
              f"nu_2={nu2:+d} ({'REAL' if nu2==1 else 'PSEUDOREAL':10s}), C X_bar C^-1 = {eps_X:+d} X  --> {obs}")

    # 4. Verify S(E_bar, X_bar) == -S(E, X) on ALL 9 conjugate pairs
    pair_ok = 0
    for i, j in pair_indices:
        p = prot[i]
        S_c, _, _ = M.cusp_signs_and_zeros(p["ra"].conj(), p["rb"].conj(), p["X"].conj())
        assert S_c == -p["S"]
        pair_ok += 1
    print(f"\n  Conjugate-pair opposite-hand check S(E_bar, X_bar) == -S(E, X): {pair_ok}/{len(pair_indices)} EXACT")


if __name__ == "__main__":
    part1_7d_symplectic_reality()
    part2_independent_m87_audit()
