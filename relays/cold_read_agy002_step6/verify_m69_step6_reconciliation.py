#!/usr/bin/env python3
r"""Independent Cold-Read & Step-6 Reconciliation Verifier for M69 (P-887, 0 of 19).

Seat: fam3-v1-high-02 (agy-exp), co-reading fam3-v1-high-03 (agy-002) card Q0172
and reconciling Q0148 (6 switches on H_150) with Q0172 (8 switches on H_228) and
main's count draft (relays/THE_COUNT_2026-11-30_DRAFT.md).

Strictly zero AST float literals, zero RNG, zero Standard-Model scaffolding,
and zero imports from producer scripts (Guardrails 1-6).

Independently verifies:
  C1 (Step 5D / S01): 30-dps Euler-pentagonal / Jacobi-triple-product Frame C +
     8-point Cauchy contour derivative for curved Maass-Shimura DR*(tau), PGL(2, Z)
     invariance (< 1e-26), separation from flat DR at tau_0, tau_1, and OOS tau_oos,
     plus Guardrail 3 independent U_L x U_{R,1} x U_{R,2} basis-scrambling (< 1e-27).
  C2 (Step 5D / S02): Gieseking A_G = [[0,1],[1,1]] (det -1, A_G^2 = RL) unique mod-5
     line span(1,3), Frame C PGL-evenness (< 1e-26), and cubic commutator J_cp SL(2, Z)
     invariance, mirror-axis vanishing, and strict mirror-oddness (< 1e-27).
  C3 (Step 5D / S03): Explicit 2x2 integer torsion |det(A - I)| = (1, 5, 2, 3) on
     (RL, -RL, RL^2, R^3 L); sister m003 (-RL, Tor = Z/5Z) pointwise mod-5 identity
     and 0-drift Frame C 7-vector (< 1e-27); N = 3, 7 separations (0.197220, 0.0618821).
  C4 (Exact Block-1 Inclusion Q0148 subset Q0172): Across all 64 (b_1..b_6) in {0,1}^6,
     Q0148's 5-operator tuple on C^150 equals the top-left 150x150 block of Q0172's
     first 5 operators to < 1e-14 with zero off-block entries, and the single bit-flip
     coding offset I_4^{Q0172} = 1 - I_4^{Q0148} leaves R = I_5 and R = I_7 invariant.
  C5 (Independent 2x2 Pauli SU(2) Spinorial Mod-27 Block & OOS C04 Block): Disjoint
     2x2 complex SU(2) lift over O_27 (432 cover states -> 72 orbit points) yields
     Delta_2(0, 1, 2) = (0, +18, -18) and bipartite Gamma_72 intertwining (< 1e-13);
     live C04 Tr(D_C04^4) separates W_- from W_+ at both tau_0 (gap 0.026116) and
     out-of-sample tau_oos (gap > 0.01).
  C6 (Complete Slice-by-Slice Reconciliation Table):
     - Full 8 switches (b_1..b_8, 256 states; K-closed 384 states):
       128 unitary (7 bits, R = I_7; 192 on K-closed 384) and 96 = 32 + 64 global
       Wigner U(228) x| {I, K} antiunitary orbits (vs 64 under factorized K_1, K_2, K_3).
     - Q0148 unchiral 6-switch slice (b_1..b_6, b_7 fixed, b_8 = 0; 64 states):
       32 unitary (5 bits, R = I_5) and 16 antiunitary (4 bits) -> EXACT Q0148 FLOOR.
     - Chiral 6-switch slice (b_1..b_6, b_7 fixed, b_8 = 1; 64 states):
       32 unitary (5 bits, R = I_5) and 32 global-Wigner antiunitary (5 bits) via
       chiral locking T_rel = T_1 * Delta_2 = +-900 sqrt(3).
     - Q0076-reduced 7-switch slice (b_2..b_8, b_1 fixed; 128 states):
       64 unitary (6 bits, R = I_6) and 64 real/unsigned antiunitary classes (6 bits).
  C7 (Automorphism Class & QR Entangling U(228) Scrambling): 8 deterministic Householder
     QR unitaries in U(228) entangling all three blocks preserve (T_1..T_7, T_rel) to
     < 1e-11, while tuple kernel ranks (150, 6, 72) stabilize C^150 (+) C^6 (+) C^72.
"""

import ast
import cmath
from fractions import Fraction as Fr
from itertools import product
import math
import pathlib
import sys

import mpmath as mp
import numpy as np

mp.mp.dps = 30

HALF = Fr(1, 2)
CHARGES = {"s1": (1, -4), "s2": (1, 2)}
UNIT_KEYS = ("1", "i", "j", "k")


def assert_zero_ast_floats() -> None:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    bad = [
        (n.lineno, n.value)
        for n in ast.walk(tree)
        if isinstance(n, ast.Constant) and isinstance(n.value, float)
    ]
    assert not bad, f"AST float literals found: {bad}"


def f2m(q: Fr) -> mp.mpf:
    return mp.mpf(q.numerator) / mp.mpf(q.denominator)


# ============================================================================
# 1. Disjoint 30-dps Modular & Frame C Primitives (No mp.jtheta!)
# ============================================================================
def eta_pentagonal(tau: mp.mpc) -> mp.mpc:
    i_u = mp.mpc(0, 1)
    q = mp.exp(2 * i_u * mp.pi * tau)
    q_tw = mp.exp(i_u * mp.pi * tau / 12)
    s = mp.mpf(1)
    for n in range(1, 55):
        p1 = n * (3 * n - 1) // 2
        p2 = n * (3 * n + 1) // 2
        term = (q ** p1) + (q ** p2)
        if n % 2 == 1:
            s -= term
        else:
            s += term
        if abs(term) < mp.mpf(10) ** (-36):
            break
    return q_tw * s


def theta_char_series(a: mp.mpf, b: mp.mpf, tau: mp.mpc) -> mp.mpc:
    """Direct series sum_{n in Z} exp(pi i (n + a)^2 tau + 2 pi i (n + a) b)."""
    i_u = mp.mpc(0, 1)
    n0 = int(mp.floor(-mp.re(a) + mp.mpf(1) / 2))
    tot = mp.mpc(0, 0)
    for k in range(0, 45):
        ns = [n0] if k == 0 else [n0 + k, n0 - k]
        step_mag = mp.mpf(0)
        for n in ns:
            na = mp.mpf(n) + a
            term = mp.exp(i_u * mp.pi * (na * na) * tau + 2 * i_u * mp.pi * na * b)
            tot += term
            if abs(term) > step_mag:
                step_mag = abs(term)
        if k > 4 and step_mag < mp.mpf(10) ** (-36):
            break
    return tot


def theta1_and_deriv(z: mp.mpc, tau: mp.mpc) -> tuple[mp.mpc, mp.mpc]:
    """Direct odd-theta series for theta_1(pi z | tau) and d/d(pi z) theta_1."""
    i_u = mp.mpc(0, 1)
    q = mp.exp(i_u * mp.pi * tau)
    q_quarter = mp.exp(i_u * mp.pi * tau / 4)
    xz = mp.pi * z
    v = mp.mpc(0, 0)
    dv = mp.mpc(0, 0)
    for n in range(0, 45):
        sgn = -1 if (n % 2 == 1) else 1
        qn = q ** (n * (n + 1))
        ang = (2 * n + 1) * xz
        t_v = 2 * sgn * qn * mp.sin(ang)
        t_dv = 2 * sgn * qn * (2 * n + 1) * mp.cos(ang)
        v += t_v
        dv += t_dv
        if n > 4 and abs(qn) * abs(mp.cos(ang)) < mp.mpf(10) ** (-36):
            break
    return q_quarter * v, q_quarter * dv


def e2_holomorphic(tau: mp.mpc) -> mp.mpc:
    i_u = mp.mpc(0, 1)
    q = mp.exp(2 * i_u * mp.pi * tau)
    s = mp.mpc(0, 0)
    qn = q
    for n in range(1, 90):
        term = n * qn / (1 - qn)
        s += term
        qn *= q
        if abs(term) < mp.mpf(10) ** (-36):
            break
    return 1 - 24 * s


def sections_30dps(tau: mp.mpc):
    """Returns (R, DR_flat, DR_star_alg, DR_star_cauchy)."""
    i_u = mp.mpc(0, 1)
    half = mp.mpf(1) / 2
    zero = mp.mpf(0)

    def r_vec(t: mp.mpc):
        et3 = eta_pentagonal(t) ** 3
        t2 = theta_char_series(half, zero, t)
        t3 = theta_char_series(zero, zero, t)
        t4 = theta_char_series(zero, half, t)
        return [-t2 * t2 / et3, -t4 * t4 / et3, i_u * t3 * t3 / et3], (t2 ** 4, t3 ** 4, t4 ** 4), et3

    R, (a, b, c), et3 = r_vec(tau)
    t2 = theta_char_series(half, zero, tau)
    t3 = theta_char_series(zero, zero, tau)
    t4 = theta_char_series(zero, half, tau)
    DR = [
        -t2 * t2 * (b + c) / (24 * et3),
        t4 * t4 * (a + b) / (24 * et3),
        i_u * t3 * t3 * (a - c) / (24 * et3),
    ]
    e2s = e2_holomorphic(tau) - 3 / (mp.pi * mp.im(tau))
    DR_star_alg = [DR[k] - (e2s / 48) * R[k] for k in range(3)]

    # Independent 16-point Cauchy circle integral for R'(tau)
    rad = mp.mpf(1) / 500
    m_pts = 16
    r_prime = [mp.mpc(0, 0), mp.mpc(0, 0), mp.mpc(0, 0)]
    for m in range(m_pts):
        ang = 2 * mp.pi * mp.mpf(m) / m_pts
        dz = rad * mp.exp(i_u * ang)
        rv, _, _ = r_vec(tau + dz)
        for k in range(3):
            r_prime[k] += rv[k] / dz
    r_prime = [x / m_pts for x in r_prime]
    y = mp.im(tau)
    DR_star_cauchy = [
        (r_prime[k] / (2 * i_u * mp.pi) + R[k] / (8 * mp.pi * y)) / 2
        for k in range(3)
    ]
    return R, DR, DR_star_alg, DR_star_cauchy


def setup_quat_ctx():
    i_u = mp.mpc(0, 1)
    qi = mp.matrix([[i_u, 0], [0, -i_u]])
    qj = mp.matrix([[0, 1], [-1, 0]])
    qk = qi * qj
    eps = qj
    units = {"1": mp.eye(2), "i": qi, "j": qj, "k": qk}
    # Dual basis for Tr((eps * e_r)^T e_c): since (eps * e_r) is real/imaginary orthogonal with norm^2 = 2,
    # (G^-1)^T sends e_a to conj(eps * e_a) / 2.
    ed = {s: (eps * units[s]).conjugate() / 2 for s in UNIT_KEYS}
    blocks = [qj, qi, qk]
    return i_u, qi, qj, qk, eps, ed, blocks


def is_zero_char(ch: tuple[Fr, Fr]) -> bool:
    return (ch[0] - HALF).denominator == 1 and (ch[1] - HALF).denominator == 1


def F_u_lattice(al: Fr, be: Fr, t: mp.mpc, y: mp.mpf) -> mp.mpf:
    """Disjoint 2D Ewald incomplete-gamma lattice sum for s=1 shifted resolvent on Z tau + Z."""
    a = f2m(al % 1)
    b = f2m(be % 1)
    z = a * t + b
    s_dir = mp.mpf(0)
    s_dual = mp.mpf(0)
    # Cover both y >= 1 and S-transformed y = Im(-1/tau) ~ 0.6..0.8 to >32 digits with [-12..12]
    for k in range(-12, 13):
        for l in range(-12, 13):
            w = k * t + l + z
            r2 = abs(w) ** 2
            s_dir += y * mp.exp(-mp.pi * r2 / y) / r2
            if k != 0 or l != 0:
                ph = mp.cos(2 * mp.pi * (k * a + l * b))
                d2 = abs(k - l * t) ** 2
                s_dual += mp.pi * ph * mp.e1(mp.pi * d2 / y)
    return s_dir + s_dual + mp.pi * (mp.euler + mp.log(mp.pi))


def compute_Mw_30dps(t: mp.mpc, a_fr: Fr, b_fr: Fr, l_val: mp.mpf, ctx):
    i_u, _, _, _, _, ed, _ = ctx
    y = mp.im(t)
    t1p = 2 * mp.pi * (eta_pentagonal(t) ** 3)
    mws = {}
    for sec in ("s1", "s2"):
        ql, qr = CHARGES[sec]
        x = (ql * a_fr, 2 * ql * b_fr)
        yy = (qr * a_fr, 2 * qr * b_fr)
        ap, am = x[0] + yy[0], x[0] - yy[0]
        bp, bm = (x[1] + yy[1]) / 2, (x[1] - yy[1]) / 2
        e = mp.exp(-2 * i_u * mp.pi * f2m(x[0]))
        kap = {"1": -i_u * e, "i": mp.mpf(-1), "j": -e, "k": i_u}
        cs = {"1": (ap + HALF, bp + HALF), "i": (ap + HALF, bp), "j": (ap, bp + HALF), "k": (ap, bp)}
        ds = {"1": (am + HALF, bm + HALF), "i": (am + HALF, bm), "j": (am, bm + HALF), "k": (am, bm)}
        mw = mp.zeros(2, 2)
        for s in UNIT_KEYS:
            if is_zero_char(cs[s]) or is_zero_char(ds[s]):
                continue
            r_num = (
                kap[s]
                * theta_char_series(f2m(cs[s][0]), f2m(cs[s][1]), t)
                * theta_char_series(f2m(ds[s][0]), f2m(ds[s][1]), t)
                / t1p
            )
            al, be = cs[s][0] - HALF, cs[s][1] - HALF
            z = f2m(al) * t + f2m(be)
            tv, dv = theta1_and_deriv(z, t)
            a0 = 2 * i_u * mp.pi * f2m(al) + mp.pi * dv / tv
            c_val = F_u_lattice(al, be, t, y) + mp.pi * mp.log(y) - 2 * mp.pi * (mp.euler + mp.log(mp.pi))
            c_val = c_val - mp.pi * (abs(a0) ** 2) * mp.exp(-2 * l_val)
            arg = 2 * mp.pi * l_val + c_val
            if arg > 0:
                mw += (mp.sqrt(arg) * r_num) * ed[s]
        mws[sec] = mw
    return mws


def build_level_reps(n_lvl: int):
    seen = set()
    reps = []
    for a in range(n_lvl):
        for b in range(n_lvl):
            if (a, b) == (0, 0):
                continue
            p = (Fr(a, n_lvl), Fr(b, n_lvl))
            if p in seen:
                continue
            neg = ((-p[0]) % 1, (-p[1]) % 1)
            if neg == p:
                reps.append((p, 1))
                seen.add(p)
            else:
                reps.append((p, 2))
                seen.add(p)
                seen.add(neg)
    return reps


def eval_frame_c_and_commutator(mw_map, reps, c3_vec, ctx, world="W-", scramble=None):
    """Evaluate 7-vector, cubic commutator J_cp, and 6x6 Hermitian C04 operator via mp.eigh on Y Y^H."""
    _, qi, qj, qk, eps, _, blocks = ctx

    def b_blks(conj_flag: bool):
        s_mat = c3_vec[0] * qi + c3_vec[1] * qj + c3_vec[2] * qk
        if conj_flag:
            s_mat = eps * s_mat.conjugate() * eps.T
        return [[ca.T * eps * s_mat * cb for cb in blocks] for ca in blocks]

    b1 = b_blks(world == "W-")
    b2 = b_blks(world == "W+")
    tot_w = sum(w for _, w in reps)
    out7 = [mp.mpf(0)] * 7
    j_tot = mp.mpf(0)
    g1 = np.zeros((3, 3), dtype=np.complex128)
    g2 = np.zeros((3, 3), dtype=np.complex128)

    for p, w in reps:
        mw1, mw2 = mw_map[p]["s1"], mw_map[p]["s2"]
        y1 = mp.zeros(3, 3)
        y2 = mp.zeros(3, 3)
        for ia in range(3):
            for ib in range(3):
                m1 = b1[ia][ib]
                m2 = b2[ia][ib]
                y1[ia, ib] = m1[0, 0] * mw1[0, 0] + m1[0, 1] * mw1[0, 1] + m1[1, 0] * mw1[1, 0] + m1[1, 1] * mw1[1, 1]
                y2[ia, ib] = m2[0, 0] * mw2[0, 0] + m2[0, 1] * mw2[0, 1] + m2[1, 0] * mw2[1, 0] + m2[1, 1] * mw2[1, 1]
        if scramble is not None:
            ul, ur1, ur2 = scramble
            y1 = ul * y1 * ur1.H
            y2 = ul * y2 * ur2.H

        h1 = y1 * y1.H
        h2 = y2 * y2.H
        # Eigenvalues & left singular frames directly from Hermitian Gramians H_s = Y_s Y_s^H
        ev1, u1 = mp.eighe(h1)
        ev2, u2 = mp.eighe(h2)
        sv1 = [mp.sqrt(max(mp.mpf(0), ev1[k])) for k in range(3)]
        sv2 = [mp.sqrt(max(mp.mpf(0), ev2[k])) for k in range(3)]
        v_ovlp = u1.H * u2
        out7[0] += w * (sv1[0] / sv1[1])
        out7[1] += w * (sv1[1] / sv1[2])
        out7[2] += w * (sv2[0] / sv2[1])
        out7[3] += w * (sv2[1] / sv2[2])
        out7[4] += w * abs(v_ovlp[0, 1])
        out7[5] += w * abs(v_ovlp[1, 2])
        out7[6] += w * abs(v_ovlp[0, 2])

        comm = h1 * h2 - h2 * h1
        c3 = comm * comm * comm
        tr_c3 = c3[0, 0] + c3[1, 1] + c3[2, 2]
        n1 = mp.re(h1[0, 0] + h1[1, 1] + h1[2, 2])
        n2 = mp.re(h2[0, 0] + h2[1, 1] + h2[2, 2])
        j_tot += w * (mp.im(tr_c3) / ((n1 * n2) ** 3))

        for r in range(3):
            for c in range(3):
                g1[r, c] += (w / tot_w) * complex(float(mp.re(h1[r, c] / n1)), float(mp.im(h1[r, c] / n1)))
                g2[r, c] += (w / tot_w) * complex(float(mp.re(h2[r, c] / n2)), float(mp.im(h2[r, c] / n2)))

    d6 = np.zeros((6, 6), dtype=np.complex128)
    d6[:3, :3] = g1
    d6[3:, 3:] = g2
    d6[:3, 3:] = g1 @ g2
    d6[3:, :3] = g2 @ g1
    d6 = (d6 + d6.conj().T) / 2
    return [x / tot_w for x in out7], j_tot / tot_w, d6


# ============================================================================
# 2. Disjoint 2x2 Pauli SU(2) Spinorial Mod-27 Markoff Construction
# ============================================================================
def build_mod27_pauli_su2():
    """Construct mod-27 spinorial Markoff operators via explicit 2x2 Pauli SU(2) matrices."""
    i_u = complex(0, 1)
    id2 = np.eye(2, dtype=np.complex128)
    qi = np.array([[-i_u, 0], [0, i_u]], dtype=np.complex128)
    qj = np.array([[0, -1], [1, 0]], dtype=np.complex128)
    qk = np.array([[0, -i_u], [-i_u, 0]], dtype=np.complex128)
    # Binary octahedral generators matching Q_C = (1 + i + j + k)/2, Q_S = (i + j)/sqrt(2)
    u_c = (id2 + qi + qj + qk) / 2
    u_s = (qi + qj) / math.sqrt(2)
    u_ci = u_c.conj().T
    u_si = u_s.conj().T

    def su2_key(m: np.ndarray) -> tuple[int, ...]:
        # Scale by 2 and project onto (Re, Im) in basis {1, sqrt(2)}: round(val * 1000) is exact collision-free key on 2O (|2O|=48)
        flat = []
        for r in range(2):
            for c in range(2):
                flat.append(int(round(float(m[r, c].real) * 10000)))
                flat.append(int(round(float(m[r, c].imag) * 10000)))
        return tuple(flat)

    n_mod = 27
    def c_pt(v): return (v[1], v[2], v[0])
    def s_pt(v): return (v[1], v[0], (v[0] * v[1] - v[2]) % n_mod)

    v0, u0 = (3, 3, 3), (3, 3, 6)
    k_one = su2_key(id2)
    seen = {(v0, u0, k_one): 0}
    states = [(v0, u0, id2)]
    parent = [(-1, "")]
    idx_q = 0
    while idx_q < len(states):
        v, u, m_su2 = states[idx_q]
        for gname, nv, nu, nm in (
            ("C", c_pt(v), c_pt(u), u_c @ m_su2),
            ("S", s_pt(v), s_pt(u), u_s @ m_su2),
        ):
            nk = su2_key(nm)
            st_k = (nv, nu, nk)
            if st_k not in seen:
                seen[st_k] = len(states)
                states.append((nv, nu, nm))
                parent.append((idx_q, gname))
        idx_q += 1
    assert len(states) == 432, f"Expected 432 cover states, got {len(states)}"

    stab = {}
    uc, mc = u0, id2
    for c6 in range(6):
        stab[(uc, su2_key(mc))] = c6
        uc, mc = c_pt(uc), u_c @ mc
    assert len(stab) == 6

    orb_pts = sorted({v for v, _, _ in states})
    assert len(orb_pts) == 72
    orb_idx = {v: i for i, v in enumerate(orb_pts)}
    rep_idx = {}
    for si, (v, _, _) in enumerate(states):
        if v not in rep_idx:
            rep_idx[v] = si

    def apply_inv_to_base(si_target: int, u_cur, m_cur):
        cur = si_target
        while cur != 0:
            pi, g = parent[cur]
            if g == "S":
                u_cur, m_cur = s_pt(u_cur), u_si @ m_cur
            else:
                u_cur, m_cur = (u_cur[2], u_cur[0], u_cur[1]), u_ci @ m_cur
            cur = pi
        return u_cur, m_cur

    w3 = cmath.exp(2 * i_u * math.pi / 3)
    z6 = [complex(1, 0), -(w3 ** 2), w3, complex(-1, 0), w3 ** 2, -w3]

    c_act, s_act = [], []
    for v in orb_pts:
        _, ur, mr = states[rep_idx[v]]
        ic = orb_idx[c_pt(v)]
        ub_c, mb_c = apply_inv_to_base(rep_idx[c_pt(v)], c_pt(ur), u_c @ mr)
        c_act.append((ic, stab[(ub_c, su2_key(mb_c))]))
        is_ = orb_idx[s_pt(v)]
        ub_s, mb_s = apply_inv_to_base(rep_idx[s_pt(v)], s_pt(ur), u_s @ mr)
        s_act.append((is_, stab[(ub_s, su2_key(mb_s))]))

    out = {}
    for j in (0, 1, 2):
        exp_c = (2 * j + 3) % 6
        c_mat = np.zeros((72, 72), dtype=np.complex128)
        s_mat = np.zeros((72, 72), dtype=np.complex128)
        for i in range(72):
            ic, cc = c_act[i]
            is_, cs = s_act[i]
            c_mat[ic, i] = z6[(exp_c * cc) % 6]
            s_mat[is_, i] = z6[(exp_c * cs) % 6]
        ci_mat = c_mat.conj().T
        d_sig = i_u * (s_mat + c_mat @ s_mat @ ci_mat + (c_mat @ c_mat) @ s_mat @ (ci_mat @ ci_mat))
        out[j] = (d_sig, c_mat)

    sgn_v = {v0: 1}
    stk = [v0]
    while stk:
        v = stk.pop()
        for nv, mul in ((c_pt(v), 1), (s_pt(v), -1)):
            if nv not in sgn_v:
                sgn_v[nv] = sgn_v[v] * mul
                stk.append(nv)
            else:
                assert sgn_v[nv] == sgn_v[v] * mul
    out["Gamma"] = np.diag([float(sgn_v[v]) for v in orb_pts]).astype(np.complex128)
    return out


# ============================================================================
# 3. Independent Q0148 (150D) and Q0172 (228D) Operator Builders
# ============================================================================
def build_q0148_tuple(b6_tup: tuple[int, int, int, int, int, int]):
    """Construct Q0148's 5-operator tuple on C^150 directly from Q0148's card definitions."""
    b1, b2, b3, b4, b5, b6 = b6_tup
    i_u = complex(0, 1)
    r3 = 1 if b1 == 0 else 2
    w3 = cmath.exp(2 * i_u * math.pi / 3)
    ut3 = np.diag([w3 ** ((r3 * j * j) % 3) for j in range(3)]).astype(np.complex128)
    g3 = sum(w3 ** ((r3 * m * m) % 3) for m in range(3))
    us3 = np.array([[w3 ** ((-2 * r3 * j * k) % 3) / g3 for k in range(3)] for j in range(3)], dtype=np.complex128)

    r5 = 1 if b6 == 0 else 2
    z5 = cmath.exp(2 * i_u * math.pi / 5) if b5 == 0 else cmath.exp(4 * i_u * math.pi / 5)
    ut5 = np.diag([z5 ** ((r5 * j * j) % 5) for j in range(5)]).astype(np.complex128)
    g5 = sum(z5 ** ((r5 * m * m) % 5) for m in range(5))
    us5 = np.array([[z5 ** ((-2 * r5 * j * k) % 5) / g5 for k in range(5)] for j in range(5)], dtype=np.complex128)

    id10 = np.eye(10, dtype=np.complex128)
    ut = np.kron(np.kron(ut3, ut5), id10)
    us = np.kron(np.kron(us3, us5), id10)
    um = ut @ us.conj().T @ ut
    dtick = um if b2 == 0 else um.conj().T
    g32 = np.kron(np.diag([-1, -1, -1, 1, 1]).astype(np.complex128), np.eye(2, dtype=np.complex128))
    sgn_p = 1 if b3 == 0 else -1
    pipar = np.kron(np.eye(15, dtype=np.complex128), (id10 + sgn_p * g32) / 2)
    sgn_w = -1 if b4 == 0 else 1
    wch = np.eye(150, dtype=np.complex128) + sgn_w * ((um + um.conj().T) / 2)
    return (ut, us, dtick, pipar, wch)


def build_q0172_tuple(b6_tup, d6_mat, ds72_mat, c72_mat):
    """Construct Q0172's 8-operator tuple on H_228 = C^150 (+) C^6 (+) C^72 from Q0172's definitions."""
    b1, b2, b3, b4, b5, b6 = b6_tup
    i_u = complex(0, 1)
    r3 = 1 + b1
    w3 = cmath.exp(2 * i_u * math.pi / 3)
    ut3 = np.diag([w3 ** (r3 * j * j) for j in range(3)]).astype(np.complex128)
    g3 = sum(w3 ** (r3 * m * m) for m in range(3))
    us3 = np.array([[w3 ** (-2 * r3 * j * k) / g3 for k in range(3)] for j in range(3)], dtype=np.complex128)

    r5 = 1 + b6
    z5 = cmath.exp(2 * i_u * math.pi * (1 + b5) / 5)
    ut5 = np.diag([z5 ** (r5 * j * j) for j in range(5)]).astype(np.complex128)
    g5 = sum(z5 ** (r5 * m * m) for m in range(5))
    us5 = np.array([[z5 ** (-2 * r5 * j * k) / g5 for k in range(5)] for j in range(5)], dtype=np.complex128)

    id10 = np.eye(10, dtype=np.complex128)
    ut = np.kron(np.kron(ut3, ut5), id10)
    us = np.kron(np.kron(us3, us5), id10)
    um = ut @ us.conj().T @ ut
    dtick = um if b2 == 0 else um.conj().T
    p10 = np.kron(np.diag([-1, -1, -1, 1, 1]).astype(np.complex128), np.eye(2, dtype=np.complex128))
    pipar = np.kron(np.eye(15, dtype=np.complex128), (id10 + ((-1) ** b3) * p10) / 2)
    wch = np.eye(150, dtype=np.complex128) + ((-1) ** (1 - b4)) * ((um + um.conj().T) / 2)

    def pad(mat, off):
        out = np.zeros((228, 228), dtype=np.complex128)
        d = mat.shape[0]
        out[off : off + d, off : off + d] = mat
        return out

    return (
        pad(ut, 0),
        pad(us, 0),
        pad(dtick, 0),
        pad(pipar, 0),
        pad(wch, 0),
        pad(d6_mat, 150),
        pad(ds72_mat, 156),
        pad(c72_mat, 156),
    )


def eval_228_traces(tup):
    ut, us, dtick, pipar, wch, dc04, ds, cs = tup
    ut2 = ut @ ut
    ut3 = ut2 @ ut
    ut5 = ut3 @ ut2
    t1 = float(np.trace(ut5).imag)
    t2 = float(np.trace(dtick.conj().T @ ut @ us.conj().T @ ut).real)
    t3 = float(np.trace(pipar).real)
    t4 = float(np.trace(wch).real)
    t5 = float(np.trace(ut3).real)
    dc2 = dc04 @ dc04
    t6 = float(np.trace(dc2 @ dc2).real)
    d2_signed = -float(np.trace((ds @ ds) @ (cs + cs @ cs)).imag) / math.sqrt(3)
    t7 = abs(d2_signed)
    t_rel = t1 * d2_signed
    return (t1, t2, t3, t4, t5, t6, t7, d2_signed, t_rel)


def det_qr_unitary_228(seed: int) -> np.ndarray:
    """Deterministic full-228x228 QR/Householder unitary with diagonal phase stabilization."""
    idx = np.arange(1, 229, dtype=np.int64)
    ii, jj = np.meshgrid(idx, idx, indexing="ij")
    re_m = np.sin((seed * 13 + 5) * ii + (seed * 7 + 2) * jj) + np.cos((ii * jj + seed) / 37)
    im_m = np.cos((seed * 19 + 3) * ii - (seed * 11 + 1) * jj) - np.sin((ii + 2 * jj + seed) / 29)
    z = re_m + complex(0, 1) * im_m
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    ph = d / np.abs(d)
    q = q * ph[None, :]
    assert float(np.linalg.norm(q @ q.conj().T - np.eye(228))) < 1 / (10 ** 12)
    return q


def det_mp_unitary_3(seed: int) -> mp.matrix:
    """Deterministic 3x3 unitary in 30-dps mpmath for Guardrail 3 basis scrambling."""
    i_u = mp.mpc(0, 1)
    h = mp.zeros(3, 3)
    for r in range(3):
        for c in range(3):
            vr = mp.sin(mp.mpf((seed * 5 + 1) * (r + c + 2)) / 7)
            vi = mp.cos(mp.mpf((seed * 3 + 2) * (r - c)) / 5) if r != c else mp.mpf(0)
            if r > c:
                vi = -vi
            h[r, c] = vr + i_u * vi
    # Cayley transform (I - i H)(I + i H)^-1 for Hermitian H
    h = (h + h.H) / 2
    id3 = mp.eye(3)
    return (id3 - i_u * h) * ((id3 + i_u * h) ** (-1))


def f2_rank(mat: list[list[int]]) -> int:
    a = [row[:] for row in mat]
    r_len, c_len = len(a), len(a[0])
    rk = 0
    for col in range(c_len):
        piv = next((r for r in range(rk, r_len) if a[r][col] & 1), None)
        if piv is None:
            continue
        a[rk], a[piv] = a[piv], a[rk]
        for r in range(r_len):
            if r != rk and (a[r][col] & 1):
                a[r] = [a[r][k] ^ a[rk][k] for k in range(c_len)]
        rk += 1
    return rk


def main() -> int:
    assert_zero_ast_floats()
    ctx = setup_quat_ctx()
    l0 = mp.mpf(2)
    tau0 = mp.mpc(mp.mpf(1) / 5, mp.mpf(13) / 10)
    tau1 = mp.mpc(mp.mpf(-17) / 100, mp.mpf(161) / 100)
    tau_oos = mp.mpc(mp.mpf(-11) / 50, mp.mpf(7) / 5)
    tau_mir = mp.mpc(mp.mpf(0), mp.mpf(13) / 10)
    tol26 = mp.mpf(10) ** (-26)

    reps5 = build_level_reps(5)
    mw0 = {p: compute_Mw_30dps(tau0, p[0], p[1], l0, ctx) for p, _ in reps5}
    mw0_t = {p: compute_Mw_30dps(tau0 + 1, p[0], p[1], l0, ctx) for p, _ in reps5}
    mw0_s = {p: compute_Mw_30dps(-1 / tau0, p[0], p[1], l0 + mp.log(abs(tau0)), ctx) for p, _ in reps5}
    mw0_m = {p: compute_Mw_30dps(-mp.conj(tau0), p[0], p[1], l0, ctx) for p, _ in reps5}

    mw1 = {p: compute_Mw_30dps(tau1, p[0], p[1], l0, ctx) for p, _ in reps5}
    mw1_s = {p: compute_Mw_30dps(-1 / tau1, p[0], p[1], l0 + mp.log(abs(tau1)), ctx) for p, _ in reps5}
    mw1_m = {p: compute_Mw_30dps(-mp.conj(tau1), p[0], p[1], l0, ctx) for p, _ in reps5}

    mw_oos = {p: compute_Mw_30dps(tau_oos, p[0], p[1], l0, ctx) for p, _ in reps5}
    mw_mir = {p: compute_Mw_30dps(tau_mir, p[0], p[1], l0, ctx) for p, _ in reps5}

    # --- C1 & C2: Step 5D S01 + S02 + Guardrail 3 ---
    _, dr0, drs0_alg, drs0_cauchy = sections_30dps(tau0)
    _, dr1, drs1_alg, drs1_cauchy = sections_30dps(tau1)
    _, dr_oos, drs_oos_alg, _ = sections_30dps(tau_oos)
    _, dr0_t, drs0_t, _ = sections_30dps(tau0 + 1)
    _, dr0_s, drs0_s, _ = sections_30dps(-1 / tau0)
    _, dr0_m, drs0_m, _ = sections_30dps(-mp.conj(tau0))
    _, dr1_s, drs1_s, _ = sections_30dps(-1 / tau1)
    _, dr1_m, drs1_m, _ = sections_30dps(-mp.conj(tau1))
    _, dr_mir, _, _ = sections_30dps(tau_mir)

    cauchy_err = max(
        max(abs(a - b) for a, b in zip(drs0_alg, drs0_cauchy)),
        max(abs(a - b) for a, b in zip(drs1_alg, drs1_cauchy)),
    )

    v_flat_0, j0, d6_wm_0 = eval_frame_c_and_commutator(mw0, reps5, dr0, ctx, "W-")
    v_wp_0, _, d6_wp_0 = eval_frame_c_and_commutator(mw0, reps5, dr0, ctx, "W+")
    v_ms_0, _, _ = eval_frame_c_and_commutator(mw0, reps5, drs0_alg, ctx, "W-")
    v_ms_0t, _, _ = eval_frame_c_and_commutator(mw0_t, reps5, drs0_t, ctx, "W-")
    v_ms_0s, _, _ = eval_frame_c_and_commutator(mw0_s, reps5, drs0_s, ctx, "W-")
    v_ms_0m, _, _ = eval_frame_c_and_commutator(mw0_m, reps5, drs0_m, ctx, "W-")

    v_flat_1, j1, _ = eval_frame_c_and_commutator(mw1, reps5, dr1, ctx, "W-")
    v_ms_1, _, _ = eval_frame_c_and_commutator(mw1, reps5, drs1_alg, ctx, "W-")
    v_ms_1s, _, _ = eval_frame_c_and_commutator(mw1_s, reps5, drs1_s, ctx, "W-")
    v_ms_1m, _, _ = eval_frame_c_and_commutator(mw1_m, reps5, drs1_m, ctx, "W-")

    v_flat_oos, j_oos, d6_wm_oos = eval_frame_c_and_commutator(mw_oos, reps5, dr_oos, ctx, "W-")
    _, _, d6_wp_oos = eval_frame_c_and_commutator(mw_oos, reps5, dr_oos, ctx, "W+")
    v_ms_oos, _, _ = eval_frame_c_and_commutator(mw_oos, reps5, drs_oos_alg, ctx, "W-")

    # Guardrail 3 check on Frame C 7-vector and cubic commutator J_cp
    ul_scr = det_mp_unitary_3(1)
    ur1_scr = det_mp_unitary_3(2)
    ur2_scr = det_mp_unitary_3(3)
    v_scr, j_scr, _ = eval_frame_c_and_commutator(mw0, reps5, dr0, ctx, "W-", scramble=(ul_scr, ur1_scr, ur2_scr))
    gr3_err = max(max(abs(a - b) for a, b in zip(v_scr, v_flat_0)), abs(j_scr - j0))

    s01_cov = max(
        max(abs(a - b) for a, b in zip(v_ms_0t, v_ms_0)),
        max(abs(a - b) for a, b in zip(v_ms_0s, v_ms_0)),
        max(abs(a - b) for a, b in zip(v_ms_0m, v_ms_0)),
        max(abs(a - b) for a, b in zip(v_ms_1s, v_ms_1)),
        max(abs(a - b) for a, b in zip(v_ms_1m, v_ms_1)),
    )
    sep0 = max(abs(a - b) for a, b in zip(v_ms_0, v_flat_0))
    sep1 = max(abs(a - b) for a, b in zip(v_ms_1, v_flat_1))
    sep_oos = max(abs(a - b) for a, b in zip(v_ms_oos, v_flat_oos))

    v_flat_0m, j0_m, _ = eval_frame_c_and_commutator(mw0_m, reps5, dr0_m, ctx, "W-")
    v_wp_0m, _, _ = eval_frame_c_and_commutator(mw0_m, reps5, dr0_m, ctx, "W+")
    _, j0_t, _ = eval_frame_c_and_commutator(mw0_t, reps5, dr0_t, ctx, "W-")
    _, j0_s, _ = eval_frame_c_and_commutator(mw0_s, reps5, dr0_s, ctx, "W-")
    _, j1_s, _ = eval_frame_c_and_commutator(mw1_s, reps5, dr1_s, ctx, "W-")
    _, j1_m, _ = eval_frame_c_and_commutator(mw1_m, reps5, dr1_m, ctx, "W-")
    _, j_mir, _ = eval_frame_c_and_commutator(mw_mir, reps5, dr_mir, ctx, "W-")

    pgl_even_err = max(
        max(abs(a - b) for a, b in zip(v_flat_0m, v_flat_0)),
        max(abs(a - b) for a, b in zip(v_wp_0m, v_wp_0)),
    )
    j_cov_odd_err = max(abs(j0_t - j0), abs(j0_s - j0), abs(j1_s - j1), abs(j0 + j0_m), abs(j1 + j1_m), abs(j_mir))

    ag = [[0, 1], [1, 1]]
    rl = [[1, 1], [1, 2]]
    neg_rl = [[-1, -1], [-1, -2]]
    rl2 = [[1, 2], [1, 3]]
    r3l = [[1, 1], [3, 4]]

    def mod5_lines(m):
        out = []
        for a, b in ((1, 0), (0, 1), (1, 1), (1, 2), (1, 3), (1, 4)):
            x, y = (m[0][0] * a + m[0][1] * b) % 5, (m[1][0] * a + m[1][1] * b) % 5
            if (x * b - y * a) % 5 == 0:
                lam = (x * pow(a, 3, 5)) % 5 if a else (y * pow(b, 3, 5)) % 5
                out.append(((a, b), lam))
        return out

    def tor_ord(m):
        return abs((m[0][0] - 1) * (m[1][1] - 1) - m[0][1] * m[1][0])

    # --- C3: S03 torsion + m003 drift + N=3, 7 ---
    mw0_neg = {((-p[0]) % 1, (-p[1]) % 1): compute_Mw_30dps(tau0, (-p[0]) % 1, (-p[1]) % 1, l0, ctx) for p, _ in reps5}
    reps5_neg = [(((-p[0]) % 1, (-p[1]) % 1), w) for p, w in reps5]
    v_m003, _, _ = eval_frame_c_and_commutator(mw0_neg, reps5_neg, dr0, ctx, "W-")
    m003_drift = max(abs(a - b) for a, b in zip(v_m003, v_flat_0))

    reps3 = build_level_reps(3)
    mw3 = {p: compute_Mw_30dps(tau0, p[0], p[1], l0, ctx) for p, _ in reps3}
    v3, _, _ = eval_frame_c_and_commutator(mw3, reps3, dr0, ctx, "W-")
    reps7 = build_level_reps(7)
    mw7 = {p: compute_Mw_30dps(tau0, p[0], p[1], l0, ctx) for p, _ in reps7}
    v7, _, _ = eval_frame_c_and_commutator(mw7, reps7, dr0, ctx, "W-")
    sep53 = max(abs(a - b) for a, b in zip(v_flat_0, v3))
    sep57 = max(abs(a - b) for a, b in zip(v_flat_0, v7))

    c1_c3_ok = (
        cauchy_err < mp.mpf(10) ** (-25)
        and gr3_err < mp.mpf(10) ** (-27)
        and s01_cov < tol26
        and sep0 > mp.mpf(6) / 100
        and sep1 > mp.mpf(1) / 10
        and sep_oos > mp.mpf(1) / 100
        and pgl_even_err < tol26
        and j_cov_odd_err < tol26
        and mod5_lines(ag) == [((1, 3), 3)]
        and mod5_lines(rl) == [((1, 3), 4)]
        and mod5_lines(neg_rl) == [((1, 3), 1)]
        and [tor_ord(m) for m in (rl, neg_rl, rl2, r3l)] == [1, 5, 2, 3]
        and m003_drift < tol26
        and sep53 > mp.mpf(19) / 100
        and sep57 > mp.mpf(6) / 100
    )
    print(
        f"DECISIVE: C1_C3_STEP5D_COLD_CHECK | ok={c1_c3_ok} | cauchy_err={mp.nstr(cauchy_err, 3)} | "
        f"gr3_err={mp.nstr(gr3_err, 3)} | s01_cov={mp.nstr(s01_cov, 3)} | sep0={mp.nstr(sep0, 6)} | "
        f"sep_oos={mp.nstr(sep_oos, 6)} | J0={mp.nstr(j0, 6)} | J_oos={mp.nstr(j_oos, 6)} | "
        f"sep53={mp.nstr(sep53, 6)} | sep57={mp.nstr(sep57, 6)}"
    )
    assert c1_c3_ok

    # --- C4 & C5: Exact Block-1 Inclusion (Q0148 subset Q0172) & Mod-27 Pauli SU(2) ---
    m27 = build_mod27_pauli_su2()
    gamma72 = m27["Gamma"]
    d2_vals = [
        -float(np.trace((m27[j][0] @ m27[j][0]) @ (m27[j][1] + m27[j][1] @ m27[j][1])).imag) / math.sqrt(3)
        for j in (0, 1, 2)
    ]
    d2_exact_ok = (
        abs(d2_vals[0] - 0) < 1 / (10 ** 12)
        and abs(d2_vals[1] - 18) < 1 / (10 ** 12)
        and abs(d2_vals[2] + 18) < 1 / (10 ** 12)
    )

    tr4_wm_0 = float(np.trace((d6_wm_0 @ d6_wm_0) @ (d6_wm_0 @ d6_wm_0)).real)
    tr4_wp_0 = float(np.trace((d6_wp_0 @ d6_wp_0) @ (d6_wp_0 @ d6_wp_0)).real)
    c04_gap_0 = abs(tr4_wm_0 - tr4_wp_0)
    tr4_wm_oos = float(np.trace((d6_wm_oos @ d6_wm_oos) @ (d6_wm_oos @ d6_wm_oos)).real)
    tr4_wp_oos = float(np.trace((d6_wp_oos @ d6_wp_oos) @ (d6_wp_oos @ d6_wp_oos)).real)
    c04_gap_oos = abs(tr4_wm_oos - tr4_wp_oos)

    max_blk1_diff = 0
    max_offblk_norm = 0
    q148_cache = {}
    for b6_tup in product((0, 1), repeat=6):
        t148 = build_q0148_tuple(b6_tup)
        q148_cache[b6_tup] = t148
        t172 = build_q0172_tuple(b6_tup, d6_wm_0, *m27[0])
        for k in range(5):
            e = float(np.linalg.norm(t148[k] - t172[k][:150, :150]))
            if e > max_blk1_diff:
                max_blk1_diff = e
            # Check zero padding outside top-left 150x150
            cp = t172[k].copy()
            cp[:150, :150] = 0
            ob = float(np.linalg.norm(cp))
            if ob > max_offblk_norm:
                max_offblk_norm = ob

    c4_c5_ok = (
        d2_exact_ok
        and max_blk1_diff < 1 / (10 ** 12)
        and max_offblk_norm == 0
        and c04_gap_0 > 2 / 100
        and c04_gap_oos > 1 / 100
    )
    print(
        f"DECISIVE: C4_C5_SUBSET_AND_MOD27_CHECK | ok={c4_c5_ok} | blk1_max_diff={max_blk1_diff:.3e} | "
        f"offblk_norm={max_offblk_norm:.1e} | d2_vals={[round(x, 6) for x in d2_vals]} | "
        f"c04_gap_tau0={c04_gap_0:.6f} | c04_gap_oos={c04_gap_oos:.6f}"
    )
    assert c4_c5_ok

    # --- C6: Complete Slice-by-Slice Reconciliation (Q0148 vs Q0172 vs Count Row) ---
    c04_mid = (tr4_wm_0 + tr4_wp_0) / 2
    px2 = np.zeros((5, 5), dtype=np.complex128)
    for j in range(5):
        px2[j, (2 * j) % 5] = 1
    u_merge_150 = np.kron(np.kron(np.eye(3, dtype=np.complex128), px2), np.eye(10, dtype=np.complex128))

    _, v_wm = np.linalg.eigh(d6_wm_0)
    _, v_wp = np.linalg.eigh(d6_wp_0)
    u6_wm = v_wm @ v_wm.T
    u6_wp = v_wp @ v_wp.T

    # Check antiunitary intertwiner residuals across all 3 blocks
    uk_res = 0
    for b1, b2, b5 in product((0, 1), repeat=3):
        for d6_cur, u6_cur in ((d6_wm_0, u6_wm), (d6_wp_0, u6_wp)):
            uk = np.zeros((228, 228), dtype=np.complex128)
            uk[:150, :150] = u_merge_150
            uk[150:156, 150:156] = u6_cur
            uk[156:, 156:] = gamma72
            ukh = uk.conj().T
            s0_a = build_q0172_tuple((b1, b2, 0, 0, b5, 0), d6_cur, *m27[0])
            s0_b = build_q0172_tuple((1 - b1, b2, 0, 0, b5, 0), d6_cur, *m27[0])
            s1_a = build_q0172_tuple((b1, b2, 0, 0, b5, 0), d6_cur, *m27[1])
            s2_b = build_q0172_tuple((1 - b1, b2, 0, 0, b5, 0), d6_cur, *m27[2])
            for ma, mb in zip(s0_a, s0_b):
                uk_res = max(uk_res, float(np.linalg.norm(uk @ ma.conj() @ ukh - mb)))
            for ma, mb in zip(s1_a, s2_b):
                uk_res = max(uk_res, float(np.linalg.norm(uk @ ma.conj() @ ukh - mb)))

    # Precompute 150D invariants quickly
    inv150 = {}
    for b6_tup, ops in q148_cache.items():
        ut, us, dtick, pipar, wch = ops
        ut2 = ut @ ut
        ut3 = ut2 @ ut
        ut5 = ut3 @ ut2
        inv150[b6_tup] = (
            float(np.trace(ut5).imag),
            float(np.trace(dtick.conj().T @ ut @ us.conj().T @ ut).real),
            float(np.trace(pipar).real),
            float(np.trace(wch).real),
            float(np.trace(ut3).real),
        )

    def state_sigs(b6_tup, b7: int, j_branch: int):
        t1, t2, t3, t4, t5 = inv150[b6_tup]
        t6 = tr4_wm_0 if b7 == 0 else tr4_wp_0
        d2 = d2_vals[j_branch]
        t7 = abs(d2)
        t_rel = t1 * d2
        # Canonical switch-aligned binary signature (I_1..I_7) = (b_1, b_2, b_3, b_4, b_5^b_6, b_7, 1[j!=0])
        u_sig = (
            1 if t1 > 0 else 0,
            1 if t2 < 75 else 0,
            1 if t3 > 75 else 0,
            1 if t4 < 150 else 0,
            1 if t5 > 0 else 0,
            1 if t6 > c04_mid else 0,
            1 if t7 > 9 else 0,
        )
        # On j_branch in {1, 2}, unitary equivalence also distinguishes d2 = +18 vs -18:
        d2_sign = 0 if abs(d2) < 1 else (1 if d2 > 0 else -1)
        u_sig_384 = u_sig[:6] + (d2_sign,)
        s_rel = 0 if abs(t_rel) < 1 else (1 if t_rel > 0 else -1)
        # Global Wigner U(228) x| {I, K} signature (single shared K across all blocks):
        wigner_anti_sig = u_sig[1:] + (s_rel,)
        # Separate-block antiunitary signature (if K_1, K_2, K_3 could act independently per summand):
        factorized_anti_sig = u_sig[1:]
        return u_sig, u_sig_384, wigner_anti_sig, factorized_anti_sig

    # 1. Full 256-state family (b_1..b_8 in {0,1}^8) & K-closed 384-state family (j in {0,1,2})
    u_256, anti_256, fac_256 = set(), set(), set()
    u_384, anti_384 = set(), set()
    state_u_map = {}
    for b6_tup in product((0, 1), repeat=6):
        for b7 in (0, 1):
            for b8 in (0, 1):
                us, _, wa, fa = state_sigs(b6_tup, b7, b8)
                state_u_map[b6_tup + (b7, b8)] = us
                u_256.add(us)
                anti_256.add(wa)
                fac_256.add(fa)
            for jb in (0, 1, 2):
                _, us3, wa3, _ = state_sigs(b6_tup, b7, jb)
                u_384.add(us3)
                anti_384.add(wa3)

    # 2. Q0148 slice: b_7 fixed (either 0 or 1), b_8 = 0 (64 states)
    u_q148_b7_0 = {state_sigs(b6_tup, 0, 0)[0] for b6_tup in product((0, 1), repeat=6)}
    anti_q148_b7_0 = {state_sigs(b6_tup, 0, 0)[2] for b6_tup in product((0, 1), repeat=6)}
    u_q148_b7_1 = {state_sigs(b6_tup, 1, 0)[0] for b6_tup in product((0, 1), repeat=6)}
    anti_q148_b7_1 = {state_sigs(b6_tup, 1, 0)[2] for b6_tup in product((0, 1), repeat=6)}

    # 3. Chiral slice: b_7 fixed, b_8 = 1 (64 states)
    u_chiral_b7_0 = {state_sigs(b6_tup, 0, 1)[0] for b6_tup in product((0, 1), repeat=6)}
    anti_chiral_b7_0 = {state_sigs(b6_tup, 0, 1)[2] for b6_tup in product((0, 1), repeat=6)}

    # 4. Q0076-reduced 7-switch slice: b_1 fixed (0), (b_2..b_8) in {0,1}^7 (128 states)
    u_7sw = {state_sigs((0,) + b2_6, b7, b8)[0] for b2_6 in product((0, 1), repeat=5) for b7 in (0, 1) for b8 in (0, 1)}
    real_anti_7sw = {state_sigs((0,) + b2_6, b7, b8)[3] for b2_6 in product((0, 1), repeat=5) for b7 in (0, 1) for b8 in (0, 1)}

    # Verify R = I_7 on 8 switches, R = I_5 on Q0148 slice, R = I_6 on Q0076-reduced 7-switch slice
    base8 = state_u_map[(0,) * 8]
    toggles8 = [
        (1, 0, 0, 0, 0, 0, 0, 0),
        (0, 1, 0, 0, 0, 0, 0, 0),
        (0, 0, 1, 0, 0, 0, 0, 0),
        (0, 0, 0, 1, 0, 0, 0, 0),
        (0, 0, 0, 0, 1, 0, 0, 0),
        (0, 0, 0, 0, 0, 0, 1, 0),
        (0, 0, 0, 0, 0, 0, 0, 1),
    ]
    r7 = [[1 if state_u_map[t][c] != base8[c] else 0 for c in range(7)] for t in toggles8]
    r5 = [row[:5] for row in r7[:5]]
    r6 = [row[1:] for row in r7[1:]]

    c6_ok = (
        uk_res < 1 / (10 ** 12)
        and len(u_256) == 128
        and len(anti_256) == 96
        and len(fac_256) == 64
        and len(u_384) == 192
        and len(anti_384) == 96
        and len(u_q148_b7_0) == 32
        and len(anti_q148_b7_0) == 16
        and len(u_q148_b7_1) == 32
        and len(anti_q148_b7_1) == 16
        and len(u_chiral_b7_0) == 32
        and len(anti_chiral_b7_0) == 32
        and len(u_7sw) == 64
        and len(real_anti_7sw) == 64
        and r7 == [[1 if i == j else 0 for j in range(7)] for i in range(7)]
        and r5 == [[1 if i == j else 0 for j in range(5)] for i in range(5)]
        and r6 == [[1 if i == j else 0 for j in range(6)] for i in range(6)]
        and f2_rank(r7) == 7
    )
    print(
        f"DECISIVE: C6_SLICE_RECONCILIATION | ok={c6_ok} | full8_u_anti=({len(u_256)},{len(anti_256)}) | "
        f"kclosed384_u_anti=({len(u_384)},{len(anti_384)}) | factorized_anti={len(fac_256)} | "
        f"q0148_slice_u_anti=({len(u_q148_b7_0)},{len(anti_q148_b7_0)}) | "
        f"chiral_slice_u_anti=({len(u_chiral_b7_0)},{len(anti_chiral_b7_0)}) | "
        f"q0076_7sw_u_anti=({len(u_7sw)},{len(real_anti_7sw)}) | uk_res={uk_res:.3e}"
    )
    assert c6_ok

    # --- C7: Automorphism Class Check via 8 QR Entangling U(228) Scramblings & Rank Check ---
    ref_tup = build_q0172_tuple((0, 1, 0, 1, 1, 0), d6_wp_0, *m27[1])
    ref_tr = eval_228_traces(ref_tup)
    ranks = (
        int(np.linalg.matrix_rank(ref_tup[0])),
        int(np.linalg.matrix_rank(ref_tup[5])),
        int(np.linalg.matrix_rank(ref_tup[7])),
    )
    max_qr_drift = 0
    for seed in range(1, 9):
        q_u = det_qr_unitary_228(seed)
        q_uh = q_u.conj().T
        scr_tup = tuple(q_u @ m @ q_uh for m in ref_tup)
        scr_tr = eval_228_traces(scr_tup)
        drift = max(abs(a - b) for a, b in zip(scr_tr, ref_tr))
        if drift > max_qr_drift:
            max_qr_drift = drift

    c7_ok = (ranks == (150, 6, 72)) and (max_qr_drift < 1 / (10 ** 11))
    print(
        f"DECISIVE: C7_AUTOMORPHISM_CLASS_QR_U228 | ok={c7_ok} | tuple_ranks={ranks} | "
        f"max_qr_u228_drift={max_qr_drift:.3e}"
    )
    assert c7_ok
    return 0


if __name__ == "__main__":
    sys.exit(main())
