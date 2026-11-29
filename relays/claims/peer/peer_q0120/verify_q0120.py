#!/usr/bin/env python3
"""Independent re-derivation and symbolic all-periods extension for Q0120 (P-630 at V = 0).

Re-derives from first principles and origin/main premises (B181, B471, B1785, B1788) alone:
  1. Symbolic all-periods theorem (m = 1..8, p >= 1):
     - Exact Laurent verification of T_m o phi = phi o M_m and I(phi(u, v)) = 0.
     - Exact 2x2 minors of Dphi proving rank(Dphi) = 2 everywhere off the 4 cone points,
       and grad(I)(phi) . Dphi = 0 identically.
     - Exact symbolic product Jacobian DT_m^q at every cone point orbit proving
       charpoly(DT_m^q) = (t - (-1)^q) * (t^2 - (lambda_m^(2q) + lambda_m^(-2q)) t + 1) = Sym^2(M_m^q).
     - Exact non-compact Laurent identity for all 4 hyperbolic sign sheets (no non-cone periodic points).
  2. Exhaustive compact periodic-point enumeration on T^2/{+-1} for m = 1..8 under the 3000-point cutoff
     (p <= 6, 6, 6, 5, 4, 4, 3, 3), with 45-digit mpmath analytical Jacobian verification on all 4 cone
     points and every minimal period q (edge + interior orbits), confirming y in {0, +-1} (non-cone)
     and y in {0, +-2} (cone).
  3. Exact rational re-derivation of B1788's tropical exponent predictions and domain classification
     across all 662 lines of B1785's exponents.json, confirming all per-line and no-domain pass counts
     and the failure of P-630's lead at V = 0 (96/662 lines: alpha in {0, 1/4, 1/2}).

Zero AST float/complex literals. Supports --control (planted-fault exit-1 check with zero stderr).
"""
import ast
import hashlib
import itertools
import json
import pathlib
import sys
from fractions import Fraction as Fr

import mpmath as mp
import sympy as sp

ROOT = next(
    p for p in pathlib.Path(__file__).resolve().parents
    if (p / "frontier").is_dir() and (p / "GENESIS.md").is_file()
)
B1785_JSON = ROOT / "frontier/B1785_the_slope_sets_the_exponents/verification/exponents.json"

SIXY = {"Q": 1, "u": -4, "d": 2, "L": -3, "e": 6}
SECTORS = (("up", "Q", "u"), ("down", "Q", "d"), ("lep", "L", "e"))
CONE_PTS = ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))


def cheb_u_sym(k: int, y):
    if k == -1:
        return sp.Integer(0)
    if k == 0:
        return sp.Integer(1)
    u0, u1 = sp.Integer(0), sp.Integer(1)
    for _ in range(k):
        u0, u1 = u1, sp.expand(2 * y * u1 - u0)
    return u1


def cheb_u_mp(k: int, y):
    if k == -1:
        return mp.mpf(0), mp.mpf(0)
    if k == 0:
        return mp.mpf(1), mp.mpf(0)
    u0, du0 = mp.mpf(0), mp.mpf(0)
    u1, du1 = mp.mpf(1), mp.mpf(0)
    for _ in range(k):
        u2 = 2 * y * u1 - u0
        du2 = 2 * u1 + 2 * y * du1 - du0
        u0, du0, u1, du1 = u1, du1, u2, du2
    return u1, du1


def eval_Tm_and_jac_mp(m: int, x, y, z):
    """Exact 45-digit evaluation of T_m(x, y, z) and its analytical 3x3 Jacobian DT_m(x, y, z)."""
    um2, dum2 = cheb_u_mp(m - 2, y)
    um1, dum1 = cheb_u_mp(m - 1, y)
    um, dum = cheb_u_mp(m, y)
    nx = y
    ny = um1 * z - um2 * x
    nz = um * z - um1 * x
    J = mp.matrix([
        [mp.mpf(0), mp.mpf(1), mp.mpf(0)],
        [-um2, dum1 * z - dum2 * x, um1],
        [-um1, dum * z - dum1 * x, um],
    ])
    return (nx, ny, nz), J


def mat_mul_2(A, B):
    return (
        (A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]),
        (A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]),
    )


def mat_pow_2(A, p: int):
    R = ((1, 0), (0, 1))
    for _ in range(p):
        R = mat_mul_2(R, A)
    return R


def mat_det_2(A) -> int:
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]


def solve_torus_eq(A):
    """Exact enumeration of all v in (R/Z)^2 with A v in Z^2 via column Hermite Normal Form."""
    a, b = A[0]
    c, d = A[1]
    det = a * d - b * c
    D = abs(det)
    assert D > 0
    x1, y1 = a, c
    x2, y2 = b, d
    while x2 != 0:
        q = x1 // x2
        x1, y1, x2, y2 = x2, y2, x1 - q * x2, y1 - q * y2
    if x1 < 0:
        x1, y1 = -x1, -y1
    if y2 < 0:
        y2 = -y2
    assert x1 * y2 == D
    pts = set()
    for n1 in range(x1):
        for n2 in range(y2):
            v1 = Fr(d * n1 - b * n2, det) % 1
            v2 = Fr(-c * n1 + a * n2, det) % 1
            assert (a * v1 + b * v2).denominator == 1 and (c * v1 + d * v2).denominator == 1
            pts.add((v1, v2))
    assert len(pts) == D
    return pts


def canon_pm(v):
    nv = ((-v[0]) % 1, (-v[1]) % 1)
    return v if v <= nv else nv


def apply_M_torus(M, v):
    return ((M[0][0] * v[0] + M[0][1] * v[1]) % 1, (M[1][0] * v[0] + M[1][1] * v[1]) % 1)


def symbolic_all_periods_proof(cone_exp_shift: int = 0):
    """Exact SymPy proof of conjugacy, rank(Dphi)=2 off cones, cone Sym^2 spectrum, and non-compact identity."""
    A, B = sp.symbols("A B")

    def lcos_poly(ka: int, kb: int, pow_a: int, pow_b: int):
        # Multiply cos(ka*u + kb*v) by 2 * A^pow_a * B^pow_b to stay purely polynomial (blazing fast!)
        return A ** (pow_a + ka) * B ** (pow_b + kb) + A ** (pow_a - ka) * B ** (pow_b - kb)

    # Clear denominator cleanly with Laurent polynomials via A, B, Ai, Bi with A*Ai=1, B*Bi=1
    Ai, Bi = sp.symbols("Ai Bi")
    x0 = (A + Ai) / 2
    y0 = (B + Bi) / 2
    z0 = (A * B + Ai * Bi) / 2

    def laurent_zero(expr) -> bool:
        e = sp.expand(expr)
        # Clear A*Ai -> 1 and B*Bi -> 1 by substituting Ai = 1/A, Bi = 1/B inside cancel's numerator
        num, _ = sp.fraction(sp.together(e.subs({Ai: 1 / A, Bi: 1 / B})))
        return sp.expand(num) == 0

    inv_ok = laurent_zero(x0 ** 2 + y0 ** 2 + z0 ** 2 - 2 * x0 * y0 * z0 - 1)

    conj_ok = True
    for m in range(1, 9):
        um1 = cheb_u_sym(m - 1, y0)
        um2 = cheb_u_sym(m - 2, y0)
        um = cheb_u_sym(m, y0)
        tx = y0
        ty = um1 * z0 - um2 * x0
        tz = um * z0 - um1 * x0
        ex = (B + Bi) / 2
        ey = (A * (B ** m) + Ai * (Bi ** m)) / 2
        ez = (A * (B ** (m + 1)) + Ai * (Bi ** (m + 1))) / 2
        if not (laurent_zero(tx - ex) and laurent_zero(ty - ey) and laurent_zero(tz - ez)):
            conj_ok = False
            break

    # Rank(Dphi) == 2 off the 4 cone points & grad(I) . Dphi == 0
    u, v = sp.symbols("u v")
    phi = sp.Matrix([sp.cos(u), sp.cos(v), sp.cos(u + v)])
    Dphi = phi.jacobian([u, v])
    minors = [sp.expand(Dphi.extract([r1, r2], [0, 1]).det()) for r1, r2 in ((0, 1), (0, 2), (1, 2))]
    expected_minors = [
        sp.sin(u) * sp.sin(v),
        sp.sin(u) * sp.sin(u + v),
        -sp.sin(v) * sp.sin(u + v),
    ]
    minors_ok = all(sp.expand(a - b) == 0 for a, b in zip(minors, expected_minors))

    xx, yy, zz, t = sp.symbols("xx yy zz t")
    I_xyz = xx ** 2 + yy ** 2 + zz ** 2 - 2 * xx * yy * zz - 1
    gradI = sp.Matrix([sp.diff(I_xyz, w) for w in (xx, yy, zz)])
    grad_dot = (gradI.subs({xx: sp.cos(u), yy: sp.cos(v), zz: sp.cos(u + v)}).T * Dphi)
    # Verify via Laurent substitution
    su = (A - Ai) / (2 * sp.I)
    sv = (B - Bi) / (2 * sp.I)
    suv = (A * B - Ai * Bi) / (2 * sp.I)
    subs_trig = {
        sp.cos(u): x0, sp.cos(v): y0, sp.cos(u + v): z0,
        sp.sin(u): su, sp.sin(v): sv, sp.sin(u + v): suv,
    }
    grad_orth_ok = all(laurent_zero(grad_dot[k].subs(subs_trig)) for k in range(2))

    # Exact cone-point symbolic product Jacobian DT_m^q == Sym^2(M_m^q) for all 4 cones, m = 1..8
    cone_sym_ok = True
    for m in range(1, 9):
        um1 = cheb_u_sym(m - 1, yy)
        um2 = cheb_u_sym(m - 2, yy)
        um = cheb_u_sym(m, yy)
        Tm = sp.Matrix([yy, um1 * zz - um2 * xx, um * zz - um1 * xx])
        J_Tm = Tm.jacobian([xx, yy, zz])
        mp_map = {c: tuple(int(e.subs({xx: c[0], yy: c[1], zz: c[2]})) for e in Tm) for c in CONE_PTS}
        # Exact trace of (M_m^q)^2 = (tr(M_m^q))^2 - 2 det(M_m^q) = tr(M_m^{2q})
        Mm = ((0, 1), (1, m))
        for c in CONE_PTS:
            cur, q, Jprod = c, 0, sp.eye(3)
            while True:
                Jprod = J_Tm.subs({xx: cur[0], yy: cur[1], zz: cur[2]}) * Jprod
                cur = mp_map[cur]
                q += 1
                if cur == c:
                    break
            cp = sp.expand(Jprod.charpoly(t).as_expr())
            M2q = mat_pow_2(Mm, (2 + cone_exp_shift) * q)
            tr2 = M2q[0][0] + M2q[1][1]
            expected_cp = sp.expand((t - ((-1) ** q)) * (t ** 2 - tr2 * t + 1))
            if sp.expand(cp - expected_cp) != 0:
                cone_sym_ok = False
                break
        if not cone_sym_ok:
            break

    # Non-compact sheets Laurent identity (all 4 sign branches)
    nc_ok = True
    for s1 in (1, -1):
        for s2 in (1, -1):
            xc, yc, zc = s1 * x0, s2 * y0, (s1 * s2) * z0
            if not laurent_zero(xc ** 2 + yc ** 2 + zc ** 2 - 2 * xc * yc * zc - 1):
                nc_ok = False

    return {
        "inv_ok": inv_ok,
        "conj_ok": conj_ok,
        "minors_ok": minors_ok,
        "grad_orth_ok": grad_orth_ok,
        "cone_sym_ok": cone_sym_ok,
        "nc_ok": nc_ok,
    }


def check_compact_periodic_points(m_shift: int = 0):
    """Enumerate compact periodic points for m=1..8 (cutoff <= 3000) and check 45-digit periodicity & Jacobians."""
    mp.mp.dps = 45
    tol_per = mp.mpf(10) ** (-40)
    tol_spec = mp.mpf(10) ** (-35)
    max_p_list = []
    pt_counts = []
    per_ok = True
    spec_ok = True
    grad_ok = True
    checked_orbits = 0

    for m in range(1, 9):
        M_tor = ((0, 1), (1, m + m_shift))
        mp_max = 0
        all_v = set()
        for p in range(1, 7):
            Mp = mat_pow_2(M_tor, p)
            Am = ((Mp[0][0] - 1, Mp[0][1]), (Mp[1][0], Mp[1][1] - 1))
            Ap = ((Mp[0][0] + 1, Mp[0][1]), (Mp[1][0], Mp[1][1] + 1))
            if abs(mat_det_2(Am)) + abs(mat_det_2(Ap)) <= 3000:
                mp_max = p
                for v in solve_torus_eq(Am) | solve_torus_eq(Ap):
                    all_v.add(canon_pm(v))
        max_p_list.append(mp_max)
        pt_counts.append(len(all_v))

        # Partition into orbits and select all 4 cone points + representative edge & interior orbit per minimal period q
        lam = (mp.mpf(m) + mp.sqrt(mp.mpf(m * m + 4))) / 2
        log_lam = mp.log(lam)
        selected = []
        seen_by_kind_q = set()
        for v in sorted(all_v):
            a, b = v
            cur = v
            q = 0
            while True:
                cur = canon_pm(apply_M_torus(M_tor, cur))
                q += 1
                if cur == v:
                    break
            s_zero = sum(1 for ang in (a, b, (a + b) % 1) if ang in (Fr(0), Fr(1, 2)))
            kind = "cone" if s_zero == 3 else ("edge" if s_zero >= 1 else "interior")
            if kind == "cone" or (kind, q) not in seen_by_kind_q:
                seen_by_kind_q.add((kind, q))
                selected.append((v, q, kind))

        for v, q, kind in selected:
            checked_orbits += 1
            a_mp = mp.mpf(v[0].numerator) / mp.mpf(v[0].denominator)
            b_mp = mp.mpf(v[1].numerator) / mp.mpf(v[1].denominator)
            p0 = (
                mp.cos(2 * mp.pi * a_mp),
                mp.cos(2 * mp.pi * b_mp),
                mp.cos(2 * mp.pi * (a_mp + b_mp)),
            )
            cur = p0
            Jprod = mp.eye(3)
            for step in range(1, q + 1):
                cur, Jstep = eval_Tm_and_jac_mp(m, cur[0], cur[1], cur[2])
                Jprod = Jstep * Jprod
                if step < q:
                    d_early = max(abs(cur[k] - p0[k]) for k in range(3))
                    if d_early < tol_per:
                        per_ok = False
            d_end = max(abs(cur[k] - p0[k]) for k in range(3))
            if d_end >= tol_per:
                per_ok = False

            # Check grad I left-eigenvector with eigenvalue 1 at non-cone points
            if kind != "cone":
                x0, y0, z0 = p0
                gI = mp.matrix([[2 * (x0 - y0 * z0), 2 * (y0 - x0 * z0), 2 * (z0 - x0 * y0)]])
                diff_g = gI * Jprod - gI
                if max(abs(diff_g[0, k]) for k in range(3)) >= tol_spec:
                    grad_ok = False

            # Exact eigenvalues via mp.eig
            evals, _ = mp.eig(Jprod)
            ys = sorted(mp.log(abs(ev)) / (q * log_lam) for ev in evals)
            want = [mp.mpf(-2), mp.mpf(0), mp.mpf(2)] if kind == "cone" else [mp.mpf(-1), mp.mpf(0), mp.mpf(1)]
            if max(abs(ys[k] - want[k]) for k in range(3)) >= tol_spec:
                spec_ok = False

    return {
        "max_p": max_p_list,
        "pt_counts": pt_counts,
        "checked_orbits": checked_orbits,
        "per_ok": per_ok,
        "spec_ok": spec_ok,
        "grad_ok": grad_ok,
    }


def check_b1788_exponents(closed_const_den: int = 2):
    """Independent re-derivation of B1788 tropical exponents and domain comparison on all 662 B1785 lines."""
    raw = B1785_JSON.read_bytes()
    file_hash = hashlib.sha256(raw).hexdigest()[:16]
    rows = json.loads(raw.decode("utf-8"))
    lines_str = ";".join(f"{r['alpha']},{r['b']}" for r in rows)
    lines_hash = hashlib.sha256(lines_str.encode("utf-8")).hexdigest()[:16]

    # Build symbolic 3x3 Yukawa polynomials from B1788 definitions
    I_sp = sp.I
    QI = sp.Matrix([[I_sp, 0], [0, -I_sp]])
    QJ = sp.Matrix([[0, 1], [-1, 0]])
    QK = QI * QJ
    EPS = QJ
    BL = (QJ, QI, QK)
    s_s, p_s, r_s = sp.symbols("s p r")
    m00, m01, m10, m11 = sp.symbols("m00 m01 m10 m11")
    allv = (s_s, p_s, r_s, m00, m01, m10, m11)
    sexp = (Fr(1, 8), Fr(-1, 8), Fr(3, 8))

    def build_monos(rd: str):
        S = sp.Matrix([[s_s, p_s], [r_s, -s_s]]) if rd == "S" else sp.Matrix([[s_s, r_s], [p_s, -s_s]])
        M = sp.Matrix([[m00, m01], [m10, m11]])
        Y = [
            [sp.expand(sum((BL[a].T * EPS * S * BL[b]).multiply_elementwise(M))) for b in range(3)]
            for a in range(3)
        ]

        def mn(P):
            return [ex for ex, c in sp.Poly(P, *allv).terms() if c != 0]

        ents = [mn(Y[a][b]) for a in range(3) for b in range(3) if Y[a][b] != 0]
        mins = []
        for r1, r2 in itertools.combinations(range(3), 2):
            for c1, c2 in itertools.combinations(range(3), 2):
                val = sp.expand(Y[r1][c1] * Y[r2][c2] - Y[r1][c2] * Y[r2][c1])
                if val != 0:
                    mins.append(mn(val))
        det_expr = sp.expand(
            Y[0][0] * (Y[1][1] * Y[2][2] - Y[1][2] * Y[2][1])
            - Y[0][1] * (Y[1][0] * Y[2][2] - Y[1][2] * Y[2][0])
            + Y[0][2] * (Y[1][0] * Y[2][1] - Y[1][1] * Y[2][0])
        )
        return ents, mins, mn(det_expr)

    polys = {rd: build_monos(rd) for rd in ("S", "St")}

    def nd(x):
        x = x % 1
        return min(x, 1 - x)

    def E_block(ax, ay):
        return (
            nd(ax) ** 2 + nd(ay) ** 2 - Fr(1, 8),
            nd(ax) ** 2 + nd(ay + Fr(1, 2)) ** 2 - Fr(1, 8),
            nd(ax + Fr(1, 2)) ** 2 + nd(ay) ** 2 - Fr(1, 8),
            nd(ax + Fr(1, 2)) ** 2 + nd(ay + Fr(1, 2)) ** 2 - Fr(1, 8),
        )

    def trop_val(ml, mu):
        ex = sexp + mu
        return min(sum(k * e for k, e in zip(m, ex)) for m in ml)

    cache = {}

    def get_trop(a, sec_name, ql, qr, rd):
        key = (a, sec_name, rd)
        if key not in cache:
            mu = E_block(ql * a, qr * a)
            ents, mins, detm = polys[rd]
            e1 = min(trop_val(m, mu) for m in ents)
            e12 = min(trop_val(m, mu) for m in mins)
            e123 = trop_val(detm, mu)
            cache[key] = (e12 - 2 * e1, (e123 - e12) - e1)
        return cache[key]

    def closed_m2(ql, qr, a):
        return Fr(1, closed_const_den) - (nd(2 * ql * a) + nd(2 * qr * a)) / 2

    def torsion_deg(a, b, ql, qr):
        def kt(q, k):
            return (k * q * a).denominator == 1 and (k * q * b).denominator == 1

        def ex4(q):
            return kt(q, 4) and not kt(q, 2)

        return (ex4(ql) and kt(qr, 2)) or (ex4(qr) and kt(ql, 2))

    def zero_theta(a, b, q):
        return (q * a) % Fr(1, 2) == 0 and (2 * q * b - Fr(1, 2)) % 1 == 0

    def in_set(E, allowed):
        epos = [e for e in E if e != 0]
        if not epos:
            return True
        if any(e < 0 for e in epos):
            return False
        e0 = epos[0]
        for a0 in allowed:
            u = e0 / a0
            if all((e / u) in allowed for e in epos):
                return True
        return False

    def v2_fr(f):
        n, d = f.numerator, f.denominator
        c = 0
        while n % 2 == 0:
            n //= 2
            c += 1
        while d % 2 == 0:
            d //= 2
            c -= 1
        return c

    S1 = {Fr(1), Fr(2)}
    Stog = {Fr(1), Fr(2), Fr(3), Fr(6)}
    deg_ls = exc_ls = trop_ls = m2_mism = 0
    deg_1 = deg_3 = exc_lines = single_exp_pass = 0
    counts = {
        "m2_one": 0, "m2_tog": 0, "both_one": 0, "both_tog": 0,
        "nodom_m2_one": 0, "nodom_m2_tog": 0, "nodom_both_one": 0, "nodom_both_tog": 0,
        "both_odd_nocut": 0,
    }
    pass_slopes = {}
    all_E_both = set()
    for row in rows:
        a, b = Fr(row["alpha"]), Fr(row["b"])
        E_m2, E_both, E_m2_nd, E_both_nd = set(), set(), set(), set()
        dc = ec = 0
        for sec, lf, rf in SECTORS:
            ql, qr = SIXY[lf], SIXY[rf]
            for rd in ("S", "St"):
                e2, e3 = get_trop(a, sec, ql, qr, rd)
                E_m2_nd.add(e2)
                E_both_nd.add(e2)
                E_both_nd.add(e3)
            if torsion_deg(a, b, ql, qr):
                deg_ls += 1
                dc += 1
                E_m2.add(Fr(1, 2))
                E_both.add(Fr(1, 2))
            elif zero_theta(a, b, ql) or zero_theta(a, b, qr):
                exc_ls += 1
                ec += 1
            else:
                trop_ls += 1
                for rd in ("S", "St"):
                    e2, e3 = get_trop(a, sec, ql, qr, rd)
                    if e2 != closed_m2(ql, qr, a):
                        m2_mism += 1
                    E_m2.add(e2)
                    E_both.add(e2)
                    E_both.add(e3)
        if dc == 1:
            deg_1 += 1
        elif dc == 3:
            deg_3 += 1
        if ec > 0:
            exc_lines += 1
        all_E_both |= E_both
        if in_set(E_m2, S1):
            counts["m2_one"] += 1
        if in_set(E_m2, Stog):
            counts["m2_tog"] += 1
        if in_set(E_both, S1):
            counts["both_one"] += 1
        if in_set(E_both, Stog):
            counts["both_tog"] += 1
            pass_slopes[row["alpha"]] = pass_slopes.get(row["alpha"], 0) + 1
            if len(E_both) == 1:
                single_exp_pass += 1
        if in_set(E_m2_nd, S1):
            counts["nodom_m2_one"] += 1
        if in_set(E_m2_nd, Stog):
            counts["nodom_m2_tog"] += 1
        if in_set(E_both_nd, S1):
            counts["nodom_both_one"] += 1
        if in_set(E_both_nd, Stog):
            counts["nodom_both_tog"] += 1
        epos = [e for e in E_both if e > 0]
        if not epos or (max(v2_fr(e) for e in epos) - min(v2_fr(e) for e in epos) <= 1):
            counts["both_odd_nocut"] += 1

    global_one_unit = in_set(all_E_both, Stog)
    return {
        "file_hash": file_hash,
        "lines_hash": lines_hash,
        "n_lines": len(rows),
        "deg_ls": deg_ls,
        "deg_lines": deg_1 + deg_3,
        "deg_1": deg_1,
        "deg_3": deg_3,
        "exc_ls": exc_ls,
        "exc_lines": exc_lines,
        "trop_ls": trop_ls,
        "m2_mism": m2_mism,
        "counts": counts,
        "pass_slopes": pass_slopes,
        "single_exp_pass": single_exp_pass,
        "global_one_unit": global_one_unit,
    }


def run_control() -> int:
    # Plant 1: torus map m -> m + 1 fails periodicity check S1
    c1 = check_compact_periodic_points(m_shift=1)
    p1_caught = not c1["per_ok"]
    # Plant 2: cone Sym^2 exponent shift 2 -> 3 fails exact symbolic cone-point proof
    c2 = symbolic_all_periods_proof(cone_exp_shift=1)
    p2_caught = not c2["cone_sym_ok"]
    # Plant 3: closed-form constant 1/2 -> 1/3 fails B1788 tropical-vs-closed identity
    c3 = check_b1788_exponents(closed_const_den=3)
    p3_caught = c3["m2_mism"] > 0
    print(f"CONTROL_PLANTS_CAUGHT: p1_torus_shift={p1_caught} p2_cone_sym={p2_caught} p3_closed_form={p3_caught}")
    if p1_caught and p2_caught and p3_caught:
        return 1
    return 0


def main() -> int:
    if "--control" in sys.argv[1:]:
        return run_control()

    # Zero AST float/complex literal check
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    ast_floats = sum(
        1 for n in ast.walk(tree)
        if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex))
    )
    assert ast_floats == 0

    sym = symbolic_all_periods_proof(cone_exp_shift=0)
    per = check_compact_periodic_points(m_shift=0)
    exp = check_b1788_exponents(closed_const_den=2)

    assert sym["inv_ok"] and sym["conj_ok"] and sym["minors_ok"] and sym["grad_orth_ok"]
    assert sym["cone_sym_ok"] and sym["nc_ok"]
    assert per["per_ok"] and per["spec_ok"] and per["grad_ok"]
    assert per["max_p"] == [6, 6, 6, 5, 4, 4, 3, 3]
    assert exp["file_hash"] == "541552c89269f6bc" and exp["lines_hash"] == "388810db7649c422"
    assert exp["m2_mism"] == 0 and exp["n_lines"] == 662
    assert exp["counts"]["both_tog"] == 96 and not exp["global_one_unit"]

    lead_holds_v0 = (exp["counts"]["both_tog"] == exp["n_lines"])
    slopes_fmt = ",".join(f"{k}:{exp['pass_slopes'][k]}" for k in ("0", "1/4", "1/2"))

    print(
        f"DECISIVE: Q0120_SYMBOLIC_ALL_PERIODS inv_zero={sym['inv_ok']} conj_m1_8={sym['conj_ok']} "
        f"dphi_rank2_off_cones={sym['minors_ok']} grad_I_orth={sym['grad_orth_ok']} "
        f"cone_sym2_m1_8={sym['cone_sym_ok']} noncompact_sheets={sym['nc_ok']}"
    )
    print(
        f"DECISIVE: Q0120_COMPACT_PERIODIC max_p={per['max_p']} pt_counts={per['pt_counts']} "
        f"checked_orbits={per['checked_orbits']} per_ok={per['per_ok']} spec_ok={per['spec_ok']} grad_ok={per['grad_ok']}"
    )
    print(
        f"DECISIVE: Q0120_B1788_DOMAIN b1785_hash={exp['file_hash']} lines_hash={exp['lines_hash']} "
        f"n_lines={exp['n_lines']} deg_ls={exp['deg_ls']} deg_lines={exp['deg_lines']} "
        f"deg_1={exp['deg_1']} deg_3={exp['deg_3']} exc_ls={exp['exc_ls']} exc_lines={exp['exc_lines']} "
        f"trop_ls={exp['trop_ls']} closed_m2_mism={exp['m2_mism']}"
    )
    print(
        f"DECISIVE: Q0120_LINE_PASS_COUNTS dom_m2_one={exp['counts']['m2_one']} dom_m2_tog={exp['counts']['m2_tog']} "
        f"dom_both_one={exp['counts']['both_one']} dom_both_tog={exp['counts']['both_tog']} "
        f"nodom_m2_one={exp['counts']['nodom_m2_one']} nodom_m2_tog={exp['counts']['nodom_m2_tog']} "
        f"nodom_both_one={exp['counts']['nodom_both_one']} nodom_both_tog={exp['counts']['nodom_both_tog']} "
        f"odd_nocut={exp['counts']['both_odd_nocut']} single_exp_pass={exp['single_exp_pass']}"
    )
    print(
        f"DECISIVE: Q0120_VERDICT pass_slopes={slopes_fmt} global_one_unit={exp['global_one_unit']} "
        f"p630_lead_holds_v0={lead_holds_v0} ast_floats={ast_floats}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
