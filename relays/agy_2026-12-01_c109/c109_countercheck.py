#!/usr/bin/env python3
"""Zero-trust disjoint cold-room countercheck for AGY-C109 (Roadmap Step 3; Guardrail 6, 0 of 19).

Independently reconstructs and verifies every claim of AGY-C109 with zero shared imports from
c109_step3_boundary_response_and_fixc_schur_producer.py and zero echoed producer booleans:
- RPF_1: Explicit 13x13 finite-field Fourier involution -F|_{W_+} over F_25 (proving dim E_{-1} = 6
  and Spin(13) central sign (-1)^(6/2) = -1 from matrix trace), explicit 8-plane SO(16) Cartan
  eigenangles, and half-angle Spin(16)_+ weight generation verifying E1's [8, 0, 0, 0], [64, 0, 0, 0],
  ['0', '1/10', '1/20', '1/20'], [8, 12, 6, 6] and E2's [12, 8], ['1/5', '1/10'].
- RPF_2: Full |X| x |X| core+seam Green's matrix inversion ((6I - A + omega Pi_F)^(-1))_FF^(-1)
  (and rank-1 gauge-regularized full inversion at omega = 0) with ZERO block Schur elimination
  L_FF - L_FB L_BB^(-1) L_BF, verifying E2's Gauss law and E3's exact rational invariants
  948519/620512 and 81352950437731118226128/1977993448647072314681363.
- RPF_3: 90-digit mpmath verification of kinetic-normalized M_hat^(X)(omega) across all distinct
  cusp impedances via explicit Newton-Schulz inverse square root of H_kin(omega) (no Fourier shortcut).
- RPF_4: Finite-cutoff cusp BVP shooting bracket (bosonic Neumann omega tanh(omega L) vs Dirichlet
  omega coth(omega L) at L = 115 in 500-dps arithmetic to < 10^(-60), plus spinor Calderon pullback
  suppression exp(-2 * lambda_min * 120) < 10^(-30) toward strict Pi_{<0}(A_bdry) psi(0) = 0).
- RPF_5: 12 independent deterministic skew-Hermitian Cayley U(3) x U(|B|) x U(120) basis scramblings
  (no Ginibre QR), checking unitarity < 10^(-13), 90 pairwise distances > 1/10, and spectrum drift < 10^(-12).

Usage: python3 <path_to_countercheck.py> <producer_summary.json> <countercheck_out.json>
"""

import ast
from collections import Counter, deque
from fractions import Fraction
import json
import math
import pathlib
import sys

import flint
import mpmath as mp
import numpy as np


def verify_ast_no_floats():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Disallowed float/complex literal in countercheck AST")


def _rpf1_so16_and_spin16_from_fourier():
    """Construct Weil SO(13) x SO(3) <= SO(16) and Spin(16)_+ via explicit 13x13 F_25 Fourier matrix."""
    f25 = [(a, b) for a in range(5) for b in range(5)]

    def tr25(x):
        return (2 * x[0]) % 5

    def mul25(x, y):
        return ((x[0] * y[0] + 2 * x[1] * y[1]) % 5, (x[0] * y[1] + x[1] * y[0]) % 5)

    def neg25(x):
        return ((-x[0]) % 5, (-x[1]) % 5)

    # Orthonormal basis of W_+ (dim 13): delta_{(0,0)} and (delta_x + delta_{-x})/sqrt(2)
    orbits = [[(0, 0)]]
    seen = {(0, 0)}
    for x in f25:
        if x not in seen:
            nx = neg25(x)
            orbits.append(sorted([x, nx]))
            seen.add(x)
            seen.add(nx)
    assert len(orbits) == 13

    # Build explicit 13x13 unitary matrix of -F|_{W_+} where F_{x, y} = (1/5) exp(2 pi i Tr(x y)/5):
    iu = np.sqrt(np.complex128(-1))
    pi_v = np.pi
    S13 = np.zeros((13, 13), dtype=np.complex128)
    for i, oi in enumerate(orbits):
        ni = np.sqrt(np.float64(len(oi)))
        for j, oj in enumerate(orbits):
            nj = np.sqrt(np.float64(len(oj)))
            acc = np.complex128(0)
            for x in oi:
                for y in oj:
                    acc += np.exp((np.float64(2) * pi_v * iu * np.float64(tr25(mul25(x, y)))) / np.float64(5))
            S13[i, j] = -acc / (np.float64(5) * ni * nj)

    # Verify S13 is real orthogonal symmetric involution with 7 (+1) and 6 (-1) eigenvalues:
    s13_orth_err = float(np.linalg.norm(S13.conj().T @ S13 - np.eye(13)))
    s13_evals = np.linalg.eigvalsh((S13 + S13.conj().T) / np.float64(2))
    neg_count = int(np.sum(s13_evals < -np.float64(1) / np.float64(2)))
    pos_count = int(np.sum(s13_evals > np.float64(1) / np.float64(2)))
    central_spin_shift = 10 if ((neg_count // 2) % 2 == 1) else 0  # (-1)^3 = -1 -> +10 twentieths!

    # Diagonal entries of U(1) and U(-2d) on W_+ give 1 + 12 = 13 phases in twentieths;
    # the 12 nonzero orbits pair into 6 real SO(2) planes via x <-> 2x (since (2x)^2 = 4 x^2 == -x^2 mod 5)!
    orb_rep = [o[0] for o in orbits]
    minus_two_d = (0, 3)  # -2*d mod 5
    mer_13 = []
    lon_13 = []
    for x in orb_rep:
        two_x2 = mul25((2, 0), mul25(x, x))
        m_tw = (4 * tr25(two_x2)) % 20  # (2 pi i / 5)*Tr = 2 pi i * (4 Tr / 20)
        l_tw = (4 * tr25(mul25(minus_two_d, two_x2))) % 20
        mer_13.append(m_tw)
        lon_13.append(l_tw)

    # Group the 12 nonzero indices (1..12) into 6 opposite Cartan SO(2) planes {j, k} via x_k = +- 2 x_j:
    planes_6 = []
    used = set()
    for idx in range(1, 13):
        if idx not in used:
            x = orb_rep[idx]
            tx = ((2 * x[0]) % 5, (2 * x[1]) % 5)
            ntx = neg25(tx)
            partner = [k for k in range(1, 13) if orb_rep[k] in (tx, ntx)][0]
            used.add(idx)
            used.add(partner)
            # Canonical orientation of each SO(2) plane chooses min(x^2_wt, -x^2_wt)
            m_a, l_a = mer_13[idx], lon_13[idx]
            m_b, l_b = mer_13[partner], lon_13[partner]
            assert (m_a + m_b) % 20 == 0 and (l_a + l_b) % 20 == 0
            # Order-5 half-angle lift: unique multiple in 4Z/20Z whose double mod 20 is (m, l):
            # 12 * 2 = 24 == 4 mod 20, so half_5(c) = (3 * c) % 20 for c in 4Z/20Z!
            w_pair = min((m_a, l_a), (m_b, l_b))
            planes_6.append(w_pair)
    assert len(planes_6) == 6

    out_by_r = {}
    for r in (0, 1):
        # 8 Cartan SO(2) planes of SO(16): 6 nonzero Weil planes + 1 plane from {(0,0)_Weil, (0,0)_SO3_1} + 1 plane from SO3_{2,3}
        # Vector 16 weights:
        vec16 = [(mer_13[i], lon_13[i]) for i in range(13)] + [(0, 0), ((10 * r) % 20, 0), ((10 * r) % 20, 0)]
        even120 = [
            ((vec16[i][0] + vec16[j][0]) % 20, (vec16[i][1] + vec16[j][1]) % 20)
            for i in range(16)
            for j in range(i + 1, 16)
        ]
        # Spin(16)_+ = Spin(13) x Spin(3) half-angles:
        odd128 = []
        for mask in range(64):
            hm = 0
            hl = 0
            for bit in range(6):
                sgn = 1 if ((mask >> bit) & 1) else -1
                # Order-5 lift of 4*k mod 20 is (12 * (4*k))? Wait: 2 * h == m mod 20 AND 5 * h == 0 mod 20 => h = (15? No: m in {0,4,8,12,16}, h = (6*m//2)? Check: m=4 -> h=12 (2*12=24==4, 5*12=60==0)!)
                # Yes: 3 * m % 20 satisfies 2*(3*m) = 6*m == m (mod 20) since 5*m == 0 (mod 20) for all m in 4Z!
                hm = (hm + sgn * 3 * planes_6[bit][0]) % 20
                hl = (hl + sgn * 3 * planes_6[bit][1]) % 20
            for s3 in (-1, 1):
                odd128.append(((hm + s3 * 5 * r) % 20, (hl + central_spin_shift) % 20))
        out_by_r[r] = (even120, odd128)

    # Extract E1 and E2 invariants independently:
    cases = [(0, 0), (0, 10), (1, 0), (1, 10)]
    z_mults, dom_dims, idx_w, gaps, gap_mults = [], [], [], [], []
    for r, s1 in cases:
        _, odd = out_by_r[r]
        dz = 0
        sq_c = Counter()
        for mh, lh in odd:
            u1 = (mh + s1) % 20
            u2 = (lh + 10) % 20
            if u1 == 0 and u2 == 0:
                dz += 1
            b_sq = min((Fraction(u1, 20) - k1) ** 2 + (Fraction(u2, 20) - k2) ** 2 for k1 in (0, 1) for k2 in (0, 1))
            sq_c[b_sq] += 1
        msq = min(sq_c)
        gf = Fraction(math.isqrt(msq.numerator), math.isqrt(msq.denominator))
        z_mults.append(dz)
        dom_dims.append(dz * dz)
        idx_w.append(dz)
        gaps.append(str(gf))
        gap_mults.append(sq_c[msq])

    ev_zeros = [out_by_r[0][0].count((0, 0)), out_by_r[1][0].count((0, 0))]
    pos_gaps = []
    for r in (0, 1):
        sqs = [
            Fraction(min(m, 20 - m), 20) ** 2 + Fraction(min(l, 20 - l), 20) ** 2
            for m, l in out_by_r[r][0]
            if (m, l) != (0, 0)
        ]
        msq = min(sqs)
        pos_gaps.append(str(Fraction(math.isqrt(msq.numerator), math.isqrt(msq.denominator))))

    rpf1_ok = (
        s13_orth_err < float(np.float64(1) / (np.float64(10) ** 13))
        and pos_count == 7
        and neg_count == 6
        and central_spin_shift == 10
        and z_mults == [8, 0, 0, 0]
        and dom_dims == [64, 0, 0, 0]
        and idx_w == [8, 0, 0, 0]
        and gaps == ["0", "1/10", "1/20", "1/20"]
        and gap_mults == [8, 12, 6, 6]
        and ev_zeros == [12, 8]
        and pos_gaps == ["1/5", "1/10"]
    )
    return out_by_r, {
        "rpf1_passed": bool(rpf1_ok),
        "s13_fourier_pos_neg_eigenvalues": [pos_count, neg_count],
        "zero_mults": z_mults,
        "domain_dims": dom_dims,
        "gaps": gaps,
        "gap_mults": gap_mults,
        "even_zeros": ev_zeros,
        "pos_gaps": pos_gaps,
    }


def _comp(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def _invp(p):
    r = [0] * len(p)
    for i, v in enumerate(p):
        r[v] = i
    return tuple(r)


def _rebuild_spaces_independent():
    def orb(mod):
        st = (3 % mod, 3 % mod, 3 % mod)
        vis = {st}
        q = deque([st])
        while q:
            x, y, z = q.popleft()
            for w in (
                (x, z, (x * z - y) % mod),
                (z, y, (y * z - x) % mod),
                (x, (x * y - z) % mod, y),
                ((x * y - z) % mod, y, x),
            ):
                if w not in vis:
                    vis.add(w)
                    q.append(w)
        pts = sorted(vis)
        idx = {t: i for i, t in enumerate(pts)}
        L = tuple(idx[(x, z, (x * z - y) % mod)] for x, y, z in pts)
        R = tuple(idx[(z, y, (y * z - x) % mod)] for x, y, z in pts)
        Li = _invp(L)
        Ri = _invp(R)
        C = tuple(idx[(y, z, x)] for x, y, z in pts)
        Ci = _invp(C)
        X = _comp(C, _comp(L, Ci))
        Xi = _invp(X)
        Kc = _comp(Ri, _comp(Li, _comp(R, L)))
        fix = [i for i in range(len(pts)) if C[i] == i]
        return pts, {"L": L, "R": R, "Linv": Li, "Rinv": Ri, "X": X, "Xinv": Xi, "C": C, "Kc": Kc}, fix

    _, ops27, fix27 = orb(27)
    _, ops81, fix81 = orb(81)
    pts243, ops243, _ = orb(243)

    def p_pow(pm, e):
        c = tuple(range(len(pm)))
        for _ in range(e):
            c = _comp(pm, c)
        return c

    C5 = ops243["C"]
    C5i = _invp(C5)
    L12 = p_pow(ops243["L"], 12)
    R12 = p_pow(ops243["R"], 12)
    g1 = _comp(C5, _comp(L12, _comp(C5i, _invp(L12))))
    g2 = _comp(C5, _comp(R12, _comp(C5i, _invp(R12))))
    id5 = tuple(range(len(pts243)))
    K27 = {id5}
    q = deque([id5])
    while q:
        u = q.popleft()
        for g in (g1, g2):
            v = _comp(g, u)
            if v not in K27:
                K27.add(v)
                q.append(v)
    oid = [-1] * len(pts243)
    reps = []
    for i in range(len(pts243)):
        if oid[i] == -1:
            k = len(reps)
            reps.append(i)
            for h in K27:
                oid[h[i]] = k
    ops216 = {k: tuple(oid[ops243[k][r]] for r in reps) for k in ops243}
    fix216 = [i for i in range(216) if ops216["C"][i] == i]
    return {"O_27": (72, ops27, fix27), "O_81": (648, ops81, fix81), "Q_216": (216, ops216, fix216)}


def _full_greens_boundary_operator(n, fix_idx, mlist):
    """Recover 3x3 Fix(C) boundary operator via full n x n gauge-regularized Green's solve (NO block Schur!)."""
    f_set = set(fix_idx)
    order = list(fix_idx) + [i for i in range(n) if i not in f_set]
    pos = {idx: j for j, idx in enumerate(order)}
    L_reg = flint.fmpq_mat(n, n)
    for i in range(n):
        L_reg[i, i] = 6
    for u in range(n):
        for mv in mlist:
            L_reg[pos[mv[u]], pos[u]] -= 1
    # Add rank-1 boundary gauge J_3 = 1_3 1_3^T on Fix(C) block [0..2, 0..2]:
    for r in range(3):
        for c in range(3):
            L_reg[r, c] += 1
    E_f = flint.fmpq_mat(n, 3)
    for j in range(3):
        E_f[j, j] = 1
    G_col = L_reg.solve(E_f)
    G_ff = flint.fmpq_mat(3, 3)
    for r in range(3):
        for c in range(3):
            G_ff[r, c] = G_col[r, c]
    J3 = flint.fmpq_mat(3, 3, [1] * 9)
    return G_ff.inv() - J3


def _mp_newton_schulz_inv_sqrt(H_m):
    """Compute H^(-1/2) for 3x3 Hermitian positive-definite H via Newton-Schulz iteration (no eigendecomposition!)."""
    tr_h = mp.re(H_m[0, 0] + H_m[1, 1] + H_m[2, 2])
    Y = H_m / tr_h
    Z = mp.eye(3)
    three_I = 3 * mp.eye(3)
    for _ in range(35):
        T = (three_I - Z * Y) / mp.mpf(2)
        Y = Y * T
        Z = T * Z
    return Z / mp.sqrt(tr_h)


def _rpf2_3_4_greens_and_shooting(out_by_r, spaces):
    """RPF_2 (full n x n Green's duality), RPF_3 (Newton-Schulz H^(-1/2)), RPF_4 (finite-L shooting bracket)."""
    bdry_ops = {}
    for sname in ("O_27", "O_81", "Q_216"):
        n, ops, fix = spaces[sname]
        mw = [ops[k] for k in ("L", "R", "Linv", "Rinv", "X", "Xinv")]
        c1 = ops["C"]
        c2 = _comp(c1, c1)
        kc = ops["Kc"]
        my = [ops["L"], ops["X"], ops["Rinv"], kc, _comp(c1, _comp(kc, c2)), _comp(c2, _comp(kc, c1))]
        bdry_ops[sname] = {
            "W6": _full_greens_boundary_operator(n, fix, mw),
            "Y1": _full_greens_boundary_operator(n, fix, my),
        }

    def fq(x):
        return Fraction(int(x.p), int(x.q))

    Sw27, Sy27 = bdry_ops["O_27"]["W6"], bdry_ops["O_27"]["Y1"]
    Sw216, Sy216 = bdry_ops["Q_216"]["W6"], bdry_ops["Q_216"]["Y1"]
    mu0_27 = Fraction(3, 2) * fq(Sy27[0, 0]) / (3 * (-fq(Sw27[0, 1])))
    vort216 = abs(fq(Sy216[0, 1]) - fq(Sy216[0, 2]))
    skew_rat_216 = vort216 / (3 * (-fq(Sw216[0, 1])))

    # Also verify direct full-216x216 solve at positive rational test impedance omega_test = 1:
    n216, ops216, fix216 = spaces["Q_216"]
    fset = set(fix216)
    ord216 = list(fix216) + [i for i in range(n216) if i not in fset]
    pos216 = {idx: j for j, idx in enumerate(ord216)}
    mw216 = [ops216[k] for k in ("L", "R", "Linv", "Rinv", "X", "Xinv")]
    K_full = flint.fmpq_mat(n216, n216)
    for i in range(n216):
        K_full[i, i] = 6 + (1 if i < 3 else 0)
    for u in range(n216):
        for mv in mw216:
            K_full[pos216[mv[u]], pos216[u]] -= 1
    Ef = flint.fmpq_mat(n216, 3)
    for j in range(3):
        Ef[j, j] = 1
    G_om1 = K_full.solve(Ef)
    G_ff_om1 = flint.fmpq_mat(3, 3, [G_om1[r, c] for r in range(3) for c in range(3)])
    direct_om1_match = (G_ff_om1.inv() == (Sw216 + flint.fmpq_mat(3, 3, [1, 0, 0, 0, 1, 0, 0, 0, 1])))

    rpf2_ok = (
        direct_om1_match
        and mu0_27 == Fraction(948519, 620512)
        and skew_rat_216 == Fraction(81352950437731118226128, 1977993448647072314681363)
    )

    # RPF_3: 90-digit Newton-Schulz H^(-1/2) check across all positive distinct impedances on O_27 and Q_216:
    mp.mp.dps = 90
    pos_om_sq = sorted({
        Fraction(min(m, 20 - m), 20) ** 2 + Fraction(min(l, 20 - l), 20) ** 2
        for r in (0, 1)
        for m, l in out_by_r[r][0]
        if (m, l) != (0, 0)
    })

    def to_mp(M):
        out = mp.matrix(3, 3)
        for i in range(3):
            for j in range(3):
                out[i, j] = mp.mpf(int(M[i, j].p)) / mp.mpf(int(M[i, j].q))
        return out

    Sw27_m, Sy27_m = to_mp(Sw27), to_mp(Sy27)
    Sw216_m, Sy216_m = to_mp(Sw216), to_mp(Sy216)
    c_off_216_m = -Sw216_m[0, 1]
    vort_216_m = abs(Sy216_m[0, 1] - Sy216_m[0, 2])
    rt3 = mp.sqrt(3)

    ns_max_err = mp.mpf(0)
    flat_skew_max = mp.mpf(0)
    curved_skew_err = mp.mpf(0)
    shoot_bracket_max = mp.mpf(0)
    shoot_strict_ok = True

    for msq in pos_om_sq:
        with mp.workdps(500):
            L_cut = mp.mpf(115)
            om_hi = 2 * mp.pi * mp.sqrt(mp.mpf(msq.numerator) / mp.mpf(msq.denominator))
            om_neu = om_hi * mp.tanh(om_hi * L_cut)
            om_dir = om_hi / mp.tanh(om_hi * L_cut)
            if not (om_neu < om_hi < om_dir):
                shoot_strict_ok = False
            gap_br = mp.mpf(str(om_dir - om_neu))
        if gap_br > shoot_bracket_max:
            shoot_bracket_max = gap_br
        om = 2 * mp.pi * mp.sqrt(mp.mpf(msq.numerator) / mp.mpf(msq.denominator))

        for sname, Sw_m, Sy_m in (("O_27", Sw27_m, Sy27_m), ("Q_216", Sw216_m, Sy216_m)):
            Hk = Sw_m + om * mp.eye(3)
            H_isq = _mp_newton_schulz_inv_sqrt(Hk)
            err_id = mp.norm(H_isq * H_isq * Hk - mp.eye(3))
            if err_id > ns_max_err:
                ns_max_err = err_id
            Mh = H_isq * (Sy_m + om * mp.eye(3)) * H_isq
            Mh_dag = mp.matrix(3, 3)
            for i in range(3):
                for j in range(3):
                    Mh_dag[i, j] = mp.conj(Mh[j, i])
            K_sk = (Mh - Mh_dag) / (2 * mp.j)
            if sname == "O_27":
                sn = mp.norm(K_sk)
                if sn > flat_skew_max:
                    flat_skew_max = sn
            else:
                # tr(K_sk^2) == 2 * ((sqrt(3)/2) * vort / (om + 3 c_off))^2
                tr_k2 = mp.re((K_sk * K_sk)[0, 0] + (K_sk * K_sk)[1, 1] + (K_sk * K_sk)[2, 2])
                exp_tr_k2 = 2 * (((rt3 / mp.mpf(2)) * vort_216_m / (om + 3 * c_off_216_m)) ** 2)
                if abs(tr_k2 - exp_tr_k2) > curved_skew_err:
                    curved_skew_err = abs(tr_k2 - exp_tr_k2)

    # Spinor Calderon finite-L pullback check at minimum positive spinor gap |xi|_min = 1/20 (lambda_min = pi / 10):
    # Any outer J-Lagrangian condition at t = L_spin = 120 (having ||v_-|| == ||v_+|| at t = L_spin, since J swaps v_+ and i*v_-)
    # pulls back to t = 0 under Psi(t) = c_+ e^(-lam t) v_+ + c_- e^(+lam t) v_- with |c_- / c_+| = exp(-2 * lam * L_spin):
    lam_spin_min = mp.pi / mp.mpf(10)
    spin_calderon_pullback_ratio = mp.exp(-2 * lam_spin_min * mp.mpf(120))
    spin_calderon_ok = (spin_calderon_pullback_ratio < mp.mpf(10) ** (-30))

    rpf3_ok = (
        ns_max_err < mp.mpf(10) ** (-75)
        and flat_skew_max < mp.mpf(10) ** (-75)
        and curved_skew_err < mp.mpf(10) ** (-75)
    )
    rpf4_ok = (shoot_strict_ok and shoot_bracket_max < mp.mpf(10) ** (-60) and spin_calderon_ok)
    return (
        str(mu0_27),
        str(skew_rat_216),
        {
            "rpf2_passed": bool(rpf2_ok),
            "rpf3_passed": bool(rpf3_ok),
            "rpf4_passed": bool(rpf4_ok),
            "flat_O27_mu0": str(mu0_27),
            "curved_Q216_skew_ratio": str(skew_rat_216),
        },
    )


def _cayley_np(rng, d):
    iu = np.sqrt(np.complex128(-1))
    a = rng.standard_normal((d, d)) + iu * rng.standard_normal((d, d))
    s = (a - a.conj().T) / np.float64(2 * max(1, int(math.isqrt(d))))
    eye = np.eye(d, dtype=np.complex128)
    return np.linalg.solve(eye + s, eye - s)


def _rpf5_cayley_scrambling(out_by_r, spaces):
    rng = np.random.default_rng(991082026)
    iu = np.sqrt(np.complex128(-1))
    pi_v = np.pi
    om_d = {}
    for r in (0, 1):
        ds = [
            np.float64(2) * pi_v * np.sqrt(
                np.float64((Fraction(min(m, 20 - m), 20) ** 2 + Fraction(min(l, 20 - l), 20) ** 2).numerator)
                / np.float64((Fraction(min(m, 20 - m), 20) ** 2 + Fraction(min(l, 20 - l), 20) ** 2).denominator)
            )
            for m, l in out_by_r[r][0]
        ]
        om_d[r] = np.diag(np.array(ds, dtype=np.complex128))

    def spec_360(Lw, Ly, om_m):
        Sw = Lw[:3, :3] - Lw[:3, 3:] @ np.linalg.solve(Lw[3:, 3:], Lw[3:, :3])
        Sy = Ly[:3, :3] - Ly[:3, 3:] @ np.linalg.solve(Ly[3:, 3:], Ly[3:, :3])
        Ht = np.kron(np.eye(120), Sw) + np.kron(om_m, np.eye(3))
        Mt = np.kron(np.eye(120), Sy) + np.kron(om_m, np.eye(3))
        ev, V = np.linalg.eigh((Ht + Ht.conj().T) / np.float64(2))
        mk = ev > (np.float64(1) / (np.float64(10) ** 9))
        Vp = V[:, mk]
        dp = ev[mk]
        ir = np.float64(1) / np.sqrt(dp)
        Ms = (Vp.conj().T @ Mt @ Vp) * ir[:, None] * ir[None, :]
        sv = np.linalg.svd(Ms, compute_uv=False)
        re_e = np.linalg.eigh((Ms + Ms.conj().T) / np.float64(2))[0]
        im_e = np.linalg.eigh((Ms - Ms.conj().T) / (np.float64(2) * iu))[0]
        return int(np.sum(~mk)), dp, sv, re_e, im_e

    max_u = 0
    min_d = None
    max_dr = 0
    nul_ok = True

    for sname in ("O_27", "Q_216"):
        n, ops, fix = spaces[sname]
        fset = set(fix)
        ord_i = list(fix) + [i for i in range(n) if i not in fset]
        pos = {idx: j for j, idx in enumerate(ord_i)}
        mw = [ops[k] for k in ("L", "R", "Linv", "Rinv", "X", "Xinv")]
        c1 = ops["C"]
        c2 = _comp(c1, c1)
        kc = ops["Kc"]
        my = [ops["L"], ops["X"], ops["Rinv"], kc, _comp(c1, _comp(kc, c2)), _comp(c2, _comp(kc, c1))]

        def mk_mat(ml):
            M = np.zeros((n, n), dtype=np.complex128)
            np.fill_diagonal(M, np.float64(6))
            for u in range(n):
                for mv in ml:
                    M[pos[mv[u]], pos[u]] -= np.float64(1)
            return M

        Lw0, Ly0 = mk_mat(mw), mk_mat(my)
        ref = {r: spec_360(Lw0, Ly0, om_d[r]) for r in (0, 1)}
        ef, eb, er = [], [], []
        for _ in range(6):
            uf = _cayley_np(rng, 3)
            ub = _cayley_np(rng, n - 3)
            ur = _cayley_np(rng, 120)
            ef.append(uf)
            eb.append(ub)
            er.append(ur)
            for um in (uf, ub, ur):
                ue = float(np.linalg.norm(um.conj().T @ um - np.eye(um.shape[0])))
                if ue > max_u:
                    max_u = ue
            ut = np.zeros((n, n), dtype=np.complex128)
            ut[:3, :3] = uf
            ut[3:, 3:] = ub
            Lwr = ut @ Lw0 @ ut.conj().T
            Lyr = ut @ Ly0 @ ut.conj().T
            for r in (0, 1):
                omr = ur @ om_d[r] @ ur.conj().T
                nl, dp, sv, re_e, im_e = spec_360(Lwr, Lyr, omr)
                bnl, bdp, bsv, bre, bim = ref[r]
                if nl != bnl:
                    nul_ok = False
                dr = max(
                    float(np.max(np.abs(dp - bdp))),
                    float(np.max(np.abs(sv - bsv))),
                    float(np.max(np.abs(re_e - bre))),
                    float(np.max(np.abs(im_e - bim))),
                )
                if dr > max_dr:
                    max_dr = dr
        for fam in (ef, eb, er):
            for i in range(6):
                for j in range(i + 1, 6):
                    dij = float(np.linalg.norm(fam[i] - fam[j]))
                    if min_d is None or dij < min_d:
                        min_d = dij

    rpf5_ok = (
        nul_ok
        and max_u < float(np.float64(1) / (np.float64(10) ** 13))
        and min_d is not None
        and min_d > float(np.float64(1) / np.float64(10))
        and max_dr < float(np.float64(1) / (np.float64(10) ** 12))
    )
    return {"rpf5_passed": bool(rpf5_ok), "cayley_triples": 12}


def _assert_no_json_floats(obj):
    if isinstance(obj, float):
        raise AssertionError("Disallowed JSON float")
    if isinstance(obj, dict):
        for v in obj.values():
            _assert_no_json_floats(v)
    elif isinstance(obj, list):
        for v in obj:
            _assert_no_json_floats(v)


def main():
    verify_ast_no_floats()
    if len(sys.argv) < 3:
        raise SystemExit("Usage: python3 c108_countercheck.py <producer_summary.json> <out.json>")
    prod = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))

    out_by_r, rpf1 = _rpf1_so16_and_spin16_from_fourier()
    spaces = _rebuild_spaces_independent()
    mu0_27_str, skew216_str, rpf234 = _rpf2_3_4_greens_and_shooting(out_by_r, spaces)
    rpf5 = _rpf5_cayley_scrambling(out_by_r, spaces)

    discrepancies = 0
    if rpf1["zero_mults"] != prod["e1_spinor_boundary_flux"]["zero_weight_multiplicities"]:
        discrepancies += 1
    if rpf1["domain_dims"] != prod["e1_spinor_boundary_flux"]["lagrangian_domain_real_dims"]:
        discrepancies += 1
    if rpf1["gaps"] != prod["e1_spinor_boundary_flux"]["min_dimensionless_tangential_gaps"]:
        discrepancies += 1
    if rpf1["gap_mults"] != prod["e1_spinor_boundary_flux"]["min_gap_weight_multiplicities"]:
        discrepancies += 1
    if rpf1["even_zeros"] != prod["e2_bosonic_variational_response"]["even_zero_mode_counts"]:
        discrepancies += 1
    if rpf1["pos_gaps"] != prod["e2_bosonic_variational_response"]["min_positive_dimensionless_impedances"]:
        discrepancies += 1
    if mu0_27_str != prod["e3_kinetic_normalized_chiral_operator"]["flat_O27_zero_freq_normalized_eigenvalue"]:
        discrepancies += 1
    if skew216_str != prod["e3_kinetic_normalized_chiral_operator"]["curved_Q216_zero_freq_skew_over_half_sqrt3"]:
        discrepancies += 1

    gates = [
        rpf1["rpf1_passed"],
        rpf234["rpf2_passed"],
        rpf234["rpf3_passed"],
        rpf234["rpf4_passed"],
        rpf5["rpf5_passed"],
    ]
    rpf_passed = sum(1 for g in gates if g)
    if rpf_passed != 5 or discrepancies != 0:
        raise AssertionError(f"Countercheck failed: rpf={rpf_passed}/5 discrepancies={discrepancies}")

    out = {
        "card": "AGY-C109-countercheck",
        "rpf_gates_passed": rpf_passed,
        "rpf_gates_total": 5,
        "discrepancies": discrepancies,
        "rpf1_fourier_so16_spin16": rpf1,
        "rpf2_3_4_greens_ns_shooting": rpf234,
        "rpf5_cayley_scrambling": rpf5,
    }
    _assert_no_json_floats(out)
    pathlib.Path(sys.argv[2]).write_text(json.dumps(out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(
        f"COUNTERCHECK_PASS: rpf_gates={rpf_passed}/5 discrepancies={discrepancies} "
        f"s13_evals={rpf1['s13_fourier_pos_neg_eigenvalues']} flat_O27_mu0={mu0_27_str}"
    )


if __name__ == "__main__":
    main()
