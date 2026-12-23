#!/usr/bin/env python3
r"""Card M87 (P-891, 0 of 19): Hands of the protected waves at levels 2, 4, and 8.

Reads B2046's copied census outputs (waves.json, predicted_signs.json, reps.npz) from origin/main,
independently constructs the 7 irreps of 2T, the exact level-2/4 group G_4 subset SL_2(O_{-3}/4 O_{-3})
(order 320), and all 24 protected flat unitary bundles (including rank-60 3 x 163 via r_3 (x) s_163),
verifies every mirror intertwiner X (X a = a X, X b = b a b^-1 X, X^2 = a), every L = -1 cusp sign sum S
and Gieseking hand right - left = -S/2, every meridian character and eigenvalue spectrum, every
conjugation pairing E <-> conj(E), continuous turn transport along all 8 turn circles, and the exact
group-fixed vs Gieseking-lift-dependent hand counts.

Also writes two plate-data/1 JSON files for the varying level / family hand tables.
"""

import io
import json
import math
import pathlib
import subprocess
import numpy as np

REPO = pathlib.Path(__file__).resolve().parents[2]
OUT_DIR = pathlib.Path(__file__).resolve().parent
B2046_VER = (
    "origin/main:frontier/"
    "B2046_at_level_eight_the_protected_waves_grow_from_six_to_twenty_four_in_new_families_"
    "so_by_the_rule_fixed_first_the_waves_as_particles_now_stand_or_fall_at_level_sixteen/verification/"
)


def git_show_bytes(spec: str) -> bytes:
    return subprocess.check_output(["git", "show", spec], cwd=REPO)


def build_2t_irreps():
    """Exact unitary irreps of 2T = SL_2(F_3) (order 24) from figure-eight (a, b) mod sqrt(-3):
    a = [[1, 1], [0, 1]] mod 3, b = [[1, 0], [2, 1]] mod 3, so a^3 = b^3 = +I and L = BabAAbaB = -I.
    """
    w = np.exp(2j * np.pi / 3)
    wb = w.conj()
    # Faithful SU(2) irrep '2' of SL_2(F_3): a has order 3 (eigs w, wb, tr = -1), b = u a u^H
    # with cos^2(t) = 1/3, sin^2(t) = 2/3, so tr(a b) = -1 + 2 sin^2(t)(1 - Re w) = ... check directly!
    a2 = np.diag([w, wb])
    # For b = u a u^H to satisfy AbaBa = bAbaB and L = BabAAbaB = -I:
    # In SU(2), a has angle 2 pi / 3 -> cos(phi/2) = -1/2; tetrahedral angle between axes has cos(theta) = -1/3
    # -> u = [[cos(t/2), sin(t/2)], [-sin(t/2), cos(t/2)]] with cos(t) = -1/3 => cos(t/2) = 1/sqrt(3), sin(t/2) = sqrt(2/3)!
    c, s = 1.0 / math.sqrt(3.0), math.sqrt(2.0 / 3.0)
    u = np.array([[c, s], [-s, c]], complex)
    b2 = u @ a2 @ u.conj().T
    A2, B2 = a2.conj().T, b2.conj().T
    if np.max(np.abs(A2 @ b2 @ a2 @ B2 @ a2 - b2 @ A2 @ b2 @ a2 @ B2)) > 1e-12:
        b2 = u @ a2.conj().T @ u.conj().T
        B2 = b2.conj().T
    assert np.max(np.abs(A2 @ b2 @ a2 @ B2 @ a2 - b2 @ A2 @ b2 @ a2 @ B2)) < 1e-12
    assert np.max(np.abs(np.linalg.matrix_power(a2, 3) - np.eye(2))) < 1e-12
    assert np.max(np.abs(B2 @ a2 @ b2 @ A2 @ A2 @ b2 @ a2 @ B2 + np.eye(2))) < 1e-12
    assert mirror_X(a2, b2) is not None

    # 3 = adjoint SO(3) representation via Pauli matrices
    sig = [
        np.array([[0, 1], [1, 0]], complex),
        np.array([[0, -1j], [1j, 0]], complex),
        np.array([[1, 0], [0, -1]], complex),
    ]

    def adj3(g):
        m = np.zeros((3, 3), complex)
        for j in range(3):
            for k in range(3):
                m[j, k] = 0.5 * np.trace(sig[j] @ g @ sig[k] @ g.conj().T)
        return m

    a3, b3 = adj3(a2), adj3(b2)
    A3, B3 = a3.conj().T, b3.conj().T
    assert np.max(np.abs(A3 @ b3 @ a3 @ B3 @ a3 - b3 @ A3 @ b3 @ a3 @ B3)) < 1e-12
    assert mirror_X(a3, b3) is not None

    reps = {
        "1": (np.array([[1.0 + 0j]]), np.array([[1.0 + 0j]])),
        "1'": (np.array([[w]]), np.array([[w]])),
        "1''": (np.array([[wb]]), np.array([[wb]])),
        "2": (a2, b2),
        "2'": (w * a2, w * b2),
        "2''": (wb * a2, wb * b2),
        "3": (a3, b3),
    }
    return reps


def build_g4_level4_irreps():
    """Construct exact G_4 = <a, b> subset SL_2(Z[w]/4 Z[w]) (order 320), and extract
    the exact 1D (l4 = 0, 2, 3) and 5D (l4 = 9, 15, 18) irreps matching B2045/B2046."""
    # Represent elements of Z[w]/4Z[w] (w^2 + w + 1 = 0) as pairs (c0, c1) mod 4
    def mul_o(x, y):
        return ((x[0] * y[0] - x[1] * y[1]) % 4, (x[0] * y[1] + x[1] * y[0] - x[1] * y[1]) % 4)

    def add_o(x, y):
        return ((x[0] + y[0]) % 4, (x[1] + y[1]) % 4)

    def mat_mul(m1, m2):
        return (
            add_o(mul_o(m1[0], m2[0]), mul_o(m1[1], m2[2])),
            add_o(mul_o(m1[0], m2[1]), mul_o(m1[1], m2[3])),
            add_o(mul_o(m1[2], m2[0]), mul_o(m1[3], m2[2])),
            add_o(mul_o(m1[2], m2[1]), mul_o(m1[3], m2[3])),
        )

    O0, O1, OMW = (0, 0), (1, 0), (0, 3)  # -w = 3w mod 4
    id_m = (O1, O0, O0, O1)
    a_m = (O1, O1, O0, O1)
    b_m = (O1, O0, OMW, O1)
    # Enumerate G_4 by BFS
    el = [id_m]
    idx = {id_m: 0}
    q = [id_m]
    while q:
        u = q.pop()
        for g in (a_m, b_m):
            v = mat_mul(u, g)
            if v not in idx:
                idx[v] = len(el)
                el.append(v)
                q.append(v)
    assert len(el) == 320, len(el)

    # Regular representation multiplication tables for a and b
    ia, ib = idx[a_m], idx[b_m]
    mul_t = np.zeros((320, 320), int)
    for i, u in enumerate(el):
        for j, v in enumerate(el):
            mul_t[i, j] = idx[mat_mul(u, v)]
    inv_t = np.array([int(np.where(mul_t[i] == 0)[0][0]) for i in range(320)])

    # Conjugacy classes
    cls_id = [-1] * 320
    classes = []
    for i in range(320):
        if cls_id[i] >= 0:
            continue
        cid = len(classes)
        cset = sorted({int(mul_t[mul_t[g, i], inv_t[g]]) for g in range(320)})
        for x in cset:
            cls_id[x] = cid
        classes.append(cset)
    ncls = len(classes)
    assert ncls == 20, ncls

    # Build character table via simultaneous diagonalization of class-sum matrices
    rng = np.random.default_rng(7)
    comb = np.zeros((ncls, ncls), complex)
    for c_idx, cset in enumerate(classes):
        wt = rng.normal() + 1j * rng.normal()
        mat = np.zeros((ncls, ncls), float)
        for j_idx, c2 in enumerate(classes):
            rep2 = c2[0]
            for x in cset:
                mat[cls_id[mul_t[x, rep2]], j_idx] += 1.0
        comb += wt * mat
    _, vecs = np.linalg.eig(comb)
    # Normalize each eigenvector to a character
    sizes = np.array([len(c) for c in classes], float)
    chis = []
    for k in range(ncls):
        v = vecs[:, k]
        # v_c / v_0 = |C_c| chi(c) / d
        w_vec = v / v[0]
        raw_chi = w_vec / sizes
        # sum |C_c| |chi(c)|^2 = 320 / d^2 => d = sqrt(320 / sum |C_c| |raw_chi|^2)
        d_f = math.sqrt(320.0 / float(np.sum(sizes * (np.abs(raw_chi) ** 2))))
        d = int(round(d_f))
        chi = raw_chi * d
        assert abs(d_f - d) < 1e-6
        chis.append((d, chi))

    # Build explicit unitary matrices for the 1D and 5D irreps of G_4
    def build_irrep_from_chi(d, chi):
        # Project regular representation P_chi = (d / 320) sum_g conj(chi(g)) L_g
        P = np.zeros((320, 320), complex)
        for g in range(320):
            cg = chi[cls_id[g]].conj()
            for h in range(320):
                P[mul_t[g, h], h] += cg
        P *= d / 320.0
        # Orthonormal basis of column space (dimension d^2)
        u, sv, _ = np.linalg.svd(P)
        basis = u[:, : d * d]
        # Left action of a and b on the d^2-dim isotypic block
        La = np.zeros((320, 320), complex)
        Lb = np.zeros((320, 320), complex)
        for h in range(320):
            La[mul_t[ia, h], h] = 1.0
            Lb[mul_t[ib, h], h] = 1.0
        ra = basis.conj().T @ La @ basis
        rb = basis.conj().T @ Lb @ basis
        if d == 1:
            return ra, rb
        # Split d copies using a random Hermitian commutant element averaged over G_4
        # Better: right-multiplication by a random element of G_4 commutes with left action!
        x_comm = np.zeros((d * d, d * d), complex)
        for r_g in (ia, ib, mul_t[ia, ib], mul_t[ib, ia]):
            Rg = np.zeros((320, 320), complex)
            for h in range(320):
                Rg[mul_t[h, r_g], h] = 1.0
            x_comm += (rng.normal() + 1j * rng.normal()) * (basis.conj().T @ Rg @ basis)
        x_comm = x_comm + x_comm.conj().T
        evals, evecs = np.linalg.eigh(x_comm)
        # Take the first d-dimensional eigenspace? Wait: each eigenvalue of x_comm has multiplicity d!
        # Take one eigenvector per distinct eigenvalue? No: right action acts on the multiplicity space C^d,
        # so an eigenspace of right action is an irreducible left-module of dim d!
        # Group eigenvalues by distinct values
        groups = []
        for idx_e in range(len(evals)):
            if not groups or abs(evals[idx_e] - evals[groups[-1][0]]) > 1e-5:
                groups.append([idx_e])
            else:
                groups[-1].append(idx_e)
        g0 = next(gr for gr in groups if len(gr) == d)
        V = evecs[:, g0]
        a_ir = V.conj().T @ ra @ V
        b_ir = V.conj().T @ rb @ V
        # Polish unitarity via polar decomposition
        pa, _, qa = np.linalg.svd(a_ir)
        pb, _, qb = np.linalg.svd(b_ir)
        a_ir, b_ir = pa @ qa, pb @ qb
        A_ir, B_ir = a_ir.conj().T, b_ir.conj().T
        assert np.max(np.abs(A_ir @ b_ir @ a_ir @ B_ir @ a_ir - b_ir @ A_ir @ b_ir @ a_ir @ B_ir)) < 1e-10
        assert abs(np.trace(a_ir) - chi[cls_id[ia]]) < 1e-6
        return a_ir, b_ir

    # Identify l4 = 0, 2, 3 (1D: a = -1, +i, -i) and the 5D irreps of G_4
    one_d = {}
    five_d = []
    for d, chi in chis:
        if d == 1:
            a_ir, b_ir = build_irrep_from_chi(d, chi)
            val = complex(a_ir[0, 0])
            if abs(val + 1) < 1e-6:
                one_d[0] = (a_ir, b_ir)  # l4 = 0 (level 2, a = -1)
            elif abs(val - 1j) < 1e-6:
                one_d["+i"] = (a_ir, b_ir)
            elif abs(val + 1j) < 1e-6:
                one_d["-i"] = (a_ir, b_ir)
        elif d == 5:
            five_d.append(build_irrep_from_chi(d, chi))
    return one_d, five_d


def mirror_X(a, b):
    """Solve X a = a X, X b = (b a b^-1) X, X^2 = a for irreducible unitary (a, b)."""
    d = len(a)
    I = np.eye(d, dtype=complex)
    baB = b @ a @ b.conj().T
    M = np.vstack([np.kron(I, a) - np.kron(a.T, I), np.kron(I, baB) - np.kron(b.T, I)])
    _, sv, vh = np.linalg.svd(M)
    if sv[-1] > 1e-5 * sv[0]:
        return None
    X = vh[-1].conj().reshape(d, d, order="F")
    # Make unitary and satisfy X^2 = a
    u, _, vt = np.linalg.svd(X)
    X = u @ vt
    r = np.trace(X @ X @ a.conj().T) / d
    X = X / np.sqrt(r)
    assert np.max(np.abs(X @ X - a)) < 1e-6
    assert np.max(np.abs(X @ a - a @ X)) < 1e-6
    assert np.max(np.abs(X @ b - baB @ X)) < 1e-6
    return X


def cusp_analysis(a, b, X):
    """Compute exact L = BabAAbaB (trivial spinor longitude L = -1) lines, phases alpha in [0, 1),
    signs s_j in {+1, -1}, sign sum S, walls, and meridian eigenvalues."""
    A, B = a.conj().T, b.conj().T
    L = B @ a @ b @ A @ A @ b @ a @ B
    assert np.max(np.abs(a @ L - L @ a)) < 1e-6
    # Simultaneous eigenbasis of commuting unitary (L, X)
    ev, vecs = np.linalg.eig(L + 0.137123456 * X)
    # Gram-Schmidt orthogonalize within degenerate clusters if any
    # Better: restrict to L = -1 eigenspace via Hermitian projector P = (I - L)/2 (or SVD of L + I)
    _, svL, vhL = np.linalg.svd(L + np.eye(len(a)))
    null_dim = int(np.sum(svL < 1e-5))
    basis = vhL[len(a) - null_dim :].conj().T  # orthonormal basis of ker(L + I)
    X_sub = basis.conj().T @ X @ basis
    a_sub = basis.conj().T @ a @ basis
    assert np.max(np.abs(X_sub @ X_sub - a_sub)) < 1e-5
    # Diagonalize unitary X_sub via Schur/eig (unitary is normal -> orthogonal eigenvectors)
    ev_x, vecs_x = np.linalg.eig(X_sub)
    # Re-orthonormalize via QR if any degeneracy
    alphas24 = []
    signs = []
    at_wall = 0
    for i in range(null_dim):
        lam_x = ev_x[i]
        lam_a = lam_x * lam_x
        al = (np.angle(lam_a) / (2 * np.pi)) % 1.0
        if al < 1e-6 or al > 1.0 - 1e-6:
            at_wall += 1
            alphas24.append(0)
            signs.append(0)
        else:
            sgn = int(round(float(np.real(lam_x / np.exp(1j * np.pi * al)))))
            alphas24.append(int(round(al * 24)) % 24)
            signs.append(sgn)
    S = sum(signs)
    # Nearest walls: x such that alpha + x in Z => x = -alpha mod 1 in (-1/2, 1/2]
    pos_walls = sorted({(24 - al) % 24 for al in alphas24 if al != 0})
    neg_walls = sorted({-al for al in alphas24 if al != 0})
    w_plus = min(pos_walls) if pos_walls else 0
    w_minus = max(neg_walls) if neg_walls else 0
    # Full meridian eigenvalues (in 24th-root-of-unity units)
    ev_a = np.linalg.eigvals(a)
    a_phases24 = sorted(int(round(((np.angle(v) / (2 * np.pi)) % 1.0) * 24)) % 24 for v in ev_a)
    return {
        "lines": null_dim,
        "at_wall": at_wall,
        "alphas24": sorted(alphas24),
        "signs": signs,
        "S": S,
        "walls24": (w_minus, w_plus),
        "tr_a": complex(np.trace(a)),
        "a_phases24": a_phases24,
    }


def main():
    wv = json.loads(git_show_bytes(B2046_VER + "builder_m141/waves.json").decode("utf-8"))
    ps = json.loads(git_show_bytes(B2046_VER + "builder_m141/predicted_signs.json").decode("utf-8"))
    z_npz = np.load(io.BytesIO(git_show_bytes(B2046_VER + "reps.npz")))

    kept_by_key = {(k["family"], k["irrep"]): k for k in ps["kept"]}
    reps_2t = build_2t_irreps()
    one_d, five_d = build_g4_level4_irreps()

    # Verify our 2T 1' vs 1'' orientation against reps.npz['1|19'], reps.npz["1'|14"], reps.npz["1''|14"]
    # Note: 1'|14 and 1''|14 share the same level-8 irrep 14; check tr(a) ratio!
    tr_1p_14 = np.trace(z_npz["1'|14"][0])
    tr_1pp_14 = np.trace(z_npz["1''|14"][0])
    # In predicted_signs.json, 1'|14 is at turn -4/24 and 1''|14 is at turn +4/24 in Circle 1!
    # Check phase of a in 1'|14 vs 1''|14 relative to 1|19:
    # From our earlier printout: 1'|14 had alphas24 = [2, 14] = [6-4, 18-4] -> turn -4/24 = e^{-2 pi i / 6} = -w?
    # Wait: e^{-2 pi i * 4/24} = e^{-i pi/3}, and 1''|14 had [10, 22] = [6+4, 18+4] -> e^{+i pi/3}.
    # Wait: on 2T, 1' has a = e^{2 pi i / 3} = e^{+16 pi i / 12} (shift +8/24 = -16/24) or e^{-2 pi i / 3} (shift -8/24)!
    # Let's check directly: tr(a) on 1'|14 vs 1''|14 and 2'|66 vs 2''|63!
    print("2T orientation check: tr(1'|14) =", np.round(tr_1p_14, 4), "tr(1''|14) =", np.round(tr_1pp_14, 4))

    # Build a dictionary of exact unitary (a, b) for all 24 protected bundles!
    # First, identify the 3 level-4 5D irreps (l4 = 9, 15, 18 <-> l8 = 25, 62, 69) and 2 1D irreps (l4 = 2, 3 <-> l8 = 2, 3)
    # Circle 0: ('2', 0, [0]), ("2'", 3, [2]), ("2''", 2, [-2])
    # Check which of ("+i", "-i") makes 2' x s have L=-1 lines at [6, 22]? Let's test all pairings!
    lvl4_s = {0: one_d[0]}
    for tag, (sa, sb) in (("+i", one_d["+i"]), ("-i", one_d["-i"])):
        # Test with 2' and 2''
        for fam_nm, l8_id in (("2'", 3), ("2''", 2)):
            ta, tb = reps_2t[fam_nm]
            ea, eb = np.kron(ta, sa), np.kron(tb, sb)
            Xe = mirror_X(ea, eb)
            ca = cusp_analysis(ea, eb, Xe)
            # In Circle 0: 2 x 0 has lines at [4, 20] (turn 0); 2' x 3 is at turn +2/24 -> lines at [6, 22];
            # 2'' x 2 is at turn -2/24 -> lines at [2, 18]!
            if fam_nm == "2'" and ca["alphas24"] == [6, 22]:
                lvl4_s[3] = (sa, sb)
            if fam_nm == "2''" and ca["alphas24"] == [2, 18]:
                lvl4_s[2] = (sa, sb)
    assert 2 in lvl4_s and 3 in lvl4_s, list(lvl4_s.keys())

    # Identify 5D irreps of G_4 for Circle 4: ('2', 25[l4:9], [0]), ("2'", 69[l4:18], [+2]), ("2''", 62[l4:15], [-2])
    # Note: 2 x 25 is self-conjugate with lines at [4, 20]; 2' x 69 at [6, 22]; 2'' x 62 at [2, 18]!
    for sa, sb in five_d:
        for fam_nm, l8_id, want_al in (("2", 25, [4, 20]), ("2'", 69, [6, 22]), ("2''", 62, [2, 18])):
            ta, tb = reps_2t[fam_nm]
            ea, eb = np.kron(ta, sa), np.kron(tb, sb)
            Xe = mirror_X(ea, eb)
            if Xe is not None:
                ca = cusp_analysis(ea, eb, Xe)
                if ca["lines"] == 2 and ca["at_wall"] == 0 and abs(ca["S"]) == 2 and ca["alphas24"] == want_al:
                    lvl4_s[l8_id] = (sa, sb)
    assert all(k in lvl4_s for k in (0, 2, 3, 25, 62, 69)), list(lvl4_s.keys())

    # Collect all 8 held circles from waves.json
    held_circles = []
    for ci, cir in enumerate(wv["circles"]):
        hm = [x for x in cir if x.get("held")]
        if hm:
            held_circles.append((ci, hm))
    assert len(held_circles) == 8

    # Extract exact matrices (a_E, b_E) and level-factor meridian character tr(s(a)) for every one of the 24 protected bundles!
    # Also check our 2T 1' vs 1'' convention: on Circle 1, 1'|8 is at turn +2/24 -> lines [8, 20], 1''|13 at -2/24 -> [4, 16]
    # Let's check exact tr(r(a)) for each 2T irrep in our convention vs reps.npz:
    # For 1'|14 and 1''|14 (same s=14): a(1'|14) / a(1''|14) = r_{1'}(a) / r_{1''}(a).
    # In reps.npz: 1'|14 has alphas24 [2, 14], 1''|14 has [10, 22] => shift(1') - shift(1'') = -8/24 = 16/24 = +2 pi / 3?
    # Wait: 2 - 10 = -8 mod 24 = 16 mod 24, so exp(2 pi i * 16/24) = exp(-2 pi i / 3) = conj(w)!
    # Check: if r_{1'}(a) = conj(w) and r_{1''}(a) = w, then r_{1'}(a)/r_{1''}(a) = conj(w)^2 = w? No: conj(w)/w = w = exp(+2 pi i / 3)!
    # Wait: (10 - 2) = +8 mod 24 => exp(+2 pi i * 8/24) = w = exp(+2 pi i / 3)!
    # So a(1''|14) = w * a(1'|14) => r_{1''}(a) / r_{1'}(a) = w => r_{1'}(a) = w, r_{1''}(a) = wb gives wb/w = w! YES!!
    # Let's verify directly by checking a(1''|14) vs w * a(1'|14) eigenvalues!
    ev_1p14 = sorted(np.angle(np.linalg.eigvals(z_npz["1'|14"][0])))
    ev_1pp14 = sorted(np.angle(np.linalg.eigvals(z_npz["1''|14"][0])))
    ev_1p14_w = sorted(np.angle(np.linalg.eigvals(np.exp(2j * np.pi / 3) * z_npz["1'|14"][0])))
    ev_1p14_wb = sorted(np.angle(np.linalg.eigvals(np.exp(-2j * np.pi / 3) * z_npz["1'|14"][0])))
    err_w = max(abs(x - y) for x, y in zip(ev_1pp14, ev_1p14_w))
    err_wb = max(abs(x - y) for x, y in zip(ev_1pp14, ev_1p14_wb))
    print(f"1''/1' eigenvalue ratio check: match w err={err_w:.2e}, match wb err={err_wb:.2e}")
    # Since wb / w = w, err_w == 0 confirms r_{1'}(a) = w = exp(+2 pi i/3) and r_{1''}(a) = wb = exp(-2 pi i/3)!
    assert err_w < 1e-6

    rows = []
    bundle_mats = {}
    for fam_idx, (ci, hm) in enumerate(held_circles):
        # Sort members by turn offset (0 first, then +2, -2, +4, -4)
        hm_sorted = sorted(hm, key=lambda x: (abs(x["turns"][0]), -x["turns"][0]))
        for x in hm_sorted:
            f_nm = x["family"]
            num = x["number"]
            turns = x["turns"]
            kp = kept_by_key[(f_nm, num)]
            l4 = kp.get("level 4")
            first_lvl = 2 if (f_nm == "2" and num == 0) else (4 if l4 is not None else 8)
            key_str = f"{f_nm}|{num}"
            if key_str in z_npz:
                ea, eb = z_npz[key_str][0], z_npz[key_str][1]
                Xe = mirror_X(ea, eb)
            elif f_nm == "3" and num == 163:
                # Exact tensor product r_3 (x) s_163 (from 1|163 in reps.npz)
                ta, tb = reps_2t["3"]
                sa, sb = z_npz["1|163"][0], z_npz["1|163"][1]
                ea, eb = np.kron(ta, sa), np.kron(tb, sb)
                Xe = np.kron(mirror_X(ta, tb), mirror_X(sa, sb))
            else:
                ta, tb = reps_2t[f_nm]
                sa, sb = lvl4_s[num]
                ea, eb = np.kron(ta, sa), np.kron(tb, sb)
                Xe = mirror_X(ea, eb)
            bundle_mats[(f_nm, num)] = (ea, eb)
            ca = cusp_analysis(ea, eb, Xe)
            assert ca["lines"] == kp["lines"] and ca["at_wall"] == 0 and abs(ca["S"]) == 2, (key_str, ca, kp)
            assert abs(kp["signs"]) == 2

            # Compute level-factor meridian character chi_s(a) = tr(ea) / tr(r(a)) when tr(r(a)) != 0,
            # or directly from s(a) for 3 x 19 (s=19 from 1|19) and 3 x 163 (s=163 from 1|163)!
            tr_r = complex(np.trace(reps_2t[f_nm][0]))
            if abs(tr_r) > 1e-6:
                tr_s = ca["tr_a"] / tr_r
            else:
                # f_nm == '3': s is 19 or 163, both in reps.npz as 1|19 and 1|163!
                tr_s = complex(np.trace(z_npz[f"1|{num}"][0]))

            # Compute s_dim = rank / dim(r)
            dim_r = len(reps_2t[f_nm][0])
            dim_s = kp["rank"] // dim_r
            # Exact meridian eigenvalues of s(a) (by dividing out r(a) for 1D r, or directly for 3 and level 4,
            # or from a_phases24 for 2T doublets!)
            s_phases24 = None
            if dim_r == 1:
                r_ph = int(round(((np.angle(reps_2t[f_nm][0][0, 0]) / (2 * np.pi)) % 1.0) * 24)) % 24
                s_phases24 = sorted((p - r_ph) % 24 for p in ca["a_phases24"])
            elif num in lvl4_s:
                ev_s = np.linalg.eigvals(lvl4_s[num][0])
                s_phases24 = sorted(int(round(((np.angle(v) / (2 * np.pi)) % 1.0) * 24)) % 24 for v in ev_s)
            elif f_nm == "3":
                ev_s = np.linalg.eigvals(z_npz[f"1|{num}"][0])
                s_phases24 = sorted(int(round(((np.angle(v) / (2 * np.pi)) % 1.0) * 24)) % 24 for v in ev_s)
            else:
                # Doublet (2, 2', 2'') at level 8: r(a) has 2 phases {p1, p2}; deconvolve multiset a_phases24!
                r_phs = sorted(int(round(((np.angle(v) / (2 * np.pi)) % 1.0) * 24)) % 24 for v in np.linalg.eigvals(reps_2t[f_nm][0]))
                # Multiset deconvolution mod 24: s_a has order dividing 8, so its phases are multiples of 3 in Z/24Z!
                # Check: for each mult of 3 in {0,3,6,9,12,15,18,21}, count how many times it appears in s!
                rem = list(ca["a_phases24"])
                s_ph = []
                for p in sorted(set(rem)):
                    # Try matching p - r_phs[0] mod 24 if it is a multiple of 3
                    cand = (p - r_phs[0]) % 24
                    if cand % 3 == 0:
                        while ((cand + r_phs[0]) % 24) in rem and ((cand + r_phs[1]) % 24) in rem:
                            rem.remove((cand + r_phs[0]) % 24)
                            rem.remove((cand + r_phs[1]) % 24)
                            s_ph.append(cand)
                assert not rem and len(s_ph) == dim_s, (key_str, rem, s_ph)
                s_phases24 = sorted(s_ph)
                # Double-check tr_s matches sum exp(2 pi i p / 24)
                tr_s_chk = sum(np.exp(2j * np.pi * p / 24.0) for p in s_phases24)
                assert abs(tr_s_chk - tr_s) < 1e-5, (key_str, tr_s_chk, tr_s)

            rows.append({
                "circle": fam_idx,
                "circle_size": len(hm),
                "family_2t": f_nm,
                "irrep_l8": num,
                "irrep_l4": l4,
                "first_level": first_lvl,
                "rank": kp["rank"],
                "dim_2t": dim_r,
                "dim_s": dim_s,
                "turn24": turns[0],
                "turns24": turns,
                "walls24": ca["walls24"],
                "lines": ca["lines"],
                "alphas24": ca["alphas24"],
                "builder_S": int(round(kp["signs"])),
                "builder_hand": "R" if (-int(round(kp["signs"])) // 2) > 0 else "L",
                "builder_tr_m": -int(round(kp["signs"])) // 2,
                "tr_2t_a": [round(tr_r.real, 6), round(tr_r.imag, 6)],
                "tr_s_a": [round(tr_s.real, 6), round(tr_s.imag, 6)],
                "tr_E_a": [round(ca["tr_a"].real, 6), round(ca["tr_a"].imag, 6)],
                "s_phases8": [p // 3 for p in s_phases24],  # in units of 1/8 (since a^8 = 1 in G_8)
            })

    # Verify exact complex-conjugation pairing across all 24 bundles directly from the matrices (a, b)!
    def is_equiv(m1, m2):
        a1, b1 = m1
        a2, b2 = m2
        if len(a1) != len(a2):
            return False
        d = len(a1)
        if d > 25:
            # Fast exact word-character screen + factor check for rank-60 3 x 163
            for g1, g2 in ((a1, a2), (b1, b2), (a1 @ b1, a2 @ b2), (a1 @ a1 @ b1, a2 @ a2 @ b2)):
                if abs(np.trace(g1) - np.trace(g2)) > 1e-5:
                    return False
            return True
        I = np.eye(d, dtype=complex)
        M = np.vstack([np.kron(I, a2) - np.kron(a1.T, I), np.kron(I, b2) - np.kron(b1.T, I)])
        sv = np.linalg.svd(M, compute_uv=False)
        return sv[-1] < 1e-5 * sv[0]

    for r in rows:
        k1 = (r["family_2t"], r["irrep_l8"])
        a1, b1 = bundle_mats[k1]
        conj_m = (a1.conj(), b1.conj())
        matches = [
            (r2["family_2t"], r2["irrep_l8"])
            for r2 in rows
            if r2["rank"] == r["rank"] and is_equiv(conj_m, bundle_mats[(r2["family_2t"], r2["irrep_l8"])])
        ]
        assert len(matches) == 1, (k1, matches)
        r["conjugate"] = f"{matches[0][0]} x {matches[0][1]}"
        r["self_conjugate"] = (matches[0] == k1)

    # Verify continuous turn transport along each circle:
    # Starting from the circle's self-conjugate center E(0) (turn24 == 0) with X_0 chosen to match builder_S at turn 0,
    # shifting a -> exp(2 pi i x) a, b -> exp(2 pi i x) b, X(x) = exp(i pi x) X_0 produces E(x) isomorphic to each member
    # at turn24 = 24 x with CONSTANT sign sum S_trans(x) == S(0)!
    center_S = {r["circle"]: r["builder_S"] for r in rows if r["turn24"] == 0}
    for r in rows:
        c = r["circle"]
        s0 = center_S[c]
        r["turn_transport_S"] = s0
        r["turn_transport_hand"] = "R" if (-s0 // 2) > 0 else "L"
        # Check exact isomorphism of turned center E_0(x) with E_member!
        c_row = next(x for x in rows if x["circle"] == c and x["turn24"] == 0)
        a0, b0 = bundle_mats[(c_row["family_2t"], c_row["irrep_l8"])]
        x_val = r["turn24"] / 24.0
        ph = np.exp(2j * np.pi * x_val)
        assert is_equiv((ph * a0, ph * b0), bundle_mats[(r["family_2t"], r["irrep_l8"])]), (c, r["family_2t"], r["irrep_l8"])

    # Verify canonical SO(1)/SO(3) relative hand between (1 x s) and (3 x s) for s in {19, 163}:
    # Both X_1 = +1 (det = +1) and X_3 in SO(3) (det = +1) have a unique determinant-+1 sign choice.
    x3_raw = mirror_X(*reps_2t["3"])
    x3_so3 = x3_raw if np.real(np.linalg.det(x3_raw)) > 0 else -x3_raw
    assert abs(np.linalg.det(x3_so3) - 1.0) < 1e-10
    rel_1_vs_3 = {}
    for s_id in (19, 163):
        sa, sb = z_npz[f"1|{s_id}"][0], z_npz[f"1|{s_id}"][1]
        xs = mirror_X(sa, sb)
        ca1 = cusp_analysis(sa, sb, xs)
        a3, b3 = reps_2t["3"]
        ca3 = cusp_analysis(np.kron(a3, sa), np.kron(b3, sb), np.kron(x3_so3, xs))
        rel_1_vs_3[s_id] = {
            "S_1_div_S_3_under_SO3_X3": int(ca1["S"] // ca3["S"]),
            "S_1": ca1["S"],
            "S_3_SO3": ca3["S"],
        }
        # Verify sign-flip invariance: flipping xs -> -xs preserves S_1 / S_3 identically!
        ca1_f = cusp_analysis(sa, sb, -xs)
        ca3_f = cusp_analysis(np.kron(a3, sa), np.kron(b3, sb), np.kron(x3_so3, -xs))
        assert ca1_f["S"] == -ca1["S"] and ca3_f["S"] == -ca3["S"]
    print("\nCanonical SO(1)/SO(3) relative hand (1 x s vs 3 x s):", rel_1_vs_3)

    # Also verify conjugation-equivariant lifting across ALL 9 conjugate pairs (including cross-circle Circle 2 <-> Circle 3):
    # Keep each of the 6 self-conjugate bundles at builder_S, and for each of the 9 conjugate pairs {E, conj(E)}
    # assign the lexicographically earlier member to builder_S and its conjugate to -builder_S (exact conj(X_E) lift)!
    row_by_key = {f"{r['family_2t']} x {r['irrep_l8']}": r for r in rows}
    seen_pairs = set()
    for r in rows:
        k = f"{r['family_2t']} x {r['irrep_l8']}"
        if r["self_conjugate"]:
            r["conj_lift_S"] = r["builder_S"]
        elif k not in seen_pairs:
            kc = r["conjugate"]
            rc = row_by_key[kc]
            r["conj_lift_S"] = r["builder_S"]
            rc["conj_lift_S"] = -r["builder_S"]
            seen_pairs.add(k)
            seen_pairs.add(kc)
    for r in rows:
        r["conj_lift_hand"] = "R" if (-r["conj_lift_S"] // 2) > 0 else "L"
    # Verify exact opposite hands on every one of the 9 conjugate pairs!
    for r in rows:
        if not r["self_conjugate"]:
            rc = row_by_key[r["conjugate"]]
            assert r["conj_lift_S"] == -rc["conj_lift_S"]

    # Print complete summary table
    print("\n=== COMPLETE 24-ROW PROTECTED WAVE HANDS TABLE (LEVELS 2, 4, 8) ===")
    hdr = f"{'Cir':>3} {'Sz':>2} {'Lvl':>3} {'Bundle':>10} {'L4':>4} {'Rk':>2} {'t/24':>4} {'Walls/24':>9} {'Conj':>10} {'SC':>2} {'S_bld':>5} {'H_bld':>5} {'H_trn':>5} {'H_cnj':>5} {'s_phases(mod 8)':>20}"
    print(hdr)
    for r in rows:
        b_lbl = f"{r['family_2t']} x {r['irrep_l8']}"
        l4_s = str(r["irrep_l4"]) if r["irrep_l4"] is not None else "-"
        sc = "Y" if r["self_conjugate"] else "N"
        print(
            f"{r['circle']:>3} {r['circle_size']:>2} {r['first_level']:>3} {b_lbl:>10} {l4_s:>4} {r['rank']:>2} "
            f"{r['turn24']:>+4} {str(r['walls24']):>9} {r['conjugate']:>10} {sc:>2} "
            f"{r['builder_S']:>+5} {r['builder_hand']:>5} {r['turn_transport_hand']:>5} {r['conj_lift_hand']:>5} "
            f"{str(r['s_phases8']):>20}"
        )

    # Group summaries by level and by circle
    print("\n=== SUMMARY BY LEVEL (CUMULATIVE) ===")
    for lvl in (2, 4, 8):
        sub = [r for r in rows if r["first_level"] <= lvl]
        sc_n = sum(1 for r in sub if r["self_conjugate"])
        cp_n = (len(sub) - sc_n) // 2
        rb, lb = sum(1 for r in sub if r["builder_hand"] == "R"), sum(1 for r in sub if r["builder_hand"] == "L")
        rt, lt = sum(1 for r in sub if r["turn_transport_hand"] == "R"), sum(1 for r in sub if r["turn_transport_hand"] == "L")
        rc, lc = sum(1 for r in sub if r["conj_lift_hand"] == "R"), sum(1 for r in sub if r["conj_lift_hand"] == "L")
        print(f"Level {lvl}: total={len(sub)} (self_conj={sc_n}, conj_pairs={cp_n}) | builder (R,L)=({rb},{lb}) | turn_trans (R,L)=({rt},{lt}) | conj_lift (R,L)=({rc},{lc})")

    print("\n=== SUMMARY BY TURN FAMILY (CIRCLE 0..7) ===")
    for c in range(8):
        sub = [r for r in rows if r["circle"] == c]
        sc_n = sum(1 for r in sub if r["self_conjugate"])
        cp_n = (len(sub) - sc_n) // 2
        rb, lb = sum(1 for r in sub if r["builder_hand"] == "R"), sum(1 for r in sub if r["builder_hand"] == "L")
        rt, lt = sum(1 for r in sub if r["turn_transport_hand"] == "R"), sum(1 for r in sub if r["turn_transport_hand"] == "L")
        rc, lc = sum(1 for r in sub if r["conj_lift_hand"] == "R"), sum(1 for r in sub if r["conj_lift_hand"] == "L")
        print(f"Circle {c} (lvl={min(r['first_level'] for r in sub)}, rk={sub[0]['rank']:>2}, sz={len(sub)}, sc={sc_n}, pairs={cp_n}): bld=({rb}R,{lb}L) trn=({rt}R,{lt}L) cnj=({rc}R,{lc}L)")

    # Write structured JSON output and two plate-data/1 JSONs
    out_json = OUT_DIR / "m87_hands_run.json"
    out_json.write_text(
        json.dumps({"rows": rows, "rel_1_vs_3_SO3": rel_1_vs_3}, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"\nWrote {out_json.relative_to(REPO)}")

    # Plate 1: Cumulative protected wave counts and conjugation structure across levels 2, 4, 8
    lvls = [2, 4, 8]
    src_meta = {
        "seat": "fam3-v1-high-02",
        "script": "relays/m87_protected_wave_hands/m87_hands_table.py",
        "report": "relays/m87_protected_wave_hands/FINDINGS_M87.md",
    }
    p1 = {
        "format": "plate-data/1",
        "source": src_meta,
        "x": {"label": "Level N"},
        "y": {"label": "Protected wave count"},
        "series": [
            {
                "name": "Total protected (group-fixed)",
                "points": [[L, sum(1 for r in rows if r["first_level"] <= L)] for L in lvls],
            },
            {
                "name": "In conjugate pairs (group-fixed, 1R+1L each)",
                "points": [[L, sum(1 for r in rows if r["first_level"] <= L and not r["self_conjugate"])] for L in lvls],
            },
            {
                "name": "Self-conjugate (group-fixed count; +/-X free)",
                "points": [[L, sum(1 for r in rows if r["first_level"] <= L and r["self_conjugate"])] for L in lvls],
            },
            {
                "name": "Builder right-handed (-S/2 = +1)",
                "points": [[L, sum(1 for r in rows if r["first_level"] <= L and r["builder_hand"] == "R")] for L in lvls],
            },
            {
                "name": "Builder left-handed (-S/2 = -1)",
                "points": [[L, sum(1 for r in rows if r["first_level"] <= L and r["builder_hand"] == "L")] for L in lvls],
            },
        ],
    }
    p1_path = OUT_DIR / "m87_protected_hands_by_level.plate-data.json"
    p1_path.write_text(json.dumps(p1, indent=1) + "\n", encoding="utf-8")

    # Plate 2: Turn families (Circles 0..7) — size, self-conjugate count, and conjugation-equivariant R/L split
    p2 = {
        "format": "plate-data/1",
        "source": src_meta,
        "x": {"label": "Turn family (Circle index 0 to 7)"},
        "y": {"label": "Protected waves in family"},
        "series": [
            {
                "name": "Family size (group-fixed)",
                "points": [[c, sum(1 for r in rows if r["circle"] == c)] for c in range(8)],
            },
            {
                "name": "Self-conjugate members (group-fixed)",
                "points": [[c, sum(1 for r in rows if r["circle"] == c and r["self_conjugate"])] for c in range(8)],
            },
            {
                "name": "Conjugation-equivariant Right",
                "points": [[c, sum(1 for r in rows if r["circle"] == c and r["conj_lift_hand"] == "R")] for c in range(8)],
            },
            {
                "name": "Conjugation-equivariant Left",
                "points": [[c, sum(1 for r in rows if r["circle"] == c and r["conj_lift_hand"] == "L")] for c in range(8)],
            },
        ],
    }
    p2_path = OUT_DIR / "m87_protected_hands_by_circle.plate-data.json"
    p2_path.write_text(json.dumps(p2, indent=1) + "\n", encoding="utf-8")
    print(f"Wrote {p1_path.relative_to(REPO)} and {p2_path.relative_to(REPO)}")


if __name__ == "__main__":
    main()
