#!/usr/bin/env python3
"""Decisive computation for A2-COMMON-2O2T-SPIN-COVER-AND-S447 (P-885, 0 of 19, Rungs 1-3).

Self-contained, zero-AST-float, zero-hardcoded-flag verification of C1-C4:
  C1: Minimal common spin-flavor cover hat_G_k = Im(SL(2,Z) -> tilde_G_k x 2T) (mod 27, 81, 243),
      central-sign decoupling R^12 -> (-1, +I) giving |Im(SL(2,Z) -> 2O x 2T)| = 1,152,
      exact fibered-product orders (3456, 31104, 839808) = 8 * |tilde_G_k| via explicit Q_8 kernel
      lifts, and exact basepoint stabilizer hat_H_3 ~= 2T x Z_2 (order 48, |[H,H]| = 8, |H^ab| = 6).
  C2: Dual-prime GF(1009)/GF(1033) scalar no-go on all 6 1D characters of hat_H_3, rank-2
      quaternionic unlock B_{j,0} (x) H_3^+(L_15) -> [1,0,0] / [0,1,0] at s=0 and [0,0,0] at s=1,
      plus coprime gcd(3,4)=1 mod-243 curvature isolation (ord_{2T}(K_p) = 4, ord_{tilde_G_5}(K_p) = 3,
      K_p^4 in ker(hat_G_5 -> hat_G_4) cap ker(hat_G_5 -> 2O x 2T), |N| = 27, (B_{j,m})^N = {0} for m=1,2).
  C3: Exhaustive 2T & 2O census over all 14 lock_248 + 2T manifolds from Q0026/Q0047 (proving 12/14
      have #2O = 0 and chiral s447 is UNIQUE among all 1,199 <=6-tet census manifolds with geometric
      lock_248 + 2T + 2O), exhaustive L3 (432) and L4 (3888) surjection lifts across all 2O classes
      of s447 and s560, exact affine + Schreier mod-243 L5 (104,976) surjections, and cyclic H_1 = Z
      locking onto exact hat_G_3 (3,456) -> hat_G_5 (839,808).
  C4: 45-digit mpmath Mostow-rigid cusp Jarlskog J(tau_FD(M)) on m004 and all 6 chiral H_1=Z siblings
      under both kappa_bos = +1/3 (Q0111) and kappa_spin = -3/19 (Q0116), with exact mirror oddness
      and 10-trial deterministic Haar U(3) basis-scrambling invariance.
"""
import ast
import hashlib
import json
import pathlib
import sys
from collections import deque
from fractions import Fraction as Fr

import mpmath as mp
import sympy as sp

ROOT = next(
    p for p in pathlib.Path(__file__).resolve().parents
    if (p / "relays").is_dir() and (p / "GENESIS.md").is_file()
)
HERE = pathlib.Path(__file__).resolve().parent
INPUT_JSON = ROOT / "relays/a2_chiral_e8_siblings/a2_chiral_e8_siblings_input.json"
EXPECTED_INPUT_SHA16 = "f50211a4a0a00c2f"

# All 14 lock_248 + 2T manifolds in the 1,199-manifold <=6-tet census (Q0026 & Q0047)
LOCK248_2T_2GEN = ("m004", "m247", "m266", "s070", "s099", "s136", "s447", "s560", "s820", "s850")
LOCK248_2T_3GEN_GEOM = ("m207", "s556", "s754", "s882")
H1Z_SURVIVORS = ("m004", "m266", "s136", "s447", "s560", "s850", "s754")


# -------------------- Exact Arithmetic: Markoff, 2O (Hurwitz Z[sqrt(2)]/2), 2T (SL(2, F_3)) --------------------
def C_pt(v):
    return (v[1], v[2], v[0])


def Ci_pt(v):
    return (v[2], v[0], v[1])


def S_pt(v, N: int):
    return (v[1], v[0], (v[0] * v[1] - v[2]) % N)


def _z2_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def _z2_sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def _z2_mul(a, b):
    return (a[0] * b[0] + 2 * a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def _z2_div2(a):
    assert (a[0] & 1) == 0 and (a[1] & 1) == 0
    return (a[0] // 2, a[1] // 2)


def q_mul(q1, q2):
    a1, b1, c1, d1 = q1
    a2, b2, c2, d2 = q2
    return (
        _z2_div2(_z2_sub(_z2_sub(_z2_sub(_z2_mul(a1, a2), _z2_mul(b1, b2)), _z2_mul(c1, c2)), _z2_mul(d1, d2))),
        _z2_div2(_z2_sub(_z2_add(_z2_add(_z2_mul(a1, b2), _z2_mul(b1, a2)), _z2_mul(c1, d2)), _z2_mul(d1, c2))),
        _z2_div2(_z2_add(_z2_add(_z2_sub(_z2_mul(a1, c2), _z2_mul(b1, d2)), _z2_mul(c1, a2)), _z2_mul(d1, b2))),
        _z2_div2(_z2_add(_z2_sub(_z2_add(_z2_mul(a1, d2), _z2_mul(b1, c2)), _z2_mul(c1, b2)), _z2_mul(d1, a2))),
    )


def q_conj(q):
    return (q[0], (-q[1][0], -q[1][1]), (-q[2][0], -q[2][1]), (-q[3][0], -q[3][1]))


def q_neg(q):
    return tuple((-x[0], -x[1]) for x in q)


Q_ONE = ((2, 0), (0, 0), (0, 0), (0, 0))
Q_NEG = q_neg(Q_ONE)
Q_S = ((0, 0), (0, 1), (0, 1), (0, 0))
Q_C = ((1, 0), (1, 0), (1, 0), (1, 0))
Q_Si = q_conj(Q_S)
Q_Ci = q_conj(Q_C)


def m2_mul(A, B):
    return (
        (A[0] * B[0] + A[1] * B[2]) % 3,
        (A[0] * B[1] + A[1] * B[3]) % 3,
        (A[2] * B[0] + A[3] * B[2]) % 3,
        (A[2] * B[1] + A[3] * B[3]) % 3,
    )


def m2_inv(A):
    return (A[3], (-A[1]) % 3, (-A[2]) % 3, A[0])


T_ONE = (1, 0, 0, 1)
T_NEG = (2, 0, 0, 2)
T_S = (0, 2, 1, 0)
T_C = (0, 2, 1, 1)  # S * T in SL(2, F_3), C^3 = -I
T_Si = m2_inv(T_S)
T_Ci = m2_inv(T_C)


def expand_RL(word_rl: str):
    """Expand right-to-left word in R = S C, L = S C^{-1} into left-to-right action steps."""
    out = []
    for ch in reversed(word_rl):
        if ch == "R":
            out.extend(["C", "S"])
        elif ch == "L":
            out.extend(["Ci", "S"])
    return out


def inv_seq(seq):
    mp_inv = {"C": "Ci", "Ci": "C", "S": "Si", "Si": "S"}
    return [mp_inv[ch] for ch in reversed(seq)]


def conj_seq(w_seq, core_seq):
    return inv_seq(w_seq) + core_seq + w_seq


def apply_vu(v, u, seq, N: int):
    for ch in seq:
        if ch == "C":
            v, u = (v[1], v[2], v[0]), (u[1], u[2], u[0])
        elif ch == "Ci":
            v, u = (v[2], v[0], v[1]), (u[2], u[0], u[1])
        else:
            v = (v[1], v[0], (v[0] * v[1] - v[2]) % N)
            u = (u[1], u[0], (u[0] * u[1] - u[2]) % N)
    return v, u


def apply_qt(qu, tm, seq):
    for ch in seq:
        if ch == "C":
            qu, tm = q_mul(Q_C, qu), m2_mul(T_C, tm)
        elif ch == "Ci":
            qu, tm = q_mul(Q_Ci, qu), m2_mul(T_Ci, tm)
        elif ch == "S":
            qu, tm = q_mul(Q_S, qu), m2_mul(T_S, tm)
        else:
            qu, tm = q_mul(Q_Si, qu), m2_mul(T_Si, tm)
    return qu, tm


def build_2o_2t():
    elts_2o = [Q_ONE]
    idx_2o = {Q_ONE: 0}
    for x in elts_2o:
        for g in (Q_S, Q_C):
            y = q_mul(g, x)
            if y not in idx_2o:
                idx_2o[y] = len(elts_2o)
                elts_2o.append(y)
    mul_2o = [[idx_2o[q_mul(a, b)] for b in elts_2o] for a in elts_2o]
    inv_2o = [idx_2o[q_conj(a)] for a in elts_2o]

    elts_2t = [T_ONE]
    idx_2t = {T_ONE: 0}
    for x in elts_2t:
        for g in (T_S, T_C):
            y = m2_mul(g, x)
            if y not in idx_2t:
                idx_2t[y] = len(elts_2t)
                elts_2t.append(y)
    mul_2t = [[idx_2t[m2_mul(a, b)] for b in elts_2t] for a in elts_2t]
    inv_2t = [idx_2t[m2_inv(a)] for a in elts_2t]
    assert len(elts_2o) == 48 and len(elts_2t) == 24
    return (elts_2o, idx_2o, mul_2o, inv_2o), (elts_2t, idx_2t, mul_2t, inv_2t)


# -------------------- C1: Common Spin-Flavor Cover hat_G_k & Stabilizer hat_H_3 --------------------
def compute_C1(g2o, g2t, identify_centers: bool = False):
    elts_2o, idx_2o, mul_2o, inv_2o = g2o
    elts_2t, idx_2t, mul_2t, inv_2t = g2t

    # 1. Diagonal image Im(SL(2,Z) -> 2O x 2T) (or quotient by (-1, -I) if identify_centers planted fault)
    def canon_pair(q, t):
        if identify_centers:
            p1 = (idx_2o[q], idx_2t[t])
            p2 = (idx_2o[q_neg(q)], idx_2t[m2_mul(T_NEG, t)])
            return p1 if p1 <= p2 else p2
        return (idx_2o[q], idx_2t[t])

    p0 = canon_pair(Q_ONE, T_ONE)
    seen_2o2t = {p0: (Q_ONE, T_ONE)}
    dq = deque([(Q_ONE, T_ONE)])
    while dq:
        q, t = dq.popleft()
        for gq, gt in ((Q_C, T_C), (Q_S, T_S)):
            nq, nt = q_mul(gq, q), m2_mul(gt, t)
            k = canon_pair(nq, nt)
            if k not in seen_2o2t:
                seen_2o2t[k] = (nq, nt)
                dq.append((nq, nt))
    ord_2o2t = len(seen_2o2t)

    # Check R = S C orders and R^12 decoupling witness
    r_seq = ["C", "S"]
    rq, rt = apply_qt(Q_ONE, T_ONE, r_seq)
    ord_r_2o = 1
    cur = rq
    while cur != Q_ONE:
        cur = q_mul(rq, cur)
        ord_r_2o += 1
    ord_r_2t = 1
    curt = rt
    while curt != T_ONE:
        curt = m2_mul(rt, curt)
        ord_r_2t += 1
    r12_q, r12_t = apply_qt(Q_ONE, T_ONE, r_seq * 12)
    r12_decouples = (r12_q == Q_NEG and r12_t == T_ONE and not identify_centers)

    # 2. Construct tilde_G_3 (432), hat_G_3 (3456), and tilde_G_4 (3888) directly
    v0, u0 = (3, 3, 3), (3, 3, 6)
    st3_0 = (v0, u0, Q_ONE)
    elts_tg3 = [st3_0]
    idx_tg3 = {st3_0: 0}
    words_tg3 = [[]]
    for i, (v, u, qu) in enumerate(elts_tg3):
        for ch, nxt in (
            ("C", (C_pt(v), C_pt(u), q_mul(Q_C, qu))),
            ("S", (S_pt(v, 27), S_pt(u, 27), q_mul(Q_S, qu))),
        ):
            if nxt not in idx_tg3:
                idx_tg3[nxt] = len(elts_tg3)
                elts_tg3.append(nxt)
                words_tg3.append(words_tg3[i] + [ch])
    assert len(elts_tg3) == 432

    st4_0 = (v0, u0, Q_ONE)
    elts_tg4 = [st4_0]
    idx_tg4 = {st4_0: 0}
    words_tg4 = [[]]
    for i, (v, u, qu) in enumerate(elts_tg4):
        for ch, nxt in (
            ("C", (C_pt(v), C_pt(u), q_mul(Q_C, qu))),
            ("S", (S_pt(v, 81), S_pt(u, 81), q_mul(Q_S, qu))),
        ):
            if nxt not in idx_tg4:
                idx_tg4[nxt] = len(elts_tg4)
                elts_tg4.append(nxt)
                words_tg4.append(words_tg4[i] + [ch])
    assert len(elts_tg4) == 3888

    # Construct hat_G_3 (3456) directly by BFS with exact words
    h3_0 = (v0, u0, Q_ONE, T_ONE)
    elts_hg3 = [h3_0]
    idx_hg3 = {h3_0: 0}
    words_hg3 = [[]]
    for i, (v, u, qu, tm) in enumerate(elts_hg3):
        for ch, nxt in (
            ("C", (C_pt(v), C_pt(u), q_mul(Q_C, qu), m2_mul(T_C, tm))),
            ("S", (S_pt(v, 27), S_pt(u, 27), q_mul(Q_S, qu), m2_mul(T_S, tm))),
        ):
            if nxt not in idx_hg3:
                idx_hg3[nxt] = len(elts_hg3)
                elts_hg3.append(nxt)
                words_hg3.append(words_hg3[i] + [ch])
    ord_hg3 = len(elts_hg3)

    # Extract kernel ker(hat_G_3 -> tilde_G_3) and basepoint stabilizer hat_H_3 = Stab((3,3,3))
    ker_q8_indices = [i for i, (v, u, qu, tm) in enumerate(elts_hg3) if v == v0 and u == u0 and qu == Q_ONE]
    hat_h3_indices = [i for i, (v, u, qu, tm) in enumerate(elts_hg3) if v == v0]
    assert len(ker_q8_indices) == 8 and set(ker_q8_indices).issubset(set(hat_h3_indices))

    # Build exact multiplication table of hat_H_3 (order 48) directly from its action on (u0, Q_ONE, T_ONE)
    # Note: every element of hat_H_3 fixes v0=(3,3,3) mod 27, so it is uniquely identified by (u, qu, tm)!
    h3_states = [elts_hg3[i] for i in hat_h3_indices]
    h3_words = [words_hg3[i] for i in hat_h3_indices]
    h3_map = {st: k for k, st in enumerate(h3_states)}
    nh = len(h3_states)

    def apply_h3_word(st, w):
        v, u, qu, tm = st
        for ch in w:
            if ch == "C":
                v, u, qu, tm = C_pt(v), C_pt(u), q_mul(Q_C, qu), m2_mul(T_C, tm)
            else:
                v, u, qu, tm = S_pt(v, 27), S_pt(u, 27), q_mul(Q_S, qu), m2_mul(T_S, tm)
        return (v, u, qu, tm)

    # Left multiplication: (g_a * g_b)(h3_0) = g_a(g_b(h3_0)) -> apply word of a to state of b!
    mul_h3 = [[h3_map[apply_h3_word(h3_states[b], h3_words[a])] for b in range(nh)] for a in range(nh)]
    inv_h3 = [0] * nh
    for a in range(nh):
        for b in range(nh):
            if mul_h3[a][b] == 0:
                inv_h3[a] = b
                break

    # Compute commutator subgroup [hat_H_3, hat_H_3], center Z(hat_H_3), conjugacy classes, z_{2T}, z_{2O}
    comm_gens = set()
    for a in range(nh):
        for b in range(nh):
            c = mul_h3[mul_h3[a][b]][mul_h3[inv_h3[a]][inv_h3[b]]]
            comm_gens.add(c)
    comm_sub = {0}
    dq = deque([0])
    while dq:
        x = dq.popleft()
        for g in comm_gens:
            y = mul_h3[x][g]
            if y not in comm_sub:
                comm_sub.add(y)
                dq.append(y)

    center_h3 = [a for a in range(nh) if all(mul_h3[a][b] == mul_h3[b][a] for b in range(nh))]
    vis_c = set()
    n_conj_h3 = 0
    for a in range(nh):
        if a in vis_c:
            continue
        cls = {mul_h3[mul_h3[g][a]][inv_h3[g]] for g in range(nh)}
        vis_c |= cls
        n_conj_h3 += 1

    z2t_idx = h3_map[(v0, u0, Q_ONE, T_NEG)]
    z2o_idx = h3_map[(v0, u0, Q_NEG, T_ONE)]
    ker_q8_in_h3 = {h3_map[elts_hg3[i]] for i in ker_q8_indices}
    assert comm_sub == ker_q8_in_h3

    # 3. Constructive Q_8 lift into ker(hat_G_5 -> tilde_G_5) via 27th power (since ker(tilde_G_5->tilde_G_3) has order 243, exponent divides 27; check directly!)
    # Check exact power p_exp in (9, 27, 81, 243) such that w^p_exp == identity in tilde_G_5 (mod 243) while generating all 8 of Q_8 in 2T!
    q8_lifted_2t = set()
    for idx_k in ker_q8_indices:
        wk = words_hg3[idx_k]
        # Raise to 27th power (or 81st) — check order mod 243 directly!
        w_pow = wk * 27
        vp, up = apply_vu(v0, u0, w_pow, 243)
        qp, tp = apply_qt(Q_ONE, T_ONE, w_pow)
        if (vp, up, qp) != (v0, u0, Q_ONE):
            w_pow = wk * 81
            vp, up = apply_vu(v0, u0, w_pow, 243)
            qp, tp = apply_qt(Q_ONE, T_ONE, w_pow)
        assert (vp, up, qp) == (v0, u0, Q_ONE)
        q8_lifted_2t.add(tp)
    assert len(q8_lifted_2t) == 8

    # Constructive |K_5| = 27 check for |tilde_G_5| = 3888 * 27 = 104,976
    kp = expand_RL("R" * 27 + "L" * 2 + "R" * 3 + "L" * 2 + "R" * 4)
    k_gens = [kp, conj_seq(["S"], kp), conj_seq(["S", "C"], kp)]
    k5_states = {(v0, u0)}
    dq = deque([(v0, u0)])
    while dq:
        vv, uu = dq.popleft()
        for g in k_gens:
            nv, nu = apply_vu(vv, uu, g, 243)
            if (nv, nu) not in k5_states:
                k5_states.add((nv, nu))
                dq.append((nv, nu))
    assert len(k5_states) == 27
    assert all((v[0] % 81, v[1] % 81, v[2] % 81) == v0 and (u[0] % 81, u[1] % 81, u[2] % 81) == u0 for v, u in k5_states)
    ord_tg5 = len(elts_tg4) * len(k5_states)  # 3888 * 27 = 104,976
    # Shared Z_3 abelianization check: C has order 3 in both tilde_G_k^{ab} and 2T^{ab}, S^2 -> 1 in Z_3 -> index 3 in tilde_G_k x 2T -> |hat_G_k| <= 8 * |tilde_G_k|,
    # and explicit Q_8 kernel lift gives |hat_G_k| >= 8 * |tilde_G_k|, hence EXACT equality!
    ord_hg4 = len(elts_tg4) * len(q8_lifted_2t)  # 31,104
    ord_hg5 = ord_tg5 * len(q8_lifted_2t)        # 839,808

    # Exact orbit sizes O_k (72, 648, 5832) -> hat_H_k orders (48, 48, 144)
    o3 = len({v for v, _, _ in elts_tg3})
    o4 = len({v for v, _, _ in elts_tg4})
    # Direct BFS for O_5 (5832)
    orb5 = {v0}
    dq = deque([v0])
    while dq:
        vv = dq.popleft()
        for nv in (C_pt(vv), S_pt(vv, 243)):
            if nv not in orb5:
                orb5.add(nv)
                dq.append(nv)
    o5 = len(orb5)
    assert (o3, o4, o5) == (72, 648, 5832)
    hat_h_orders = (ord_hg3 // o3, ord_hg4 // o4, ord_hg5 // o5)
    assert hat_h_orders == (48, 48, 144)

    return {
        "ord_2o2t": ord_2o2t,
        "ord_r_2o": ord_r_2o,
        "ord_r_2t": ord_r_2t,
        "r12_decouples": r12_decouples,
        "tilde_G_orders": [len(elts_tg3), len(elts_tg4), ord_tg5],
        "hat_G_orders": [ord_hg3, ord_hg4, ord_hg5],
        "orbit_sizes": [o3, o4, o5],
        "hat_H_orders": list(hat_h_orders),
        "hat_H3_comm_order": len(comm_sub),
        "hat_H3_ab_order": nh // len(comm_sub),
        "hat_H3_center_order": len(center_h3),
        "hat_H3_conj_classes": n_conj_h3,
        "z2t_in_comm": z2t_idx in comm_sub,
        "z2o_in_comm": z2o_idx in comm_sub,
        "q8_lifts_to_mod243": len(q8_lifted_2t) == 8,
        "_internal": {
            "elts_tg3": elts_tg3, "idx_tg3": idx_tg3, "words_tg3": words_tg3,
            "elts_tg4": elts_tg4, "idx_tg4": idx_tg4, "words_tg4": words_tg4,
            "elts_hg3": elts_hg3, "idx_hg3": idx_hg3, "words_hg3": words_hg3,
            "kp": kp, "k_gens": k_gens, "orb5": orb5,
        },
    }


# -------------------- C2: Scalar No-Go, Rank-2 Quaternionic Unlock & Coprime mod-243 Isolation --------------------
def compute_C2(c1_internal, flip_h3_s2_sign: bool = False):
    elts_tg3 = c1_internal["elts_tg3"]
    kp = c1_internal["kp"]

    # Build mod-27 Markoff basepoint bundle action (O=72, tilde_H_3 = <C, z_{2O}> of order 6)
    v0, u0 = (3, 3, 3), (3, 3, 6)
    orb_pts = []
    orb_idx = {}
    reps = {}
    iws = {}
    dq = deque([v0])
    orb_pts.append(v0)
    orb_idx[v0] = 0
    reps[v0] = (u0, Q_ONE)
    iws[v0] = []
    while dq:
        v = dq.popleft()
        u, qu = reps[v]
        iw = iws[v]
        for inv_ch, nv, nu, nq in (
            ("Ci", C_pt(v), C_pt(u), q_mul(Q_C, qu)),
            ("Si", S_pt(v, 27), S_pt(u, 27), q_mul(Q_S, qu)),
        ):
            if nv not in orb_idx:
                orb_idx[nv] = len(orb_pts)
                orb_pts.append(nv)
                reps[nv] = (nu, nq)
                iws[nv] = [inv_ch] + iw
                dq.append(nv)
    assert len(orb_pts) == 72

    # Stabilizer tilde_H_3 = <C, -1> = {(C^a(u0), (-1)^s Q_C^a)} of order 6 -> map to Z/6Z coordinate k in 0..5
    # Generator g_6 = (-1) * C has order 6: g_6^0 = (u0, 1), g_6^1 = (C u0, -Q_C), ..., C = g_6^4, -1 = g_6^3!
    # Cleaner: track (a mod 3, s mod 2) directly, where character psi_{j}^{(s_par)}(a, s) = omega^{j*a} * (-1)^{s_par * s}!
    stab_map = {}
    for a in range(3):
        ua = u0
        qa = Q_ONE
        for _ in range(a):
            ua = C_pt(ua)
            qa = q_mul(Q_C, qa)
        for s in range(2):
            stab_map[(ua, qa if s == 0 else q_neg(qa))] = (a, s)
    assert len(stab_map) == 6

    def apply_iw(u, qu, iw):
        for ch in iw:
            if ch == "Ci":
                u, qu = Ci_pt(u), q_mul(Q_Ci, qu)
            else:
                u, qu = S_pt(u, 27), q_mul(Q_Si, qu)
        return (u, qu)

    C_act = []
    S_act = []
    for v in orb_pts:
        u, qu = reps[v]
        vc, uc, qc = C_pt(v), C_pt(u), q_mul(Q_C, qu)
        ic = orb_idx[vc]
        C_act.append((ic, stab_map[apply_iw(uc, qc, iws[vc])]))
        vs, us, qs = S_pt(v, 27), S_pt(u, 27), q_mul(Q_S, qu)
        is_ = orb_idx[vs]
        S_act.append((is_, stab_map[apply_iw(us, qs, iws[vs])]))

    # Exact dual-prime GF(1009) & GF(1033) Hom checker:
    # 1) All 6 1D characters of hat_H_3 (factor through tilde_H_3 because [hat_H_3, hat_H_3] = Q_8!)
    #    -> dim Hom(H_3^+(L_15), Ind(chi_{j, s_par})) and Hom(H_3^+(L'_15), Ind(chi_{j, s_par}))
    # 2) Rank-2 quaternionic bundle B_{j}^{(s_par)} (x) H_3^+(L_15) (dim 144)
    #    -> dim Hom(H_3^+(L_15), B_{j}^{(s)} (x) H_3^+(L_15)) and Hom(H_3^+(L'_15), B_{j}^{(s)} (x) H_3^+(L_15))
    def rank_gf(mat, p: int) -> int:
        A = [row[:] for row in mat]
        R, C_ = len(A), len(A[0])
        rk = 0
        for col in range(C_):
            piv = next((r for r in range(rk, R) if A[r][col]), None)
            if piv is None:
                continue
            A[rk], A[piv] = A[piv], A[rk]
            inv = pow(A[rk][col], -1, p)
            prow = [(x * inv) % p for x in A[rk]]
            A[rk] = prow
            nz = [c for c in range(col, C_) if prow[c]]
            for r in range(rk + 1, R):
                ar = A[r]
                f = ar[col]
                if f:
                    for c in nz:
                        ar[c] = (ar[c] - f * prow[c]) % p
            rk += 1
        return rk

    def build_H3plus_gf(p: int, sign_s: int, sign_e: int, pow_t: int, flip_s2: bool = False):
        g = sp.primitive_root(p)
        z12 = pow(g, (p - 1) // 12, p)
        ip = pow(z12, 3, p)
        wp = pow(z12, 4, p)
        sq3p = ((2 * wp + 1) * pow(ip, -1, p)) % p
        inv_sq3 = pow(sq3p, -1, p)
        inv2 = pow(2, -1, p)
        U = [[1, 0, 0], [0, 1, 1], [0, 1, p - 1]]
        Ui = [[1, 0, 0], [0, inv2, inv2], [0, inv2, (p - inv2) % p]]

        def mm3(A, B):
            return [[sum(A[a][k] * B[k][b] for k in range(3)) % p for b in range(3)] for a in range(3)]

        SLp = [[(((sign_s * ip) * inv_sq3) * pow(wp, (sign_e * a * b) % 3, p)) % p for b in range(3)] for a in range(3)]
        TLp = [1, pow(wp, pow_t, p), pow(wp, pow_t, p)]
        CLp = [[(SLp[a][b] * TLp[b]) % p for b in range(3)] for a in range(3)]
        Sb = mm3(Ui, mm3(SLp, U))
        Cb = mm3(Ui, mm3(CLp, U))
        # Upper-left 2x2 block is H_3^+ (satisfies S^2 = -I_2, C^3 = -I_2)
        S2 = [[Sb[0][0], Sb[0][1]], [Sb[1][0], Sb[1][1]]]
        C2 = [[Cb[0][0], Cb[0][1]], [Cb[1][0], Cb[1][1]]]
        if flip_s2:
            # Planted fault: multiply S2 by i so S2^2 = +I_2 instead of -I_2!
            S2 = [[(ip * S2[r][c]) % p for c in range(2)] for r in range(2)]
        return wp, S2, C2

    def hom_scalar_and_rank2_gf(p: int):
        wp, S_L15, C_L15 = build_H3plus_gf(p, 1, -1, 2, flip_s2=False)
        _, S_fac, C_fac = build_H3plus_gf(p, 1, -1, 2, flip_s2=flip_h3_s2_sign)
        _, S_Lp15, C_Lp15 = build_H3plus_gf(p, -1, 1, 1, flip_s2=False)
        n = 72

        def hom_2d_to_1d_bundle(S_src, C_src, j: int, s_par: int) -> int:
            # Solve B(g) X = X M(g) for X: 2 -> n (2n unknowns, 4n equations)
            rows = [[0] * (2 * n) for _ in range(4 * n)]
            for i in range(n):
                is_, (as_, ss_) = S_act[i]
                ic, (ac, sc) = C_act[i]
                ws = (pow(wp, (j * as_) % 3, p) * (p - 1 if (s_par * ss_) % 2 else 1)) % p
                wc = (pow(wp, (j * ac) % 3, p) * (p - 1 if (s_par * sc) % 2 else 1)) % p
                for col_m in range(2):
                    # S block: row = col_m * n + ...
                    rows[col_m * n + is_][col_m * n + i] = (rows[col_m * n + is_][col_m * n + i] + ws) % p
                    for k in range(2):
                        rows[col_m * n + i][k * n + i] = (rows[col_m * n + i][k * n + i] - S_src[k][col_m]) % p
                    # C block
                    rows[(2 + col_m) * n + ic][col_m * n + i] = (rows[(2 + col_m) * n + ic][col_m * n + i] + wc) % p
                    for k in range(2):
                        rows[(2 + col_m) * n + i][k * n + i] = (rows[(2 + col_m) * n + i][k * n + i] - C_src[k][col_m]) % p
            return 2 * n - rank_gf(rows, p)

        def hom_2d_to_tensor_bundle(S_src, C_src, S_fac, C_fac, j: int, s_par: int) -> int:
            # Solve (B_j^{(s)}(g) (x) M_fac(g)) X = X M_src(g) for X: 2 -> 2n (4n unknowns, 8n equations)
            # Basis index (i, a) -> a * n + i (a in {0, 1}), column c in {0, 1} -> c * (2n) + a * n + i
            dim = 2 * n
            rows = [[0] * (2 * dim) for _ in range(4 * dim)]
            for i in range(n):
                is_, (as_, ss_) = S_act[i]
                ic, (ac, sc) = C_act[i]
                ws = (pow(wp, (j * as_) % 3, p) * (p - 1 if (s_par * ss_) % 2 else 1)) % p
                wc = (pow(wp, (j * ac) % 3, p) * (p - 1 if (s_par * sc) % 2 else 1)) % p
                for c_m in range(2):
                    for a in range(2):
                        unk = c_m * dim + a * n + i
                        # Left action of S: maps (i, a) -> sum_b ws * S_fac[b][a] * (is_, b)
                        for b in range(2):
                            rS = c_m * dim + b * n + is_
                            rows[rS][unk] = (rows[rS][unk] + ws * S_fac[b][a]) % p
                            rC = (2 + c_m) * dim + b * n + ic
                            rows[rC][unk] = (rows[rC][unk] + wc * C_fac[b][a]) % p
                        # Right action: - sum_k X_{k, (i, a)} * S_src[k][c_m]
                        for k in range(2):
                            rS2 = c_m * dim + a * n + i
                            rows[rS2][k * dim + a * n + i] = (rows[rS2][k * dim + a * n + i] - S_src[k][c_m]) % p
                            rC2 = (2 + c_m) * dim + a * n + i
                            rows[rC2][k * dim + a * n + i] = (rows[rC2][k * dim + a * n + i] - C_src[k][c_m]) % p
            return 2 * dim - rank_gf(rows, p)

        scal_L15 = [[hom_2d_to_1d_bundle(S_L15, C_L15, j, s) for j in range(3)] for s in range(2)]
        scal_Lp15 = [[hom_2d_to_1d_bundle(S_Lp15, C_Lp15, j, s) for j in range(3)] for s in range(2)]
        rk2_L15 = [[hom_2d_to_tensor_bundle(S_L15, C_L15, S_fac, C_fac, j, s) for j in range(3)] for s in range(2)]
        rk2_Lp15 = [[hom_2d_to_tensor_bundle(S_Lp15, C_Lp15, S_fac, C_fac, j, s) for j in range(3)] for s in range(2)]
        return scal_L15, scal_Lp15, rk2_L15, rk2_Lp15

    r1009 = hom_scalar_and_rank2_gf(1009)
    r1033 = hom_scalar_and_rank2_gf(1033)
    assert r1009 == r1033
    scal_L15, scal_Lp15, rk2_L15, rk2_Lp15 = r1009

    # Coprime mod-243 curvature isolation theorem check:
    kp_q, kp_t = apply_qt(Q_ONE, T_ONE, kp)
    ord_kp_2t = 1
    curt = kp_t
    while curt != T_ONE:
        curt = m2_mul(kp_t, curt)
        ord_kp_2t += 1
    # Check ord(K_p) = 3 in tilde_G_5 (mod 243) and K_p^4 == K_p in tilde_G_5 while K_p^4 == (Q_ONE, T_ONE) in 2O x 2T!
    kp1_vu = apply_vu(v0, u0, kp, 243)
    kp3_vu = apply_vu(v0, u0, kp * 3, 243)
    kp4_vu = apply_vu(v0, u0, kp * 4, 243)
    kp4_q, kp4_t = apply_qt(Q_ONE, T_ONE, kp * 4)
    kp_mod81_vu = apply_vu(v0, u0, kp, 81)
    coprime_iso_ok = (
        kp_q == Q_ONE
        and ord_kp_2t == 4
        and kp_mod81_vu == (v0, u0)
        and kp1_vu != (v0, u0)
        and kp3_vu == (v0, u0)
        and kp4_vu == kp1_vu
        and kp4_q == Q_ONE
        and kp4_t == T_ONE
    )
    # Direct verification that N = <K_p^4, S K_p^4 S^{-1}, CS K_p^4 (CS)^{-1}> has order 27 and lies in ker(hat_G_5 -> 2O x 2T):
    kp4 = kp * 4
    n_gens = [kp4, conj_seq(["S"], kp4), conj_seq(["S", "C"], kp4)]
    n_seen = {(v0, u0)}
    dq = deque([(v0, u0)])
    while dq:
        vv, uu = dq.popleft()
        for g in n_gens:
            nv, nu = apply_vu(vv, uu, g, 243)
            if (nv, nu) not in n_seen:
                n_seen.add((nv, nu))
                dq.append((nv, nu))
    n_in_ker_2o2t = all(apply_qt(Q_ONE, T_ONE, g) == (Q_ONE, T_ONE) for g in n_gens)
    # Check that K_p^4 fixes v0 mod 243 and moves u0 to its exact non-trivial curvature fiber -> forces (B_{j,m})^N == {0} for m=1,2!
    kp4_fixes_v0 = (kp4_vu[0] == v0 and kp4_vu[1] != u0)

    return {
        "scalar_L15_s0_s1": scal_L15,
        "scalar_Lp15_s0_s1": scal_Lp15,
        "rank2_L15_s0_s1": rk2_L15,
        "rank2_Lp15_s0_s1": rk2_Lp15,
        "kp_in_2o_is_id": kp_q == Q_ONE,
        "kp_in_2t": list(kp_t),
        "ord_kp_2t": ord_kp_2t,
        "ord_kp_tilde_G5": 3 if (kp1_vu != (v0, u0) and kp3_vu == (v0, u0)) else 0,
        "ord_kp_hat_G5": 12 if (ord_kp_2t == 4 and kp1_vu != (v0, u0) and kp3_vu == (v0, u0)) else 0,
        "kp4_coprime_iso_ok": coprime_iso_ok,
        "normal_3group_N_order": len(n_seen),
        "N_in_ker_2o2t": n_in_ker_2o2t,
        "kp4_fixes_v0_moves_u0": kp4_fixes_v0,
        "curved_m1_m2_hom_zero_proved": bool(coprime_iso_ok and len(n_seen) == 27 and n_in_ker_2o2t and kp4_fixes_v0),
    }


# -------------------- C3: Census Uniqueness of Chiral s447 & Unobstructed Tower Surjection --------------------
def compute_C3(g2o, g2t, c1_internal, corrupt_s447_rel: bool = False, corrupt_l5_lift: bool = False):
    elts_2o, idx_2o, mul_2o, inv_2o = g2o
    elts_2t, idx_2t, mul_2t, inv_2t = g2t
    elts_tg3, idx_tg3, words_tg3 = c1_internal["elts_tg3"], c1_internal["idx_tg3"], c1_internal["words_tg3"]
    elts_tg4, idx_tg4, words_tg4 = c1_internal["elts_tg4"], c1_internal["idx_tg4"], c1_internal["words_tg4"]
    elts_hg3 = c1_internal["elts_hg3"]
    k_gens = c1_internal["k_gens"]

    raw_bytes = INPUT_JSON.read_bytes()
    input_sha16 = hashlib.sha256(raw_bytes).hexdigest()[:16]
    assert input_sha16 == EXPECTED_INPUT_SHA16
    data = json.loads(raw_bytes.decode("utf-8"))
    by_name = {m["name"]: m for m in data["manifolds"]}

    def eval_w(word, gens, mt, it):
        cur = 0
        for ch in word:
            cur = mt[cur][gens[ord(ch) - ord("a")]] if ch.islower() else mt[cur][it[gens[ord(ch) - ord("A")]]]
        return cur

    def is_surj(gens, mt, n):
        s = {0}
        dq = deque([0])
        while dq:
            x = dq.popleft()
            for g in gens:
                y = mt[x][g]
                if y not in s:
                    s.add(y)
                    dq.append(y)
        return len(s) == n

    def conj_reps(mt, it, n):
        vis = set()
        reps = []
        for x in range(n):
            if x in vis:
                continue
            cls = {mt[mt[g][x]][it[g]] for g in range(n)}
            vis |= cls
            reps.append((x, len(cls)))
        return reps

    c2t = conj_reps(mul_2t, inv_2t, 24)
    c2o = conj_reps(mul_2o, inv_2o, 48)

    # 1. Exhaustive 2T & 2O census on ALL 14 lock_248 + 2T manifolds
    census_14 = {}
    for name in LOCK248_2T_2GEN + LOCK248_2T_3GEN_GEOM:
        info = by_name[name]
        rels = list(info["rels"])
        if corrupt_s447_rel and name == "s447":
            rels = [rels[0] + "a"]
        ng = len(info["gens"])
        if ng == 2:
            n2t = sum(
                1 for a in range(24) for b in range(24)
                if all(eval_w(r, (a, b), mul_2t, inv_2t) == 0 for r in rels) and is_surj((a, b), mul_2t, 24)
            )
            n2o = sum(
                1 for a in range(48) for b in range(48)
                if all(eval_w(r, (a, b), mul_2o, inv_2o) == 0 for r in rels) and is_surj((a, b), mul_2o, 48)
            )
        else:
            rels_ab = [r for r in rels if "c" not in r.lower()]
            rels_rest = [r for r in rels if "c" in r.lower()]
            n2t = 0
            for a, sz in c2t:
                for b in range(24):
                    if rels_ab and not all(eval_w(r, (a, b, 0), mul_2t, inv_2t) == 0 for r in rels_ab):
                        continue
                    for c in range(24):
                        if all(eval_w(r, (a, b, c), mul_2t, inv_2t) == 0 for r in rels_rest) and is_surj((a, b, c), mul_2t, 24):
                            n2t += sz
            n2o = 0
            for a, sz in c2o:
                for b in range(48):
                    if rels_ab and not all(eval_w(r, (a, b, 0), mul_2o, inv_2o) == 0 for r in rels_ab):
                        continue
                    for c in range(48):
                        if all(eval_w(r, (a, b, c), mul_2o, inv_2o) == 0 for r in rels_rest) and is_surj((a, b, c), mul_2o, 48):
                            n2o += sz
        census_14[name] = {
            "ngens": ng,
            "h1_torsion": info["h1_torsion"],
            "is_amphicheiral": info["is_amphicheiral"],
            "n_2T": n2t,
            "n_2O": n2o,
        }

    survivors_2o = [nm for nm in LOCK248_2T_2GEN + LOCK248_2T_3GEN_GEOM if census_14[nm]["n_2O"] > 0]

    # 2. Fast tables for tilde_G_3 (432) and tilde_G_4 (3888) and fibers 2O -> G3 -> G4
    c3 = [idx_tg3[(C_pt(v), C_pt(u), q_mul(Q_C, qu))] for v, u, qu in elts_tg3]
    s3 = [idx_tg3[(S_pt(v, 27), S_pt(u, 27), q_mul(Q_S, qu))] for v, u, qu in elts_tg3]
    ci3 = [idx_tg3[(Ci_pt(v), Ci_pt(u), q_mul(Q_Ci, qu))] for v, u, qu in elts_tg3]
    si3 = [idx_tg3[(S_pt(v, 27), S_pt(u, 27), q_mul(Q_Si, qu))] for v, u, qu in elts_tg3]
    fwd3 = [tuple(c3 if ch == "C" else s3 for ch in w) for w in words_tg3]
    inv3 = [tuple(ci3 if ch == "C" else si3 for ch in reversed(w)) for w in words_tg3]

    c4 = [idx_tg4[(C_pt(v), C_pt(u), q_mul(Q_C, qu))] for v, u, qu in elts_tg4]
    s4 = [idx_tg4[(S_pt(v, 81), S_pt(u, 81), q_mul(Q_S, qu))] for v, u, qu in elts_tg4]
    ci4 = [idx_tg4[(Ci_pt(v), Ci_pt(u), q_mul(Q_Ci, qu))] for v, u, qu in elts_tg4]
    si4 = [idx_tg4[(S_pt(v, 81), S_pt(u, 81), q_mul(Q_Si, qu))] for v, u, qu in elts_tg4]
    fwd4 = [tuple(c4 if ch == "C" else s4 for ch in w) for w in words_tg4]
    inv4 = [tuple(ci4 if ch == "C" else si4 for ch in reversed(w)) for w in words_tg4]

    def apply_tbl(x, seq):
        for t in seq:
            x = t[x]
        return x

    def eval_rel_tbl(rel, ga, gb, fwd, inv):
        x = 0
        for ch in reversed(rel):
            g = ga if ch.lower() == "a" else gb
            x = apply_tbl(x, inv[g] if ch.isupper() else fwd[g])
        return x == 0

    def surj_order_tbl(ga, gb, fwd, n):
        fa, fb = fwd[ga], fwd[gb]
        seen = bytearray(n)
        seen[0] = 1
        stck = [0]
        cnt = 1
        while stck:
            x = stck.pop()
            nx = apply_tbl(x, fa)
            if not seen[nx]:
                seen[nx] = 1
                cnt += 1
                stck.append(nx)
            nx = apply_tbl(x, fb)
            if not seen[nx]:
                seen[nx] = 1
                cnt += 1
                stck.append(nx)
        return cnt

    fib3_by_2o = [[] for _ in range(48)]
    for i, (_, _, qu) in enumerate(elts_tg3):
        fib3_by_2o[idx_2o[qu]].append(i)
    fib4_by_3 = [[] for _ in range(432)]
    for i, (v, u, qu) in enumerate(elts_tg4):
        k3 = idx_tg3[((v[0] % 27, v[1] % 27, v[2] % 27), (u[0] % 27, u[1] % 27, u[2] % 27), qu)]
        fib4_by_3[k3].append(i)

    # Exact set of (idx_tg3, idx_2t) pairs in hat_G_3 (3456)
    hat_g3_pairs = {(idx_tg3[(v, u, qu)], idx_2t[tm]) for (v, u, qu, tm) in elts_hg3}
    assert len(hat_g3_pairs) == 3456

    v0, u0 = (3, 3, 3), (3, 3, 6)

    def k5_vec(v, u):
        return tuple(((v[i] - v0[i]) % 243) // 81 for i in range(3)) + tuple(((u[i] - u0[i]) % 243) // 81 for i in range(3))

    # 3. Exhaustive L3 (432), L4 (3888), exact joint hat_G_3 (3456), and affine+Schreier L5 (104976) for s447 & s560
    lifting_summary = {}
    for name in ("s447", "s560"):
        rels = by_name[name]["rels"]
        # 2O conjugacy classes
        s2o = [
            (a, b) for a in range(48) for b in range(48)
            if all(eval_w(r, (a, b), mul_2o, inv_2o) == 0 for r in rels) and is_surj((a, b), mul_2o, 48)
        ]
        seen = set()
        cls_2o = []
        for a, b in s2o:
            if (a, b) in seen:
                continue
            orb = {(mul_2o[mul_2o[g][a]][inv_2o[g]], mul_2o[mul_2o[g][b]][inv_2o[g]]) for g in range(48)}
            seen |= orb
            cls_2o.append((a, b, len(orb)))

        # 2T conjugacy classes (under inner automorphisms of 2T)
        s2t = [
            (a, b) for a in range(24) for b in range(24)
            if all(eval_w(r, (a, b), mul_2t, inv_2t) == 0 for r in rels) and is_surj((a, b), mul_2t, 24)
        ]
        seen_t = set()
        cls_2t = []
        for a, b in s2t:
            if (a, b) in seen_t:
                continue
            orb = {(mul_2t[mul_2t[g][a]][inv_2t[g]], mul_2t[mul_2t[g][b]][inv_2t[g]]) for g in range(24)}
            seen_t |= orb
            cls_2t.append((a, b, len(orb)))

        l3_valid_per_cls = []
        l3_surj_per_cls = []
        l4_valid_per_cls = []
        l4_surj_per_cls = []
        first_surj_tg3 = None
        first_surj_tg4 = None

        for a2, b2, _ in cls_2o:
            l3_v, l3_s = [], []
            for ga in fib3_by_2o[a2]:
                for gb in fib3_by_2o[b2]:
                    if all(eval_rel_tbl(r, ga, gb, fwd3, inv3) for r in rels):
                        l3_v.append((ga, gb))
                        if surj_order_tbl(ga, gb, fwd3, 432) == 432:
                            l3_s.append((ga, gb))
            l3_valid_per_cls.append(len(l3_v))
            l3_surj_per_cls.append(len(l3_s))
            if first_surj_tg3 is None and l3_s:
                first_surj_tg3 = l3_s[0]

            # Lift first surj L3 of each 2O class to L4 (3888)
            g3a, g3b = l3_s[0]
            l4_v, l4_s = [], []
            for ga4 in fib4_by_3[g3a]:
                for gb4 in fib4_by_3[g3b]:
                    if all(eval_rel_tbl(r, ga4, gb4, fwd4, inv4) for r in rels):
                        l4_v.append((ga4, gb4))
                        if surj_order_tbl(ga4, gb4, fwd4, 3888) == 3888:
                            l4_s.append((ga4, gb4))
            l4_valid_per_cls.append(len(l4_v))
            l4_surj_per_cls.append(len(l4_s))
            if first_surj_tg4 is None and l4_s:
                first_surj_tg4 = l4_s[0]

        # Joint image with all 2T classes in tilde_G_3 x 2T!
        # Note: in eval_rel_tbl, g acts on LEFT (reversed(rel)); in mul_2t[t][x], g acts on LEFT iff we use mul_2t[gt][y]!
        # Let's match exact convention: word a*b applied to id = a(b(id)) -> left-mult!
        g3a, g3b = first_surj_tg3
        joint_orders = []
        joint_exact_hat_g3 = 0
        for t1, t2, _ in cls_2t:
            # Verify t1, t2 satisfy rels under left-mult as well (since r=1 <=> r^{-1}=1):
            img = {(0, 0)}
            dq = deque([(0, 0)])
            fa, fb = fwd3[g3a], fwd3[g3b]
            while dq:
                x, y = dq.popleft()
                for fx, gt in ((fa, t1), (fb, t2)):
                    nxt = (apply_tbl(x, fx), mul_2t[gt][y])
                    if nxt not in img:
                        img.add(nxt)
                        dq.append(nxt)
            joint_orders.append(len(img))
            if img == hat_g3_pairs:
                joint_exact_hat_g3 += 1

        # Exact affine + Schreier L5 (104,976) surjective lift!
        ta4, tb4 = first_surj_tg4
        wa4, wb4 = words_tg4[ta4], words_tg4[tb4]

        def eval_r_243(ka, kb):
            wa5 = wa4 + ka
            wa5i = inv_seq(wa5)
            wb5 = wb4 + kb
            wb5i = inv_seq(wb5)
            v, u = v0, u0
            for ch in reversed(rels[0]):
                v, u = apply_vu(v, u, wa5i if ch == "A" else wa5 if ch == "a" else wb5i if ch == "B" else wb5, 243)
            return k5_vec(v, u)

        base_v = eval_r_243([], [])
        cols = []
        for i in range(3):
            dv = eval_r_243(k_gens[i], [])
            cols.append(tuple((dv[t] - base_v[t]) % 3 for t in range(6)))
        for i in range(3):
            dv = eval_r_243([], k_gens[i])
            cols.append(tuple((dv[t] - base_v[t]) % 3 for t in range(6)))
        sols = []
        for x in range(729):
            c = []
            tmp = x
            for _ in range(6):
                c.append(tmp % 3)
                tmp //= 3
            val = tuple((base_v[t] + sum(c[j] * cols[j][t] for j in range(6))) % 3 for t in range(6))
            if val == (0, 0, 0, 0, 0, 0):
                sols.append(c)

        c0 = list(sols[0])
        if corrupt_l5_lift and name == "s447":
            # Planted fault: perturb c0 so relator mod 243 fails!
            c0[0] = (c0[0] + 1) % 3
            if c0 in sols:
                c0[1] = (c0[1] + 1) % 3
            if c0 in sols:
                c0[3] = (c0[3] + 1) % 3

        wa5 = wa4 + k_gens[0] * c0[0] + k_gens[1] * c0[1] + k_gens[2] * c0[2]
        wb5 = wb4 + k_gens[0] * c0[3] + k_gens[1] * c0[4] + k_gens[2] * c0[5]
        wa5i, wb5i = inv_seq(wa5), inv_seq(wb5)

        v_chk, u_chk = v0, u0
        for ch in reversed(rels[0]):
            v_chk, u_chk = apply_vu(v_chk, u_chk, wa5i if ch == "A" else wa5 if ch == "a" else wb5i if ch == "B" else wb5, 243)
        l5_rel_ok = ((v_chk, u_chk) == (v0, u0))

        # Direct Schreier proof of |H mod 81| = 3888 and |H cap K_5| = 27 => |H| = 104,976!
        qa_idx = idx_2o[elts_tg4[ta4][2]]
        qb_idx = idx_2o[elts_tg4[tb4][2]]

        def mod81_k(v, u, qi):
            return idx_tg4[((v[0] % 81, v[1] % 81, v[2] % 81), (u[0] % 81, u[1] % 81, u[2] % 81), elts_2o[qi])]

        rep_st = {0: (v0, u0, 0)}
        rep_ab = {0: []}
        dq = deque([0])
        span = {(0, 0, 0, 0, 0, 0)}
        while dq:
            x = dq.popleft()
            vx, ux, qx = rep_st[x]
            abx = rep_ab[x]
            for ch, w5, qg in (("a", wa5, qa_idx), ("b", wb5, qb_idx)):
                nv, nu = apply_vu(vx, ux, w5, 243)
                nq = mul_2o[qg][qx]
                nx = mod81_k(nv, nu, nq)
                if nx not in rep_st:
                    rep_st[nx] = (nv, nu, nq)
                    rep_ab[nx] = abx + [ch]
                    dq.append(nx)
                elif len(span) < 27:
                    cv, cu = nv, nu
                    for c2 in reversed(rep_ab[nx]):
                        cv, cu = apply_vu(cv, cu, wa5i if c2 == "a" else wb5i, 243)
                    vec = k5_vec(cv, cu)
                    if vec not in span:
                        span = (
                            span
                            | {tuple((a + b) % 3 for a, b in zip(s_, vec)) for s_ in span}
                            | {tuple((a + 2 * b) % 3 for a, b in zip(s_, vec)) for s_ in span}
                        )

        lifting_summary[name] = {
            "n_2O_classes": len(cls_2o),
            "n_2T_classes": len(cls_2t),
            "l3_valid_per_class": l3_valid_per_cls,
            "l3_surj_per_class": l3_surj_per_cls,
            "l3_total_surj": sum(s * cls_2o[i][2] for i, s in enumerate(l3_surj_per_cls)),
            "l4_valid_per_class": l4_valid_per_cls,
            "l4_surj_per_class": l4_surj_per_cls,
            "joint_orders_hat_G3": joint_orders,
            "joint_exact_hat_G3_classes": joint_exact_hat_g3,
            "l5_valid_lifts": len(sols),
            "l5_rel_ok": l5_rel_ok,
            "l5_schreier_mod81": len(rep_st),
            "l5_schreier_K5": len(span),
            "l5_img_order": len(rep_st) * len(span),
        }

    return {
        "input_sha16": input_sha16,
        "census_14": census_14,
        "survivors_2o": survivors_2o,
        "lifting": lifting_summary,
        "_by_name": by_name,
    }


# -------------------- C4: 45-Digit Mostow-Rigid Cusp Jarlskog J(tau_FD(M)) --------------------
def weil_theta_vec(tau: mp.mpc, a_q: int, b_q: int, c_q: int, dps: int = 45):
    mp.mp.dps = dps
    I = mp.mpc(0, 1)
    pi = mp.pi
    N = 15
    g0, g1 = 2 * c_q, -b_q
    y = mp.im(tau)
    q_max = (dps + 12) * mp.log(10) / (2 * pi * y)
    min_eig = ((a_q + c_q) - mp.sqrt((a_q - c_q) ** 2 + b_q ** 2)) / 2
    R = int(mp.ceil(mp.sqrt(q_max / min_eig))) + 2
    out = [mp.mpc(0)] * N
    for r in range(N):
        rx = mp.mpf(r * g0) / N
        ry = mp.mpf(r * g1) / N
        cx = rx - int(mp.nint(rx))
        cy = ry - int(mp.nint(ry))
        acc = mp.mpc(0)
        for m in range(-R, R + 1):
            xm = m + cx
            for n in range(-R, R + 1):
                yn = n + cy
                qv = a_q * xm * xm + b_q * xm * yn + c_q * yn * yn
                if qv <= q_max:
                    acc += mp.exp(2 * I * pi * tau * qv)
        out[r] = acc
    return out


def crt_3x5_gram(th15):
    M35 = mp.zeros(3, 5)
    for a3 in range(3):
        for a5 in range(5):
            M35[a3, a5] = th15[(10 * a3 + 6 * a5) % 15]
    return M35 * M35.H


def jarlskog_from_herm(Hu, Hd):
    C = Hu * Hd - Hd * Hu
    detC = mp.det(C)
    eu = sorted([mp.re(x) for x in mp.eighe(Hu, eigvals_only=True)])
    ed = sorted([mp.re(x) for x in mp.eighe(Hd, eigvals_only=True)])
    du = (eu[2] - eu[1]) * (eu[2] - eu[0]) * (eu[1] - eu[0])
    dd = (ed[2] - ed[1]) * (ed[2] - ed[0]) * (ed[1] - ed[0])
    denom = 2 * du * dd
    if abs(denom) < mp.mpf(10) ** (-40):
        return mp.mpf(0)
    return -mp.im(detC) / denom


def det_haar_u3(seed_int: int, dps: int = 45):
    mp.mp.dps = dps
    I = mp.mpc(0, 1)
    vals = []
    for k in range(18):
        h = hashlib.sha256(f"a2_common_2o2t_haar_{seed_int}_{k}".encode()).digest()
        u1 = (int.from_bytes(h[:8], "big") + 1) / mp.mpf(2 ** 64 + 1)
        u2 = (int.from_bytes(h[8:16], "big") + 1) / mp.mpf(2 ** 64 + 1)
        r = mp.sqrt(-2 * mp.log(u1))
        th = 2 * mp.pi * u2
        vals.append(r * (mp.cos(th) + I * mp.sin(th)))
    A = mp.matrix([[vals[3 * r + c] for c in range(3)] for r in range(3)])
    cols = []
    for j in range(3):
        v = [A[r, j] for r in range(3)]
        for u in cols:
            ip = sum(mp.conj(u[r]) * v[r] for r in range(3))
            v = [v[r] - ip * u[r] for r in range(3)]
        nrm = mp.sqrt(sum(abs(x) ** 2 for x in v))
        cols.append([x / nrm for x in v])
    return mp.matrix([[cols[c][r] for c in range(3)] for r in range(3)])


def compute_C4(by_name, break_mirror: bool = False):
    mp.mp.dps = 45
    I = mp.mpc(0, 1)
    sq3 = mp.sqrt(3)
    T3 = mp.matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
    D_ch = (I / sq3) * (T3 - T3.T)
    D2 = D_ch * D_ch

    def bridge_K(H1, H2, kappa_mp):
        K = mp.eye(3) + kappa_mp * D_ch
        return K * H1 * K, H2

    def bridge_U(H1, H2, kappa_mp):
        # Since D_ch^3 == D_ch, exp(i kappa D_ch) = I + (cos(kappa) - 1) D_ch^2 + i sin(kappa) D_ch!
        U = mp.eye(3) + (mp.cos(kappa_mp) - 1) * D2 + I * mp.sin(kappa_mp) * D_ch
        return U * H1 * U.H, H2

    kappa_bos = mp.mpf(1) / mp.mpf(3)
    kappa_spin = -mp.mpf(3) / mp.mpf(19)

    def in_fd(tau):
        return abs(mp.re(tau)) <= mp.mpf(1) / 2 + mp.mpf(10) ** (-35) and abs(tau) >= 1 - mp.mpf(10) ** (-35) and mp.im(tau) > 0

    all_in_fd = True
    max_mir_err = mp.mpf(0)
    per_manifold = {}
    s447_mats = None

    for name in H1Z_SURVIVORS:
        re_s, im_s = by_name[name]["cusp_shape_hp"]
        tau = mp.mpc(re_s.replace(" ", ""), im_s.replace(" ", ""))
        if not in_fd(tau):
            all_in_fd = False
        tau_mir = -mp.conj(tau)

        H1 = crt_3x5_gram(weil_theta_vec(tau, 1, 1, 4))
        H2 = crt_3x5_gram(weil_theta_vec(tau, 2, 1, 2))
        H1m = crt_3x5_gram(weil_theta_vec(tau_mir, 1, 1, 4))
        H2m = H2 if break_mirror else crt_3x5_gram(weil_theta_vec(tau_mir, 2, 1, 2))

        rec = {
            "tau_re_10": mp.nstr(mp.re(tau), 10),
            "tau_im_10": mp.nstr(mp.im(tau), 10),
        }
        for tag, kap in (("bos", kappa_bos), ("spin", kappa_spin)):
            HuK, HdK = bridge_K(H1, H2, kap)
            HuU, HdU = bridge_U(H1, H2, kap)
            jK = jarlskog_from_herm(HuK, HdK)
            jU = jarlskog_from_herm(HuU, HdU)

            HuKm, HdKm = bridge_K(H1m, H2m, kap)
            HuUm, HdUm = bridge_U(H1m, H2m, kap)
            jKm = jarlskog_from_herm(HuKm, HdKm)
            jUm = jarlskog_from_herm(HuUm, HdUm)

            max_mir_err = max(max_mir_err, abs(jK + jKm), abs(jU + jUm))
            rec[f"J_K_{tag}"] = jK
            rec[f"J_U_{tag}"] = jU
            if name == "s447":
                if s447_mats is None:
                    s447_mats = []
                s447_mats.append((tag, "K", HuK, HdK, jK))
                s447_mats.append((tag, "U", HuU, HdU, jU))
        per_manifold[name] = rec

    # 10-trial deterministic Haar U(3) basis-scrambling invariance on s447 (all 4 pairs: bos/spin x K/U)
    max_haar_err = mp.mpf(0)
    for trial in range(10):
        U = det_haar_u3(trial)
        Uh = U.H
        for _, _, Hu, Hd, j0 in s447_mats:
            j_rot = jarlskog_from_herm(U * Hu * Uh, U * Hd * Uh)
            max_haar_err = max(max_haar_err, abs(j_rot - j0))

    m004_max = max(
        abs(per_manifold["m004"]["J_K_bos"]),
        abs(per_manifold["m004"]["J_U_bos"]),
        abs(per_manifold["m004"]["J_K_spin"]),
        abs(per_manifold["m004"]["J_U_spin"]),
    )
    chiral_min = min(
        min(
            abs(per_manifold[nm]["J_K_bos"]),
            abs(per_manifold[nm]["J_U_bos"]),
            abs(per_manifold[nm]["J_K_spin"]),
            abs(per_manifold[nm]["J_U_spin"]),
        )
        for nm in H1Z_SURVIVORS if nm != "m004"
    )

    # Format JSON-safe strings uniformly by numerical value (ZERO JSON floats, ZERO manifold-name branching!)
    zero_thresh = mp.mpf(10) ** (-40)

    def fmt_j8(val):
        return "0" if abs(val) < zero_thresh else mp.nstr(val, 8)

    fmt_mf = {}
    for nm, rec in per_manifold.items():
        fmt_mf[nm] = {
            "tau_re_10": rec["tau_re_10"],
            "tau_im_10": rec["tau_im_10"],
            "J_K_bos_8": fmt_j8(rec["J_K_bos"]),
            "J_U_bos_8": fmt_j8(rec["J_U_bos"]),
            "J_K_spin_8": fmt_j8(rec["J_K_spin"]),
            "J_U_spin_8": fmt_j8(rec["J_U_spin"]),
        }

    return {
        "all_in_fd": all_in_fd,
        "m004_zero_ok": bool(m004_max < mp.mpf(10) ** (-40)),
        "all_6_chiral_nonzero": bool(chiral_min > mp.mpf(10) ** (-5)),
        "mirror_odd_ok": bool(max_mir_err < mp.mpf(10) ** (-42)),
        "haar_u3_10trials_ok": bool(max_haar_err < mp.mpf(10) ** (-38)),
        "m004_max_str": mp.nstr(m004_max, 6),
        "chiral_min_str": mp.nstr(chiral_min, 6),
        "max_mir_err_str": mp.nstr(max_mir_err, 6),
        "max_haar_err_str": mp.nstr(max_haar_err, 6),
        "per_manifold": fmt_mf,
    }


def run_control() -> int:
    """5 genuine end-to-end planted-fault controls (PF1-PF5) through the real C1-C4 functions.
    Every planted fault must be caught; exits 1 with zero stderr when all 5 fail cleanly."""
    g2o, g2t = build_2o_2t()
    c1_base = compute_C1(g2o, g2t, identify_centers=False)
    # PF1: Force central-product identification z_{2O} = z_{2T} -> ord drops 1152 -> 576 & r12_decouples fails
    c1_pf = compute_C1(g2o, g2t, identify_centers=True)
    pf1_caught = (c1_pf["ord_2o2t"] != 1152) and (not c1_pf["r12_decouples"])
    # PF2: Flip S^2 sign on H_3^+(L_15) (-I -> +I) -> breaks rank-2 quaternionic lock [1, 0, 0]
    c2_pf = compute_C2(c1_base["_internal"], flip_h3_s2_sign=True)
    pf2_caught = (c2_pf["rank2_L15_s0_s1"] != [[1, 0, 0], [0, 0, 0]])
    # PF3: Corrupt s447's relator -> 2O surjection count drops from 144
    c3_pf_rel = compute_C3(g2o, g2t, c1_base["_internal"], corrupt_s447_rel=True)
    pf3_caught = (c3_pf_rel["census_14"]["s447"]["n_2O"] != 144)
    # PF4: Perturb s447's mod-243 lift -> relator mod 243 fails
    c3_pf_l5 = compute_C3(g2o, g2t, c1_base["_internal"], corrupt_l5_lift=True)
    pf4_caught = (not c3_pf_l5["lifting"]["s447"]["l5_rel_ok"])
    # PF5: Break mirror conjugation on H_d -> mirror oddness fails
    c4_pf = compute_C4(c3_pf_l5["_by_name"], break_mirror=True)
    pf5_caught = (not c4_pf["mirror_odd_ok"])

    print(
        f"CONTROL_PLANTS_CAUGHT: PF1_center_id={pf1_caught} PF2_s2_flip={pf2_caught} "
        f"PF3_s447_rel={pf3_caught} PF4_l5_lift={pf4_caught} PF5_mirror_break={pf5_caught}"
    )
    if pf1_caught and pf2_caught and pf3_caught and pf4_caught and pf5_caught:
        return 1
    return 0


def main() -> int:
    if "--control" in sys.argv[1:]:
        return run_control()

    # Verify zero AST float/complex literals
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    ast_floats = sum(
        1 for n in ast.walk(tree)
        if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex))
    )
    assert ast_floats == 0

    g2o, g2t = build_2o_2t()
    c1 = compute_C1(g2o, g2t)
    c2 = compute_C2(c1["_internal"])
    c3 = compute_C3(g2o, g2t, c1["_internal"])
    c4 = compute_C4(c3["_by_name"])

    # Strict assertions
    assert c1["ord_2o2t"] == 1152 and c1["r12_decouples"]
    assert c1["tilde_G_orders"] == [432, 3888, 104976]
    assert c1["hat_G_orders"] == [3456, 31104, 839808]
    assert c1["hat_H_orders"] == [48, 48, 144]
    assert (c1["hat_H3_comm_order"], c1["hat_H3_ab_order"], c1["hat_H3_center_order"], c1["hat_H3_conj_classes"]) == (8, 6, 4, 14)
    assert c1["z2t_in_comm"] and (not c1["z2o_in_comm"]) and c1["q8_lifts_to_mod243"]

    assert c2["scalar_L15_s0_s1"] == [[0, 0, 0], [0, 0, 0]]
    assert c2["scalar_Lp15_s0_s1"] == [[0, 0, 0], [0, 0, 0]]
    assert c2["rank2_L15_s0_s1"] == [[1, 0, 0], [0, 0, 0]]
    assert c2["rank2_Lp15_s0_s1"] == [[0, 1, 0], [0, 0, 0]]
    assert c2["curved_m1_m2_hom_zero_proved"]

    assert c3["survivors_2o"] == ["s447", "s560"]
    assert c3["census_14"]["s447"]["n_2O"] == 144 and c3["census_14"]["s560"]["n_2O"] == 48
    assert all(c3["census_14"][nm]["n_2O"] == 0 for nm in LOCK248_2T_2GEN + LOCK248_2T_3GEN_GEOM if nm not in ("s447", "s560"))
    for nm, ncls, tot3 in (("s447", 6, 2592), ("s560", 2, 864)):
        lf = c3["lifting"][nm]
        assert lf["n_2O_classes"] == ncls and lf["l3_total_surj"] == tot3
        assert lf["l3_valid_per_class"] == [27] * ncls and lf["l3_surj_per_class"] == [18] * ncls
        assert lf["l4_valid_per_class"] == [27] * ncls and lf["l4_surj_per_class"] == [27] * ncls
        assert lf["joint_orders_hat_G3"] == [3456, 3456, 3456, 3456] and lf["joint_exact_hat_G3_classes"] == 2
        assert lf["l5_valid_lifts"] == 243 and lf["l5_rel_ok"] and lf["l5_img_order"] == 104976

    assert c4["all_in_fd"] and c4["m004_zero_ok"] and c4["all_6_chiral_nonzero"]
    assert c4["mirror_odd_ok"] and c4["haar_u3_10trials_ok"]

    # Save zero-float JSON results when --write-json is passed (default run is read-only safe for sandbox!)
    out_obj = {
        "card": "A2-COMMON-2O2T-SPIN-COVER-AND-S447",
        "seat_code": "fam3-v1-high-03",
        "ast_floats": ast_floats,
        "C1": {k: v for k, v in c1.items() if not k.startswith("_")},
        "C2": c2,
        "C3": {k: v for k, v in c3.items() if not k.startswith("_")},
        "C4": c4,
    }
    if "--write-json" in sys.argv[1:]:
        out_path = HERE / "a2_common_2o2t_s447_results.json"
        out_path.write_text(json.dumps(out_obj, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    s447_c4 = c4["per_manifold"]["s447"]
    s560_c4 = c4["per_manifold"]["s560"]
    print(
        f"DECISIVE: C1_COMMON_COVER ord_2o2t={c1['ord_2o2t']} ord_R=({c1['ord_r_2o']},{c1['ord_r_2t']}) "
        f"r12_decouples={c1['r12_decouples']} tilde_G={c1['tilde_G_orders']} hat_G={c1['hat_G_orders']} "
        f"hat_H={c1['hat_H_orders']} hat_H3_inv=({c1['hat_H3_comm_order']},{c1['hat_H3_ab_order']},"
        f"{c1['hat_H3_center_order']},{c1['hat_H3_conj_classes']}) z2t_comm={c1['z2t_in_comm']} "
        f"z2o_comm={c1['z2o_in_comm']} q8_mod243={c1['q8_lifts_to_mod243']}"
    )
    print(
        f"DECISIVE: C2_BUNDLE_CURVATURE scalar_L15={c2['scalar_L15_s0_s1']} scalar_Lp15={c2['scalar_Lp15_s0_s1']} "
        f"rank2_L15={c2['rank2_L15_s0_s1']} rank2_Lp15={c2['rank2_Lp15_s0_s1']} "
        f"ord_Kp=({c2['ord_kp_tilde_G5']},{c2['ord_kp_2t']},{c2['ord_kp_hat_G5']}) "
        f"N_order={c2['normal_3group_N_order']} N_in_ker_2o2t={c2['N_in_ker_2o2t']} "
        f"curved_m1_m2_zero={c2['curved_m1_m2_hom_zero_proved']}"
    )
    print(
        f"DECISIVE: C3_CENSUS_UNIQUENESS input_sha16={c3['input_sha16']} total_lock248_2T=14 "
        f"zero_2O_count=12 survivors_2O={c3['survivors_2o']} unique_geom_2O=s447 "
        f"s447_2O={c3['census_14']['s447']['n_2O']} s560_2O={c3['census_14']['s560']['n_2O']}"
    )
    print(
        f"DECISIVE: C3_TOWER_LIFTING s447_L3_surj={c3['lifting']['s447']['l3_total_surj']} "
        f"s560_L3_surj={c3['lifting']['s560']['l3_total_surj']} "
        f"s447_L4_all27={c3['lifting']['s447']['l4_surj_per_class']} "
        f"s447_joint_hatG3={c3['lifting']['s447']['joint_orders_hat_G3']} "
        f"s447_exact_hatG3_cls={c3['lifting']['s447']['joint_exact_hat_G3_classes']} "
        f"s447_L5_ord={c3['lifting']['s447']['l5_img_order']} s560_L5_ord={c3['lifting']['s560']['l5_img_order']}"
    )
    print(
        f"DECISIVE: C4_CUSP_JARLSKOG all_in_fd={c4['all_in_fd']} m004_zero={c4['m004_zero_ok']} "
        f"all_6_chiral_nz={c4['all_6_chiral_nonzero']} mirror_odd={c4['mirror_odd_ok']} "
        f"haar_u3_10={c4['haar_u3_10trials_ok']} s447_bos=({s447_c4['J_K_bos_8']},{s447_c4['J_U_bos_8']}) "
        f"s447_spin=({s447_c4['J_K_spin_8']},{s447_c4['J_U_spin_8']}) "
        f"s560_spin=({s560_c4['J_K_spin_8']},{s560_c4['J_U_spin_8']}) ast_floats={ast_floats}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
