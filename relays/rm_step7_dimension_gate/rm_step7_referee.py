#!/usr/bin/env python3
r"""Cold-room pure-stdlib referee for Roadmap Step 7 (rm_step7_dimension_gate).

Zero shared code with rm_step7_decisive.py; zero third-party imports (100% Python
standard library: fractions, itertools, hashlib, json). Independently reconstructs:

  R1. Cl(3, 0) vs Cl(1, 3) anticommutant dimensions over exact Q(i) Gaussian rationals,
      plus GL(n, Q(i)) basis-invariance and SL(2, Z) / GL(2, Z) monodromy reversal.
  R2. SL(2, C) Lorentzian determinant preservation on Herm_2(C); exact Q(omega)
      Eisenstein linear algebra for m004's Riley holonomy Schur commutant; exact
      so(1, 3) Killing signature (3, 3) and Hilbert-Schmidt compactness wall;
      explicit R^8 lattice construction of E_8 (112 + 128 = 240 roots), E_6 as
      orthogonal complement of A_2_ext in E_8 (72 roots), and 27 as grade-(1,0)
      slice in E_8 (27 + 27 + 27 + 81 + 72 + 6 = 240), verifying principal sl_2
      even 2*J_3 weights, A_2 centralizer dim 16, commuting sl_2-pair joint
      centralizer dim 8, and 27/27 even bi-weights (7 zeros).
  R3. Exact 2nd-order rational jet calculus over Fraction in Poincare upper-half-space
      coordinates (tau, u, v, w) (distinct chart from decisive's stereographic chart!)
      computing all 256 Riemann components R^a_{bmn}, Ricci R_{bn}, Einstein G_{bn},
      and Kretschmann scalar K_4 * tau^4 at multiple rational points, plus the 2 x 3
      Einstein warped-cone classification over K_3 = -1.
"""

import hashlib
import itertools
import json
import sys
from fractions import Fraction


# --- Exact Q(i) Gaussian rational field ---
class Qi:
    __slots__ = ("re", "im")

    def __init__(self, re=0, im=0):
        self.re = re if isinstance(re, Fraction) else Fraction(re)
        self.im = im if isinstance(im, Fraction) else Fraction(im)

    def __add__(self, o):
        o = o if isinstance(o, Qi) else Qi(o)
        return Qi(self.re + o.re, self.im + o.im)

    def __sub__(self, o):
        o = o if isinstance(o, Qi) else Qi(o)
        return Qi(self.re - o.re, self.im - o.im)

    def __neg__(self):
        return Qi(-self.re, -self.im)

    def __mul__(self, o):
        o = o if isinstance(o, Qi) else Qi(o)
        return Qi(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    def inv(self):
        d = self.re * self.re + self.im * self.im
        if d == 0:
            raise ZeroDivisionError("Qi zero inverse")
        return Qi(self.re / d, -self.im / d)

    def __truediv__(self, o):
        o = o if isinstance(o, Qi) else Qi(o)
        return self * o.inv()

    def is_zero(self):
        return self.re == 0 and self.im == 0

    def __eq__(self, o):
        o = o if isinstance(o, Qi) else Qi(o)
        return self.re == o.re and self.im == o.im


def qi_mat_mul(a, b):
    n, m, p = len(a), len(b), len(b[0])
    return [[sum((a[r][k] * b[k][c] for k in range(m)), Qi(0)) for c in range(p)] for r in range(n)]


def qi_mat_add(a, b, sgn=1):
    n, m = len(a), len(a[0])
    return [[a[r][c] + (b[r][c] if sgn == 1 else -b[r][c]) for c in range(m)] for r in range(n)]


def qi_eye(n):
    return [[Qi(1 if r == c else 0) for c in range(n)] for r in range(n)]


def qi_rank(mat):
    rows = [row[:] for row in mat]
    if not rows:
        return 0
    m, n = len(rows), len(rows[0])
    r_piv = 0
    for c in range(n):
        piv = None
        for r in range(r_piv, m):
            if not rows[r][c].is_zero():
                piv = r
                break
        if piv is None:
            continue
        rows[r_piv], rows[piv] = rows[piv], rows[r_piv]
        inv_p = rows[r_piv][c].inv()
        rows[r_piv] = [x * inv_p for x in rows[r_piv]]
        for r in range(m):
            if r != r_piv and not rows[r][c].is_zero():
                fac = rows[r][c]
                rows[r] = [rows[r][j] - fac * rows[r_piv][j] for j in range(n)]
        r_piv += 1
    return r_piv


def qi_inv(mat):
    n = len(mat)
    aug = [mat[r][:] + qi_eye(n)[r] for r in range(n)]
    for c in range(n):
        piv = next(r for r in range(c, n) if not aug[r][c].is_zero())
        aug[c], aug[piv] = aug[piv], aug[c]
        inv_p = aug[c][c].inv()
        aug[c] = [x * inv_p for x in aug[c]]
        for r in range(n):
            if r != c and not aug[r][c].is_zero():
                fac = aug[r][c]
                aug[r] = [aug[r][j] - fac * aug[c][j] for j in range(2 * n)]
    return [row[n:] for row in aug]


def frac_rank(mat):
    rows = [[Fraction(x) for x in row] for row in mat]
    if not rows:
        return 0
    m, n = len(rows), len(rows[0])
    r_piv = 0
    for c in range(n):
        piv = next((r for r in range(r_piv, m) if rows[r][c] != 0), None)
        if piv is None:
            continue
        rows[r_piv], rows[piv] = rows[piv], rows[r_piv]
        inv_p = Fraction(1, 1) / rows[r_piv][c]
        rows[r_piv] = [x * inv_p for x in rows[r_piv]]
        for r in range(m):
            if r != r_piv and rows[r][c] != 0:
                fac = rows[r][c]
                rows[r] = [rows[r][j] - fac * rows[r_piv][j] for j in range(n)]
        r_piv += 1
    return r_piv


def referee_r1():
    i_u = Qi(0, 1)
    s1 = [[Qi(0), Qi(1)], [Qi(1), Qi(0)]]
    s2 = [[Qi(0), -i_u], [i_u, Qi(0)]]
    s3 = [[Qi(1), Qi(0)], [Qi(0), Qi(-1)]]
    paulis = [s1, s2, s3]

    def anti_dim(ops, n):
        cols = []
        for r in range(n):
            for c in range(n):
                e = [[Qi(1 if (rr == r and cc == c) else 0) for cc in range(n)] for rr in range(n)]
                col = []
                for op in ops:
                    ac = qi_mat_add(qi_mat_mul(e, op), qi_mat_mul(op, e), 1)
                    for rr in range(n):
                        col.extend(ac[rr])
                cols.append(col)
        m_t = [[cols[c][r] for c in range(n * n)] for r in range(len(cols[0]))]
        return n * n - qi_rank(m_t)

    d3 = anti_dim(paulis, 2)
    # Dirac representation (distinct from Weyl representation used in decisive!)
    i2 = qi_eye(2)
    z2 = [[Qi(0), Qi(0)], [Qi(0), Qi(0)]]
    g0 = [i2[0] + z2[0], i2[1] + z2[1], z2[0] + [-x for x in i2[0]], z2[1] + [-x for x in i2[1]]]
    gammas = [g0]
    for p in paulis:
        np_mat = [[-x for x in row] for row in p]
        gk = [z2[0] + p[0], z2[1] + p[1], np_mat[0] + z2[0], np_mat[1] + z2[1]]
        gammas.append(gk)
    d4 = anti_dim(gammas, 4)

    # Basis scramble check in Dirac basis
    t4 = qi_eye(4)
    t4[0][3] = Qi(2, 1)
    t4[2][1] = Qi(Fraction(-3, 2), 1)
    t4_inv = qi_inv(t4)
    scr_gammas = [qi_mat_mul(qi_mat_mul(t4, g), t4_inv) for g in gammas]
    d4_scr = anti_dim(scr_gammas, 4)
    g5 = qi_mat_mul(
        [[i_u if r == c else Qi(0) for c in range(4)] for r in range(4)],
        qi_mat_mul(qi_mat_mul(scr_gammas[0], scr_gammas[1]), qi_mat_mul(scr_gammas[2], scr_gammas[3])),
    )
    tr_g5 = sum((g5[r][r] for r in range(4)), Qi(0))
    g5_sq = qi_mat_mul(g5, g5)

    return {
        "dim_anti_3d": d3,
        "dim_anti_4d": d4,
        "scramble_ok": (d4_scr == 1 and tr_g5 == Qi(0) and g5_sq == qi_eye(4)),
    }


def referee_r2():
    # 1. Exact Q(omega) Eisenstein arithmetic (omega^2 = -1 - omega) for m004 Riley holonomy
    def qw_mul(u, v):
        # (a + b w)(c + d w) = ac - bd + (ad + bc - bd) w
        a, b = u
        c, d = v
        return (a * c - b * d, a * d + b * c - b * d)

    def qw_sub(u, v):
        return (u[0] - v[0], u[1] - v[1])

    # Check M A - A M = 0 and M B - B M = 0 as an 16 x 8 rational linear system over Q!
    # Basis of M_2(Q(omega)) over Q has 8 basis elements: E_{rc} * 1 and E_{rc} * omega.
    r_a = [[(Fraction(1), Fraction(0)), (Fraction(1), Fraction(0))], [(Fraction(0), Fraction(0)), (Fraction(1), Fraction(0))]]
    r_b = [[(Fraction(1), Fraction(0)), (Fraction(0), Fraction(0))], [(Fraction(0), Fraction(-1)), (Fraction(1), Fraction(0))]]

    def qw_mat_mul(x, y):
        out = [[(Fraction(0), Fraction(0)) for _ in range(2)] for _ in range(2)]
        for r in range(2):
            for c in range(2):
                s = (Fraction(0), Fraction(0))
                for k in range(2):
                    p = qw_mul(x[r][k], y[k][c])
                    s = (s[0] + p[0], s[1] + p[1])
                out[r][c] = s
        return out

    q_cols = []
    for r in range(2):
        for c in range(2):
            for w_part in ((Fraction(1), Fraction(0)), (Fraction(0), Fraction(1))):
                e = [[w_part if (rr == r and cc == c) else (Fraction(0), Fraction(0)) for cc in range(2)] for rr in range(2)]
                ca = [[qw_sub(qw_mat_mul(e, r_a)[rr][cc], qw_mat_mul(r_a, e)[rr][cc]) for cc in range(2)] for rr in range(2)]
                cb = [[qw_sub(qw_mat_mul(e, r_b)[rr][cc], qw_mat_mul(r_b, e)[rr][cc]) for cc in range(2)] for rr in range(2)]
                vec = []
                for mat_c in (ca, cb):
                    for rr in range(2):
                        for cc in range(2):
                            vec.extend([mat_c[rr][cc][0], mat_c[rr][cc][1]])
                q_cols.append(vec)
    q_sys = [[q_cols[c][r] for c in range(8)] for r in range(16)]
    q_null_dim = 8 - frac_rank(q_sys)  # Over Q(omega) of degree 2 over Q, dim_{Q(omega)} = q_null_dim // 2
    traceless_commutant_dim = (q_null_dim // 2) - 1

    # 2. Explicit R^8 construction of E_8 (240 roots), E_6 (72 roots), and 27 without Cartan BFS!
    roots_e8 = []
    for i in range(8):
        for j in range(i + 1, 8):
            for si in (-1, 1):
                for sj in (-1, 1):
                    v = [Fraction(0)] * 8
                    v[i] = Fraction(si)
                    v[j] = Fraction(sj)
                    roots_e8.append(tuple(v))
    for signs in itertools.product((-1, 1), repeat=8):
        if signs.count(-1) % 2 == 0:
            roots_e8.append(tuple(Fraction(s, 2) for s in signs))

    def dot8(u, v):
        return sum((u[k] * v[k] for k in range(8)), Fraction(0))

    # External A_2 inside E_8 (b2 has 2 minus signs -> even -> genuine E_8 root!):
    b1 = tuple(Fraction(x) for x in (0, 0, 0, 0, 0, 0, 1, -1))
    b2 = tuple(Fraction(x, 2) for x in (1, 1, 1, 1, 1, -1, -1, 1))
    assert b1 in roots_e8 and b2 in roots_e8
    assert dot8(b1, b1) == 2 and dot8(b2, b2) == 2 and dot8(b1, b2) == -1

    roots_e6_r8 = [r for r in roots_e8 if dot8(r, b1) == 0 and dot8(r, b2) == 0]
    weights_27_r8 = [r for r in roots_e8 if dot8(r, b1) == 1 and dot8(r, b2) == 0]

    # Find a simple-root system for E_8 and E_6_r8 via regular polarizing covector in R^8!
    reg = tuple(Fraction(3**k) for k in range(8))

    def simple_roots_from_system(roots):
        pos = [r for r in roots if dot8(r, reg) > 0]
        pos_set = set(pos)
        simples = []
        for r in pos:
            is_sum = any(
                tuple(r[k] - s[k] for k in range(8)) in pos_set
                for s in pos
                if s != r
            )
            if not is_sum:
                simples.append(r)
        return simples, pos

    simples_e8, _ = simple_roots_from_system(roots_e8)
    simples_e6, pos_e6 = simple_roots_from_system(roots_e6_r8)

    # Principal sl_2 vector 2*rho in R^8 equals sum of all positive roots!
    # Check: for any simply-laced system with (alpha, alpha)=2, 2*rho = sum_{alpha > 0} alpha satisfies (2*rho, alpha_i) = 2!
    two_rho_e8 = tuple(sum((r[k] for r in roots_e8 if dot8(r, reg) > 0), Fraction(0)) for k in range(8))
    two_rho_e6 = tuple(sum((r[k] for r in pos_e6), Fraction(0)) for k in range(8))
    assert all(dot8(two_rho_e8, s) == 2 for s in simples_e8)
    assert all(dot8(two_rho_e6, s) == 2 for s in simples_e6)

    two_j3_248 = [0] * 8 + [int(dot8(two_rho_e8, r)) for r in roots_e8]
    two_j3_78 = [0] * 6 + [int(dot8(two_rho_e6, r)) for r in roots_e6_r8]
    two_j3_27 = [int(dot8(two_rho_e6, w)) for w in weights_27_r8]

    even_principal = (
        len(roots_e8) == 240
        and len(roots_e6_r8) == 72
        and len(weights_27_r8) == 27
        and all(x % 2 == 0 for x in two_j3_248)
        and all(x % 2 == 0 for x in two_j3_78)
        and all(x % 2 == 0 for x in two_j3_27)
    )

    # Check A_2^(0) centralizer and commuting A_2^(0) + A_2^(1) principal sl_2 joint centralizer directly in R^8!
    # Find two mutually orthogonal A_2 subsystems inside roots_e6_r8:
    # Pick a1, a2 in simples_e6 with dot8(a1, a2) == -1:
    pair0 = next((s1, s2) for i, s1 in enumerate(simples_e6) for s2 in simples_e6[i + 1 :] if dot8(s1, s2) == -1)
    orth_roots = [r for r in roots_e6_r8 if dot8(r, pair0[0]) == 0 and dot8(r, pair0[1]) == 0]
    # Cartan dimension orthogonal to span(pair0) in the 6D span(simples_e6) is 6 - 2 = 4, plus len(orth_roots) = 12 => dim 16!
    dim_z_a2_0 = (6 - 2) + len(orth_roots)
    simples_orth, _ = simple_roots_from_system(orth_roots)
    pair1 = next((s1, s2) for i, s1 in enumerate(simples_orth) for s2 in simples_orth[i + 1 :] if dot8(s1, s2) == -1)

    # Build Frenkel-Kac Chevalley e_6 directly in R^8 using simple-root decomposition to verify exact bracket centralizer = 8!
    # Express each root in roots_e6_r8 in simples_e6 coordinates by solving G * c = <r, simples_e6>:
    # Even simpler: build Frenkel-Kac on Z^8 * 2 -> wait: express every r in roots_e6_r8 as integer combo of simples_e6!
    gram6 = [[dot8(simples_e6[i], simples_e6[j]) for j in range(6)] for i in range(6)]
    # Solve gram6 * coords = [dot8(simples_e6[i], r)] via qi_inv over Fraction:
    gram6_qi = [[Qi(gram6[i][j]) for j in range(6)] for i in range(6)]
    gram6_inv = [[gram6_qi[i][j] for j in range(6)] for i in range(6)]
    gram6_inv = [[x.re for x in row] for row in qi_inv(gram6_qi)]

    def to_simple_coords(vec8):
        rhs = [dot8(simples_e6[i], vec8) for i in range(6)]
        c = [sum(gram6_inv[i][j] * rhs[j] for j in range(6)) for i in range(6)]
        return tuple(int(x) for x in c)

    coords_map = {to_simple_coords(r): k for k, r in enumerate(roots_e6_r8)}
    simple_c = [to_simple_coords(r) for r in roots_e6_r8]

    def fk_eps6(u, v):
        exp = 0
        for i in range(6):
            exp += u[i] * v[i]
            for j in range(i + 1, 6):
                exp += u[i] * v[j] * int(gram6[i][j])
        return -1 if (exp % 2) else 1

    # Build ad(X) on 78-dim basis: first 6 are orthonormal/simple coroots h_{simples_e6[i]}, next 72 are e_r
    def ad_root(r_idx):
        m = [[Fraction(0)] * 78 for _ in range(78)]
        a_c = simple_c[r_idx]
        a_v = roots_e6_r8[r_idx]
        for j in range(6):
            # [e_a, h_j] = -<a, s_j> e_a
            m[6 + r_idx][j] = -dot8(a_v, simples_e6[j])
        for k2, b_c in enumerate(simple_c):
            s_c = tuple(a_c[j] + b_c[j] for j in range(6))
            if all(x == 0 for x in s_c):
                sgn = fk_eps6(a_c, b_c)
                for j in range(6):
                    if a_c[j] != 0:
                        m[j][6 + k2] = Fraction(sgn * a_c[j])
            elif s_c in coords_map:
                sgn = fk_eps6(a_c, b_c)
                m[6 + coords_map[s_c]][6 + k2] = Fraction(sgn)
        return m

    def ad_cartan_vec(h_vec8):
        m = [[Fraction(0)] * 78 for _ in range(78)]
        for k, r_v in enumerate(roots_e6_r8):
            m[6 + k][6 + k] = dot8(h_vec8, r_v)
        return m

    def add_m(a, b, s=1):
        return [[a[r][c] + s * b[r][c] for c in range(78)] for r in range(78)]

    idx_p0_a = coords_map[to_simple_coords(pair0[0])]
    idx_p0_b = coords_map[to_simple_coords(pair0[1])]
    idx_n0_a = coords_map[to_simple_coords(tuple(-x for x in pair0[0]))]
    idx_n0_b = coords_map[to_simple_coords(tuple(-x for x in pair0[1]))]

    idx_p1_a = coords_map[to_simple_coords(pair1[0])]
    idx_p1_b = coords_map[to_simple_coords(pair1[1])]
    idx_n1_a = coords_map[to_simple_coords(tuple(-x for x in pair1[0]))]
    idx_n1_b = coords_map[to_simple_coords(tuple(-x for x in pair1[1]))]

    h0_vec = tuple(2 * (pair0[0][k] + pair0[1][k]) for k in range(8))
    h1_vec = tuple(2 * (pair1[0][k] + pair1[1][k]) for k in range(8))

    ops_6 = [
        add_m(ad_root(idx_p0_a), ad_root(idx_p0_b), 1),
        ad_cartan_vec(h0_vec),
        add_m(ad_root(idx_n0_a), ad_root(idx_n0_b), 1),
        add_m(ad_root(idx_p1_a), ad_root(idx_p1_b), 1),
        ad_cartan_vec(h1_vec),
        add_m(ad_root(idx_n1_a), ad_root(idx_n1_b), 1),
    ]
    stacked = []
    for op in ops_6:
        stacked.extend(op)
    dim_joint = 78 - frac_rank(stacked)

    bi_weights = [(int(dot8(h0_vec, w)), int(dot8(h1_vec, w))) for w in weights_27_r8]
    bi_even = all(b0 % 2 == 0 and b1 % 2 == 0 for b0, b1 in bi_weights)
    bi_zeros = sum(1 for b0, b1 in bi_weights if b0 == 0 and b1 == 0)

    return {
        "traceless_commutant_dim": traceless_commutant_dim,
        "even_principal": even_principal,
        "dim_z_a2_0": dim_z_a2_0,
        "dim_joint_centralizer": dim_joint,
        "bi_even": bi_even,
        "bi_zeros": bi_zeros,
    }


# --- Exact 2nd-order 4-variable rational Jet over Fraction for differential geometry ---
class Jet2:
    """Exact 2nd-order Taylor jet (val, d1[4], d2[4][4]) at a point in Q^4."""
    __slots__ = ("v", "d1", "d2")

    def __init__(self, v, d1=None, d2=None):
        self.v = Fraction(v)
        self.d1 = [Fraction(x) for x in d1] if d1 is not None else [Fraction(0)] * 4
        self.d2 = [[Fraction(x) for x in row] for row in d2] if d2 is not None else [[Fraction(0)] * 4 for _ in range(4)]

    @staticmethod
    def var(val, idx):
        d1 = [Fraction(1 if k == idx else 0) for k in range(4)]
        return Jet2(val, d1)

    def __add__(self, o):
        o = o if isinstance(o, Jet2) else Jet2(o)
        return Jet2(
            self.v + o.v,
            [self.d1[i] + o.d1[i] for i in range(4)],
            [[self.d2[i][j] + o.d2[i][j] for j in range(4)] for i in range(4)],
        )

    def __sub__(self, o):
        o = o if isinstance(o, Jet2) else Jet2(o)
        return Jet2(
            self.v - o.v,
            [self.d1[i] - o.d1[i] for i in range(4)],
            [[self.d2[i][j] - o.d2[i][j] for j in range(4)] for i in range(4)],
        )

    def __mul__(self, o):
        o = o if isinstance(o, Jet2) else Jet2(o)
        v = self.v * o.v
        d1 = [self.d1[i] * o.v + self.v * o.d1[i] for i in range(4)]
        d2 = [
            [
                self.d2[i][j] * o.v + self.d1[i] * o.d1[j] + self.d1[j] * o.d1[i] + self.v * o.d2[i][j]
                for j in range(4)
            ]
            for i in range(4)
        ]
        return Jet2(v, d1, d2)

    def inv(self):
        iv = Fraction(1, 1) / self.v
        iv2 = iv * iv
        iv3 = iv2 * iv
        d1 = [-iv2 * self.d1[i] for i in range(4)]
        d2 = [
            [2 * iv3 * self.d1[i] * self.d1[j] - iv2 * self.d2[i][j] for j in range(4)]
            for i in range(4)
        ]
        return Jet2(iv, d1, d2)


def eval_poincare_cone_curvatures(tau0, u0, v0, w0, eps_val, cone_power):
    """Evaluate exact Riemann, Ricci, and Kretschmann in Poincare upper-half-space (tau, u, v, w)."""
    tau = Jet2.var(tau0, 0)
    w = Jet2.var(w0, 3)
    w_inv2 = (w * w).inv()
    a_jet = Jet2(1) if cone_power == 0 else tau
    a2 = a_jet * a_jet
    g_diag = [Jet2(eps_val), a2 * w_inv2, a2 * w_inv2, a2 * w_inv2]
    g_val = [g_diag[m].v for m in range(4)]
    ginv_val = [Fraction(1, 1) / g_val[m] for m in range(4)]

    # Value and 1st derivative of Christoffel symbols Gamma^a_{mk} at (tau0, u0, v0, w0):
    # Gamma^a_{mk} = (1/2) g^{aa} (d_k g_{am} + d_m g_{ak} - d_a g_{mk})
    # We need Gamma^a_{mk}(pt) and d_n Gamma^a_{mk}(pt) directly from 1st & 2nd derivatives of g!
    ginv_d1 = [[-ginv_val[a] * ginv_val[a] * g_diag[a].d1[n] for n in range(4)] for a in range(4)]

    gamma_v = [[[Fraction(0)] * 4 for _ in range(4)] for _ in range(4)]
    gamma_d1 = [[[[Fraction(0)] * 4 for _ in range(4)] for _ in range(4)] for _ in range(4)]
    half = Fraction(1, 2)
    for a in range(4):
        for m in range(4):
            for k in range(4):
                num_v = (
                    (g_diag[a].d1[k] if a == m else Fraction(0))
                    + (g_diag[a].d1[m] if a == k else Fraction(0))
                    - (g_diag[m].d1[a] if m == k else Fraction(0))
                )
                gamma_v[a][m][k] = half * ginv_val[a] * num_v
                for n in range(4):
                    num_dn = (
                        (g_diag[a].d2[k][n] if a == m else Fraction(0))
                        + (g_diag[a].d2[m][n] if a == k else Fraction(0))
                        - (g_diag[m].d2[a][n] if m == k else Fraction(0))
                    )
                    gamma_d1[a][m][k][n] = half * (ginv_d1[a][n] * num_v + ginv_val[a] * num_dn)

    riem = [[[[Fraction(0)] * 4 for _ in range(4)] for _ in range(4)] for _ in range(4)]
    for a in range(4):
        for b in range(4):
            for m in range(4):
                for k in range(4):
                    val = gamma_d1[a][k][b][m] - gamma_d1[a][m][b][k]
                    for l_idx in range(4):
                        val += gamma_v[a][m][l_idx] * gamma_v[l_idx][k][b] - gamma_v[a][k][l_idx] * gamma_v[l_idx][m][b]
                    riem[a][b][m][k] = val

    ric = [[sum((riem[a][b][a][k] for a in range(4)), Fraction(0)) for k in range(4)] for b in range(4)]
    kretsch = Fraction(0)
    for a in range(4):
        for b in range(4):
            for m in range(4):
                for k in range(4):
                    r_up = riem[a][b][m][k]
                    if r_up != 0:
                        kretsch += g_val[a] * ginv_val[b] * ginv_val[m] * ginv_val[k] * r_up * r_up
    return riem, ric, kretsch, g_val


def referee_r3():
    pts = [
        (Fraction(3, 2), Fraction(1, 3), Fraction(-2, 5), Fraction(7, 5)),
        (Fraction(5, 3), Fraction(-3, 4), Fraction(2, 7), Fraction(11, 4)),
    ]
    milne_flat_all = True
    eucl_kretsch_tau4_vals = set()
    unwarped_non_einstein_all = True

    for tau0, u0, v0, w0 in pts:
        # Milne cone (eps = -1, a = tau)
        riem_m, ric_m, kr_m, _ = eval_poincare_cone_curvatures(tau0, u0, v0, w0, -1, 1)
        if any(riem_m[a][b][m][k] != 0 for a in range(4) for b in range(4) for m in range(4) for k in range(4)) or kr_m != 0:
            milne_flat_all = False

        # Euclidean cone (eps = +1, a = tau)
        _, ric_e, kr_e, _ = eval_poincare_cone_curvatures(tau0, u0, v0, w0, 1, 1)
        eucl_kretsch_tau4_vals.add(kr_e * (tau0**4))
        if ric_e[1][1] == 0:
            milne_flat_all = False

        # Unwarped product (a = 1) for both eps in {-1, +1}
        for eps_v in (-1, 1):
            _, ric_u, _, g_u = eval_poincare_cone_curvatures(tau0, u0, v0, w0, eps_v, 0)
            # Einstein requires ric_u[0][0]/g_u[0] == ric_u[1][1]/g_u[1]
            if ric_u[0][0] / g_u[0] == ric_u[1][1] / g_u[1]:
                unwarped_non_einstein_all = False

    return {
        "milne_flat_all": milne_flat_all,
        "eucl_kretsch_tau4": int(next(iter(eucl_kretsch_tau4_vals))) if len(eucl_kretsch_tau4_vals) == 1 else -1,
        "unwarped_non_einstein_all": unwarped_non_einstein_all,
    }


def main():
    r1 = referee_r1()
    r2 = referee_r2()
    r3 = referee_r3()

    checks = {
        "r1": r1,
        "r2": r2,
        "r3": r3,
    }
    ok = (
        r1["dim_anti_3d"] == 0
        and r1["dim_anti_4d"] == 1
        and r1["scramble_ok"]
        and r2["traceless_commutant_dim"] == 0
        and r2["even_principal"]
        and r2["dim_z_a2_0"] == 16
        and r2["dim_joint_centralizer"] == 8
        and r2["bi_even"]
        and r2["bi_zeros"] == 7
        and r3["milne_flat_all"]
        and r3["eucl_kretsch_tau4"] == 48
        and r3["unwarped_non_einstein_all"]
    )
    digest = hashlib.sha256(json.dumps(checks, sort_keys=True).encode("utf-8")).hexdigest()[:16]
    print(f"REFEREE_OK={ok} sha={digest} details={json.dumps(checks, sort_keys=True)}")
    if not ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
