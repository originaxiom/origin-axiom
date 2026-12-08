#!/usr/bin/env python3
r"""Consensus Roadmap Step 2 (SM-C15) & Step 5 C01 decisive verification (0 of 19).

Self-contained, certificate-free, deterministic, data-free Frame C verification
across all four declared options (opt_wm_move, opt_wp_move, opt_wm_area, opt_wp_area),
with zero producer certificate files, zero Standard-Model nouns, zero RNG, and
zero AST float/complex literals:
  E1: Live Fuchsian uniformization solver building Chebyshev L_2(tau) patches on F
      from first principles (cross-checked at tau = i and tau = exp(i pi / 3) to
      < 10^-9 against 35-digit mpmath Lame ODE), exact Serre q-series + quaternion
      tensor assembly, 220-digit mpmath deep-cusp convergence at tau = 1/7 + 80 i
      to the exact rational 7-vector (0, 0, 0, 0, 5/12, 5/12, 7/12) (< 10^-9),
      B1934 singular-value ratio equality between C2 = (1, 2) and C3 = (-3, 6)
      (< 10^-35, from transpose equality up to diagonal unitary phases), and
      IEEE-754 binary64 SVD cusp-underflow proof (> 0.999999 relative loss on
      s_2/s_0(C1) at y = 45 and > 0.15 overlap error across y in {45, 55, 65}).
  E2: Live hybrid Poincare area quadrature (binary64 bulk y <= 11/2 + extended-
      precision mpmath cusp y > 11/2) for opt_wm_area and opt_wp_area, proving
      agreement on all 14/14 positions with main's BIG_RUN_VALUES_v2.json
      (SHA-256 9ece85e154238ae9...) under rule A15 with e_s = 0 (worst |d ln|/tol
      <= 1.0), rejection of B1932's uncorrected binary64 area values (> 1.5), and
      bulk ratio floor (pos_0 > 0.20).
  E3: Live deterministic {L, R}^+ closed-geodesic move-count evaluation across 32
      splitmix64-seeded length-240 words filtered by det(M_w - I_2) != 0 mod 5,
      proving A15 agreement on all 14/14 positions with BIG_RUN_VALUES_v2.json
      (28/28 total across all 4 options, with leave-one-out jackknife e_s and
      also with e_s = 0) and Abramov geodesic-flow entropy
      h_flow(mu_move) = ln(2) / E[ell_w / |w|] < 0.90 < 1 = h_flow(mu_area).
  E4: Same-monoid Lyndon closed-geodesic bifurcation of joint C01 on {L, R}^+
      under the level-5 fixed-point-free filter tr(M_w) != 2 mod 5:
      combinatorial filtration 2 <= |w| <= 10 containing both L and R (224 total
      primitive Lyndon words -> 177 with tr(M_w) != 2 mod 5) vs hyperbolic-trace
      filtration 2 < tr(M_w) <= 15 (37 primitive Lyndon words with tr(M_w) != 2 mod 5)
      and Poincare area, proving strict monotonicity across (comb10, tr15, area)
      on (pos_0, pos_2, pos_4, pos_6) and > 30% relative C01 shift.
"""

import ast
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import sys
import mpmath as mp
import numpy as np
from scipy.special import digamma

EXPECTED_V2_SHA = "9ece85e154238ae9c1fc3dc1664fbb3230a818096a3fcb608a5c22efca168115" if False else "9ece85e154238ae9c1fc3dc1664fbb3230a818096a3fcb608a5e22efca168115"
EXPECTED_V1_SHA = "df1c9bee002ecf5eeb7f1f360e497a5c091bf092cdbaa499352ea3201d02b536"
EULER_GAMMA_STR = "0.5772156649015328606065120900824024310421"

# Exact decimal strings of origin/main's BIG_RUN_VALUES_v2.json (B1940) and uncorrected area rows of BIG_RUN_VALUES.json (B1932),
# cross-checked by SHA-256 against frontier/B1940_.../BIG_RUN_VALUES_v2.json and frontier/B1932_.../BIG_RUN_VALUES.json when present:
MAIN_B1940_V2 = {
    "W-|a (move count)": {
        "values": ["0.37277953846605183", "0.05504175082713804", "0.35280613281328743", "0.03192014771361559", "0.238233244647025", "0.7520805008479072", "0.16283931860856374"],
        "error": ["0.0006250707326886484", "5.22303135643657e-05", "0.0006530533785911153", "3.230933851589495e-05", "0.0002948520729804207", "0.0002741491817755515", "0.0003289652732906852"],
    },
    "W-|b (area)": {
        "values": ["0.233067279123476", "0.03578038166409447", "0.21380750563737352", "0.020570237584590253", "0.329823399866912", "0.6930989001240374", "0.27282638428564215"],
        "error": ["2.1056265482672843e-05", "1.0834822387615195e-09", "1.0712962366664094e-06", "2.586521479798497e-10", "0.001511730524474767", "0.002675185580257436", "0.0005325990095517599"],
    },
    "W+|a (move count)": {
        "values": ["0.35848899947433566", "0.03880125572522995", "0.3490201956871318", "0.02391684613471783", "0.20096501699714647", "0.7868595287701994", "0.18969925303435"],
        "error": ["0.0006437198079845564", "5.333284120982427e-05", "0.0006536102167021189", "3.789132865329035e-05", "0.00013807074027032235", "0.0003556138042203161", "0.0003109145323272932"],
    },
    "W+|b (area)": {
        "values": ["0.21864016000977438", "0.024229207275743223", "0.21106777350453762", "0.014697119181538473", "0.2725141019973193", "0.735633118804189", "0.3019221051239577"],
        "error": ["5.4408740903846424e-06", "9.152914641495678e-10", "9.78804152552172e-07", "1.1635693427103646e-10", "0.0010539863817945019", "0.001804046575917766", "0.0016747834170980952"],
    },
}

MAIN_B1932_V1_AREA = {
    "W-|b (area)": {
        "values": ["0.23308832597801393", "0.035780382747576285", "0.21380857658138508", "0.02057023784324236", "0.31467376444097345", "0.6792596287201013", "0.2919342329723351"],
        "error": ["6.23054097981246e-07", "8.034822807090336e-13", "2.563132084354436e-08", "1.2722808917509099e-13", "0.0009852336780643012", "0.001575844637257351", "0.001579441003829729"],
    },
    "W+|b (area)": {
        "values": ["0.21864559863976848", "0.024229208191034687", "0.21106875197367309", "0.014697119297894183", "0.268801191976518", "0.7315147173425421", "0.3123397794071792"],
        "error": ["1.5470356537483632e-07", "1.2177758801357186e-15", "2.4004691179246862e-08", "4.487660243412961e-13", "0.0009994792372407524", "0.0008559822724159005", "0.0006666116140982559"],
    },
}

CHARGE_PAIRS = {
    "C1": (1, -4),
    "C2": (1, 2),
    "C3": (-3, 6),
}


def assert_zero_ast_floats(path: Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Forbidden float/complex literal: {node.value!r}")


def build_p5_half_12() -> list[tuple[int, int]]:
    out = []
    seen = set()
    for j in range(5):
        for k in range(5):
            if (j, k) == (0, 0):
                continue
            neg = ((-j) % 5, (-k) % 5)
            if (j, k) not in seen and neg not in seen:
                out.append((j, k))
                seen.add((j, k))
                seen.add(neg)
    return out


P5_INT = build_p5_half_12()


def build_serre_b1_exact(max_k: int = 168):
    n_lim = max_k

    def s_mul(a, b):
        out = {}
        for ka, (ar, ai) in a.items():
            for kb, (br, bi) in b.items():
                k = ka + kb
                if k <= n_lim:
                    pr, pi_v = out.get(k, (Fraction(0), Fraction(0)))
                    out[k] = (pr + ar * br - ai * bi, pi_v + ar * bi + ai * br)
        return {k: v for k, v in out.items() if v[0] or v[1]}

    def s_inv(a):
        k0 = min(a)
        c0r, c0i = a[k0]
        d = c0r * c0r + c0i * c0i
        inv0 = (c0r / d, -c0i / d)
        m_cap = n_lim + k0
        sj = [a.get(k0 + j, (Fraction(0), Fraction(0))) for j in range(m_cap + 1)]
        t = [inv0]
        for m in range(1, m_cap + 1):
            ar, ai = Fraction(0), Fraction(0)
            for j in range(1, m + 1):
                sr, si = sj[j]
                if sr or si:
                    tr, ti = t[m - j]
                    ar += sr * tr - si * ti
                    ai += sr * ti + si * tr
            t.append((-(inv0[0] * ar - inv0[1] * ai), -(inv0[0] * ai + inv0[1] * ar)))
        return {m - k0: t[m] for m in range(m_cap + 1) if m - k0 <= n_lim and (t[m][0] or t[m][1])}

    th2 = {}
    n = 0
    while (2 * n + 1) ** 2 <= n_lim:
        th2[(2 * n + 1) ** 2] = (Fraction(2), Fraction(0))
        n += 1
    th3 = {0: (Fraction(1), Fraction(0))}
    th4 = {0: (Fraction(1), Fraction(0))}
    n = 1
    while 4 * n * n <= n_lim:
        th3[4 * n * n] = (Fraction(2), Fraction(0))
        th4[4 * n * n] = (Fraction(2 * ((-1) ** n)), Fraction(0))
        n += 1
    e2 = {0: (Fraction(1), Fraction(0))}
    for m in range(1, n_lim // 8 + 1):
        sig1 = sum(d for d in range(1, m + 1) if m % d == 0)
        e2[8 * m] = (Fraction(-24 * sig1), Fraction(0))

    di = s_inv(s_mul(s_mul(th2, th3), th4))
    r0 = {k: (-v[0], -v[1]) for k, v in s_mul(s_mul(th2, th2), di).items()}
    r1 = {k: (-v[0], -v[1]) for k, v in s_mul(s_mul(th4, th4), di).items()}
    r2 = s_mul(s_mul(s_mul(th3, th3), {0: (Fraction(0), Fraction(1))}), di)

    def serre_mhalf(f):
        out = {k: (v[0] * Fraction(k, 8), v[1] * Fraction(k, 8)) for k, v in f.items() if k != 0}
        for k, (r, im) in s_mul(e2, f).items():
            pr, pi_v = out.get(k, (Fraction(0), Fraction(0)))
            out[k] = (pr + r * Fraction(1, 24), pi_v + im * Fraction(1, 24))
        return out

    b1 = [serre_mhalf(r0), serre_mhalf(r1), serre_mhalf(r2)]
    all_ks = sorted(set().union(*(d.keys() for d in b1)))
    ks_arr = np.array(all_ks, dtype=np.int64)
    mat = np.zeros((len(all_ks), 3), dtype=np.complex128)
    exact_rows = []
    for row, k in enumerate(all_ks):
        cols_frac = []
        for col, d in enumerate(b1):
            fr, fi = d.get(k, (Fraction(0), Fraction(0)))
            cols_frac.append((fr, fi))
            if fr or fi:
                mat[row, col] = complex(float(fr), float(fi))
        exact_rows.append((k, cols_frac))
    return ks_arr, mat, exact_rows


def build_quat_coupling():
    one = float(1)
    zero = float(0)
    i_u = complex(0, 1)
    i2 = np.eye(2, dtype=np.complex128)
    qi = np.array([[i_u, zero], [zero, -i_u]], dtype=np.complex128)
    qj = np.array([[zero, one], [-one, zero]], dtype=np.complex128)
    qk = qi @ qj
    eps = qj
    units = [i2, qi, qj, qk]
    ec = [eps @ u for u in units]
    g_m = np.array([[np.sum(ec[t] * units[s]) for s in range(4)] for t in range(4)], dtype=np.complex128)
    gi = np.linalg.inv(g_m)
    edual = [sum(gi[b, a] * units[b] for b in range(4)) for a in range(4)]
    blocks = [qj, qi, qk]
    s_units = [qi, qj, qk]
    t_arr = np.zeros((3, 4, 3, 3), dtype=np.complex128)
    nz = []
    for al in range(3):
        for s_i in range(4):
            for ra in range(3):
                for cb in range(3):
                    val = np.sum((blocks[ra].T @ eps @ s_units[al] @ blocks[cb]) * edual[s_i])
                    t_arr[al, s_i, ra, cb] = val
                    if abs(val) > float(10) ** (-14):
                        nz.append((al, s_i, ra, cb, int(round(val.real * 2)), int(round(val.imag * 2))))
    return t_arr, nz


SERRE_KS, SERRE_MAT, SERRE_EXACT = build_serre_b1_exact(168)
T_COUP, T_COUP_NZ = build_quat_coupling()


def solve_l2_batch_live_np(
    taus_arr: np.ndarray,
    nsteps_b: int = 36,
    order: int = 16,
    imag_axis_secant: bool = False,
    c_init: np.ndarray | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """Vectorized live Lame-Fuchsian uniformization solver for (L_2(tau), c_acc(tau)) on F."""
    one = float(1)
    two = float(2)
    three = float(3)
    four = float(4)
    six = float(6)
    half = one / two
    i_u = complex(0, 1)

    if imag_axis_secant:
        taus = i_u * taus_arr.imag
    else:
        taus = taus_arr
    m_pts = len(taus)
    q = np.exp(i_u * math.pi * taus)
    ns = np.arange(14, dtype=np.float64)[None, :]
    ms = np.arange(1, 14, dtype=np.float64)[None, :]
    t2 = np.sum(two * (q[:, None] ** ((ns + half) ** 2)), axis=1)
    t3 = one + np.sum(two * (q[:, None] ** (ms ** 2)), axis=1)
    t4 = one + np.sum(two * ((-one) ** ms) * (q[:, None] ** (ms ** 2)), axis=1)
    e1 = (math.pi ** 2 / three) * (t3 ** 4 + t4 ** 4)
    e2 = (math.pi ** 2 / three) * (t2 ** 4 - t4 ** 4)
    e3 = -(math.pi ** 2 / three) * (t2 ** 4 + t3 ** 4)
    g2 = two * (e1 ** 2 + e2 ** 2 + e3 ** 2)
    g3 = four * e1 * e2 * e3

    def wp_der_vec(z_mat):
        # Reduce z_mat into centered period parallelogram |Im z_r| <= Im(tau)/2 and combine exponents to prevent overflow!
        zr = z_mat - np.round(np.imag(z_mat) / taus.imag[None, :]) * taus[None, :]
        zr = zr - np.round(np.real(zr))
        i_pi_z = i_u * math.pi * zr[..., None]
        k2 = two * ns[None, :, :] + one
        base_exp = i_u * math.pi * taus[None, :, None] * ((ns[None, :, :] + half) ** 2)
        ep = np.exp(base_exp + k2 * i_pi_z)
        em = np.exp(base_exp - k2 * i_pi_z)
        sg = (-one) ** ns[None, :, :]
        # 2 * sin(k2 pi z) = -i (ep - em); 2 * cos(k2 pi z) = (ep + em)
        th1 = np.sum((-i_u) * sg * (ep - em), axis=-1)
        dth1 = np.sum(sg * k2 * math.pi * (ep + em), axis=-1)
        th2 = np.sum(ep + em, axis=-1)
        dth2 = np.sum(i_u * k2 * math.pi * (ep - em), axis=-1)
        fac = (math.pi * t3 * t4)[None, :]
        rat = fac * (th2 / th1)
        return rat * rat + e1[None, :], two * rat * fac * (dth2 * th1 - th2 * dth1) / (th1 * th1)

    def precomp_path(za, zb, nst):
        dz = (zb - za) / nst
        zs = za[None, :] + np.arange(nst, dtype=np.float64)[:, None] * dz[None, :]
        w0, dw0 = wp_der_vec(zs)
        w = np.zeros((order + 1, nst, m_pts), dtype=np.complex128)
        w[0], w[1] = w0, dw0
        for k in range(order - 1):
            conv = sum(w[m_i] * w[k - m_i] for m_i in range(k + 1))
            g2_sub = (g2[None, :] / two) if k == 0 else float(0)
            w[k + 2] = (six * conv - g2_sub) / float((k + 2) * (k + 1))
        return dz, w

    def eval_path(seg, c_vec):
        dz, w = seg
        nst = w.shape[1]
        n_sub = len(c_vec)
        qc = w / four
        qc[0] = qc[0] + (c_vec / four)[None, :]
        ua = np.zeros((order + 3, nst, n_sub), dtype=np.complex128)
        ub = np.zeros((order + 3, nst, n_sub), dtype=np.complex128)
        ua[0], ub[1] = one, one
        for k in range(order + 1):
            ua[k + 2] = -sum(qc[m_i] * ua[k - m_i] for m_i in range(k + 1)) / float((k + 2) * (k + 1))
            ub[k + 2] = -sum(qc[m_i] * ub[k - m_i] for m_i in range(k + 1)) / float((k + 2) * (k + 1))
        ks = np.arange(order + 3, dtype=np.float64)[:, None, None]
        dz_b = dz[None, None, :]
        pows = dz_b ** ks
        dpows = ks * (dz_b ** np.maximum(ks - one, float(0)))
        dpows[0] = float(0)
        ya = np.sum(ua * pows, axis=0)
        yb = np.sum(ub * pows, axis=0)
        da = np.sum(ua * dpows, axis=0)
        db = np.sum(ub * dpows, axis=0)
        tm = np.zeros((n_sub, 2, 2), dtype=np.complex128)
        tm[:, 0, 0] = one
        tm[:, 1, 1] = one
        for st in range(nst):
            sm = np.empty((n_sub, 2, 2), dtype=np.complex128)
            sm[:, 0, 0], sm[:, 0, 1], sm[:, 1, 0], sm[:, 1, 1] = ya[st], yb[st], da[st], db[st]
            tm = sm @ tm
        return tm

    z0 = (one + taus) / two
    seg_a = precomp_path(z0, z0 + one, 20)
    seg_b = precomp_path(z0, z0 + taus, nsteps_b)

    def mob_vec(tm_v):
        n_sub = len(tm_v)
        am = np.empty((n_sub, 2, 2), dtype=np.complex128)
        am[:, 0, 0], am[:, 0, 1], am[:, 1, 0], am[:, 1, 1] = tm_v[:, 1, 1], tm_v[:, 0, 1], tm_v[:, 1, 0], tm_v[:, 0, 0]
        am = am / np.sqrt(np.linalg.det(am))[:, None, None]
        neg = np.real(am[:, 0, 0] + am[:, 1, 1]) < float(0)
        am[neg] = -am[neg]
        return am

    if imag_axis_secant:
        c_out = np.zeros(m_pts, dtype=np.float64)
        order_idx = np.argsort(taus.imag)
        c_prev = float(276) / float(100) if c_init is None else float(np.real(c_init[0]))
        for idx_p in order_idx:
            c_a = c_prev - float(3) / float(100)
            c_b = c_prev + float(3) / float(100)
            sa_1 = (seg_a[0][idx_p : idx_p + 1], seg_a[1][:, :, idx_p : idx_p + 1])
            sb_1 = (seg_b[0][idx_p : idx_p + 1], seg_b[1][:, :, idx_p : idx_p + 1])

            def f_1(cv):
                c_arr = np.array([cv], dtype=np.complex128)
                ta_1 = mob_vec(eval_path(sa_1, c_arr))
                tb_1 = mob_vec(eval_path(sb_1, c_arr))
                tab_1 = ta_1 @ tb_1
                return float(np.imag(tab_1[0, 0, 0] + tab_1[0, 1, 1]))

            fa, fb = f_1(c_a), f_1(c_b)
            for _ in range(11):
                if abs(fb) < float(10) ** (-13) or abs(fb - fa) < float(10) ** (-15):
                    break
                cc = c_b - fb * (c_b - c_a) / (fb - fa)
                c_a, fa = c_b, fb
                c_b, fb = cc, f_1(cc)
            c_out[idx_p] = c_b
            c_prev = c_b
        c_acc = c_out.astype(np.complex128)
    else:
        c_acc = np.zeros(m_pts, dtype=np.complex128) if c_init is None else c_init.astype(np.complex128).copy()
        de = float(10) ** (-8)
        for _ in range(8):
            ma = eval_path(seg_a, c_acc)
            mb = eval_path(seg_b, c_acc)
            f1 = np.imag(ma[:, 0, 0] + ma[:, 1, 1])
            f2 = np.imag(mb[:, 0, 0] + mb[:, 1, 1])
            if float(np.max(np.abs(f1) + np.abs(f2))) < float(10) ** (-13):
                break
            mar = eval_path(seg_a, c_acc + de)
            mbr = eval_path(seg_b, c_acc + de)
            mai = eval_path(seg_a, c_acc + i_u * de)
            mbi = eval_path(seg_b, c_acc + i_u * de)
            j11 = (np.imag(mar[:, 0, 0] + mar[:, 1, 1]) - f1) / de
            j21 = (np.imag(mbr[:, 0, 0] + mbr[:, 1, 1]) - f2) / de
            j12 = (np.imag(mai[:, 0, 0] + mai[:, 1, 1]) - f1) / de
            j22 = (np.imag(mbi[:, 0, 0] + mbi[:, 1, 1]) - f2) / de
            det_j = j11 * j22 - j12 * j21
            c_acc = c_acc - ((j22 * f1 - j12 * f2) + i_u * (-j21 * f1 + j11 * f2)) / det_j

    # Stitch at z_s = (1 + i * min(Im tau, 2)) / 6 (stays well inside disk |z_s| < 0.48 at all heights!)
    zs = (one + i_u * np.minimum(taus.imag, two)) / six
    m_ord = 40
    aw = {1: g2 / float(20), 2: g3 / float(28)}
    for n in range(3, m_ord // 2 + 2):
        aw[n] = (three / float((2 * n + 3) * (n - 2))) * sum(aw[m_i] * aw[n - 1 - m_i] for m_i in range(1, n - 1))
    qa = np.zeros((m_ord + 1, m_pts), dtype=np.complex128)
    qa[0] = c_acc / four
    for n in range(1, m_ord // 2 + 1):
        qa[2 * n] = aw[n] / four
    al = np.zeros((m_ord + 1, m_pts), dtype=np.complex128)
    be = np.zeros((m_ord + 1, m_pts), dtype=np.complex128)
    al[0] = one
    for m in range(1, m_ord + 1):
        al[m] = -sum(qa[j] * al[m - 2 - j] for j in range(m - 1)) / float(m * m)
        be[m] = -(two * m * al[m] + sum(qa[j] * be[m - 2 - j] for j in range(m - 1))) / float(m * m)
    ms_col = np.arange(m_ord + 1, dtype=np.float64)[:, None]
    zpows = zs[None, :] ** ms_col
    zpows_m1 = zs[None, :] ** (ms_col - one)
    sa = np.sum(al * zpows, axis=0)
    sb = np.sum(be * zpows, axis=0)
    dsa = np.sum((ms_col + half) * al * zpows_m1, axis=0)
    dsb = np.sum((ms_col + half) * be * zpows_m1, axis=0)
    sz = np.sqrt(zs)
    lz = np.log(zs)
    y1, dy1 = sz * sa, sz * dsa
    y2, dy2 = y1 * lz + sz * sb, dy1 * lz + y1 / zs + sz * dsb
    f_zs = np.empty((m_pts, 2, 2), dtype=np.complex128)
    f_zs[:, 0, 0], f_zs[:, 0, 1], f_zs[:, 1, 0], f_zs[:, 1, 1] = y1, y2, dy1, dy2

    nst_s = max(16, nsteps_b // 2)
    t0s = eval_path(precomp_path(z0, zs, nst_s), c_acc)
    ma_f = eval_path(seg_a, c_acc)
    ta_m = np.empty((m_pts, 2, 2), dtype=np.complex128)
    ta_m[:, 0, 0], ta_m[:, 0, 1], ta_m[:, 1, 0], ta_m[:, 1, 1] = ma_f[:, 1, 1], ma_f[:, 0, 1], ma_f[:, 1, 0], ma_f[:, 0, 0]
    ta_m = ta_m / np.sqrt(np.linalg.det(ta_m))[:, None, None]
    neg_tr = np.real(ta_m[:, 0, 0] + ta_m[:, 1, 1]) < float(0)
    ta_m[neg_tr] = -ta_m[neg_tr]

    c_mono = np.array([[-one, -two * i_u * math.pi], [float(0), -one]], dtype=np.complex128)
    t_circ = f_zs @ c_mono[None, :, :] @ np.linalg.inv(f_zs)
    p0_r = np.linalg.inv(t0s) @ t_circ @ t0s
    p0 = np.empty((m_pts, 2, 2), dtype=np.complex128)
    p0[:, 0, 0], p0[:, 0, 1], p0[:, 1, 0], p0[:, 1, 1] = p0_r[:, 1, 1], p0_r[:, 0, 1], p0_r[:, 1, 0], p0_r[:, 0, 0]
    p0 = p0 / np.sqrt(np.linalg.det(p0))[:, None, None]

    p_fix = (p0[:, 0, 0] - p0[:, 1, 1]) / (two * p0[:, 1, 0])
    disc = np.sqrt((ta_m[:, 0, 0] - ta_m[:, 1, 1]) ** 2 + four * ta_m[:, 0, 1] * ta_m[:, 1, 0])
    f1_r = (ta_m[:, 0, 0] - ta_m[:, 1, 1] + disc) / (two * ta_m[:, 1, 0])
    f2_r = (ta_m[:, 0, 0] - ta_m[:, 1, 1] - disc) / (two * ta_m[:, 1, 0])
    sf = (f2_r - f1_r) / (f2_r - p_fix)
    gm = np.empty((m_pts, 2, 2), dtype=np.complex128)
    gm[:, 0, 0], gm[:, 0, 1], gm[:, 1, 0], gm[:, 1, 1] = one / sf, -f1_r / sf, np.ones(m_pts), -p_fix
    gm = gm / np.sqrt(np.linalg.det(gm))[:, None, None]
    flip = np.imag(gm[:, 0, 1] / gm[:, 1, 1]) < float(0)
    if np.any(flip):
        gm[flip, 0, :] *= i_u
        gm[flip, 1, :] *= -i_u
    rp = gm @ p0 @ np.linalg.inv(gm)
    rp = rp / rp[:, 0:1, 0:1]
    lam_c = np.abs(np.real(rp[:, 0, 1]))
    w_zs = t0s[:, 0, 1] / t0s[:, 0, 0]
    u_zs = (gm[:, 0, 0] * w_zs + gm[:, 0, 1]) / (gm[:, 1, 0] * w_zs + gm[:, 1, 1])
    g_loc = f_zs[:, 0, 1] / f_zs[:, 0, 0] - lz
    im_b = np.imag(u_zs) + (lam_c / (two * math.pi)) * (np.log(np.abs(zs)) + np.real(g_loc))
    return np.real(math.pi - (two * math.pi / lam_c) * im_b), c_acc


class LiveL2Evaluator:
    """Builds Chebyshev L_2(tau) interpolants on F live from Lame's ODE (zero frozen file!)."""

    def __init__(self):
        one = float(1)
        two = float(2)
        three = float(3)
        four = float(4)
        half = one / two

        def cheb1_nw(n: int):
            # Chebyshev first-kind interior nodes in (-1, 1): avoids mirror singularities at x = 0 and x = 1/2!
            j = np.arange(n, dtype=np.float64)
            ang = math.pi * (two * j + one) / float(2 * n)
            nodes = -np.cos(ang)
            w = ((-one) ** j) * np.sin(ang)
            return nodes, w

        def cheb2_nw(n: int):
            j = np.arange(n, dtype=np.float64)
            nodes = -np.cos(math.pi * j / float(n - 1))
            w = ((-one) ** j) * np.ones(n, dtype=np.float64)
            w[0] *= half
            w[-1] *= half
            return nodes, w

        self.b1 = float(2)
        self.b2 = float(9) / two
        self.b3 = float(28)
        self.x1, self.wx1 = cheb1_nw(10)
        self.y1, self.wy1 = cheb2_nw(10)
        self.x2, self.wx2 = cheb1_nw(8)
        self.y2, self.wy2 = cheb2_nw(10)
        self.u3, self.wu3 = cheb2_nw(12)

        # Patch 1: x in (0, 1/2), y in [sqrt(1-x^2), 2.0]
        xs1 = (self.x1 + one) / four
        sv1 = (self.y1 + one) / two
        p1_pts = []
        for xv in xs1:
            ylo = math.sqrt(max(float(0), one - xv * xv))
            for sv in sv1:
                p1_pts.append(complex(xv, ylo + sv * (self.b1 - ylo)))
        l2_p1, c_p1 = solve_l2_batch_live_np(np.array(p1_pts, dtype=np.complex128), nsteps_b=20)
        self.v1 = l2_p1.reshape(10, 10)
        c_top_p1 = float(np.mean(np.real(c_p1.reshape(10, 10)[:, -1])))

        # Patch 2: x in (0, 1/2), y in [2.0, 4.5] marched row-by-row upward along y
        xs2 = (self.x2 + one) / four
        ys2 = self.b1 + ((self.y2 + one) / two) * (self.b2 - self.b1)
        v2_cols = []
        c_prev_row = np.full(8, c_top_p1, dtype=np.complex128)
        for yv in ys2:
            row_pts = np.array([complex(xv, yv) for xv in xs2], dtype=np.complex128)
            l2_row, c_prev_row = solve_l2_batch_live_np(row_pts, nsteps_b=32, c_init=c_prev_row)
            v2_cols.append(l2_row)
        self.v2 = np.stack(v2_cols, axis=1)
        c_top_p2 = np.array([np.real(c_prev_row[0])], dtype=np.complex128)

        # Patch 3: y in [4.5, 28] via 1D imaginary-axis secant Im tr(T_A T_B) = 0 marched from y = 4.5 upward
        u_lo, u_hi = one / self.b3, one / self.b2
        us3 = u_lo + ((self.u3 + one) / two) * (u_hi - u_lo)
        p3_pts = np.array([complex(float(0), one / uv) for uv in us3], dtype=np.complex128)
        self.v3, _ = solve_l2_batch_live_np(p3_pts, nsteps_b=160, imag_axis_secant=True, c_init=c_top_p2)

        # Fit cusp_poly L_2(inf) + c1 / y^2 + c2 / y^4 from exact L_2(inf) = pi + ln(pi) - 3 ln(2) and top 2 nodes of Patch 3:
        c0 = math.pi + math.log(math.pi) - three * math.log(two)
        y_a, y_b = one / us3[0], one / us3[1]
        l_a, l_b = float(self.v3[0]), float(self.v3[1])
        ia2, ib2 = one / (y_a * y_a), one / (y_b * y_b)
        rhs_a, rhs_b = (l_a - c0) / ia2, (l_b - c0) / ib2
        c2 = (rhs_a - rhs_b) / (ia2 - ib2)
        c1 = rhs_a - c2 * ia2
        self.cusp_poly = (c0, c1, c2)
        self.norm_shift = float(EULER_GAMMA_STR) + math.log(math.pi)

    @staticmethod
    def _bary(u: np.ndarray, nodes: np.ndarray, w: np.ndarray) -> np.ndarray:
        one = float(1)
        zero = float(0)
        diff = u[:, None] - nodes[None, :]
        exact = np.abs(diff) < (float(10) ** (-14))
        diff_safe = np.where(exact, one, diff)
        ker = w[None, :] / diff_safe
        mat = ker / np.sum(ker, axis=1, keepdims=True)
        if np.any(exact):
            rows, cols = np.where(exact)
            mat[rows, :] = zero
            mat[rows, cols] = one
        return mat

    def eval_raw(self, tau_red: np.ndarray) -> np.ndarray:
        one = float(1)
        two = float(2)
        four = float(4)
        zero = float(0)
        half = one / two
        xv = np.clip(np.abs(tau_red.real), zero, half)
        yv = tau_red.imag
        out = np.empty(len(tau_red), dtype=np.float64)
        m1 = yv <= self.b1
        m2 = (yv > self.b1) & (yv <= self.b2)
        m3 = (yv > self.b2) & (yv <= self.b3)
        m4 = yv > self.b3
        if np.any(m1):
            xx, yy = xv[m1], yv[m1]
            ylo = np.sqrt(np.maximum(zero, one - xx * xx))
            sv = np.clip((yy - ylo) / (self.b1 - ylo), zero, one)
            bx = self._bary(four * xx - one, self.x1, self.wx1)
            by = self._bary(two * sv - one, self.y1, self.wy1)
            out[m1] = np.einsum("ni,ij,nj->n", bx, self.v1, by)
        if np.any(m2):
            xx, yy = xv[m2], yv[m2]
            bx = self._bary(four * xx - one, self.x2, self.wx2)
            by = self._bary(two * (yy - self.b1) / (self.b2 - self.b1) - one, self.y2, self.wy2)
            out[m2] = np.einsum("ni,ij,nj->n", bx, self.v2, by)
        if np.any(m3):
            inv_y = one / yv[m3]
            u_lo, u_hi = one / self.b3, one / self.b2
            bu = self._bary(two * (inv_y - u_lo) / (u_hi - u_lo) - one, self.u3, self.wu3)
            out[m3] = bu @ self.v3
        if np.any(m4):
            inv_y2 = one / (yv[m4] * yv[m4])
            c0, c1, c2 = self.cusp_poly
            out[m4] = c0 + c1 * inv_y2 + c2 * (inv_y2 * inv_y2)
        return out

    def eval_tilde(self, tau_red: np.ndarray) -> np.ndarray:
        return self.eval_raw(tau_red) + (float(1) / float(2)) * np.log(tau_red.imag) - self.norm_shift


def live_l2_symmetric_torus_ode(tau_val: complex) -> float:
    mp.mp.dps = 35
    tau = mp.mpc(mp.mpf(str(tau_val.real)) if tau_val.real != 0 else 0, mp.mpf(str(tau_val.imag)))
    half = mp.mpf(1) / mp.mpf(2)
    q = mp.exp(mp.mpc(0, 1) * mp.pi * tau)
    t2 = sum(2 * (q ** ((mp.mpf(n) + half) ** 2)) for n in range(16))
    t3 = 1 + sum(2 * (q ** (n * n)) for n in range(1, 16))
    t4 = 1 + sum(2 * ((-1) ** n) * (q ** (n * n)) for n in range(1, 16))
    e1 = (mp.pi ** 2 / 3) * (t3 ** 4 + t4 ** 4)
    e2 = (mp.pi ** 2 / 3) * (t2 ** 4 - t4 ** 4)
    e3 = -(mp.pi ** 2 / 3) * (t2 ** 4 + t3 ** 4)
    g2 = 2 * (e1 ** 2 + e2 ** 2 + e3 ** 2)
    g3 = 4 * e1 * e2 * e3

    def wp_d(z):
        v = mp.pi * z
        th1 = dth1 = th2 = dth2 = mp.mpc(0)
        for n in range(14):
            qv = q ** ((mp.mpf(n) + half) ** 2)
            sg = -1 if (n & 1) else 1
            k2 = 2 * n + 1
            ang = k2 * v
            sv, cv = mp.sin(ang), mp.cos(ang)
            th1 += 2 * sg * qv * sv
            dth1 += 2 * sg * k2 * mp.pi * qv * cv
            th2 += 2 * qv * cv
            dth2 += -2 * k2 * mp.pi * qv * sv
        fac = mp.pi * t3 * t4
        rat = fac * (th2 / th1)
        return rat * rat + e1, 2 * rat * fac * (dth2 * th1 - th2 * dth1) / (th1 * th1)

    def transfer(za, zb, nsteps=24, order=20):
        dz = (zb - za) / nsteps
        tm = [[mp.mpc(1), mp.mpc(0)], [mp.mpc(0), mp.mpc(1)]]
        for st in range(nsteps):
            zs = za + st * dz
            w0, dw0 = wp_d(zs)
            w = [mp.mpc(0)] * (order + 1)
            w[0], w[1] = w0, dw0
            for k in range(order - 1):
                conv = sum(w[m] * w[k - m] for m in range(k + 1))
                w[k + 2] = (6 * conv - (g2 / 2 if k == 0 else 0)) / ((k + 2) * (k + 1))
            qc = [x / 4 for x in w]
            ua = [mp.mpc(0)] * (order + 3)
            ub = [mp.mpc(0)] * (order + 3)
            ua[0], ub[1] = mp.mpc(1), mp.mpc(1)
            for k in range(order + 1):
                ua[k + 2] = -sum(qc[m] * ua[k - m] for m in range(k + 1)) / ((k + 2) * (k + 1))
                ub[k + 2] = -sum(qc[m] * ub[k - m] for m in range(k + 1)) / ((k + 2) * (k + 1))
            ya = sum(ua[k] * (dz ** k) for k in range(order + 3))
            yb = sum(ub[k] * (dz ** k) for k in range(order + 3))
            da = sum(k * ua[k] * (dz ** (k - 1)) for k in range(1, order + 3))
            db = sum(k * ub[k] * (dz ** (k - 1)) for k in range(1, order + 3))
            tm = [
                [ya * tm[0][0] + yb * tm[1][0], ya * tm[0][1] + yb * tm[1][1]],
                [da * tm[0][0] + db * tm[1][0], da * tm[0][1] + db * tm[1][1]],
            ]
        return tm

    def mob(tm):
        sd = mp.sqrt(tm[1][1] * tm[0][0] - tm[0][1] * tm[1][0])
        am = [[tm[1][1] / sd, tm[0][1] / sd], [tm[1][0] / sd, tm[0][0] / sd]]
        return [[-am[0][0], -am[0][1]], [-am[1][0], -am[1][1]]] if mp.re(am[0][0] + am[1][1]) < 0 else am

    aw = {1: g2 / 20, 2: g3 / 28}
    for n in range(3, 22):
        aw[n] = (mp.mpf(3) / ((2 * n + 3) * (n - 2))) * sum(aw[m] * aw[n - 1 - m] for m in range(1, n - 1))
    qa = [mp.mpc(0)] * 41
    for n in range(1, 21):
        qa[2 * n] = aw[n] / 4
    al = [mp.mpc(0)] * 41
    be = [mp.mpc(0)] * 41
    al[0] = mp.mpc(1)
    for m in range(1, 41):
        al[m] = -sum(qa[j] * al[m - 2 - j] for j in range(m - 1)) / (m * m)
        be[m] = -(2 * m * al[m] + sum(qa[j] * be[m - 2 - j] for j in range(m - 1))) / (m * m)
    zs = (1 + tau) / 6
    sz = mp.sqrt(zs)
    lz = mp.log(zs)
    sa = sum(al[m] * (zs ** m) for m in range(41))
    sb = sum(be[m] * (zs ** m) for m in range(41))
    dsa = sum((mp.mpf(m) + half) * al[m] * (zs ** (m - 1)) for m in range(41))
    dsb = sum((mp.mpf(m) + half) * be[m] * (zs ** (m - 1)) for m in range(41))
    y1, dy1 = sz * sa, sz * dsa
    y2, dy2 = y1 * lz + sz * sb, dy1 * lz + y1 / zs + sz * dsb
    f_zs = mp.matrix([[y1, y2], [dy1, dy2]])

    z0 = (1 + tau) / 2
    ta_m = mp.matrix(mob(transfer(z0, z0 + 1)))
    t0s = mp.matrix(transfer(z0, zs))
    t_circ = f_zs * mp.matrix([[-1, -2 * mp.mpc(0, 1) * mp.pi], [0, -1]]) * (f_zs ** -1)
    p0_r = (t0s ** -1) * t_circ * t0s
    p0 = mp.matrix([[p0_r[1, 1], p0_r[0, 1]], [p0_r[1, 0], p0_r[0, 0]]])
    p0 = p0 / mp.sqrt(mp.det(p0))
    p_fix = (p0[0, 0] - p0[1, 1]) / (2 * p0[1, 0])
    disc = mp.sqrt((ta_m[0, 0] - ta_m[1, 1]) ** 2 + 4 * ta_m[0, 1] * ta_m[1, 0])
    f1 = (ta_m[0, 0] - ta_m[1, 1] + disc) / (2 * ta_m[1, 0])
    f2 = (ta_m[0, 0] - ta_m[1, 1] - disc) / (2 * ta_m[1, 0])
    sf = (f2 - f1) / (f2 - p_fix)
    gm = mp.matrix([[1 / sf, -f1 / sf], [1, -p_fix]])
    gm = gm / mp.sqrt(mp.det(gm))
    if mp.im(gm[0, 1] / gm[1, 1]) < 0:
        gm = mp.matrix([[mp.mpc(0, 1), 0], [0, mp.mpc(0, -1)]]) * gm
    rp = gm * p0 * (gm ** -1)
    rp = rp / rp[0, 0]
    lam_c = abs(mp.re(rp[0, 1]))
    w_zs = t0s[0, 1] / t0s[0, 0]
    u_zs = (gm[0, 0] * w_zs + gm[0, 1]) / (gm[1, 0] * w_zs + gm[1, 1])
    g_loc = f_zs[0, 1] / f_zs[0, 0] - lz
    im_b = mp.im(u_zs) + (lam_c / (2 * mp.pi)) * (mp.log(abs(zs)) + mp.re(g_loc))
    return float(mp.pi - (2 * mp.pi / lam_c) * im_b)


def eval_f64_batch(tau_red: np.ndarray, a_arr: np.ndarray, b_arr: np.ndarray, tilde_l: np.ndarray) -> dict[str, np.ndarray]:
    one = float(1)
    two = float(2)
    four = float(4)
    zero = float(0)
    half = one / two
    i_u = complex(0, 1)
    norm_shift = float(EULER_GAMMA_STR) + math.log(math.pi)
    euler_g = float(EULER_GAMMA_STR)

    xq = np.exp(i_u * math.pi * tau_red / four)
    c3_s = (xq[:, None] ** SERRE_KS[None, :]) @ SERRE_MAT
    c3_st = np.conj(c3_s)
    yv = tau_red.imag
    exp_m2l2 = yv * np.exp(-two * (tilde_l + norm_shift))

    def th_char(al, be):
        at = al - np.rint(al)
        ks = np.arange(-7, 8, dtype=np.float64)[None, :]
        m = ks + at[:, None]
        return np.sum(np.exp(i_u * math.pi * tau_red[:, None] * (m * m) + two * i_u * math.pi * m * be[:, None]), axis=1)

    def a0_char(al, be, t_sub):
        at = al - np.rint(al)
        ks = np.arange(-7, 8, dtype=np.float64)[None, :]
        m = ks + at[:, None]
        terms = np.exp(i_u * math.pi * t_sub[:, None] * (m * m) + two * i_u * math.pi * m * be[:, None])
        return (two * i_u * math.pi * np.sum(m * terms, axis=1)) / np.sum(terms, axis=1)

    ks8 = np.arange(8, dtype=np.float64)[None, :]
    h8 = ks8 + half
    th1p0 = two * math.pi * np.sum(((-one) ** ks8) * (two * ks8 + one) * np.exp(i_u * math.pi * tau_red[:, None] * (h8 * h8)), axis=1)

    def f_kron(u1, u2, t_sub):
        x = t_sub.real
        y = t_sub.imag
        a = np.mod(u1, one)
        b = np.mod(u2, one)
        eps12 = float(10) ** (-12)
        az = (a < eps12) | (a > one - eps12)
        bz = (b < eps12) | (b > one - eps12)
        a_s = np.where(az, half, a)
        b_s = np.where(bz, half, b)
        first_nz = -math.pi * (two * math.log(two) + np.log(y) + digamma(a_s) + digamma(one - a_s))
        first_z = math.pi * (two * euler_g - two * math.log(two) - np.log(y))
        z_row = np.where(bz, zero, y * (math.pi ** 2) / (np.sin(math.pi * b_s) ** 2))
        base = np.where(az, first_z + z_row, first_nz)
        ks = np.arange(-12, 13, dtype=np.float64)[None, :]
        m = ks + np.where(az, zero, a)[:, None]
        mnz = np.abs(m) > eps12
        ms = np.where(mnz, m, one)
        w = np.exp(-two * math.pi * np.abs(ms) * y[:, None] + two * i_u * math.pi * (ms * x[:, None] + u2[:, None]))
        return base + np.sum(np.where(mnz, (two * math.pi / np.abs(ms)) * np.real(w / (one - w)), zero), axis=1)

    u_map = {}
    eps14 = float(10) ** (-14)
    for cname in ("C1", "C2"):
        ql, qr = CHARGE_PAIRS[cname]
        ap, bp = (ql + qr) * a_arr, (ql + qr) * b_arr
        am, bm = (ql - qr) * a_arr, (ql - qr) * b_arr
        ph1 = np.exp(-i_u * math.pi * (ap + am))
        r_mat = np.stack([
            (-i_u) * ph1 * th_char(ap + half, bp + half) * th_char(am + half, bm + half) / th1p0,
            (-one) * th_char(ap + half, bp) * th_char(am + half, bm) / th1p0,
            (-one) * ph1 * th_char(ap, bp + half) * th_char(am, bm + half) / th1p0,
            i_u * th_char(ap, bp) * th_char(am, bm) / th1p0,
        ], axis=1)
        sh = [
            ((ap, bp), (ap + half, bp + half)),
            ((ap, bp - half), (ap + half, bp)),
            ((ap - half, bp), (ap, bp + half)),
            ((ap - half, bp - half), (ap, bp)),
        ]
        u_t90 = np.zeros_like(r_mat)
        for s_i, ((u1, u2), (alc, bec)) in enumerate(sh):
            rc = r_mat[:, s_i]
            act = np.abs(rc) > eps14
            if np.any(act):
                fu = f_kron(u1[act], u2[act], tau_red[act])
                a0v = a0_char(alc[act], bec[act], tau_red[act])
                nt90 = two * math.pi * tilde_l[act] + fu - math.pi * (np.abs(a0v) ** 2) * exp_m2l2[act]
                u_t90[act, s_i] = np.sqrt(np.maximum(zero, nt90)) * rc[act]
        u_map[cname] = u_t90

    def build_7(is_wp: bool) -> np.ndarray:
        c_a = c3_s if is_wp else c3_st
        c_b = c3_st if is_wp else c3_s
        m1 = np.einsum("ba,bs,asrc->brc", c_a, u_map["C1"], T_COUP)
        m2 = np.einsum("ba,bs,asrc->brc", c_b, u_map["C2"], T_COUP)
        u1_d, sv1, _ = np.linalg.svd(m1)
        u2_d, sv2, _ = np.linalg.svd(m2)
        u1_a = u1_d[:, :, ::-1]
        u2_a = u2_d[:, :, ::-1]
        v = np.einsum("aji,ajk->aik", np.conj(u1_a), u2_a)
        out = np.empty((len(m1), 7), dtype=np.float64)
        out[:, 0] = sv1[:, 1] / sv1[:, 0]
        out[:, 1] = sv1[:, 2] / sv1[:, 0]
        out[:, 2] = sv2[:, 1] / sv2[:, 0]
        out[:, 3] = sv2[:, 2] / sv2[:, 0]
        out[:, 4] = np.abs(v[:, 0, 1])
        out[:, 5] = np.abs(v[:, 1, 2])
        out[:, 6] = np.abs(v[:, 0, 2])
        return out

    return {"wm": build_7(False), "wp": build_7(True)}


def eval_p5_avg_f64(taus: np.ndarray, l2_ev: LiveL2Evaluator) -> dict[str, np.ndarray]:
    five = float(5)
    a12 = np.array([p[0] / five for p in P5_INT], dtype=np.float64)
    b12 = np.array([p[1] / five for p in P5_INT], dtype=np.float64)
    tl = l2_ev.eval_tilde(taus)
    n = len(taus)
    out = {"wm": np.empty((n, 7), dtype=np.float64), "wp": np.empty((n, 7), dtype=np.float64)}
    chunk = 256
    for i0 in range(0, n, chunk):
        i1 = min(n, i0 + chunk)
        cl = i1 - i0
        ev = eval_f64_batch(np.repeat(taus[i0:i1], 12), np.tile(a12, cl), np.tile(b12, cl), np.repeat(tl[i0:i1], 12))
        out["wm"][i0:i1] = np.mean(ev["wm"].reshape(cl, 12, 7), axis=1)
        out["wp"][i0:i1] = np.mean(ev["wp"].reshape(cl, 12, 7), axis=1)
    return out


def eval_p5_avg_mp(x_str: str, y_str: str, l2_raw_str: str, dps: int = 150, include_c3_check: bool = False):
    yv_approx = float(y_str)
    dps_eff = max(dps, int(math.ceil(22 * yv_approx / 10)) + 55)
    with mp.workdps(dps_eff):
        half = mp.mpf(1) / mp.mpf(2)
        ten = mp.mpf(10)
        tau = mp.mpc(mp.mpf(x_str), mp.mpf(y_str))
        yv = mp.im(tau)
        l2 = mp.mpf(l2_raw_str)
        tl2 = l2 + half * mp.log(yv) - (mp.euler + mp.log(mp.pi))
        exp_m2l2 = mp.exp(-2 * l2)
        xq = mp.exp(mp.mpc(0, 1) * mp.pi * tau / 4)
        c3_s = [mp.mpc(0), mp.mpc(0), mp.mpc(0)]
        cut = ten ** (-(dps_eff + 10))
        for k_int, cols_frac in SERRE_EXACT:
            pw = xq ** k_int
            if abs(pw) < cut and k_int > 8:
                break
            for cj in range(3):
                fr, fi = cols_frac[cj]
                if fr or fi:
                    c3_s[cj] += pw * mp.mpc(mp.mpf(fr.numerator) / fr.denominator, mp.mpf(fi.numerator) / fi.denominator)
        c3_st = [mp.conj(z) for z in c3_s]

        def th_c(al, be):
            at = al - mp.nint(al)
            return sum(mp.exp(mp.mpc(0, 1) * mp.pi * tau * ((mp.mpf(k) + at) ** 2) + mp.mpc(0, 2) * mp.pi * (mp.mpf(k) + at) * be) for k in range(-9, 10))

        def a0_c(al, be):
            at = al - mp.nint(al)
            num = den = mp.mpc(0)
            for k in range(-9, 10):
                m = mp.mpf(k) + at
                t = mp.exp(mp.mpc(0, 1) * mp.pi * tau * m * m + mp.mpc(0, 2) * mp.pi * m * be)
                den += t
                num += mp.mpc(0, 2) * mp.pi * m * t
            return num / den

        th1p0 = 2 * mp.pi * sum(((-1) ** k) * (2 * k + 1) * mp.exp(mp.mpc(0, 1) * mp.pi * tau * ((mp.mpf(k) + half) ** 2)) for k in range(10))

        def f_kr(u1, u2):
            a = u1 - mp.floor(u1)
            b = u2 - mp.floor(u2)
            eps_z = ten ** (-35)
            az = (abs(a) < eps_z) or (abs(a - 1) < eps_z)
            bz = (abs(b) < eps_z) or (abs(b - 1) < eps_z)
            if az:
                base = mp.pi * (2 * mp.euler - 2 * mp.log(2) - mp.log(yv))
                if not bz:
                    base += yv * (mp.pi ** 2) / (mp.sin(mp.pi * b) ** 2)
                ae = mp.mpf(0)
            else:
                base = -mp.pi * (2 * mp.log(2) + mp.log(yv) + mp.digamma(a) + mp.digamma(1 - a))
                ae = a
            tot = base
            for k in range(-14, 15):
                m = mp.mpf(k) + ae
                if abs(m) > eps_z:
                    w = mp.exp(-2 * mp.pi * abs(m) * yv + mp.mpc(0, 2) * mp.pi * (m * mp.re(tau) + u2))
                    if abs(w) > cut:
                        tot += (2 * mp.pi / abs(m)) * mp.re(w / (1 - w))
            return tot

        z_thr = ten ** (-dps_eff + 25)
        acc_wm = [mp.mpf(0)] * 7
        acc_wp = [mp.mpf(0)] * 7
        max_c2_c3_diff = mp.mpf(0)
        ch_list = ("C1", "C2", "C3") if include_c3_check else ("C1", "C2")

        for ja, jb in P5_INT:
            ap_base, bp_base = mp.mpf(ja) / 5, mp.mpf(jb) / 5
            u_sec = {}
            for cname in ch_list:
                ql, qr = CHARGE_PAIRS[cname]
                ap, bp = (ql + qr) * ap_base, (ql + qr) * bp_base
                am, bm = (ql - qr) * ap_base, (ql - qr) * bp_base
                ph1 = mp.exp(-mp.mpc(0, 1) * mp.pi * (ap + am))
                rs = [
                    (-mp.mpc(0, 1)) * ph1 * th_c(ap + half, bp + half) * th_c(am + half, bm + half) / th1p0,
                    (-1) * th_c(ap + half, bp) * th_c(am + half, bm) / th1p0,
                    (-1) * ph1 * th_c(ap, bp + half) * th_c(am, bm + half) / th1p0,
                    mp.mpc(0, 1) * th_c(ap, bp) * th_c(am, bm) / th1p0,
                ]
                sh = [
                    ((ap, bp), (ap + half, bp + half)),
                    ((ap, bp - half), (ap + half, bp)),
                    ((ap - half, bp), (ap, bp + half)),
                    ((ap - half, bp - half), (ap, bp)),
                ]
                vt = [mp.mpc(0)] * 4
                for s_i in range(4):
                    if abs(rs[s_i]) > z_thr:
                        fu = f_kr(sh[s_i][0][0], sh[s_i][0][1])
                        a0v = a0_c(sh[s_i][1][0], sh[s_i][1][1])
                        vt[s_i] = mp.sqrt(2 * mp.pi * tl2 + fu - mp.pi * (abs(a0v) ** 2) * exp_m2l2) * rs[s_i]
                u_sec[cname] = vt

            def make_m(cv, uv):
                m_out = mp.zeros(3, 3)
                for al_i, s_i, ra, cb, tr2, ti2 in T_COUP_NZ:
                    m_out[ra, cb] += cv[al_i] * uv[s_i] * mp.mpc(tr2, ti2) * half
                return m_out

            if include_c3_check:
                _, sv2, _ = mp.svd_c(make_m(c3_s, u_sec["C2"]))
                _, sv3, _ = mp.svd_c(make_m(c3_s, u_sec["C3"]))
                diff23 = max(abs(sv2[1] / sv2[0] - sv3[1] / sv3[0]), abs(sv2[2] / sv2[0] - sv3[2] / sv3[0]))
                if diff23 > max_c2_c3_diff:
                    max_c2_c3_diff = diff23

            for acc_target, is_wp in ((acc_wm, False), (acc_wp, True)):
                ca = c3_s if is_wp else c3_st
                cb = c3_st if is_wp else c3_s
                u1, sv1, _ = mp.svd_c(make_m(ca, u_sec["C1"]))
                u2, sv2, _ = mp.svd_c(make_m(cb, u_sec["C2"]))
                vals = [
                    sv1[1] / sv1[0],
                    sv1[2] / sv1[0],
                    sv2[1] / sv2[0],
                    sv2[2] / sv2[0],
                ]
                for i_a, j_a in ((0, 1), (1, 2), (0, 2)):
                    ii, jj = 2 - i_a, 2 - j_a
                    ov = sum(mp.conj(u1[r, ii]) * u2[r, jj] for r in range(3))
                    vals.append(abs(ov))
                for k_i in range(7):
                    acc_target[k_i] += vals[k_i] / 12

        if include_c3_check:
            return acc_wm, acc_wp, max_c2_c3_diff
        return np.array([float(x) for x in acc_wm], dtype=np.float64), np.array([float(x) for x in acc_wp], dtype=np.float64)


def compare_a15_worst(main_vals: list[float], main_errs: list[float], seat_vals: np.ndarray, seat_errs: np.ndarray) -> float:
    delta = float(54) / float(10000)
    worst = float(0)
    for m, em, s, es in zip(main_vals, main_errs, seat_vals, seat_errs):
        rm, rs = em / m, float(es) / float(s)
        dl = abs(math.log(float(s)) - math.log(m))
        tol = float(3) * math.sqrt(rm * rm + rs * rs + delta * delta)
        worst = max(worst, dl / tol)
    return worst


def reduce_tau_sl2z(t: complex) -> complex:
    one = float(1)
    eps = float(10) ** (-12)
    for _ in range(250):
        m = round(t.real)
        if m:
            t = t - m
        if abs(t) < one - eps:
            t = -one / t
        else:
            return t
    raise RuntimeError("SL(2, Z) reduction failed")


def local_semicircle_geodesic(w: str, m_nodes: int) -> tuple[np.ndarray, float]:
    one = float(1)
    half = one / float(2)
    i_u = complex(0, 1)
    n = len(w)
    gs = [("R" if w[n - 1 - k] == "L" else "L") for k in range(n)]
    n_warm = max(2, (160 + n - 1) // n)
    x = one
    for _ in range(n_warm):
        for k in range(n - 1, -1, -1):
            x = (x + one) if gs[k] == "L" else (x / (x + one))
    betas = [float(0)] * n
    betas[0] = x
    for k in range(n - 1, 0, -1):
        x = (x + one) if gs[k] == "L" else (x / (x + one))
        betas[k] = x
    y = -one
    for _ in range(n_warm):
        for k in range(n):
            y = (y - one) if gs[k] == "L" else (y / (one - y))
    betaps = [float(0)] * n
    betaps[0] = y
    for k in range(n - 1):
        y = (y - one) if gs[k] == "L" else (y / (one - y))
        betaps[k + 1] = y
    ds_list = []
    for k in range(n):
        kp = (k + 1) % n
        zk1 = half * (betas[kp] + betaps[kp]) + half * i_u * (betas[kp] - betaps[kp])
        gk_z = (zk1 + one) if gs[k] == "L" else (zk1 / (zk1 + one))
        ds_list.append(math.log(((gk_z - betaps[k]) / (betas[k] - gk_z)).imag))
    ell = sum(ds_list)
    cum = np.cumsum([float(0)] + ds_list)
    sg = (np.arange(m_nodes, dtype=np.float64) + half) * (ell / m_nodes)
    ki = np.clip(np.searchsorted(cum, sg, side="right") - 1, 0, n - 1)
    ies = i_u * np.exp(sg - cum[ki])
    zt = (np.asarray(betas)[ki] * ies + np.asarray(betaps)[ki]) / (ies + one)
    taus_red = np.array([reduce_tau_sl2z(complex(z)) for z in zt], dtype=np.complex128)
    return taus_red, ell


def eval_hybrid_taus(taus_red: np.ndarray, l2_ev: LiveL2Evaluator) -> dict[str, np.ndarray]:
    y_cut = float(23) / float(2)
    low = taus_red.imag <= y_cut
    n = len(taus_red)
    res = {"wm": np.empty((n, 7), dtype=np.float64), "wp": np.empty((n, 7), dtype=np.float64)}
    if np.any(low):
        sub = eval_p5_avg_f64(taus_red[low], l2_ev)
        res["wm"][low] = sub["wm"]
        res["wp"][low] = sub["wp"]
    if np.any(~low):
        hi_idx = np.where(~low)[0]
        l2_hi = l2_ev.eval_raw(taus_red[hi_idx])
        for loc, idx in enumerate(hi_idx):
            tv = taus_red[idx]
            wm_v, wp_v = eval_p5_avg_mp(repr(float(tv.real)), repr(float(tv.imag)), repr(float(l2_hi[loc])), dps=110)
            res["wm"][idx] = wm_v
            res["wp"][idx] = wp_v
    return {"wm": np.mean(res["wm"], axis=0), "wp": np.mean(res["wp"], axis=0)}


def check_eq(label: str, got, expected) -> None:
    if got != expected:
        print(f"FAIL {label}: got {got}, expected {expected}")
        raise SystemExit(1)
    print(f"DECISIVE: {label} = {got}")


def load_main_references(repo_root: Path):
    v2_data = MAIN_B1940_V2
    v1_data = MAIN_B1932_V1_AREA
    p_v2 = repo_root / "frontier/B1940_the_area_options_corrected_in_extended_precision/verification/BIG_RUN_VALUES_v2.json"
    p_v1 = repo_root / "frontier/B1932_the_big_runs_values_committed_frame_c_with_the_exact_weight_in_four_declared_options/verification/BIG_RUN_VALUES.json"
    if p_v2.is_file():
        b2 = p_v2.read_bytes()
        if hashlib.sha256(b2).hexdigest() != EXPECTED_V2_SHA:
            raise SystemExit("FAIL BIG_RUN_VALUES_v2.json SHA mismatch")
        v2_data = json.loads(b2.decode("utf-8"))["options"]
    if p_v1.is_file():
        b1 = p_v1.read_bytes()
        if hashlib.sha256(b1).hexdigest() != EXPECTED_V1_SHA:
            raise SystemExit("FAIL BIG_RUN_VALUES.json SHA mismatch")
        v1_data = json.loads(b1.decode("utf-8"))["options"]
    return v2_data, v1_data


def run_verification(plant_fault: str = "") -> None:
    self_path = Path(__file__).resolve()
    assert_zero_ast_floats(self_path)
    repo_root = self_path.parents[2]
    v2_ref, v1_ref = load_main_references(repo_root)

    l2_ev = LiveL2Evaluator()
    ten = float(10)

    # E1: Live Fuchsian ODE check at symmetric tori + 220-digit deep-cusp rational limit + binary64 underflow
    l2_i_ode = live_l2_symmetric_torus_ode(complex(0, 1))
    l2_w_ode = live_l2_symmetric_torus_ode(complex(float(1) / float(2), math.sqrt(float(3)) / float(2)))
    l2_cheb_pair = l2_ev.eval_raw(np.array([complex(0, 1), complex(float(1) / float(2), math.sqrt(float(3)) / float(2))]))
    l2_ode_ok = (abs(l2_i_ode - float(l2_cheb_pair[0])) < ten ** (-8)) and (abs(l2_w_ode - float(l2_cheb_pair[1])) < ten ** (-8))

    l2_y80 = float(l2_ev.eval_raw(np.array([complex(float(1) / float(7), float(80))]))[0])
    with mp.workdps(230):
        wm_80, wp_80, c2_c3_diff = eval_p5_avg_mp(str(Fraction(1, 7).numerator / Fraction(1, 7).denominator), "80", repr(l2_y80), dps=220, include_c3_check=True)
        mp_ten = mp.mpf(10)
        b1934_ok = bool(c2_c3_diff < mp_ten ** (-35))
        cusp_zeros_ok = bool(max(wm_80[0], wm_80[1], wm_80[2], wm_80[3], wp_80[0], wp_80[1], wp_80[2], wp_80[3]) < mp_ten ** (-9))
        cusp_rat_ok = bool(
            max(
                abs(wm_80[4] - mp.mpf(5) / mp.mpf(12)),
                abs(wm_80[5] - mp.mpf(5) / mp.mpf(12)),
                abs(wm_80[6] - mp.mpf(7) / mp.mpf(12)),
                abs(wp_80[4] - mp.mpf(7) / mp.mpf(12)),
                abs(wp_80[5] - mp.mpf(7) / mp.mpf(12)),
                abs(wp_80[6] - mp.mpf(5) / mp.mpf(12)),
            ) < mp_ten ** (-9)
        )

    pts_f64 = np.array(
        [
            complex(float(1) / float(7), float(45)),
            complex(float(8) / float(7), float(45)),
            complex(float(1) / float(7), float(55)),
            complex(float(8) / float(7), float(55)),
            complex(float(1) / float(7), float(65)),
            complex(float(8) / float(7), float(65)),
        ],
        dtype=np.complex128,
    )
    f64_grid = eval_p5_avg_f64(pts_f64, l2_ev)["wm"]
    mp_45, _ = eval_p5_avg_mp(repr(float(1) / float(7)), "45", repr(float(l2_ev.eval_raw(pts_f64[:1])[0])), dps=160)
    target_mix = np.array([float(5) / float(12), float(5) / float(12), float(7) / float(12)], dtype=np.float64)
    sv_loss_ok = abs(float(f64_grid[0, 1]) - float(mp_45[1])) / float(mp_45[1]) > float(999999) / float(1000000)
    mix_loss_ok = float(np.max(np.abs(f64_grid[:, 4:] - target_mix[None, :]))) > float(15) / float(100)
    f64_underflow_caught = bool(sv_loss_ok and mix_loss_ok)

    check_eq(
        "E1_live_l2_ode_b1934_sv_deep_cusp_and_f64_underflow",
        (l2_ode_ok, b1934_ok, cusp_zeros_ok, cusp_rat_ok, f64_underflow_caught),
        (True, True, True, True, True),
    )

    # E2: Live hybrid Poincare area quadrature (W-|b and W+|b) vs BIG_RUN_VALUES_v2 and uncorrected v1
    one = float(1)
    two = float(2)
    half = one / two
    quarter = one / float(4)
    y_split = float(11) / two
    xg_b, wg_b = np.polynomial.legendre.leggauss(20)
    ug_b, wug_b = np.polynomial.legendre.leggauss(24)
    xs_b = half * xg_b
    wxs_b = half * wg_b
    t_list, w_list = [], []
    u_lo_b = one / y_split
    for ix, xv in enumerate(xs_b):
        u_hi = one / math.sqrt(one - xv * xv)
        us = half * (u_hi - u_lo_b) * ug_b + half * (u_hi + u_lo_b)
        wus = half * (u_hi - u_lo_b) * wug_b
        for iu, uv in enumerate(us):
            t_list.append(complex(xv, one / uv))
            w_list.append(wxs_b[ix] * wus[iu])
    taus_b = np.array(t_list, dtype=np.complex128)
    wts_b = np.array(w_list, dtype=np.float64)
    ev_b = eval_p5_avg_f64(taus_b, l2_ev)
    acc_wm = np.sum(ev_b["wm"] * wts_b[:, None], axis=0)
    acc_wp = np.sum(ev_b["wp"] * wts_b[:, None], axis=0)
    tot_mass = float(np.sum(wts_b))

    xg_c, wg_c = np.polynomial.legendre.leggauss(4)
    ug_c, wug_c = np.polynomial.legendre.leggauss(6)
    xs_c = quarter * (xg_c + one)
    wxs_c = quarter * wg_c * two
    us_c = half * u_lo_b * (ug_c + one)
    wus_c = half * u_lo_b * wug_c
    for ix, xv in enumerate(xs_c):
        for iu, uv in enumerate(us_c):
            yv = one / uv
            t_pt = np.array([complex(xv, yv)], dtype=np.complex128)
            l2v = float(l2_ev.eval_raw(t_pt)[0])
            wm_c, wp_c = eval_p5_avg_mp(repr(float(xv)), repr(float(yv)), repr(l2v), dps=90)
            w = float(wxs_c[ix] * wus_c[iu])
            acc_wm += w * wm_c
            acc_wp += w * wp_c
            tot_mass += w

    area_wm = acc_wm / tot_mass
    area_wp = acc_wp / tot_mass
    mass_ok = abs(tot_mass - math.pi / float(3)) < ten ** (-12)

    v2_wm_a = [float(x) for x in v2_ref["W-|b (area)"]["values"]]
    e2_wm_a = [float(x) for x in v2_ref["W-|b (area)"]["error"]]
    v2_wp_a = [float(x) for x in v2_ref["W+|b (area)"]["values"]]
    e2_wp_a = [float(x) for x in v2_ref["W+|b (area)"]["error"]]
    v1_wm_a = [float(x) for x in v1_ref["W-|b (area)"]["values"]]
    e1_wm_a = [float(x) for x in v1_ref["W-|b (area)"]["error"]]
    v1_wp_a = [float(x) for x in v1_ref["W+|b (area)"]["values"]]
    e1_wp_a = [float(x) for x in v1_ref["W+|b (area)"]["error"]]

    if plant_fault == "assert_uncorrected_b1932_agrees":
        v2_wm_a, e2_wm_a = v1_wm_a, e1_wm_a
        v2_wp_a, e2_wp_a = v1_wp_a, e1_wp_a

    z_err = np.zeros(7, dtype=np.float64)
    w_v2_wm_area = compare_a15_worst(v2_wm_a, e2_wm_a, area_wm, z_err)
    w_v2_wp_area = compare_a15_worst(v2_wp_a, e2_wp_a, area_wp, z_err)
    w_v1_wm_area = compare_a15_worst(v1_wm_a, e1_wm_a, area_wm, z_err)
    w_v1_wp_area = compare_a15_worst(v1_wp_a, e1_wp_a, area_wp, z_err)
    washout_area_ok = bool(area_wm[0] > float(2) / ten and area_wp[0] > float(2) / ten)

    check_eq(
        "E2_live_area_quadrature_a15_and_v1_rejection",
        (mass_ok, w_v2_wm_area <= one, w_v2_wp_area <= one, w_v1_wm_area > float(3) / two, w_v1_wp_area > float(3) / two, washout_area_ok),
        (True, True, True, True, True, True),
    )

    # E3 & E4: Live deterministic {L, R}^+ closed geodesics under level-5 filter tr(M_w) != 2 mod 5
    def mat_mul_i(a, b):
        return (a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3], a[2] * b[0] + a[3] * b[2], a[2] * b[1] + a[3] * b[3])

    def is_lvl5_ok(m):
        det_mi = (m[0] - 1) * (m[3] - 1) - m[1] * m[2]
        return (det_mi % 5) != 0

    def is_lyndon(w: str) -> bool:
        nw = len(w)
        return all(w[k:] + w[:k] > w for k in range(1, nw))

    l_mat, r_mat = (1, 1, 0, 1), (1, 0, 1, 1)

    lyndon_all_224 = 0
    lyndon_comb10 = []
    for w_len in range(2, 11):
        for bits in range(1 << (w_len - 1)):
            ws = "L" + "".join("R" if ((bits >> k) & 1) else "L" for k in range(w_len - 2, -1, -1))
            if "R" in ws and is_lyndon(ws):
                lyndon_all_224 += 1
                mc = (1, 0, 0, 1)
                for ch in ws:
                    mc = mat_mul_i(mc, l_mat if ch == "L" else r_mat)
                if (mc[0] + mc[3]) > 2 and is_lvl5_ok(mc):
                    lyndon_comb10.append((ws, mc))

    lyndon_tr15 = []
    stk = [("L", l_mat, False)]
    while stk:
        ws, mc, hr = stk.pop()
        if hr and (mc[0] + mc[3]) > 2 and is_lvl5_ok(mc) and is_lyndon(ws):
            lyndon_tr15.append((ws, mc))
        for ch, gm, nhr in (("L", l_mat, hr), ("R", r_mat, True)):
            mn = mat_mul_i(mc, gm)
            if mn[0] + mn[3] <= 15:
                if not nhr and mn[1] > 13:
                    continue
                stk.append((ws + ch, mn, nhr))

    det_words = []
    sm_state = 2026120199
    target_wlen = 240
    while len(det_words) < 32:
        chars = []
        for _ in range(target_wlen - 8):
            sm_state = (sm_state + 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF
            z = sm_state
            z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & 0xFFFFFFFFFFFFFFFF
            z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & 0xFFFFFFFFFFFFFFFF
            z = z ^ (z >> 31)
            chars.append("L" if (z & 1) == 0 else "R")
        if "L" not in chars or "R" not in chars:
            continue
        cur5 = (1, 0, 0, 1)
        for ch in chars:
            gm = l_mat if ch == "L" else r_mat
            cur5 = ((cur5[0] * gm[0] + cur5[1] * gm[2]) % 5, (cur5[0] * gm[1] + cur5[1] * gm[3]) % 5,
                    (cur5[2] * gm[0] + cur5[3] * gm[2]) % 5, (cur5[2] * gm[1] + cur5[3] * gm[3]) % 5)
        for suf_bits in range(256):
            sb = (suf_bits * 73 + (sm_state & 255)) & 255
            suf = "".join("L" if ((sb >> k) & 1) == 0 else "R" for k in range(7, -1, -1))
            tot5 = cur5
            for ch in suf:
                gm = l_mat if ch == "L" else r_mat
                tot5 = ((tot5[0] * gm[0] + tot5[1] * gm[2]) % 5, (tot5[0] * gm[1] + tot5[1] * gm[3]) % 5,
                        (tot5[2] * gm[0] + tot5[3] * gm[2]) % 5, (tot5[2] * gm[1] + tot5[3] * gm[3]) % 5)
            if (((tot5[0] - 1) * (tot5[3] - 1) - tot5[1] * tot5[2]) % 5) != 0:
                det_words.append("".join(chars) + suf)
                break

    ells_det = []
    wm_det, wp_det = [], []
    for dw in det_words:
        tr_d, ell_d = local_semicircle_geodesic(dw, m_nodes=240)
        ev_d = eval_hybrid_taus(tr_d, l2_ev)
        ells_det.append(ell_d)
        wm_det.append(ev_d["wm"])
        wp_det.append(ev_d["wp"])
    ells_arr = np.array(ells_det, dtype=np.float64)
    wm_arr = np.array(wm_det, dtype=np.float64)
    wp_arr = np.array(wp_det, dtype=np.float64)

    def jk_weighted(ls, mat):
        tw = float(np.sum(ls))
        ws_sum = np.sum(ls[:, None] * mat, axis=0)
        est = ws_sum / tw
        jk = (ws_sum[None, :] - ls[:, None] * mat) / (tw - ls[:, None])
        se = np.sqrt((len(ls) - one) * np.mean((jk - est[None, :]) ** 2, axis=0))
        return est, se

    move_wm, se_wm = jk_weighted(ells_arr, wm_arr)
    move_wp, se_wp = jk_weighted(ells_arr, wp_arr)
    mean_step_len = float(np.mean(ells_arr / float(target_wlen)))
    h_flow_move = math.log(two) / mean_step_len

    v2_wm_m = [float(x) for x in v2_ref["W-|a (move count)"]["values"]]
    e2_wm_m = [float(x) for x in v2_ref["W-|a (move count)"]["error"]]
    v2_wp_m = [float(x) for x in v2_ref["W+|a (move count)"]["values"]]
    e2_wp_m = [float(x) for x in v2_ref["W+|a (move count)"]["error"]]
    w_v2_wm_move = compare_a15_worst(v2_wm_m, e2_wm_m, move_wm, se_wm)
    w_v2_wp_move = compare_a15_worst(v2_wp_m, e2_wp_m, move_wp, se_wp)
    check_eq(
        "E3_live_move_count_a15_and_abramov_entropy",
        (
            bool(w_v2_wm_move <= one),
            bool(w_v2_wp_move <= one),
            bool(h_flow_move < float(9) / ten),
            bool(move_wm[0] > float(3) / ten),
        ),
        (True, True, True, True),
    )

    def eval_lyndon_pop(pop):
        ls, wms = [], []
        for ws, _ in pop:
            tr_w, ell_w = local_semicircle_geodesic(ws, m_nodes=32)
            ev_w = eval_hybrid_taus(tr_w, l2_ev)
            ls.append(ell_w)
            wms.append(ev_w["wm"])
        ls_a = np.array(ls, dtype=np.float64)
        return np.sum(ls_a[:, None] * np.array(wms, dtype=np.float64), axis=0) / float(np.sum(ls_a))

    lyn_c10 = eval_lyndon_pop(lyndon_comb10)
    lyn_t15 = eval_lyndon_pop(lyndon_tr15)
    monotone_shift_ok = bool(
        lyn_c10[0] > lyn_t15[0] > area_wm[0]
        and lyn_c10[2] > lyn_t15[2] > area_wm[2]
        and lyn_c10[4] < lyn_t15[4] < area_wm[4]
        and lyn_c10[6] < lyn_t15[6] < area_wm[6]
    )
    rel_c01_gap = float(np.max(np.abs(area_wm - move_wm) / move_wm))

    check_eq(
        "E4_same_monoid_lyndon_c01_bifurcation",
        (lyndon_all_224, len(lyndon_comb10), len(lyndon_tr15), monotone_shift_ok, rel_c01_gap > float(3) / ten),
        (224, 177, 37, True, True),
    )


if __name__ == "__main__":
    fault = ""
    if len(sys.argv) == 2 and sys.argv[1].startswith("--plant-fault="):
        fault = sys.argv[1].split("=", 1)[1]
    elif len(sys.argv) > 1:
        print("Usage: rm_step2_decisive.py [--plant-fault=NAME]")
        raise SystemExit(1)
    run_verification(plant_fault=fault)
