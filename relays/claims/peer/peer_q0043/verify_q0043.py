#!/usr/bin/env python3
"""Independent zero-shared-code verification and exact-rational V2/V4/L6 extension of Q0043 (P-610)."""
from fractions import Fraction as F
import itertools
import math
import sys
import sympy as sp
from sympy.polys.matrices import DomainMatrix

ALLOWED_R = (0, 4, 8, 12, 16, 20)
M_RANGE = range(-24, 25)
COND_NAMES = ("0", "V2", "V4", "L6")


class TurnMonomial:
    """Monomial matrix sending basis vector j to p[j] with phase exp(2 pi i t[j]), t in Q/Z."""

    def __init__(self, perm, turns):
        self.p = tuple(perm)
        self.t = tuple(F(x) % 1 for x in turns)

    def __mul__(self, other):
        d = len(self.p)
        return TurnMonomial(
            [self.p[other.p[j]] for j in range(d)],
            [other.t[j] + self.t[other.p[j]] for j in range(d)],
        )

    def shift(self, delta):
        return TurnMonomial(self.p, [x + delta for x in self.t])

    def inv(self):
        d = len(self.p)
        q = [0] * d
        u = [F(0)] * d
        for j, img in enumerate(self.p):
            q[img] = j
            u[img] = -self.t[j]
        return TurnMonomial(q, u)

    def __eq__(self, other):
        return self.p == other.p and self.t == other.t

    def cycles(self):
        seen = set()
        out = []
        for j in range(len(self.p)):
            if j in seen:
                continue
            cyc = []
            cur = j
            while cur not in seen:
                seen.add(cur)
                cyc.append(cur)
                cur = self.p[cur]
            out.append(cyc)
        return out

    def eig_turns(self):
        turns = []
        for cyc in self.cycles():
            tot = sum(self.t[j] for j in cyc)
            clen = len(cyc)
            turns.extend(((tot + k) / clen) % 1 for k in range(clen))
        return sorted(turns)

    def det_turn(self):
        sgn = sum(len(c) - 1 for c in self.cycles()) % 2
        return (sum(self.t) + F(sgn, 2)) % 1

    def scalar_turn(self):
        if any(self.p[j] != j for j in range(len(self.p))) or len(set(self.t)) != 1:
            return None
        return self.t[0]


def bs_chi_monomial(weight_k, mat_s, mat_t):
    weight_k = F(weight_k)
    d = len(mat_s.p)
    s_sq = (mat_s * mat_s).scalar_turn()
    if s_sq is None or s_sq != (-weight_k / 2) % 1:
        return None
    alpha = lambda m: sum(m.eig_turns(), F(0))
    return (
        d
        + d * weight_k / 12
        - alpha(mat_s.shift(weight_k / 4))
        - alpha((mat_s * mat_t).shift(weight_k / 6).inv())
        - alpha(mat_t)
    )


def twist_eta(mat_s, mat_t, exp_a):
    return mat_s.shift(F(-exp_a, 8)), mat_t.shift(F(exp_a, 24))


def exact_piece_turns():
    """Exact rational eigenvalue turns of V2 = 1_triv (x) C^2_{2O} and V4 = 2_std (x) C^2_{2O}
    for BOTH valid Mp2(Z) identifications (S = S~, T = L) and (S = S~^-1, T = L^-1)."""
    # Verify symbolically in Q(zeta_8) that g_L = diag(zeta_8, zeta_8^-1) and g_R = [[1,-1],[1,1]]/sqrt(2)
    # satisfy g_St = g_R * g_L^-1 * g_R with g_St^2 = -I_2 = (g_St * g_L)^3:
    i_u = sp.I
    z8 = (1 + i_u) / sp.sqrt(2)
    g_l = sp.Matrix([[z8, 0], [0, sp.conjugate(z8)]])
    g_r = sp.Matrix([[1, -1], [1, 1]]) / sp.sqrt(2)
    g_st = sp.simplify(g_r * g_l.inv() * g_r)
    assert sp.simplify(g_st * g_st + sp.eye(2)) == sp.zeros(2)
    assert sp.simplify((g_st * g_l) ** 3 + sp.eye(2)) == sp.zeros(2)
    assert sp.simplify(g_st.trace()) == 0 and sp.simplify(g_st.det()) == 1
    assert sp.simplify((g_st * g_l).trace()) == 1 and sp.simplify((g_st * g_l).det()) == 1

    # Hence on C^2_{2O}: S has turns (1/4, 3/4), ST has turns (1/6, 5/6), T has turns (1/8, 7/8)
    # under BOTH (g_St, g_L) and (g_St^-1, g_L^-1) (since Spec(M^-1) = -Spec(M) and g_St^-1 g_L^-1 ~ (g_St g_L)^-1).
    v2 = {
        "d": 2,
        "s2_turn": F(1, 2),
        "S": (F(1, 4), F(3, 4)),
        "ST": (F(1, 6), F(5, 6)),
        "T": (F(1, 8), F(7, 8)),
    }
    # On S_3 permutation representation P_3 = 1_triv (+) 2_std:
    # S~ = (0 1) and L = (0 2) are transpositions -> turns (0, 1/2) on 2_std;
    # S~ * L is a 3-cycle -> turns (1/3, 2/3) on 2_std; and P_3(S)^2 = I_3 -> s2_turn unchanged!
    v4 = {
        "d": 4,
        "s2_turn": F(1, 2),
        "S": tuple(sorted(((a + b) % 1) for a in v2["S"] for b in (F(0), F(1, 2)))),
        "ST": tuple(sorted(((a + b) % 1) for a in v2["ST"] for b in (F(1, 3), F(2, 3)))),
        "T": tuple(sorted(((a + b) % 1) for a in v2["T"] for b in (F(0), F(1, 2)))),
    }
    return {"V2": v2, "V4": v4}


def bs_chi_from_piece(weight_k, piece, exp_a):
    weight_k = F(weight_k)
    s2_twisted = (piece["s2_turn"] - F(exp_a, 4)) % 1
    if s2_twisted != (-weight_k / 2) % 1:
        return None
    d = piece["d"]
    a_s = sum(((t + weight_k / 4 - F(exp_a, 8)) % 1) for t in piece["S"])
    a_st = sum(((-(t + weight_k / 6 - F(exp_a, 12))) % 1) for t in piece["ST"])
    a_t = sum(((t + F(exp_a, 24)) % 1) for t in piece["T"])
    return d + d * weight_k / 12 - a_s - a_st - a_t


# Exact Gaussian-rational series in x = q^(1/8) truncated at x^N_MAX for the independent q-series check
N_MAX = 160


class Q8Series:
    def __init__(self, coeffs=None):
        self.c = {k: v for k, v in (coeffs or {}).items() if v != (F(0), F(0))}

    @staticmethod
    def const(re_v, im_v=0, deg=0):
        return Q8Series({deg: (F(re_v), F(im_v))})

    def __add__(self, other):
        out = dict(self.c)
        for k, (ar, ai) in other.c.items():
            xr, xi = out.get(k, (F(0), F(0)))
            out[k] = (xr + ar, xi + ai)
        return Q8Series(out)

    def __sub__(self, other):
        out = dict(self.c)
        for k, (ar, ai) in other.c.items():
            xr, xi = out.get(k, (F(0), F(0)))
            out[k] = (xr - ar, xi - ai)
        return Q8Series(out)

    def __mul__(self, other):
        out = {}
        for k1, (r1, i1) in self.c.items():
            for k2, (r2, i2) in other.c.items():
                k = k1 + k2
                if k > N_MAX:
                    continue
                xr, xi = out.get(k, (F(0), F(0)))
                out[k] = (xr + r1 * r2 - i1 * i2, xi + r1 * i2 + i1 * r2)
        return Q8Series(out)

    def inv(self):
        k0 = min(self.c)
        r0, i0 = self.c[k0]
        norm2 = r0 * r0 + i0 * i0
        inv0 = (r0 / norm2, -i0 / norm2)
        c_mul = lambda p, q: (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0])
        span = N_MAX + k0
        seq = [self.c.get(k0 + j, (F(0), F(0))) for j in range(span + 1)]
        res = [inv0]
        for m in range(1, span + 1):
            acc = (F(0), F(0))
            for j in range(1, m + 1):
                if seq[j] != (F(0), F(0)):
                    pr = c_mul(seq[j], res[m - j])
                    acc = (acc[0] + pr[0], acc[1] + pr[1])
            val = c_mul(inv0, acc)
            res.append((-val[0], -val[1]))
        return Q8Series({m - k0: res[m] for m in range(span + 1) if m - k0 <= N_MAX})

    def q_deriv(self):
        return Q8Series({k: (r * F(k, 8), i * F(k, 8)) for k, (r, i) in self.c.items()})


def build_modular_engine():
    th2 = Q8Series({(2 * n + 1) ** 2: (F(2), F(0)) for n in range(10) if (2 * n + 1) ** 2 <= N_MAX})
    th3_d = {0: (F(1), F(0))}
    th4_d = {0: (F(1), F(0))}
    for n in range(1, 10):
        if 4 * n * n <= N_MAX:
            th3_d[4 * n * n] = (F(2), F(0))
            th4_d[4 * n * n] = (F(2 * ((-1) ** n)), F(0))
    th3, th4 = Q8Series(th3_d), Q8Series(th4_d)
    denom_inv = (th2 * th3 * th4).inv()
    neg1 = Q8Series.const(-1)
    iu = Q8Series.const(0, 1)
    r_vec = [neg1 * th2 * th2 * denom_inv, neg1 * th4 * th4 * denom_inv, iu * th3 * th3 * denom_inv]

    def eisenstein(wt, scale):
        d = {0: (F(1), F(0))}
        for n in range(1, N_MAX // 8 + 1):
            sig = sum(div ** (wt - 1) for div in range(1, n + 1) if n % div == 0)
            d[8 * n] = (F(scale * sig), F(0))
        return Q8Series(d)

    e2, e4, e6 = eisenstein(2, -24), eisenstein(4, 240), eisenstein(6, -504)
    serre = lambda f, k: f.q_deriv() - e2 * f * Q8Series.const(F(k, 12))
    d1 = [serre(c, F(-1, 2)) for c in r_vec]
    d2 = [serre(c, F(3, 2)) for c in d1]
    delta = (e4 * e4 * e4 - e6 * e6) * Q8Series.const(F(1, 1728))
    return {"R": r_vec, "D1": d1, "D2": d2, "e4": e4, "e6": e6, "Dinv": delta.inv()}


def qseries_pow(s, exp_k):
    out = Q8Series.const(1)
    base = s
    k = exp_k
    while k > 0:
        if k & 1:
            out = out * base
        k >>= 1
        if k:
            base = base * base
    return out


def dressed_q_dim(eng, r_val, m_val, pole_m):
    k2 = 3 - r_val
    iu = Q8Series.const(0, 1)
    dinv_m = qseries_pow(eng["Dinv"], pole_m)
    gens = []
    for vec, wt in ((eng["R"], (k2 + 1) // 2), (eng["D1"], (k2 - 3) // 2), (eng["D2"], (k2 - 7) // 2)):
        tot_w = wt + 12 * pole_m
        if tot_w < 0:
            continue
        for a in range(tot_w // 4 + 1):
            for b in range(tot_w // 6 + 1):
                if 4 * a + 6 * b == tot_w:
                    mod_f = dinv_m * qseries_pow(eng["e4"], a) * qseries_pow(eng["e6"], b)
                    gv = [mod_f * c for c in vec]
                    gens.append([gv[0], gv[1] + iu * gv[2], gv[1] - iu * gv[2]])
    if not gens:
        return 0
    exp_a = r_val + m_val
    bounds = [int(8 * (((e + F(exp_a, 24)) % 1) - F(exp_a, 24))) for e in (F(1, 8), F(7, 8), F(3, 8))]
    # Split complex linear constraints into pure rational real & imaginary rows for fast exact rank!
    rat_rows = []
    for line_i in range(3):
        degs = sorted({deg for g in gens for deg in g[line_i].c if deg < bounds[line_i]})
        for deg in degs:
            re_row = [g[line_i].c.get(deg, (F(0), F(0)))[0] for g in gens]
            im_row = [g[line_i].c.get(deg, (F(0), F(0)))[1] for g in gens]
            # Wait: coefficients over C, so c = u + i v on g = g_r + i g_i gives:
            # Re(c g) = u g_r - v g_i = 0 and Im(c g) = u g_i + v g_r = 0 (2N real cols -> divide nullity by 2)
            rat_rows.append(re_row + [-x for x in im_row])
            rat_rows.append(im_row + re_row)
    if not rat_rows:
        return len(gens)
    # Clear denominators per row and compute ZZ rank via DomainMatrix
    zz_rows = []
    for r in rat_rows:
        if not any(r):
            continue
        lcm_d = 1
        for q in r:
            if q != 0:
                lcm_d = lcm_d * q.denominator // sp.ilcm(1, 1) if False else math.lcm(lcm_d, q.denominator)
        zz_rows.append([sp.ZZ(int(q * lcm_d)) for q in r])
    if not zz_rows:
        return len(gens)
    from sympy.polys.matrices import DomainMatrix
    rk_real = DomainMatrix(zz_rows, (len(zz_rows), 2 * len(gens)), sp.ZZ).rank()
    assert (2 * len(gens) - rk_real) % 2 == 0
    return (2 * len(gens) - rk_real) // 2


def verify_k2_e8():
    roots = []
    for i, j in itertools.combinations(range(8), 2):
        for si, sj in itertools.product((1, -1), repeat=2):
            v = [F(0)] * 8
            v[i], v[j] = F(si), F(sj)
            roots.append(tuple(v))
    for signs in itertools.product((1, -1), repeat=8):
        if signs.count(-1) % 2 == 0:
            roots.append(tuple(F(s, 2) for s in signs))
    dot8 = lambda x, y: sum(a * b for a, b in zip(x, y))
    al = (F(1), F(-1)) + (F(0),) * 6
    be = (F(0), F(1), F(-1)) + (F(0),) * 5
    e6_roots = [x for x in roots if dot8(x, al) == 0 and dot8(x, be) == 0]
    cls_27 = [x for x in roots if (dot8(x, al), dot8(x, be)) == (1, 0)]
    # Exact projection orthogonal to span(al, be): Gram matrix of (al, be) is [[2, -1], [-1, 2]], inverse [[2,1],[1,2]]/3
    w27 = []
    for x in cls_27:
        xa, xb = dot8(x, al), dot8(x, be)
        ca, cb = (2 * xa + xb) / 3, (xa + 2 * xb) / 3
        w27.append(tuple(x[k] - ca * al[k] - cb * be[k] for k in range(8)))
    idx27 = sorted({sum(dot8(mu, g) ** 2 for mu in w27) / 2 for g in e6_roots})
    mu0 = w27[0]
    d5_roots = [g for g in e6_roots if dot8(g, mu0) == 0]
    by_ip = {}
    for mu in w27:
        by_ip.setdefault(dot8(mu, mu0), []).append(mu)
    w16 = next(v for v in by_ip.values() if len(v) == 16)
    w10 = next(v for v in by_ip.values() if len(v) == 10)
    idx16 = sorted({sum(dot8(mu, g) ** 2 for mu in w16) / 2 for g in d5_roots})
    idx10 = sorted({sum(dot8(mu, g) ** 2 for mu in w10) / 2 for g in d5_roots})
    return len(roots), len(e6_roots), len(w27), idx27, len(d5_roots), idx16, idx10


import math


def run_audit(drop_linv_sign=False):
    rho_s = TurnMonomial([1, 0, 2], [F(1, 8)] * 3)
    t_phases = [F(1, 8), F(1, 8), F(1, 8)] if drop_linv_sign else [F(1, 8), F(5, 8), F(1, 8)]
    rho_t = TurnMonomial([0, 2, 1], t_phases)

    # R1 Mp2(Z) relations
    s2 = rho_s * rho_s
    mp2_ok = (
        s2.scalar_turn() == F(1, 4)
        and s2 == (rho_s * rho_t) * (rho_s * rho_t) * (rho_s * rho_t)
        and s2 * s2 * s2 * s2 == TurnMonomial([0, 1, 2], [0, 0, 0])
        and rho_t.eig_turns() == [F(1, 8), F(3, 8), F(7, 8)]
    )

    # R2 C8 chi_{3/2 + 12n}(rho) = 3n for n = 0..4
    c8_chi = [int(bs_chi_monomial(F(3, 2) + 12 * n, rho_s, rho_t)) for n in range(5)]

    # R3 determinant character c(a) mod 24
    det_exps = []
    det_consistent = True
    for a in range(24):
        sx, tx = twist_eta(rho_s, rho_t, a)
        ct = int(tx.det_turn() * 24) % 24
        det_consistent &= sx.det_turn() == F(-ct, 8) % 1
        det_exps.append(ct)

    adm_by_r = {
        r: [m for m in M_RANGE if int(twist_eta(rho_s, rho_t, r + m)[1].det_turn() * 24) % 24 == 0]
        for r in ALLOWED_R
    }
    whole_units_adm = [m for v in adm_by_r.values() for m in v if m % 24 == 0]

    # R4 Exact rational index table across ALL 4 conditions (0, V2, V4, L6)
    pieces = exact_piece_turns()
    cond_members = {"0": (), "V2": ("V2",), "V4": ("V4",), "L6": ("V2", "V4")}
    threes = []
    for r in ALLOWED_R:
        for m in adm_by_r[r]:
            if abs(m) >= 24:
                continue
            a = r + m
            sx, tx = twist_eta(rho_s, rho_t, a)
            base_chi = bs_chi_monomial(F(3, 2) + F(m, 2), sx, tx)
            if base_chi is None:
                continue
            for cd in COND_NAMES:
                val = -base_chi
                ok_cd = True
                for p_nm in cond_members[cd]:
                    p_chi = bs_chi_from_piece(F(1) + F(m, 2), pieces[p_nm], a)
                    if p_chi is None:
                        ok_cd = False
                        break
                    val += p_chi
                if ok_cd and val.denominator == 1 and abs(int(val)) == 3:
                    threes.append((r, m, cd))
    threes.sort()
    least_m = min((abs(m) for _, m, _ in threes), default=None)

    return {
        "mp2_ok": mp2_ok,
        "c8_chi": c8_chi,
        "det_consistent": det_consistent,
        "det_exps": det_exps,
        "whole_units_adm": whole_units_adm,
        "threes": threes,
        "least_m": least_m,
    }


def main():
    res = run_audit(drop_linv_sign=False)
    assert res["mp2_ok"] and res["det_consistent"]
    assert res["c8_chi"] == [0, 3, 6, 9, 12]
    assert res["det_exps"] == [(9 + 3 * a) % 24 for a in range(24)]
    assert res["whole_units_adm"] == []
    expected_twelve = sorted([
        (4, 17, "0"), (4, -23, "L6"), (12, 17, "0"), (12, -23, "0"),
        (12, -23, "L6"), (20, -23, "L6"), (0, 21, "0"), (0, 21, "L6"),
        (8, 21, "0"), (8, 21, "L6"), (8, -19, "0"), (16, 21, "L6"),
    ])
    assert res["threes"] == expected_twelve and res["least_m"] == 17
    k_set = sorted({(r + m) % 24 for r, m, _ in res["threes"]})
    assert k_set == [5, 13, 21]

    eng = build_modular_engine()
    q_c8 = [(dressed_q_dim(eng, 0, 24 * n, 2 * n + 1), dressed_q_dim(eng, 0, 24 * n, 2 * n + 3)) for n in (1, 2)]
    assert q_c8 == [(3, 3), (6, 6)]
    pos_cond0 = [(4, 17), (12, 17), (0, 21), (8, 21)]
    q_w134 = {f"{r},{m}": (dressed_q_dim(eng, r, m, 3), dressed_q_dim(eng, r, m, 5)) for r, m in pos_cond0}
    assert all(v == (3, 3) for v in q_w134.values())

    k2_stats = verify_k2_e8()
    assert k2_stats == (240, 72, 27, [F(6)], 40, [F(4)], [F(2)])
    for r in ALLOWED_R:
        for m in M_RANGE:
            c_exp = (9 + 3 * (r + m)) % 24
            anom_27 = ((6 * c_exp) % 24, (6 * c_exp) % 24, (27 * c_exp) % 24)
            anom_16 = ((4 * c_exp) % 24, (4 * c_exp) % 24, (16 * c_exp) % 24)
            assert (anom_27 == (0, 0, 0)) == (c_exp == 0) == ((m + r - 5) % 8 == 0)
            assert (anom_16 == (0, 0, 0)) == (m % 2 == 1)

    print(f"DECISIVE: Q0043 Mp2_ok={res['mp2_ok']} C8_chi_0_to_4={res['c8_chi']} q_dims_O_delta_2delta={q_c8}")
    print(f"DECISIVE: Q0043 det_9_plus_3a={res['det_consistent']} whole_units_admissible={res['whole_units_adm']}")
    print(
        f"DECISIVE: Q0043 exact_rational_V2_V4_L6 threes_count={len(res['threes'])} "
        f"least_abs_m={res['least_m']} k_mod24={k_set}"
    )
    print(f"DECISIVE: Q0043 positive_m_qseries_dims={q_w134}")
    print(
        f"DECISIVE: Q0043 K2_E8 roots={k2_stats[0]} E6={k2_stats[1]} "
        f"idx27={int(k2_stats[3][0])} idx16={int(k2_stats[5][0])} idx10={int(k2_stats[6][0])}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
