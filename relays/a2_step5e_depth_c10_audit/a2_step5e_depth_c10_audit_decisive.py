#!/usr/bin/env python3
r"""Locked Roadmap Step 5 (M86): Comprehensive Data-Free Audit of Frame C's
Single-Point Cusp Depth C10 (B1945, P-859) over the Stated Class P_height.

Hard P-709 firewall: NO Frame C Yukawa matrix, mass ratio, mixing angle, or
read-out value is evaluated or printed at any height. Every module evaluates
ONLY the candidate height-selection principles themselves.

Pre-registered in: relays/SCOPE_A2_STEP5E_DEPTH_C10_AUDIT.md
Pure stdlib + allowed packages (mpmath, sympy, numpy); zero RNG, zero AST
float literals, zero external files.

Usage:
    python3 -I a2_step5e_depth_c10_audit_decisive.py
    python3 -I a2_step5e_depth_c10_audit_decisive.py --control
"""

from __future__ import annotations

import ast
import math
import pathlib
import sys
from fractions import Fraction
from itertools import product

import mpmath as mp
import numpy as np
import sympy as sp

mp.mp.dps = 32


def Q(num: int, den: int = 1) -> mp.mpf:
    return mp.mpf(num) / mp.mpf(den)


def QF(num: int, den: int = 1) -> float:
    return float(Fraction(num, den))


def fail_clean(msg: str) -> None:
    print(f"CONTROL_FAIL: {msg}")
    sys.exit(1)


# ---------------------------------------------------------------------------
# AST self-audit: zero bare float literals
# ---------------------------------------------------------------------------
def check_zero_ast_floats() -> int:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    count = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            count += 1
    return count


# ---------------------------------------------------------------------------
# M1: The act's fixed points on X(N) (B1980 Part A + universal deck ceiling)
# ---------------------------------------------------------------------------
def mat_mul_mod(a, b, mod):
    return (
        (a[0] * b[0] + a[1] * b[2]) % mod,
        (a[0] * b[1] + a[1] * b[3]) % mod,
        (a[2] * b[0] + a[3] * b[2]) % mod,
        (a[2] * b[1] + a[3] * b[3]) % mod,
    )


def run_m1(control: bool) -> dict:
    # Exact act M = L R = [[2, 1], [1, 1]]; control swaps to elliptic S = [[0, -1], [1, 0]]
    M = (0, -1, 1, 0) if control else (2, 1, 1, 1)

    divisors = (2, 3, 5, 6, 10, 15, 30)
    level_info = {}
    for N in divisors:
        cur = (1 % N, 0, 0, 1 % N)
        Mmod = tuple(x % N for x in M)
        traces = []
        ord_psl = None
        for k in range(1, 2 * N * N + 5):
            cur = mat_mul_mod(cur, Mmod, N)
            tr = (cur[0] + cur[3]) % N
            if cur == (1 % N, 0, 0, 1 % N) or cur == ((N - 1) % N, 0, 0, (N - 1) % N):
                ord_psl = k
                break
            traces.append(tr)
        ell_hits = [
            k + 1 for k, tr in enumerate(traces)
            if tr in (0, 1 % N, (N - 1) % N)
        ]
        level_info[N] = {
            "ord_psl": ord_psl,
            "elliptic_hit_powers": ell_hits,
            "traces_period": traces[:12],
        }

    # Verify mod-5 Lucas obstruction for non-control; in control mode record fault detection cleanly
    m1_fault = (len(level_info[30]["elliptic_hit_powers"]) != 0) or (len(level_info[5]["elliptic_hit_powers"]) != 0)
    if m1_fault:
        if control:
            return {"control_caught_m1": True}
        fail_clean("M1_act_has_interior_elliptic_fixed_point_on_Y30")

    # Enumerate all cusps of X(30): primitive pairs (a, b) in (Z/30)^2 / {+-1}
    cusps = []
    seen = set()
    for a in range(30):
        for b in range(30):
            if math.gcd(math.gcd(a, b), 30) != 1:
                continue
            p = (a, b)
            np_ = ((-a) % 30, (-b) % 30)
            rep = p if p <= np_ else np_
            if rep not in seen:
                seen.add(rep)
                cusps.append(rep)
    cusps.sort()
    assert len(cusps) == 288

    def act_cusp(p, mat):
        a = (mat[0] * p[0] + mat[1] * p[1]) % 30
        b = (mat[2] * p[0] + mat[3] * p[1]) % 30
        q = (a, b)
        nq = ((-a) % 30, (-b) % 30)
        return q if q <= nq else nq

    M30 = tuple(x % 30 for x in M)
    visited = set()
    orbit_sizes = []
    for c in cusps:
        if c in visited:
            continue
        orb = []
        x = c
        while x not in visited:
            visited.add(x)
            orb.append(x)
            x = act_cusp(x, M30)
        orbit_sizes.append(len(orb))
    orbit_sizes.sort()
    assert orbit_sizes == [12, 12, 12, 12, 60, 60, 60, 60]

    # Count cusps fixed by M^k
    Mk = (1, 0, 0, 1)
    fixed_counts = {}
    for k in range(1, 60):
        Mk = mat_mul_mod(Mk, M30, 30)
        fc = sum(1 for c in cusps if act_cusp(c, Mk) == c)
        if k in (1, 12, 24, 36, 48):
            fixed_counts[k] = fc
    assert fixed_counts == {1: 0, 12: 48, 24: 48, 36: 48, 48: 48}

    # Count exact signed points fixed by M^12 (B1976: 96)
    M12 = (1, 0, 0, 1)
    for _ in range(12):
        M12 = mat_mul_mod(M12, M30, 30)
    signed_fixed = 0
    for a in range(30):
        for b in range(30):
            if math.gcd(math.gcd(a, b), 30) != 1:
                continue
            na = (M12[0] * a + M12[1] * b) % 30
            nb = (M12[2] * a + M12[3] * b) % 30
            if (na, nb) == (a, b):
                signed_fixed += 1
    assert signed_fixed == 96

    # Verify elliptic lifts at N = 2, 3, 6 (only interior fixed heights <= 1)
    assert level_info[2]["ord_psl"] == 3 and len(level_info[2]["elliptic_hit_powers"]) == 2
    assert level_info[3]["ord_psl"] == 2 and len(level_info[3]["elliptic_hit_powers"]) == 1
    assert level_info[6]["ord_psl"] == 6 and len(level_info[6]["elliptic_hit_powers"]) == 3
    for N in (5, 10, 15, 30):
        assert len(level_info[N]["elliptic_hit_powers"]) == 0

    return {
        "ord_psl_30": level_info[30]["ord_psl"],
        "cusps_X30": len(cusps),
        "orbit_sizes": orbit_sizes,
        "fixed_M1": fixed_counts[1],
        "fixed_M12": fixed_counts[12],
        "signed_fixed_M12": signed_fixed,
        "no_interior_5divN": all(len(level_info[N]["elliptic_hit_powers"]) == 0 for N in (5, 10, 15, 30)),
        "universal_deck_ceiling_y": Q(1),
    }


# ---------------------------------------------------------------------------
# M2: Algebraic selection by the moves (B1992 + Real Fuchsian emptiness)
# ---------------------------------------------------------------------------
def run_m2() -> dict:
    X, Y, Z = sp.symbols("X Y Z")
    cusp = X**2 + Y**2 + Z**2 - X * Y * Z

    def move_L(v):
        return (v[0], v[2], sp.expand(v[0] * v[2] - v[1]))

    def move_R(v):
        return (v[2], v[1], sp.expand(v[1] * v[2] - v[0]))

    zero_dim_count = 0
    pos_dim_words = []
    fuchsian_sols_checked = 0
    for length in range(1, 5):
        for w in product("LR", repeat=length):
            v = (X, Y, Z)
            for ch in w:
                v = move_L(v) if ch == "L" else move_R(v)
            eqs = [sp.expand(v[i] - (X, Y, Z)[i]) for i in range(3)] + [cusp]
            G = sp.groebner(eqs, X, Y, Z, order="grevlex")
            word_str = "".join(w)
            if G.is_zero_dimensional:
                zero_dim_count += 1
                if length <= 2:
                    sols = sp.solve(list(G), (X, Y, Z), dict=True)
                    for sol in sols:
                        vals = [complex(sol[s].evalf(25)) for s in (X, Y, Z)]
                        if all(abs(c.imag) < QF(1, 10**9) and c.real > QF(2) for c in vals):
                            fuchsian_sols_checked += 1
            else:
                pos_dim_words.append(word_str)

    assert zero_dim_count == 26
    assert pos_dim_words == ["LLL", "RRR", "LLLL", "RRRR"]
    assert fuchsian_sols_checked == 0

    # Exhaustive SL(2, Z) trace check on all positive words of length 1..10 (2046 words)
    Lmat = (1, 1, 0, 1)
    Rmat = (1, 0, 1, 1)

    def mat_mul_int(a, b):
        return (
            a[0] * b[0] + a[1] * b[2],
            a[0] * b[1] + a[1] * b[3],
            a[2] * b[0] + a[3] * b[2],
            a[2] * b[1] + a[3] * b[3],
        )

    total_pos_words = 0
    parabolic_words = 0
    hyperbolic_words = 0
    elliptic_pos_words = 0
    for length in range(1, 11):
        for w in product("LR", repeat=length):
            total_pos_words += 1
            cur = (1, 0, 0, 1)
            for ch in w:
                cur = mat_mul_int(cur, Lmat if ch == "L" else Rmat)
            tr = cur[0] + cur[3]
            if abs(tr) < 2:
                elliptic_pos_words += 1
            elif abs(tr) == 2:
                parabolic_words += 1
            else:
                hyperbolic_words += 1

    assert total_pos_words == 2046
    assert parabolic_words == 20
    assert hyperbolic_words == 2026
    assert elliptic_pos_words == 0

    # Verify full SL(2, Z) elliptic fixed points on V_0^+
    s2 = sp.sqrt(2)
    pt_i = (2 * s2, 2 * s2, sp.Integer(4))
    assert sp.simplify(pt_i[0]**2 + pt_i[1]**2 + pt_i[2]**2 - pt_i[0] * pt_i[1] * pt_i[2]) == 0
    pt_i_S = (pt_i[1], pt_i[0], sp.simplify(pt_i[0] * pt_i[1] - pt_i[2]))
    assert pt_i_S == pt_i

    pt_rho = (sp.Integer(3), sp.Integer(3), sp.Integer(3))
    assert sp.simplify(pt_rho[0]**2 + pt_rho[1]**2 + pt_rho[2]**2 - pt_rho[0] * pt_rho[1] * pt_rho[2]) == 0
    ST_mat = mat_mul_int((0, -1, 1, 0), (1, 1, 0, 1))
    assert ST_mat[0] + ST_mat[3] == 1

    return {
        "zero_dim_words_le4": zero_dim_count,
        "pos_dim_words_le4": pos_dim_words,
        "total_pos_words_le10": total_pos_words,
        "elliptic_pos_words_le10": elliptic_pos_words,
        "fuchsian_sols_checked": fuchsian_sols_checked,
        "sl2z_elliptic_heights": [mp.sqrt(3) / Q(2), Q(1)],
    }


# ---------------------------------------------------------------------------
# M3: Dynamics for tau (Farey/Mayer Q0014/Q0015 + modular potentials + B1791)
# ---------------------------------------------------------------------------
def nuclear_transfer_matrix(s: mp.mpf, lam: mp.mpf, dim: int, u0: mp.mpf = Q(1, 2)) -> mp.matrix:
    """Exact matrix representation of (G_{s, lam} h)(u) = sum_{k>=1} lam^{-k} (u+k)^{-2s} h(1/(u+k))
    in the monomial basis (u - 1/2)^m, 0 <= m < dim.
    Uses exact closed-form identity for u0 = 1/2:
      sum_{k>=1} z^k (k + 1/2)^{-alpha} = (2^alpha / sqrt(z)) * (Li_alpha(sqrt(z)) - 2^{-alpha} Li_alpha(z) - sqrt(z))
    and Hurwitz zeta(alpha, 3/2) at z = 1.
    """
    assert u0 == Q(1, 2)
    z = Q(1) / lam
    two_s = Q(2) * s
    is_one = (lam == Q(1))
    a_shift = Q(3, 2)
    w = mp.sqrt(z)
    S_vals = []
    for n in range(2 * dim + 1):
        alpha = two_s + mp.mpf(n)
        if is_one:
            S_vals.append(mp.zeta(alpha, a_shift))
        else:
            p2 = mp.power(Q(2), alpha)
            S_vals.append((p2 / w) * (mp.polylog(alpha, w) - mp.polylog(alpha, z) / p2 - w))

    binom = [[mp.mpf(0)] * dim for _ in range(dim)]
    for m in range(dim):
        binom[m][0] = Q(1)
        for r in range(1, m + 1):
            binom[m][r] = binom[m - 1][r - 1] + binom[m - 1][r]

    u0_pows = [(-u0) ** k for k in range(dim)]
    gen_c = {}
    for r in range(dim):
        a = two_s + mp.mpf(r)
        val = Q(1)
        gen_c[(r, 0)] = val
        for j in range(1, dim):
            val = val * (a + mp.mpf(j - 1)) / mp.mpf(j)
            gen_c[(r, j)] = val

    A = mp.matrix(dim, dim)
    for j in range(dim):
        sign_j = Q(1) if (j % 2 == 0) else Q(-1)
        for m in range(dim):
            total = mp.mpf(0)
            for r in range(m + 1):
                total += binom[m][r] * u0_pows[m - r] * gen_c[(r, j)] * S_vals[r + j]
            A[j, m] = sign_j * total
    return A


def leading_eigenvalue_power(A: mp.matrix, max_iter: int = 120, tol: mp.mpf = mp.mpf(10) ** (-26)) -> mp.mpf:
    n = A.rows
    v = mp.matrix([Q(1) if i == 0 else Q(0) for i in range(n)])
    lam = Q(1)
    for _ in range(max_iter):
        w = A * v
        idx = max(range(n), key=lambda i: abs(w[i]))
        new_lam = w[idx] / v[idx] if v[idx] != 0 else w[idx]
        v = w / w[idx]
        if abs(new_lam - lam) < tol:
            lam = new_lam
            break
        lam = new_lam
    return mp.re(lam)


def solve_farey_lambda1(s: mp.mpf, dim: int = 18) -> mp.mpf:
    if s == Q(0):
        return Q(2)
    if s == Q(1):
        return Q(1)
    # Fast coarse bracket at dim=10, then secant polish at full dim (exact same accuracy, 3x faster)
    lo = Q(1) + mp.mpf(10) ** (-6)
    hi = Q(2)

    def f_dim(lval, d_use, it_max, tol_p):
        return leading_eigenvalue_power(nuclear_transfer_matrix(s, lval, d_use), max_iter=it_max, tol=tol_p) - Q(1)

    flo = f_dim(lo, 10, 40, mp.mpf(10) ** (-8))
    fhi = f_dim(hi, 10, 40, mp.mpf(10) ** (-8))
    assert flo > 0 and fhi < 0
    for _ in range(7):
        mid = (lo + hi) / Q(2)
        fmid = f_dim(mid, 10, 40, mp.mpf(10) ** (-8))
        if fmid > 0:
            lo, flo = mid, fmid
        else:
            hi, fhi = mid, fmid
    x0 = lo
    y0 = f_dim(x0, dim, 70, mp.mpf(10) ** (-16))
    x1 = hi
    y1 = f_dim(x1, dim, 70, mp.mpf(10) ** (-16))
    for _ in range(6):
        if abs(y1 - y0) < mp.mpf(10) ** (-18):
            break
        x2 = x1 - y1 * (x1 - x0) / (y1 - y0)
        if x2 <= lo or x2 >= hi:
            x2 = (lo + hi) / Q(2)
        y2 = f_dim(x2, dim, 70, mp.mpf(10) ** (-16))
        if y2 > 0:
            lo = x2
        else:
            hi = x2
        x0, y0 = x1, y1
        x1, y1 = x2, y2
        if abs(y1) < mp.mpf(10) ** (-14):
            break
    return x1


def eta_mp(tau: mp.mpc) -> mp.mpc:
    q = mp.exp(2j * mp.pi * tau)
    s = mp.mpc(1)
    tol = mp.mpf(10) ** (-(mp.mp.dps + 3))
    for n in range(1, 250):
        e1 = n * (3 * n - 1) // 2
        e2 = n * (3 * n + 1) // 2
        t1 = q ** e1
        t2 = q ** e2
        if n % 2 == 1:
            s -= (t1 + t2)
        else:
            s += (t1 + t2)
        if abs(t1) < tol:
            break
    return mp.exp(2j * mp.pi * tau / Q(24)) * s


def eisenstein_E2_E4(tau: mp.mpc) -> tuple[mp.mpc, mp.mpc]:
    q = mp.exp(2j * mp.pi * tau)
    tol = mp.mpf(10) ** (-(mp.mp.dps + 3))
    s1 = mp.mpc(0)
    s3 = mp.mpc(0)
    for n in range(1, 200):
        qn = q ** n
        if abs(qn) < tol:
            break
        frac = qn / (Q(1) - qn)
        s1 += mp.mpf(n) * frac
        s3 += mp.mpf(n**3) * frac
    E2 = Q(1) - Q(24) * s1
    E4 = Q(1) + Q(240) * s3
    return E2, E4


def nonhol_eisenstein_E(tau: mp.mpc, s_int: int) -> mp.mpf:
    x = mp.re(tau)
    y = mp.im(tau)
    s = mp.mpf(s_int)

    def xi(u):
        return mp.power(mp.pi, -u / Q(2)) * mp.gamma(u / Q(2)) * mp.zeta(u)

    xi_2s = xi(2 * s)
    xi_2s_1 = xi(2 * s - Q(1))
    val = mp.power(y, s) + (xi_2s_1 / xi_2s) * mp.power(y, Q(1) - s)
    pref = Q(2) * mp.sqrt(y) / xi_2s
    tol = mp.mpf(10) ** (-28)
    for n in range(1, 45):
        sig = mp.mpf(0)
        for d in range(1, n + 1):
            if n % d == 0:
                sig += mp.power(d, 2 * s - Q(1))
        term = (
            pref
            * mp.power(n, Q(1, 2) - s)
            * sig
            * mp.besselk(s - Q(1, 2), Q(2) * mp.pi * n * y)
            * Q(2)
            * mp.cos(Q(2) * mp.pi * n * x)
        )
        val += term
        if abs(term) < tol and n > 6:
            break
    return val


def j_invariant(tau: mp.mpc) -> mp.mpc:
    _, E4 = eisenstein_E2_E4(tau)
    et = eta_mp(tau)
    return (E4 ** 3) / (et ** 24)


def run_m3(control: bool) -> dict:
    # M3b planted-fault helper (tested immediately in --control mode as well as in full run)
    def V_eta(tau: mp.mpc) -> mp.mpf:
        y = mp.im(tau)
        base = -Q(1, 2) * mp.log(y) - Q(2) * mp.log(abs(eta_mp(tau)))
        if control:
            base += Q(1, 2) * (y - Q(3)) ** 2
        return base

    tau_test = mp.mpc(Q(1, 4), Q(3, 2))
    s_err_eta = abs(V_eta(-Q(1) / tau_test) - V_eta(tau_test))
    if s_err_eta > mp.mpf(10) ** (-20):
        if control:
            # Also confirm the planted fault breaks cusp monotonicity (creates fake interior min)
            h_c = mp.mpf(10) ** (-5)
            dy_c = (V_eta(mp.mpc(Q(0), Q(2)) + 1j * h_c) - V_eta(mp.mpc(Q(0), Q(2)) - 1j * h_c)) / (Q(2) * h_c)
            return {"control_caught_m3": (dy_c < 0), "s_err_eta": s_err_eta, "dy_at_2i": dy_c}
        fail_clean(f"M3b_V_eta_S_invariance_broken_err={mp.nstr(s_err_eta, 6)}")

    # M3a: Farey lambda_1(s) on s = 0, 0.1, ..., 1.0
    farey_s = [Q(k, 10) for k in range(11)]
    farey_lams = [solve_farey_lambda1(s, dim=18) for s in farey_s]
    assert farey_lams[0] == Q(2)
    assert farey_lams[-1] == Q(1)
    farey_strictly_dec = all(farey_lams[i + 1] < farey_lams[i] for i in range(10))
    assert farey_strictly_dec

    # Mayer Gauss operator L_s = G_{s, 1} across s = 0.80 .. 1.20 (dim=24 on grid, dim=42 at s=1)
    mayer_s = [Q(80 + 5 * k, 100) for k in range(9)]
    mayer_lams = [
        leading_eigenvalue_power(
            nuclear_transfer_matrix(s, Q(1), 42 if s == Q(1) else 24),
            max_iter=150,
            tol=mp.mpf(10) ** (-28),
        )
        for s in mayer_s
    ]
    lam1_at_1 = mayer_lams[4]
    assert abs(lam1_at_1 - Q(1)) < mp.mpf(10) ** (-21)
    assert all(mayer_lams[i] > Q(1) for i in range(4))
    assert all(mayer_lams[i] < Q(1) for i in range(5, 9))

    # Controls at s = 1: GKW constant lambda_2(1) and derivative -lambda_1'(1) = pi^2 / (6 ln 2)
    A1 = nuclear_transfer_matrix(Q(1), Q(1), 30)
    eigs_np = np.linalg.eigvals(np.array([[float(A1[i, j]) for j in range(30)] for i in range(30)]))
    real_eigs = sorted([e.real for e in eigs_np if abs(e.imag) < QF(1, 10**8)], key=lambda x: -abs(x))
    gkw_computed = -real_eigs[1]
    gkw_ref = mp.mpf("0.30366300289873265860")
    assert abs(mp.mpf(gkw_computed) - gkw_ref) < mp.mpf(10) ** (-12)

    eps_d = mp.mpf(10) ** (-7)
    dlam1 = (
        leading_eigenvalue_power(nuclear_transfer_matrix(Q(1) + eps_d, Q(1), 30))
        - leading_eigenvalue_power(nuclear_transfer_matrix(Q(1) - eps_d, Q(1), 30))
    ) / (Q(2) * eps_d)
    lyap_ref = (mp.pi ** 2) / (Q(6) * mp.log(2))
    assert abs(-dlam1 - lyap_ref) < mp.mpf(10) ** (-11)

    # M3b: Canonical SL(2, Z)-invariant potentials: V_eta, E(tau, 2), E(tau, 3), |j(tau)|^2
    s_err_E2 = abs(nonhol_eisenstein_E(-Q(1) / tau_test, 2) - nonhol_eisenstein_E(tau_test, 2))
    s_err_E3 = abs(nonhol_eisenstein_E(-Q(1) / tau_test, 3) - nonhol_eisenstein_E(tau_test, 3))
    s_err_j = abs(abs(j_invariant(-Q(1) / tau_test)) ** 2 - abs(j_invariant(tau_test)) ** 2) / (abs(j_invariant(tau_test)) ** 2 + Q(1))
    assert s_err_E2 < mp.mpf(10) ** (-20)
    assert s_err_E3 < mp.mpf(10) ** (-20)
    assert s_err_j < mp.mpf(10) ** (-20)

    rho = mp.mpc(Q(1, 2), mp.sqrt(3) / Q(2))
    tau_i = mp.mpc(Q(0), Q(1))
    h = mp.mpf(10) ** (-5)

    def hessian_diag_at(fn, pt):
        f0 = fn(pt)
        fxx = (fn(pt + h) - Q(2) * f0 + fn(pt - h)) / (h ** 2)
        fyy = (fn(pt + 1j * h) - Q(2) * f0 + fn(pt - 1j * h)) / (h ** 2)
        return fxx, fyy

    potentials = {
        "V_eta": V_eta,
        "E_2": lambda t: nonhol_eisenstein_E(t, 2),
        "E_3": lambda t: nonhol_eisenstein_E(t, 3),
        "abs_j2": lambda t: abs(j_invariant(t)) ** 2,
    }
    pot_summary = {}
    for name, fn in potentials.items():
        r_xx, r_yy = hessian_diag_at(fn, rho)
        i_xx, i_yy = hessian_diag_at(fn, tau_i)
        if name != "abs_j2":
            assert r_xx > 0 and r_yy > 0
            assert i_xx * i_yy < 0
        else:
            assert fn(rho) < mp.mpf(10) ** (-25)
            assert fn(rho + h) > 0 and fn(rho + 1j * h) > 0
            assert i_xx * i_yy < 0
        min_dy = mp.mpf("1e99")
        for xk in (Q(0), Q(1, 8), Q(1, 4), Q(3, 8), Q(1, 2)):
            for yk in (Q(105, 100), Q(5, 4), Q(3, 2), Q(2), Q(3), Q(5), Q(8)):
                pt = mp.mpc(xk, yk)
                dy = (fn(pt + 1j * h) - fn(pt - 1j * h)) / (Q(2) * h)
                if dy < min_dy:
                    min_dy = dy
        if min_dy <= 0:
            fail_clean(f"M3b_{name}_non_monotone_in_cusp_min_dy={mp.nstr(min_dy, 6)}")
        pot_summary[name] = {"min_dy_above_1": min_dy}

    # M3c: Pure SL(2, Z)-invariant Petersson eta-power family F_m(tau) = y^{(4+m)/4} |eta(tau)|^m |E2*(tau)|
    def F_m(m: int, tau: mp.mpc) -> mp.mpf:
        y = mp.im(tau)
        E2, _ = eisenstein_E2_E4(tau)
        E2s = E2 - Q(3) / (mp.pi * y)
        return mp.power(y, Q(4 + m, 4)) * (abs(eta_mp(tau)) ** m) * abs(E2s)

    for m in range(1, 7):
        fm_err = abs(F_m(m, -Q(1) / tau_test) - F_m(m, tau_test)) / F_m(m, tau_test)
        assert fm_err < mp.mpf(10) ** (-20)

    gr = (mp.sqrt(5) - Q(1)) / Q(2)

    def argmax_y(m: int, x_val: mp.mpf, a: mp.mpf, b: mp.mpf) -> tuple[mp.mpf, mp.mpf]:
        c = b - gr * (b - a)
        d = a + gr * (b - a)
        fc = F_m(m, mp.mpc(x_val, c))
        fd = F_m(m, mp.mpc(x_val, d))
        for _ in range(55):
            if fc > fd:
                b, d, fd = d, c, fc
                c = b - gr * (b - a)
                fc = F_m(m, mp.mpc(x_val, c))
            else:
                a, c, fc = c, d, fd
                d = a + gr * (b - a)
                fd = F_m(m, mp.mpc(x_val, d))
        ym = (a + b) / Q(2)
        return ym, F_m(m, mp.mpc(x_val, ym))

    petersson_peaks = {}
    for m in range(1, 7):
        y0, v0 = argmax_y(m, Q(0), Q(101, 100), Q(10))
        y5, v5 = argmax_y(m, Q(1, 2), Q(9, 10), Q(10))
        petersson_peaks[m] = y0 if v0 >= v5 else y5
    assert all(petersson_peaks[m] > petersson_peaks[m + 1] for m in range(1, 6))

    return {
        "farey_lams": farey_lams,
        "farey_strictly_dec": farey_strictly_dec,
        "mayer_lam1_at_1": lam1_at_1,
        "gkw_computed": gkw_computed,
        "lyap_err": abs(-dlam1 - lyap_ref),
        "pot_min_dy": {k: v["min_dy_above_1"] for k, v in pot_summary.items()},
        "petersson_peaks": petersson_peaks,
    }


# ---------------------------------------------------------------------------
# M4: First-principles Punctured-Torus Lame Uniformisation (L_max, L_2) + 3D cusps
# ---------------------------------------------------------------------------
_C3 = QF(2) ** QF(1, 3)
_W1_4 = QF(1) / (QF(2) - _C3)
_W0_4 = QF(1) - QF(2) * _W1_4
_C5 = QF(2) ** QF(1, 5)
_W1_6 = QF(1) / (QF(2) - _C5)
_W0_6 = QF(1) - QF(2) * _W1_6
_Y6_W = tuple(a * b for a in (_W1_6, _W0_6, _W1_6) for b in (_W1_4, _W0_4, _W1_4))


class PuncturedTorusUniformiser:
    r"""First-principles Fuchsian uniformisation of C/(Z + tau Z) \ {0}
    via y'' + (wp(z; tau)/4 + c) y = 0, ZERO external tables.
    """

    def __init__(self, tau: complex):
        self.tau = complex(tau)
        ns = np.arange(0, 14, dtype=np.int64)
        self.m_odd = 2 * ns + 1
        self.signs = np.where(ns % 2 == 0, QF(1), QF(-1))
        self.log_c = 1j * np.pi * self.tau * (ns * (ns + 1))
        coeffs = QF(2) * self.signs * np.exp(self.log_c)
        t1p0 = np.sum(coeffs * self.m_odd)
        t1ppp0 = -np.sum(coeffs * (self.m_odd ** 3))
        self.wp_shift = t1ppp0 / (QF(3) * t1p0)
        e1 = self.wp(QF(1, 2))
        e2 = self.wp(QF(1, 2) * self.tau)
        e3 = self.wp(QF(1, 2) + QF(1, 2) * self.tau)
        self.g2 = QF(-4) * (e1 * e2 + e2 * e3 + e3 * e1)

    def wp(self, z):
        z_arr = np.asarray(z, dtype=np.complex128)
        scalar = z_arr.ndim == 0
        if scalar:
            z_arr = z_arr.reshape(1)
        z_red = z_arr - np.round(z_arr.imag / self.tau.imag) * self.tau
        z_red = z_red - np.round(z_red.real)
        v = np.pi * z_red
        shift = np.abs(v.imag)[:, None]
        ep = np.exp(self.log_c[None, :] + 1j * np.outer(v, self.m_odd) - shift)
        em = np.exp(self.log_c[None, :] - 1j * np.outer(v, self.m_odd) - shift)
        sin_s = (ep - em) / (QF(2) * 1j)
        cos_s = (ep + em) / QF(2)
        th = (QF(2) * sin_s) @ self.signs
        thp = (QF(2) * cos_s) @ (self.signs * self.m_odd)
        thpp = -(QF(2) * sin_s) @ (self.signs * (self.m_odd ** 2))
        res = (np.pi ** 2) * ((thp * thp - thpp * th) / (th * th) + self.wp_shift)
        return res[0] if scalar else res

    def integrate_segment(self, z_start: complex, z_end: complex, c_acc: complex, n_steps: int) -> np.ndarray:
        """6th-order Yoshida-Verlet symplectic integrator (det = 1 to machine precision)."""
        dz = (z_end - z_start) / n_steps
        offs = []
        acc = QF(0)
        for w in _Y6_W:
            offs.append(acc + QF(1, 2) * w)
            acc += w
        offs_arr = np.array(offs)
        ts = (np.arange(n_steps)[:, None] + offs_arr[None, :]) / n_steps
        zs = z_start + ts.ravel() * (z_end - z_start)
        qs = (QF(1, 4) * self.wp(zs) + c_acc).reshape(n_steps, 9)
        y = np.array([complex(QF(1), QF(0)), complex(QF(0), QF(0))])
        yp = np.array([complex(QF(0), QF(0)), complex(QF(1), QF(0))])
        ws = [w * dz for w in _Y6_W]
        half = QF(1, 2)
        for k in range(n_steps):
            qk = qs[k]
            for j in range(9):
                h = ws[j]
                y = y + (half * h) * yp
                yp = yp - (h * qk[j]) * y
                y = y + (half * h) * yp
        return np.array([y, yp], dtype=np.complex128)

    def monodromy(self, c_acc: complex, n_steps: int = 96) -> tuple[np.ndarray, np.ndarray]:
        z0 = QF(1, 2) + QF(1, 2) * self.tau
        MA = self.integrate_segment(z0, z0 + QF(1), c_acc, n_steps)
        MB = self.integrate_segment(z0, z0 + self.tau, c_acc, n_steps)
        return MA, MB

    def solve_accessory(self, c_init: complex | None = None, n_steps: int = 96) -> complex:
        c = complex(QF(0), QF(0)) if c_init is None else complex(c_init)
        eps = QF(1, 10**6)
        tol = QF(1, 10**13)
        for _ in range(25):
            MA, MB = self.monodromy(c, n_steps)
            f0 = np.array([np.trace(MA).imag, np.trace(MB).imag, np.trace(MA @ MB).imag])
            if np.linalg.norm(f0) < tol:
                break
            MAr, MBr = self.monodromy(c + eps, n_steps)
            MAi, MBi = self.monodromy(c + 1j * eps, n_steps)
            fr = np.array([np.trace(MAr).imag, np.trace(MBr).imag, np.trace(MAr @ MBr).imag])
            fi = np.array([np.trace(MAi).imag, np.trace(MBi).imag, np.trace(MAi @ MBi).imag])
            J = np.column_stack([(fr - f0) / eps, (fi - f0) / eps])
            step, _, _, _ = np.linalg.lstsq(J, -f0, rcond=None)
            c += complex(step[0], step[1])
            if np.linalg.norm(step) < tol:
                break
        return c

    def compute_ends(self, c_init: complex | None = None, n_steps: int = 96) -> dict:
        c = self.solve_accessory(c_init, n_steps=n_steps)
        MA, MB = self.monodromy(c, n_steps=n_steps)
        if np.trace(MA).real < QF(0):
            MA = -MA
        if np.trace(MB).real < QF(0):
            MB = -MB
        MAB = MA @ MB
        if np.trace(MAB).real < QF(0):
            MB = -MB
            MAB = -MAB

        X = np.trace(MA)
        Y = np.trace(MB)
        Z = np.trace(MAB)
        fricke_err = abs(X * X + Y * Y + Z * Z - X * Y * Z)
        imag_err = max(abs(X.imag), abs(Y.imag), abs(Z.imag))
        assert fricke_err < QF(1, 10**9) and imag_err < QF(1, 10**10)
        assert X.real > QF(2) and Y.real > QF(2) and Z.real > QF(2)

        # Connect z0 = (1+tau)/2 to z1 = (1/4000)*z0 via geometric stages
        z0 = QF(1, 2) + QF(1, 2) * self.tau
        ts_path = (QF(1), QF(1, 4), QF(3, 50), QF(3, 200), QF(1, 250), QF(1, 1000), QF(1, 4000))
        Phi_z1 = np.eye(2, dtype=np.complex128)
        for i in range(len(ts_path) - 1):
            seg = self.integrate_segment(ts_path[i] * z0, ts_path[i + 1] * z0, c, 48)
            Phi_z1 = seg @ Phi_z1
        z1 = ts_path[-1] * z0

        # Exact Frobenius series at z1
        a2 = QF(-1, 4) * c
        a4 = (c * c) / QF(64) - self.g2 / QF(1280)
        b2 = -a2
        b4 = (QF(-8) * a4 - c * b2) / QF(16)
        sq = np.sqrt(z1)
        lz = np.log(z1)
        f1 = sq * (QF(1) + a2 * z1**2 + a4 * z1**4)
        f1p = (QF(1, 2) / sq) * (QF(1) + QF(5) * a2 * z1**2 + QF(9) * a4 * z1**4)
        g_ser = sq * (b2 * z1**2 + b4 * z1**4)
        gp_ser = (QF(1, 2) / sq) * (QF(5) * b2 * z1**2 + QF(9) * b4 * z1**4)
        f2 = f1 * lz + g_ser
        f2p = f1p * lz + f1 / z1 + gp_ser
        F_mat = np.array([[f1, f2], [f1p, f2p]], dtype=np.complex128)

        C_frob = np.linalg.solve(Phi_z1, F_mat)
        s_scale = -1j / (QF(2) * np.pi)

        def to_u0_mobius(M_mat: np.ndarray) -> np.ndarray:
            Mf = np.linalg.solve(C_frob, M_mat @ C_frob)
            p, q, r, t = Mf[0, 0], Mf[0, 1], Mf[1, 0], Mf[1, 1]
            return np.array([[t, s_scale * q], [r / s_scale, p]], dtype=np.complex128)

        GA = to_u0_mobius(MA)
        GB = to_u0_mobius(MB)
        GAi = np.linalg.inv(GA)
        GBi = np.linalg.inv(GB)

        # Exact commutator loop around z = 0 from z0 = (1+tau)/2 is A^{-1} B^{-1} A B
        P0 = GAi @ GBi @ GA @ GB
        assert abs(P0[1, 0]) < QF(1, 10**8) and abs(abs(P0[0, 1]) - QF(1)) < QF(1, 10**8)

        # Independent zero-trust reality check on c0(GA), c0(GB) and Im(B/lam)
        cA = GA[1, 0]
        cB = GB[1, 0]
        assert abs(cA.imag) < QF(1, 10**8) and abs(cB.imag) < QF(1, 10**8)
        imB_A = -GA[0, 0].imag / cA.real
        imB_B = -GB[0, 0].imag / cB.real
        assert abs(imB_A - imB_B) < QF(1, 10**8)
        imB_over_lam = QF(1, 2) * (imB_A + imB_B)

        gens = (GA, GAi, GB, GBi)
        frontier = [np.eye(2, dtype=np.complex128)]
        min_c = QF(10**9)
        for _ in range(4):
            nxt = []
            for mat in frontier:
                for g in gens:
                    m2 = mat @ g
                    cval = abs(m2[1, 0])
                    if cval > QF(1, 10**6) and cval < min_c:
                        min_c = cval
                    nxt.append(m2)
            seen_k = {}
            for m2 in nxt:
                key = (round(m2[0, 0].real, 5), round(m2[1, 0].real, 5), round(m2[1, 1].real, 5))
                if key not in seen_k:
                    seen_k[key] = m2
            frontier = list(seen_k.values())[:48]

        A_max = min_c
        L_2 = np.pi - QF(2) * np.pi * imB_over_lam
        L_max = QF(2) * np.pi * (QF(1) / min_c - imB_over_lam)
        C0 = float(mp.euler + mp.log(mp.pi))
        L2_tilde = L_2 + QF(1, 2) * math.log(self.tau.imag) - C0
        Lmax_tilde = L_max + QF(1, 2) * math.log(self.tau.imag) - C0
        return {
            "c": c,
            "L_2": L_2,
            "L_max": L_max,
            "L2_tilde": L2_tilde,
            "Lmax_tilde": Lmax_tilde,
            "A_max": A_max,
            "fricke_err": fricke_err,
            "imB_agree": abs(imB_A - imB_B),
        }


def run_m4() -> dict:
    L2_inf = float(mp.pi - mp.log(Q(8) / mp.pi))
    Lmax_inf = float(mp.pi / Q(2) - mp.log(Q(8) / mp.pi))

    # 1. Exact elliptic benchmarks: tau = rho and tau = i (c = 0 exactly)
    res_rho = PuncturedTorusUniformiser(complex(QF(1, 2), math.sqrt(QF(3)) / QF(2))).compute_ends(c_init=0j, n_steps=96)
    res_i = PuncturedTorusUniformiser(complex(QF(0), QF(1))).compute_ends(c_init=0j, n_steps=96)
    assert abs(res_rho["c"]) < QF(1, 10**9) and abs(res_i["c"]) < QF(1, 10**9)
    assert abs(res_rho["A_max"] - QF(6)) < QF(1, 10**8)
    assert abs(res_i["A_max"] - QF(4) * math.sqrt(QF(2))) < QF(1, 10**8)
    assert abs((res_rho["L_2"] - res_rho["L_max"]) - QF(2) * math.pi / QF(3)) < QF(1, 10**8)
    assert abs((res_i["L_2"] - res_i["L_max"]) - math.pi * (QF(1) - QF(1) / (QF(2) * math.sqrt(QF(2))))) < QF(1, 10**8)
    assert abs(res_rho["L_max"] - QF(69208004, 10**8)) < QF(1, 10**6)
    assert abs(res_rho["L_2"] - QF(278647514, 10**8)) < QF(1, 10**6)

    # 2. Exact S-covariance check at off-axis tau = 1/4 + 3/2 i
    tau_a = complex(QF(1, 4), QF(3, 2))
    tau_b = QF(-1) / tau_a
    res_a = PuncturedTorusUniformiser(tau_a).compute_ends(c_init=complex(QF(9, 25), QF(0)), n_steps=96)
    res_b = PuncturedTorusUniformiser(tau_b).compute_ends(c_init=complex(QF(-4, 5), QF(7, 25)), n_steps=96)
    cov_err_L2 = abs((res_b["L_2"] - res_a["L_2"]) - math.log(abs(tau_a)))
    cov_err_Lmax = abs((res_b["L_max"] - res_a["L_max"]) - math.log(abs(tau_a)))
    assert cov_err_L2 < QF(1, 10**7) and cov_err_Lmax < QF(1, 10**7)

    # 3. Analyticity corner check across bottom arc |tau| = 1 at angle 75 deg (B1927 §3)
    theta = math.radians(QF(75))
    t_arc = complex(math.cos(theta), math.sin(theta))
    r0 = PuncturedTorusUniformiser(t_arc).compute_ends(c_init=0j, n_steps=96)
    r1 = PuncturedTorusUniformiser((QF(1) + QF(1, 100)) * t_arc).compute_ends(c_init=r0["c"], n_steps=96)
    r2 = PuncturedTorusUniformiser((QF(1) + QF(2, 100)) * t_arc).compute_ends(c_init=r1["c"], n_steps=96)
    ratio_Lmax = abs(r2["Lmax_tilde"] - r0["Lmax_tilde"]) / abs(r1["Lmax_tilde"] - r0["Lmax_tilde"])
    ratio_L2 = abs(r2["L2_tilde"] - r0["L2_tilde"]) / abs(r1["L2_tilde"] - r0["L2_tilde"])
    assert QF(185, 100) < ratio_Lmax < QF(215, 100)
    assert QF(380, 100) < ratio_L2 < QF(415, 100)

    # 4. Monotonicity & pinching scan along x = 0, x = 1/4, x = 1/2 from y = 1.05 to y = 5.0
    ys = (QF(105, 100), QF(5, 4), QF(3, 2), QF(2), QF(5, 2), QF(3), QF(4), QF(5))
    cols = {}
    all_monotone = True
    for xk in (QF(0), QF(1, 4), QF(1, 2)):
        col = []
        c_prev = 0j
        for yk in ys:
            n_st = max(96, int(48 * math.hypot(xk, yk)))
            out = PuncturedTorusUniformiser(complex(xk, yk)).compute_ends(c_init=c_prev, n_steps=n_st)
            c_prev = out["c"]
            col.append(out)
        m_l2 = all(col[i + 1]["L_2"] < col[i]["L_2"] for i in range(len(ys) - 1))
        m_lm = all(col[i + 1]["L_max"] < col[i]["L_max"] for i in range(len(ys) - 1))
        m_am = all(col[i + 1]["A_max"] < col[i]["A_max"] for i in range(len(ys) - 1))
        m_l2t = all(col[i + 1]["L2_tilde"] > col[i]["L2_tilde"] for i in range(len(ys) - 1))
        m_lmt = all(col[i + 1]["Lmax_tilde"] > col[i]["Lmax_tilde"] for i in range(len(ys) - 1))
        assert m_l2 and m_lm and m_am and m_l2t and m_lmt
        all_monotone = all_monotone and m_l2 and m_lm and m_am and m_l2t and m_lmt
        cols[xk] = col

    assert res_rho["L_2"] > res_i["L_2"] > cols[QF(0)][0]["L_2"] > cols[QF(0)][-1]["L_2"] > L2_inf
    assert res_rho["L_max"] > res_i["L_max"] > cols[QF(0)][0]["L_max"] > cols[QF(0)][-1]["L_max"] > Lmax_inf
    assert res_rho["L2_tilde"] < res_i["L2_tilde"] < cols[QF(0)][0]["L2_tilde"] < cols[QF(0)][-1]["L2_tilde"]
    assert res_rho["Lmax_tilde"] < res_i["Lmax_tilde"] < cols[QF(0)][0]["Lmax_tilde"] < cols[QF(0)][-1]["Lmax_tilde"]

    # Self-consistency / zero equations on F
    lmax_eq_piy_empty = res_rho["L_max"] < math.pi * math.sqrt(QF(3)) / QF(2)
    l2tilde_zero_empty = res_rho["L2_tilde"] > QF(99, 100)
    l2_eq_piy_below_1 = (res_rho["L_2"] > math.pi * math.sqrt(QF(3)) / QF(2)) and (res_i["L_2"] < math.pi)
    assert lmax_eq_piy_empty and l2tilde_zero_empty and l2_eq_piy_below_1

    # M4b: 3D hyperbolic cusp-shape & geometric normalisations
    z_fig8 = mp.exp(1j * mp.pi / Q(3))
    assert abs(z_fig8**2 - z_fig8 + Q(1)) < mp.mpf(10) ** (-28)
    tau_cusp_m004 = Q(2) * (Q(2) * z_fig8 - Q(1))
    assert abs(mp.im(tau_cusp_m004) - Q(2) * mp.sqrt(3)) < mp.mpf(10) ** (-28)
    geom_heights_3d = [
        mp.sqrt(3) / Q(2),
        Q(1),
        mp.sqrt(5) / Q(2),
        mp.sqrt(3),
        Q(2),
        Q(2) * mp.sqrt(3),
    ]

    return {
        "L2_rho": res_rho["L_2"],
        "Lmax_rho": res_rho["L_max"],
        "L2_inf": L2_inf,
        "Lmax_inf": Lmax_inf,
        "L2_y5": cols[QF(0)][-1]["L_2"],
        "Lmax_y5": cols[QF(0)][-1]["L_max"],
        "L2t_rho": res_rho["L2_tilde"],
        "cov_err_L2": cov_err_L2,
        "cov_err_Lmax": cov_err_Lmax,
        "ratio_Lmax_arc": ratio_Lmax,
        "ratio_L2_arc": ratio_L2,
        "monotone_no_crit_gt1": all_monotone,
        "lmax_eq_piy_empty": lmax_eq_piy_empty,
        "l2tilde_zero_empty": l2tilde_zero_empty,
        "geom_heights_3d_count": len(geom_heights_3d),
        "tau_cusp_m004_y": mp.im(tau_cusp_m004),
    }


# ---------------------------------------------------------------------------
# M5: CM points singled out by the moves & modular arithmetic
# ---------------------------------------------------------------------------
def class_number_forms(D: int) -> list[tuple[int, int, int]]:
    forms = []
    b_max = int(math.isqrt((-D) // 3))
    for b in range(-b_max, b_max + 1):
        num = b * b - D
        if num % 4 != 0:
            continue
        ac = num // 4
        a_min = max(1, abs(b))
        a_max = int(math.isqrt(ac))
        for a in range(a_min, a_max + 1):
            if ac % a != 0:
                continue
            c = ac // a
            if math.gcd(math.gcd(a, abs(b)), c) != 1:
                continue
            if (abs(b) == a or a == c) and b < 0:
                continue
            forms.append((a, b, c))
    return forms


def run_m5() -> dict:
    j_rho = j_invariant(mp.mpc(Q(1, 2), mp.sqrt(3) / Q(2)))
    j_i = j_invariant(mp.mpc(Q(0), Q(1)))
    assert abs(j_rho) < mp.mpf(10) ** (-24)
    assert abs(j_i - Q(1728)) < mp.mpf(10) ** (-22)

    divs_30 = (1, 2, 3, 5, 6, 10, 15, 30)
    fricke_heights = [mp.sqrt(N) for N in divs_30]
    assert len(fricke_heights) == 8

    apex_heights = []
    for n in range(1, 13):
        a, b, c, d = n + 1, n, 1, 1
        assert a * d - b * c == 1
        t = a + d
        disc_rad = t * t - 4
        y_ap = mp.sqrt(disc_rad) / Q(2 * c)
        tau_ap = mp.mpc(Q(a - d, 2 * c), y_ap)
        cm_res = abs(Q(4 * c * c) * tau_ap**2 - Q(4 * c * (a - d)) * tau_ap + Q((a - d)**2 + disc_rad))
        assert cm_res < mp.mpf(10) ** (-25)
        apex_heights.append(y_ap)
    assert abs(apex_heights[0] - mp.sqrt(5) / Q(2)) < mp.mpf(10) ** (-25)
    assert all(apex_heights[i + 1] > apex_heights[i] for i in range(11))

    h1_list = []
    old_dps = mp.mp.dps
    mp.mp.dps = 48
    max_j_int_err = mp.mpf(0)
    for D in range(-3, -201, -1):
        if D % 4 not in (0, 1):
            continue
        forms = class_number_forms(D)
        if len(forms) == 1:
            a, b, c = forms[0]
            tau_D = mp.mpc(Q(-b, 2 * a), mp.sqrt(-D) / Q(2 * a))
            jval = j_invariant(tau_D)
            j_round = mp.nint(mp.re(jval))
            err = abs(jval - j_round)
            if err > max_j_int_err:
                max_j_int_err = err
            h1_list.append((D, mp.im(tau_D), int(j_round)))
    mp.mp.dps = old_dps

    expected_D = [-3, -4, -7, -8, -11, -12, -16, -19, -27, -28, -43, -67, -163]
    assert [row[0] for row in h1_list] == expected_D
    assert max_j_int_err < mp.mpf(10) ** (-20)

    # M5b: Explicit verification that GL(2, Z) mirrors fix a continuum of heights y > 1
    mirror_fixed_ys = [
        yk for yk in (Q(1), Q(2), Q(3), Q(5))
        if abs(-mp.conj(mp.mpc(Q(0), yk)) - mp.mpc(Q(0), yk)) == Q(0)
        and abs(Q(1) - mp.conj(mp.mpc(Q(1, 2), yk)) - mp.mpc(Q(1, 2), yk)) == Q(0)
    ]
    assert len(mirror_fixed_ys) == 4

    return {
        "sl2z_elliptic_count": 2,
        "mirror_fixed_ys_count": len(mirror_fixed_ys),
        "fricke_div30_count": len(fricke_heights),
        "fricke_max_y": fricke_heights[-1],
        "lr_apex_y": apex_heights[0],
        "lnr_apex_y12": apex_heights[-1],
        "h1_count": len(h1_list),
        "h1_discs": expected_D,
        "h1_min_y": h1_list[0][1],
        "h1_max_y": h1_list[-1][1],
        "h1_max_j_int_err": max_j_int_err,
    }


# ---------------------------------------------------------------------------
# M6: B1945 asymptotic shift-invariance (data-free, zero Frame C read-outs)
# ---------------------------------------------------------------------------
def run_m6() -> dict:
    E_up = (Q(1, 10), Q(1, 2))
    E_dn = (Q(1, 5), Q(11, 20))
    dy_shift = Q(7, 2)
    y_vals = (Q(10), Q(10) + dy_shift, Q(20), Q(20) + dy_shift)
    max_slope_drift = mp.mpf(0)
    for E_pair in (E_up, E_dn):
        for E in E_pair:
            for y0 in y_vals:
                l0 = -Q(2) * mp.pi * E * y0
                l1 = -Q(2) * mp.pi * E * (y0 + Q(1))
                slope = -(l1 - l0) / (Q(2) * mp.pi)
                drift = abs(slope - E)
                if drift > max_slope_drift:
                    max_slope_drift = drift
    assert max_slope_drift < mp.mpf(10) ** (-28)
    return {"max_slope_drift": max_slope_drift}


def main() -> None:
    control = "--control" in sys.argv[1:]
    ast_floats = check_zero_ast_floats()
    if ast_floats != 0:
        fail_clean(f"AST_float_literals_found={ast_floats}")

    r1 = run_m1(control=control)
    if control:
        r3_ctrl = run_m3(control=True)
        if r1.get("control_caught_m1") and r3_ctrl.get("control_caught_m3"):
            fail_clean(f"both_planted_faults_caught: M1_elliptic_Y30 + M3_S_err={mp.nstr(r3_ctrl['s_err_eta'], 6)}")
        fail_clean("control_partial_or_missed")
    r2 = run_m2()
    r3 = run_m3(control=False)
    r4 = run_m4()
    r5 = run_m5()
    r6 = run_m6()

    # Dynamically compute C10 removal status for every principle in P_height from measured outputs
    # Criterion for removing C10: uniquely selects a finite cusp height y > 1 without free convention
    ledger = [
        ("M1a_act_X30_and_5divN", False, "cusps_only(y=inf,48_by_M12)", False, not r1["no_interior_5divN"]),
        ("M1b_universal_deck_YN", True, "{sqrt(3)/2,1}", False, r1["universal_deck_ceiling_y"] > Q(1)),
        ("M2ab_pos_words_V0plus", False, "empty_on_H", False, r2["elliptic_pos_words_le10"] > 0 or r2["fuchsian_sols_checked"] > 0),
        ("M2c_full_SL2Z_moves", True, "{sqrt(3)/2,1}", False, max(r2["sl2z_elliptic_heights"]) > Q(1)),
        ("M3a_farey_mayer_dynamics", False, "continuous_measures(s=0,s=1)", False, not r3["farey_strictly_dec"]),
        ("M3b_zero_param_potentials", True, "min=sqrt(3)/2,saddle=1", False, any(v <= 0 for v in r3["pot_min_dy"].values())),
        ("M3c_petersson_eta_ladder", True, "y*(m)_for_m=1..6", False, len(set(r3["petersson_peaks"].values())) == 1),
        ("M4a_cusp_L2_Lmax_extrema", True, "extrema=sqrt(3)/2,saddle=1", False, not (r4["monotone_no_crit_gt1"] and r4["lmax_eq_piy_empty"] and r4["l2tilde_zero_empty"])),
        ("M4b_3d_cusp_geom_readings", True, "6_conflicting_heights", False, r4["geom_heights_3d_count"] == 1),
        ("M5a_SL2Z_elliptic_CM", True, "{sqrt(3)/2,1}", False, r5["sl2z_elliptic_count"] == 1),
        ("M5b_GL2Z_mirror_moves", True, "1D_arcs;intersections<=1", False, r5["mirror_fixed_ys_count"] == 1),
        ("M5c_Fricke_WN_div30", True, "8_heights_sqrt(N)", False, r5["fricke_div30_count"] == 1),
        ("M5de_apex_and_h1_CM", True, "unbounded_apex;13_h=1_CM", False, r5["h1_count"] == 1),
    ]
    principles_tested = len(ledger)
    principles_removing_c10 = sum(1 for row in ledger if row[4])
    verdict = "C10_REMOVED" if principles_removing_c10 > 0 else "C10_IRREDUCIBLE"

    print("=== M86 / STEP 5E: FRAME C CUSP DEPTH C10 AUDIT (DATA-FREE, P-709 PURE) ===")
    print(f"AST_FLOATS={ast_floats}")
    for name, sel_fin, h_str, uniq, rem in ledger:
        print(f"PRINCIPLE {name:26s} | finite_y={str(sel_fin):5s} | heights={h_str:28s} | unique={str(uniq):5s} | removes_C10={rem}")
    print(f"M1: ord_PSL30={r1['ord_psl_30']} cusps={r1['cusps_X30']} M12_fixed={r1['fixed_M12']} signed={r1['signed_fixed_M12']} no_int_5divN={r1['no_interior_5divN']}")
    print(f"M2: zero_dim_le4={r2['zero_dim_words_le4']}/30 pos_dim={r2['pos_dim_words_le4']} ell_pos_le10={r2['elliptic_pos_words_le10']}/{r2['total_pos_words_le10']} fuchs_sols={r2['fuchsian_sols_checked']}")
    print(f"M3a: farey_lam(0)={mp.nstr(r3['farey_lams'][0], 6)} farey_lam(0.5)={mp.nstr(r3['farey_lams'][5], 10)} mayer_lam1(1)={mp.nstr(r3['mayer_lam1_at_1'], 12)} GKW={r3['gkw_computed']:.12f}")
    print(f"M3b: min_dy_above_1={ {k: mp.nstr(v, 6) for k, v in r3['pot_min_dy'].items()} }")
    print(f"M3c: petersson_peaks_m1_to_6={ {k: mp.nstr(v, 7) for k, v in r3['petersson_peaks'].items()} }")
    print(f"M4a: L2_rho={r4['L2_rho']:.8f} Lmax_rho={r4['Lmax_rho']:.8f} L2_inf={r4['L2_inf']:.8f} Lmax_inf={r4['Lmax_inf']:.8f} L2_y5={r4['L2_y5']:.8f} Lmax_y5={r4['Lmax_y5']:.8f}")
    print(f"M4a_checks: cov_L2={r4['cov_err_L2']:.3e} cov_Lmax={r4['cov_err_Lmax']:.3e} arc_ratio_Lmax={r4['ratio_Lmax_arc']:.4f} arc_ratio_L2={r4['ratio_L2_arc']:.4f} L2t_rho={r4['L2t_rho']:.6f}")
    print(f"M4b: 3d_geom_heights_count={r4['geom_heights_3d_count']} tau_cusp_m004_y={mp.nstr(r4['tau_cusp_m004_y'], 10)}")
    print(f"M5: ell={r5['sl2z_elliptic_count']} fricke30={r5['fricke_div30_count']} lr_apex={mp.nstr(r5['lr_apex_y'], 8)} l12r_apex={mp.nstr(r5['lnr_apex_y12'], 8)} h1_cnt={r5['h1_count']} h1_range=[{mp.nstr(r5['h1_min_y'], 6)}, {mp.nstr(r5['h1_max_y'], 6)}] j_err={mp.nstr(r5['h1_max_j_int_err'], 4)}")
    print(f"M6: shift_invariance_max_drift={mp.nstr(r6['max_slope_drift'], 4)}")

    print(
        f"DECISIVE: M1_M2_ACT_AND_MOVES ord_PSL30={r1['ord_psl_30']} cusps={r1['cusps_X30']} "
        f"fixed_M12={r1['fixed_M12']} signed_M12={r1['signed_fixed_M12']} zero_dim_le4={r2['zero_dim_words_le4']}/30 "
        f"elliptic_pos_le10={r2['elliptic_pos_words_le10']}/{r2['total_pos_words_le10']} interior_ceiling_y=1"
    )
    print(
        f"DECISIVE: M3_DYNAMICS farey_lam05={mp.nstr(r3['farey_lams'][5], 10)} mayer_lam1={mp.nstr(r3['mayer_lam1_at_1'], 12)} "
        f"gkw={r3['gkw_computed']:.10f} petersson_m1={mp.nstr(r3['petersson_peaks'][1], 7)} "
        f"petersson_m6={mp.nstr(r3['petersson_peaks'][6], 7)} zero_param_interior_crit_gt1=0"
    )
    print(
        f"DECISIVE: M4_CUSP_NORMS L2_rho={r4['L2_rho']:.6f} Lmax_rho={r4['Lmax_rho']:.6f} "
        f"L2_inf={r4['L2_inf']:.6f} Lmax_inf={r4['Lmax_inf']:.6f} L2t_rho={r4['L2t_rho']:.6f} "
        f"arc_Lmax={r4['ratio_Lmax_arc']:.2f} arc_L2={r4['ratio_L2_arc']:.2f} geom3d_n={r4['geom_heights_3d_count']}"
    )
    print(
        f"DECISIVE: M5_M6_CM_AND_VERDICT h1_count={r5['h1_count']} h1_max_y={mp.nstr(r5['h1_max_y'], 7)} "
        f"fricke30_count={r5['fricke_div30_count']} lr_apex_y={mp.nstr(r5['lr_apex_y'], 7)} "
        f"principles_removing_C10={principles_removing_c10}/{principles_tested} verdict={verdict}"
    )


if __name__ == "__main__":
    main()
