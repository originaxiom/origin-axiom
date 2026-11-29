#!/usr/bin/env python3
"""Authoritative Producer v1 for Card A2-NATIVE-SPECTRAL-CHORD-ACTION (fam3-v1-high-03, 0 of 19).
Tests Corridor #2: the weave's zero-parameter native spectral & topological invariants across all 12
order-30 chords (j in J_12 = {1,2,3,4,6,7,8,9,11,12,13,14}) and the full fundamental domain F:
  N1: Exact Kronecker-limit Ray-Singer analytic torsion F_RS(a, b; tau) = -2 ln |theta_{1/2-a,1/2-b}/eta|
      (exact T/S covariance < 1e-46, exact rational Bernoulli cusp-slope theorem C_j across SM-15, UNW-5,
      and FUND q=1, 2:1 breaking of the SM-R384 u=3 Galois twin {j=6 (1/5), j=12 (2/5)}, and full 2D
      fundamental-domain minimization over F including strict interior 0 < Re(tau) < 1/2 for both fermionic
      and bosonic cusp-bounded chords).
  N2: Exact Fox-calculus m004 twisted Reidemeister torsion polynomials over Q[t] for all 5 canonical
      representations (trivial, 2T+, Ad(2T), hyperbolic SL(2,O_3), Ad(SL(2,O_3))), evaluated on all 12
      chords t = exp(2 pi i j / 30), including exact golden-ratio Ad(2T) spectrum {phi^-1, phi}.
  N3: Exact 288-pair partition sum, 10-word SL(2,Z) unimodular scrambling (< 1e-44), and 5/5 planted faults.

Pure stdlib + mpmath + sympy, zero AST/JSON floats, platform-invariant DECISIVE lines.
"""
import ast
import cmath
import json
import math
import pathlib
import sys
from fractions import Fraction as Fr

import mpmath as mp
import sympy as sp


J12 = (1, 2, 3, 4, 6, 7, 8, 9, 11, 12, 13, 14)
NON5 = (0, 5, 10, 15)
SM15 = ((6, 1), (3, -4), (3, 2), (2, -3), (1, 6))
UNW5 = ((1, 1), (1, -4), (1, 2), (1, -3), (1, 6))
FUND1 = ((1, 1),)


def canon_pair(a: Fr, b: Fr):
    a, b = a % 1, b % 1
    return min((a, b), ((-a) % 1, (-b) % 1))


def build_order30_fibers():
    """Partition all 288 primitive order-30 pairs in (Z/30Z)^2/{+-1} by a = j/30 (j in 0..15)."""
    pairs = set()
    for ja in range(30):
        for jb in range(30):
            if math.gcd(math.gcd(ja, jb), 30) == 1:
                pairs.add(canon_pair(Fr(ja, 30), Fr(jb, 30)))
    assert len(pairs) == 288
    fibers = {}
    for a, b in sorted(pairs):
        j = int(a * 30)
        fibers.setdefault(j, []).append((a, b))
    assert sorted(fibers.keys()) == sorted(J12 + NON5)
    assert sum(len(fibers[j]) for j in J12) == 240
    assert sum(len(fibers[j]) for j in NON5) == 48
    return fibers


def B2_frac(x: Fr) -> Fr:
    r = x - math.floor(x)
    return r * r - r + Fr(1, 6)


def th_char(al: mp.mpf, be: mp.mpf, tau: mp.mpc, K: int = 16):
    I = mp.mpc(0, 1)
    pi = mp.pi
    acc = mp.mpc(0)
    for n in range(-K, K + 1):
        m = n + al
        acc += mp.exp(I * pi * tau * m * m + 2 * I * pi * m * be)
    return acc


def eta_fn(tau: mp.mpc):
    I = mp.mpc(0, 1)
    pi = mp.pi
    q = mp.exp(2 * I * pi * tau)
    return mp.exp(I * pi * tau / 12) * mp.qp(q, q)


def F_RS_point(a: Fr, b: Fr, tau: mp.mpc, eta_val=None, K: int = 16):
    """Exact Kronecker-limit fermionic Ray-Singer free energy -ln det' Delta_{(a,b)}(tau)."""
    am = mp.mpf(a.numerator) / a.denominator
    bm = mp.mpf(b.numerator) / b.denominator
    if eta_val is None:
        eta_val = eta_fn(tau)
    val = abs(th_char(mp.mpf(1) / 2 - am, mp.mpf(1) / 2 - bm, tau, K=K) / eta_val)
    return -2 * mp.log(val)


def chord_V_RS(fiber_pts, weights, tau: mp.mpc, dps: int = 50, K: int = 16):
    """Equal-DOF average fermionic Ray-Singer torsion per primitive pair on a chord:
    V_RS^{(w, j)}(tau) = (1 / |C_j|) sum_{(a,b) in C_j} sum_{(nf, qf) in weights} nf * F_RS(qf*a, qf*b; tau)."""
    mp.mp.dps = dps
    et = eta_fn(tau)
    mults = {}
    for a, b in fiber_pts:
        for nf, qf in weights:
            key = canon_pair(qf * a, qf * b)
            mults[key] = mults.get(key, 0) + nf
    tot = mp.mpf(0)
    for (qa, qb), wt in mults.items():
        tot += wt * F_RS_point(qa, qb, tau, eta_val=et, K=K)
    return tot / len(fiber_pts)


def _f_rs_c(a_f: float, b_f: float, tau_c: complex, abs_eta: float, K: int = 8) -> float:
    """Fast 15-digit cmath Kronecker-limit evaluator for 2D global landscape scan (verified at 50-digit mpmath)."""
    I_pi = complex(0, math.pi)
    I_2pi = complex(0, 2 * math.pi)
    al = (1 / 2) - a_f
    be = (1 / 2) - b_f
    acc = complex(0, 0)
    for n in range(-K, K + 1):
        m = n + al
        acc += cmath.exp(I_pi * tau_c * (m * m) + I_2pi * (m * be))
    return -2 * math.log(abs(acc) / abs_eta)


def _abs_eta_c(tau_c: complex) -> float:
    I_pi = complex(0, math.pi)
    q = cmath.exp(2 * I_pi * tau_c)
    prod = complex(1, 0)
    qn = q
    for _ in range(1, 36):
        prod *= (1 - qn)
        qn *= q
        if abs(qn) < 10 ** (-17):
            break
    return abs(cmath.exp(I_pi * tau_c / 12) * prod)


def minimize_chord_2d(fiber_pts, weights, sign_mult: int):
    """Find global minimum of sign_mult * V_RS(tau) over fundamental domain half F_+ = {0 <= x <= 1/2, x^2 + y^2 >= 1}
    using a dense 2D cmath scan (strict interior 0 < x < 1/2 + arc + axes) + golden-section polish,
    then polish and certify final value at 50-digit mpmath."""
    mults = {}
    for a, b in fiber_pts:
        for nf, qf in weights:
            key = canon_pair(qf * a, qf * b)
            mults[key] = mults.get(key, 0) + nf
    inv_n = 1 / len(fiber_pts)
    items_f = [(qa.numerator / qa.denominator, qb.numerator / qb.denominator, wt) for (qa, qb), wt in mults.items()]

    def f_eval(x: float, y: float) -> float:
        tau_c = complex(x, y)
        ae = _abs_eta_c(tau_c)
        acc = 0
        for af, bf, wt in items_f:
            acc += wt * _f_rs_c(af, bf, tau_c, ae, K=8)
        return sign_mult * acc * inv_n

    best_v = 10 ** 30
    best_x = 0
    best_y = 1

    # 1. Dense 2D grid covering x = 0..1/2 (step 1/24) and y from boundary arc up to 4
    for kx in range(13):
        xv = kx / 24
        y_arc = math.sqrt(1 - xv * xv)
        y_cands = [y_arc] + [y_arc + ky / 8 for ky in range(1, 25)]
        for yv in y_cands:
            v = f_eval(xv, yv)
            if v < best_v:
                best_v, best_x, best_y = v, xv, yv

    # 2. Polish along arc, x=0 axis, x=1/2 axis, AND 2D alternating interior search
    half = 1 / 2
    gr = (math.sqrt(5) - 1) / 2

    def gold_1d(fn, lo, hi, iters=50):
        a, b = lo, hi
        c = b - gr * (b - a)
        d = a + gr * (b - a)
        fc, fd = fn(c), fn(d)
        for _ in range(iters):
            if fc < fd:
                b, d, fd = d, c, fc
                c = b - gr * (b - a)
                fc = fn(c)
            else:
                a, c, fc = c, d, fd
                d = a + gr * (b - a)
                fd = fn(d)
        xm = (a + b) / 2
        return xm, fn(xm)

    cands = [(best_x, best_y, best_v)]
    xa, va = gold_1d(lambda x: f_eval(x, math.sqrt(1 - x * x)), max(0, best_x - 1 / 12), min(half, best_x + 1 / 12), iters=50)
    cands.append((xa, math.sqrt(1 - xa * xa), va))
    y0, v0 = gold_1d(lambda y: f_eval(0, y), 1, 4, iters=55)
    cands.append((0, y0, v0))
    y_om = math.sqrt(3) / 2
    y5, v5 = gold_1d(lambda y: f_eval(half, y), y_om, 4, iters=55)
    cands.append((half, y5, v5))

    cx, cy = best_x, best_y
    step = 1 / 12
    for _ in range(7):
        y_lo = math.sqrt(1 - cx * cx)
        cy, _ = gold_1d(lambda y: f_eval(cx, y), max(y_lo, cy - step), cy + step, iters=32)
        x_lo = math.sqrt(max(0, 1 - cy * cy))
        cx, cv = gold_1d(lambda x: f_eval(x, cy), max(x_lo, cx - step), min(half, cx + step), iters=32)
        step /= 4
    cands.append((cx, cy, cv))

    bx_f, by_f, _ = min(cands, key=lambda t: t[2])
    tol_b = 1 / 10000
    on_arc = abs(bx_f * bx_f + by_f * by_f - 1) < tol_b
    on_x0 = abs(bx_f) < tol_b
    on_xh = abs(bx_f - half) < tol_b
    if on_arc and on_x0:
        loc = "corner_i"
        bx, by = mp.mpf(0), mp.mpf(1)
    elif on_arc and on_xh:
        loc = "corner_omega"
        bx, by = mp.mpf(1) / 2, mp.sqrt(3) / 2
    elif on_arc:
        loc = "unit_arc"
        bx = mp.mpf(int(round(bx_f * 10 ** 10))) / (10 ** 10)
        by = mp.sqrt(1 - bx * bx)
    elif on_x0:
        loc = "axis_Re0"
        bx = mp.mpf(0)
        by = mp.mpf(int(round(by_f * 10 ** 10))) / (10 ** 10)
    elif on_xh:
        loc = "axis_ReHalf"
        bx = mp.mpf(1) / 2
        by = mp.mpf(int(round(by_f * 10 ** 10))) / (10 ** 10)
    else:
        loc = "strict_interior"
        bx = mp.mpf(int(round(bx_f * 10 ** 10))) / (10 ** 10)
        by = mp.mpf(int(round(by_f * 10 ** 10))) / (10 ** 10)

    mp.mp.dps = 50
    v50 = sign_mult * chord_V_RS(fiber_pts, weights, mp.mpc(bx, by), dps=50, K=16)
    return bx, by, v50, loc


def compute_m004_twisted_torsions():
    """Exact symbolic Fox-calculus twisted Reidemeister torsion polynomials of m004 for 5 canonical reps:
      1. Trivial (d=1): Delta_1(t) = t^2 - 3t + 1
      2. 2T (+S_q, order 6, d=2): tau_{2T+}(t) = (t - 1)^2
      3. Ad(2T) (d=3): tau_{Ad(2T)}(t) = t^3 - 1
      4. Hyperbolic SL(2, O_3) (d=2): Delta_{hyp}(t) = t^2 - 4t + 1
      5. Ad(SL(2, O_3)) (d=3): tau_{Ad(hyp)}(t) = (t - 1)(t^2 - 5t + 1)
    Evaluates all 5 on all 12 order-30 chords t = exp(2 pi i j / 30)."""
    t = sp.Symbol("t")

    def fibred_torsion(A, B, S):
        d = A.rows
        I = sp.eye(d)
        J_fox = sp.Matrix.vstack(
            sp.Matrix.hstack(t * S - (I + A * B), -A),
            sp.Matrix.hstack(-I, t * S - A),
        )
        num = sp.factor(sp.expand(J_fox.det()))
        den = sp.factor(sp.expand((t * S - I).det()))
        return sp.factor(sp.cancel(num / den))

    I_q = sp.Matrix([[sp.I, 0], [0, -sp.I]])
    J_q = sp.Matrix([[0, 1], [-1, 0]])
    K_q = I_q * J_q
    S_q = (sp.eye(2) + I_q + J_q + K_q) / 2
    assert sp.simplify(S_q * I_q * S_q.inv() - J_q) == sp.zeros(2, 2)
    assert sp.simplify(S_q * J_q * S_q.inv() - K_q) == sp.zeros(2, 2)

    A3 = sp.diag(1, -1, -1)
    B3 = sp.diag(-1, 1, -1)
    S3 = sp.Matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
    assert S3 * A3 * S3.inv() == A3 * B3 * A3 and S3 * B3 * S3.inv() == A3 * B3

    tau_triv = fibred_torsion(sp.Matrix([[1]]), sp.Matrix([[1]]), sp.Matrix([[1]]))
    tau_2Tp = fibred_torsion(I_q, J_q, S_q)
    tau_2Tm = fibred_torsion(I_q, J_q, -S_q)
    tau_Ad2T = fibred_torsion(A3, B3, S3)
    assert sp.expand(tau_triv * (t - 1) - (t ** 2 - 3 * t + 1)) == 0
    assert sp.expand(tau_2Tp - (t - 1) ** 2) == 0
    assert sp.expand(tau_2Tm - (t + 1) ** 2) == 0
    assert sp.expand(tau_Ad2T - (t ** 3 - 1)) == 0

    # Hyperbolic SL(2, O_3) Riley rep: w^2 + w + 1 = 0, X = [[1,1],[0,1]], Y = [[1,0],[-w,1]], X W = W Y, W = Y X^-1 Y^-1 X
    w = (-1 + sp.I * sp.sqrt(3)) / 2
    X = sp.Matrix([[1, 1], [0, 1]])
    Y = sp.Matrix([[1, 0], [-w, 1]])
    W = Y * X.inv() * Y.inv() * X
    assert sp.simplify(X * W - W * Y) == sp.zeros(2, 2)
    # Relator R = x y x^-1 y^-1 x y^-1 x^-1 y x y^-1 = x W y^-1 W^-1 = 1 (check!)
    R_word = [("x", 1), ("y", 1), ("x", -1), ("y", -1), ("x", 1), ("y", -1), ("x", -1), ("y", 1), ("x", 1), ("y", -1)]
    def check_rel(gens):
        M = sp.eye(gens["x"].rows)
        for g, e in R_word:
            M = M * (gens[g] if e == 1 else gens[g].inv())
        return sp.simplify(M - sp.eye(gens["x"].rows)) == sp.zeros(gens["x"].rows, gens["x"].rows)
    assert check_rel({"x": X, "y": Y})

    def riley_torsion(gens):
        d = gens["x"].rows
        dx = sp.zeros(d, d)
        cur = sp.eye(d)
        for g, e in R_word:
            M = (t * gens[g] if e == 1 else (gens[g].inv() / t)).applyfunc(sp.expand)
            if g == "x":
                if e == 1:
                    dx = (dx + cur).applyfunc(sp.expand)
                else:
                    dx = (dx - cur * M).applyfunc(sp.expand)
            cur = (cur * M).applyfunc(sp.expand)
        num = sp.factor(sp.expand(dx.det()))
        den = sp.factor(sp.expand((t * gens["y"] - sp.eye(d)).det()))
        return sp.factor(sp.cancel(num / den))

    tau_hyp = riley_torsion({"x": X, "y": Y})
    # Ad(SL(2, O_3)) on sl(2, C) basis (E, H, F)
    Eb = [sp.Matrix([[0, 1], [0, 0]]), sp.Matrix([[1, 0], [0, -1]]), sp.Matrix([[0, 0], [1, 0]])]
    def adj3(G):
        Gi = G.inv()
        return sp.Matrix([[(G * B * Gi)[0, 1], (G * B * Gi)[0, 0], (G * B * Gi)[1, 0]] for B in Eb]).T.applyfunc(sp.expand)
    X_ad, Y_ad = adj3(X), adj3(Y)
    assert check_rel({"x": X_ad, "y": Y_ad})
    tau_Adhyp = riley_torsion({"x": X_ad, "y": Y_ad})
    # Normalize up to +-t^k unit
    assert sp.expand(tau_hyp * t ** 2 - (t ** 2 - 4 * t + 1)) == 0
    assert sp.expand(tau_Adhyp * (-(t ** 3)) - (t - 1) * (t ** 2 - 5 * t + 1)) == 0

    # Evaluate magnitudes across all 12 chords t = exp(2 pi i j / 30) at 40 digits
    mp.mp.dps = 40
    I = mp.mpc(0, 1)
    pi = mp.pi
    phi = (1 + mp.sqrt(5)) / 2
    vals = {"triv": {}, "2Tp": {}, "2Tm": {}, "Ad2T": {}, "hyp": {}, "Adhyp": {}}
    for j in J12:
        tj = mp.exp(2 * I * pi * mp.mpf(j) / 30)
        vals["triv"][j] = abs(tj * tj - 3 * tj + 1)
        vals["2Tp"][j] = abs((tj - 1) ** 2)
        vals["2Tm"][j] = abs((tj + 1) ** 2)
        vals["Ad2T"][j] = abs(tj ** 3 - 1)
        vals["hyp"][j] = abs(tj * tj - 4 * tj + 1)
        vals["Adhyp"][j] = abs((tj - 1) * (tj * tj - 5 * tj + 1))

    # Verify all 4 exact cyclotomic shells of Ad(2T): |t^3 - 1| = 2|sin(pi j / 10)|
    #   {1, 9, 11}: phi^{-1},  {2, 8, 12}: sqrt((5 - sqrt(5))/2),  {3, 7, 13}: phi,  {4, 6, 14}: sqrt((5 + sqrt(5))/2)
    s_lo = mp.sqrt((5 - mp.sqrt(5)) / 2)
    s_hi = mp.sqrt((5 + mp.sqrt(5)) / 2)
    min_ad2t_val = min(vals["Ad2T"].values())
    max_ad2t_val = max(vals["Ad2T"].values())
    ad2t_min_chords = [j for j in J12 if abs(vals["Ad2T"][j] - min_ad2t_val) < mp.mpf(10) ** (-30)]
    ad2t_phi_chords = [j for j in J12 if abs(vals["Ad2T"][j] - phi) < mp.mpf(10) ** (-30)]
    ad2t_max_chords = [j for j in J12 if abs(vals["Ad2T"][j] - max_ad2t_val) < mp.mpf(10) ** (-30)]
    ad2t_golden_ok = (
        abs(min_ad2t_val - 1 / phi) < mp.mpf(10) ** (-36)
        and abs(max_ad2t_val - s_hi) < mp.mpf(10) ** (-36)
        and max(abs(vals["Ad2T"][j] - s_lo) for j in (2, 8, 12)) < mp.mpf(10) ** (-36)
        and ad2t_min_chords == [1, 9, 11]
        and ad2t_phi_chords == [3, 7, 13]
        and ad2t_max_chords == [4, 6, 14]
    )
    ranks = {k: sorted(J12, key=lambda j: vals[k][j]) for k in vals}
    return {
        "polys": {
            "Delta_triv": "t^2 - 3*t + 1",
            "tau_2Tp": "(t - 1)^2",
            "tau_2Tm": "(t + 1)^2",
            "tau_Ad2T": "t^3 - 1",
            "Delta_hyp": "t^2 - 4*t + 1",
            "tau_Adhyp": "(t - 1)*(t^2 - 5*t + 1)",
        },
        "ad2t_golden_ok": ad2t_golden_ok,
        "ad2t_min_chords": ad2t_min_chords,
        "ad2t_phi_chords": ad2t_phi_chords,
        "ad2t_max_chords": ad2t_max_chords,
        "rankings_min_to_max": ranks,
        "vals": {k: {str(j): mp.nstr(vals[k][j], 14) for j in J12} for k in vals},
    }


def main() -> int:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    ast_floats = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)))
    assert ast_floats == 0

    fibers = build_order30_fibers()
    mp.mp.dps = 50

    # ---------------- PART N1: Exact Ray-Singer Covariance, Cusp Slopes, & 2D Landscape ----------------
    # 1. Exact T, S, and 10-word SL(2, Z) unimodular scrambling invariance of F_RS_point
    tau0 = mp.mpc(mp.mpf(17) / 100, mp.mpf(163) / 100)
    a0, b0 = Fr(7, 30), Fr(11, 30)
    f_base = F_RS_point(a0, b0, tau0)
    # Apply 10 non-trivial SL(2, Z) words built from T: (tau->tau+1, (a,b)->(a, b-a)) and S: (tau->-1/tau, (a,b)->(-b, a))
    words = ("T", "S", "TS", "ST", "TST", "STT", "TSTS", "STST", "TTST", "STTS")
    max_sl2z_err = mp.mpf(0)
    for w_str in words:
        tc, ac, bc = tau0, a0, b0
        for ch in w_str:
            if ch == "T":
                tc, ac, bc = tc + 1, ac, (bc - ac) % 1
            else:
                tc, ac, bc = -1 / tc, (-bc) % 1, ac % 1
        max_sl2z_err = max(max_sl2z_err, abs(F_RS_point(ac, bc, tc) - f_base))

    # 2. Exact T-invariance, mirror-symmetry V(-conj(tau)) == V(tau), and S-breaking of single chord j=12
    #    plus exact non-vanishing across all 240 x 5 = 1,200 (5-part mark, SM-charge) pairs vs exact SL(2, Z) invariance of all-288 FUND sum
    v_j12_0 = chord_V_RS(fibers[12], SM15, tau0, dps=50)
    v_j12_T = chord_V_RS(fibers[12], SM15, tau0 + 1, dps=50)
    v_j12_M = chord_V_RS(fibers[12], SM15, -mp.conj(tau0), dps=50)
    v_j12_S = chord_V_RS(fibers[12], SM15, -1 / tau0, dps=50)
    single_T_err = abs(v_j12_0 - v_j12_T)
    single_M_err = abs(v_j12_0 - v_j12_M)
    single_S_break = abs(v_j12_0 - v_j12_S)

    # Check all 240 x 5 = 1,200 (5-part mark, SM-charge) pairs are strictly nonzero (no (0, 0) zero-mode)
    zero_mode_5part_count = 0
    for j in J12:
        for a, b in fibers[j]:
            for _, qf in SM15:
                if (qf * a) % 1 == 0 and (qf * b) % 1 == 0:
                    zero_mode_5part_count += 1
    assert zero_mode_5part_count == 0

    all288_pts = [pt for j in sorted(fibers) for pt in fibers[j]]
    v_288_0 = chord_V_RS(all288_pts, FUND1, tau0, dps=50)
    v_288_T = chord_V_RS(all288_pts, FUND1, tau0 + 1, dps=50)
    v_288_S = chord_V_RS(all288_pts, FUND1, -1 / tau0, dps=50)
    all288_TS_err = max(abs(v_288_0 - v_288_T), abs(v_288_0 - v_288_S))

    # Exact partition sum identity: sum_j |C_j| V_RS^{(j)} / 288 == V_RS^{(all-288)}
    part_sum = sum(len(fibers[j]) * chord_V_RS(fibers[j], FUND1, tau0, dps=50) for j in sorted(fibers)) / 288
    part_err = abs(part_sum - v_288_0)

    # 3. Exact rational Bernoulli cusp slopes C_j across all 12 chords for SM-15, UNW-5, FUND-1
    slopes_sm15 = {j: sum(nf * B2_frac(qf * Fr(j, 30)) for nf, qf in SM15) for j in J12}
    slopes_unw5 = {j: sum(nf * B2_frac(qf * Fr(j, 30)) for nf, qf in UNW5) for j in J12}
    slopes_fund = {j: sum(nf * B2_frac(qf * Fr(j, 30)) for nf, qf in FUND1) for j in J12}

    # Verify numerical cusp slope at y = 20 matches exact rational C_j for all 12 SM-15 chords to < 1e-6
    tau_cusp = mp.mpc(mp.mpf(13) / 100, mp.mpf(20))
    max_cusp_err = mp.mpf(0)
    for j in J12:
        num_sl = chord_V_RS(fibers[j], SM15, tau_cusp, dps=40, K=10) / (2 * mp.pi * 20)
        ex_sl = mp.mpf(slopes_sm15[j].numerator) / slopes_sm15[j].denominator
        max_cusp_err = max(max_cusp_err, abs(num_sl - ex_sl))

    sm15_pos = [j for j in J12 if slopes_sm15[j] > 0]
    sm15_neg = [j for j in J12 if slopes_sm15[j] < 0]
    unw5_pos = [j for j in J12 if slopes_unw5[j] > 0]
    unw5_neg = [j for j in J12 if slopes_unw5[j] < 0]
    fund_pos = [j for j in J12 if slopes_fund[j] > 0]
    fund_neg = [j for j in J12 if slopes_fund[j] < 0]

    # Exact average cusp slope of all-288 FUND sum:
    c_all288 = sum(len(fibers[j]) * B2_frac(Fr(j, 30)) for j in sorted(fibers)) / 288

    # 4. Full 2D Fundamental-Domain Minimization for all cusp-bounded chords:
    # (a) Fermionic SM-15 (+V_RS, cusp-bounded on j in {1, 2, 3})
    ferm_minima = {}
    for j in sm15_pos:
        bx, by, bv, loc = minimize_chord_2d(fibers[j], SM15, +1)
        ferm_minima[j] = {"x": mp.nstr(bx, 12), "y": mp.nstr(by, 12), "V": mp.nstr(bv, 14), "V_mp": bv, "loc": loc}
    ferm_rank = sorted(sm15_pos, key=lambda j: ferm_minima[j]["V_mp"])

    # (b) Bosonic SM-15 (-V_RS, cusp-bounded on all 9 chords j in {4, 6, 7, 8, 9, 11, 12, 13, 14})
    bos_minima = {}
    for j in sm15_neg:
        bx, by, bv, loc = minimize_chord_2d(fibers[j], SM15, -1)
        bos_minima[j] = {"x": mp.nstr(bx, 12), "y": mp.nstr(by, 12), "V": mp.nstr(bv, 14), "V_mp": bv, "loc": loc}
    bos_rank = sorted(sm15_neg, key=lambda j: bos_minima[j]["V_mp"])

    # Check if ANY chord spontaneously breaks mirror symmetry (loc == "strict_interior" or "unit_arc")
    any_mirror_break_ferm = any(ferm_minima[j]["loc"] in ("strict_interior", "unit_arc") for j in sm15_pos)
    any_mirror_break_bos = any(bos_minima[j]["loc"] in ("strict_interior", "unit_arc") for j in sm15_neg)

    # (c) All-288 FUND sum at omega_+ and i
    mp.mp.dps = 50
    v288_om = chord_V_RS(all288_pts, FUND1, mp.mpc(mp.mpf(1) / 2, mp.sqrt(3) / 2), dps=50)
    v288_i = chord_V_RS(all288_pts, FUND1, mp.mpc(0, 1), dps=50)

    # ---------------- PART N2: Exact m004 Twisted Reidemeister Torsion ----------------
    m004_res = compute_m004_twisted_torsions()

    # ---------------- PART N3: 5 Internal Planted Fault Controls (PF1..PF5) ----------------
    mp.mp.dps = 50
    # Exact composite-level sum rule: prod_{d|30} d^{mu(30/d)} = 1 => V_{RS}^{(all-288, q=1)}(tau) == 0 identically!
    mobius_norm_30 = Fr(30 * 2 * 3 * 5, 15 * 10 * 6 * 1)
    all288_zero_ok = (
        mobius_norm_30 == 1
        and abs(v_288_0) < mp.mpf(10) ** (-48)
        and abs(v288_om) < mp.mpf(10) ** (-48)
        and abs(v288_i) < mp.mpf(10) ** (-48)
    )

    # PF1: Corrupt (1/2 - a, 1/2 - b) -> (a, b) breaks T-covariance (tau -> tau + 1, b -> b - a) by O(1)
    def F_RS_bad_char(a: Fr, b: Fr, tau: mp.mpc):
        am = mp.mpf(a.numerator) / a.denominator
        bm = mp.mpf(b.numerator) / b.denominator
        return -2 * mp.log(abs(th_char(am, bm, tau) / eta_fn(tau)))
    pf1_err = abs(F_RS_bad_char(a0, b0, tau0) - F_RS_bad_char(a0, (b0 - a0) % 1, tau0 + 1))
    pf1_ok = (pf1_err > mp.mpf(1) / 100)

    # PF2: Drop eta(tau) breaks S-invariance by |tau| factor
    val_no_eta0 = -2 * mp.log(abs(th_char(mp.mpf(1) / 2 - mp.mpf(7) / 30, mp.mpf(1) / 2 - mp.mpf(11) / 30, tau0)))
    val_no_etaS = -2 * mp.log(abs(th_char(mp.mpf(1) / 2 - mp.mpf(19) / 30, mp.mpf(1) / 2 - mp.mpf(7) / 30, -1 / tau0)))
    pf2_ok = (abs(val_no_eta0 - val_no_etaS) > mp.mpf(1) / 10)

    # PF3: Non-5-part pair (0, 1/6) under lepton e charge (q = 6) hits exact zero mode theta_{1/2, 1/2}(0, tau) == 0
    th_zero = abs(th_char(mp.mpf(1) / 2, mp.mpf(1) / 2, tau0))
    pf3_ok = (th_zero < mp.mpf(10) ** (-45))

    # PF4: False C_4 Galois invariance of C_j fails cleanly (C_12 = -7/10 != C_6 = -3/10)
    pf4_ok = (slopes_sm15[12] == Fr(-7, 10) and slopes_sm15[6] == Fr(-3, 10) and slopes_sm15[12] != slopes_sm15[6])

    # PF5: False m004 Riley sign (w = (1 + i sqrt(3))/2 instead of (-1 + i sqrt(3))/2) breaks X W == W Y
    w_bad = (1 + sp.I * sp.sqrt(3)) / 2
    Xb = sp.Matrix([[1, 1], [0, 1]])
    Yb = sp.Matrix([[1, 0], [-w_bad, 1]])
    Wb = Yb * Xb.inv() * Yb.inv() * Xb
    pf5_ok = (sp.simplify(Xb * Wb - Wb * Yb) != sp.zeros(2, 2))

    pf_passed = sum(1 for x in (pf1_ok, pf2_ok, pf3_ok, pf4_ok, pf5_ok) if x)

    all_ok = (
        max_sl2z_err < mp.mpf(10) ** (-44)
        and single_T_err < mp.mpf(10) ** (-44)
        and single_M_err < mp.mpf(10) ** (-44)
        and single_S_break > mp.mpf(1) / 10
        and zero_mode_5part_count == 0
        and all288_TS_err < mp.mpf(10) ** (-44)
        and all288_zero_ok
        and part_err < mp.mpf(10) ** (-44)
        and max_cusp_err < mp.mpf(10) ** (-6)
        and sm15_pos == [1, 2, 3]
        and unw5_pos == [1, 2, 14]
        and fund_pos == [1, 2, 3, 4, 6]
        and slopes_sm15[12] == Fr(-7, 10)
        and slopes_unw5[12] == Fr(-31, 150)
        and m004_res["ad2t_golden_ok"]
        and pf_passed == 5
    )

    # Save zero-JSON-float results
    out_data = {
        "card": "A2-NATIVE-SPECTRAL-CHORD-ACTION",
        "seat_code": "fam3-v1-high-03",
        "ast_floats": ast_floats,
        "N1_ray_singer": {
            "sl2z_10word_lt_1e44": bool(max_sl2z_err < mp.mpf(10) ** (-44)),
            "single_T_lt_1e44": bool(single_T_err < mp.mpf(10) ** (-44)),
            "single_mirror_lt_1e44": bool(single_M_err < mp.mpf(10) ** (-44)),
            "single_S_breaks": bool(single_S_break > mp.mpf(1) / 10),
            "zero_mode_5part_count": zero_mode_5part_count,
            "all288_TS_lt_1e44": bool(all288_TS_err < mp.mpf(10) ** (-44)),
            "all288_composite_zero_lt_1e48": all288_zero_ok,
            "part_sum_lt_1e44": bool(part_err < mp.mpf(10) ** (-44)),
            "cusp_y20_lt_1e6": bool(max_cusp_err < mp.mpf(10) ** (-6)),
            "c_all288_fund": str(c_all288),
            "v288_omega_lt_1e48": bool(abs(v288_om) < mp.mpf(10) ** (-48)),
            "v288_i_lt_1e48": bool(abs(v288_i) < mp.mpf(10) ** (-48)),
            "slopes_sm15": {str(j): str(slopes_sm15[j]) for j in J12},
            "slopes_unw5": {str(j): str(slopes_unw5[j]) for j in J12},
            "slopes_fund": {str(j): str(slopes_fund[j]) for j in J12},
            "ferm_sm15_pos_rank": ferm_rank,
            "ferm_sm15_minima": {str(j): {k: v for k, v in ferm_minima[j].items() if k != "V_mp"} for j in sm15_pos},
            "bos_sm15_neg_rank": bos_rank,
            "bos_sm15_minima": {str(j): {k: v for k, v in bos_minima[j].items() if k != "V_mp"} for j in sm15_neg},
            "any_mirror_break_ferm": any_mirror_break_ferm,
            "any_mirror_break_bos": any_mirror_break_bos,
        },
        "N2_m004_torsion": m004_res,
        "pf_passed": pf_passed,
        "all_ok": all_ok,
    }
    out_path = pathlib.Path(__file__).with_name("a2_native_spectral_chord_action_results.json")
    out_path.write_text(json.dumps(out_data, indent=1, sort_keys=True) + "\n", encoding="utf-8")

    # Platform-invariant DECISIVE lines (exact integers, booleans, rationals, rankings!)
    print(f"DECISIVE: N1_RS_SLOPES sm15_pos={sm15_pos} unw5_pos={unw5_pos} fund_pos={fund_pos} C12_sm15={slopes_sm15[12]} C6_sm15={slopes_sm15[6]} C12_unw5={slopes_unw5[12]} all288_zero={all288_zero_ok} sl2z_ok={max_sl2z_err < mp.mpf(10)**(-44)} part_ok={part_err < mp.mpf(10)**(-44)}")
    print(f"DECISIVE: N1_RS_MINIMA ferm_rank={ferm_rank} ferm_locs={[ferm_minima[j]['loc'] for j in ferm_rank]} bos_rank={bos_rank} bos_locs={[bos_minima[j]['loc'] for j in bos_rank]} mirror_break=({any_mirror_break_ferm},{any_mirror_break_bos})")
    print(f"DECISIVE: N2_M004_TORSION ad2t_4shells={m004_res['ad2t_golden_ok']} min_triv={m004_res['rankings_min_to_max']['triv'][0]} min_2Tp={m004_res['rankings_min_to_max']['2Tp'][0]} min_2Tm={m004_res['rankings_min_to_max']['2Tm'][0]} min_hyp={m004_res['rankings_min_to_max']['hyp'][0]} min_Adhyp={m004_res['rankings_min_to_max']['Adhyp'][0]} min_Ad2T={m004_res['ad2t_min_chords']}")
    print(f"DECISIVE: SUMMARY all_ok={all_ok} pf={pf_passed}/5 ast_floats={ast_floats}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
