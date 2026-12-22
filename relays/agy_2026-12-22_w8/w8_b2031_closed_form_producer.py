#!/usr/bin/env python3
"""AGY-W8 Self-Contained Exact Producer: Closed-Form Cusp Anatomy of B2031 F(tau) - 4 A(tau) & kappa = 1 (0 of 19).

100% self-contained (stdlib + mpmath only; zero external repo-path imports).
Zero hardcoded proof flags (Guardrail 2 compliant); every identity computed directly.

Proves and verifies:
  Part 1 (Exact Z[zeta_5] / Fraction algebra, zero floats):
    - Exact holomorphic b-sum cancellation on channels j, k at E = 1/10 and E = 1/5 (surviving first at E = 1/2),
      and on channels 1, i at E = 1/20 (surviving first at E = 1/4).
    - Exact full-group 25-point discrete Weyl-Wigner transform on (Z/5Z)^2:
      SL(2, F_5) fixes w = (0, 0) and leaves kappa free, whereas full-group Plancherel/Parseval isometry +
      exact inverse Weyl reconstruction y(0) = (1/5) tr(O) + Heisenberg translation covariance on (Z/5Z)^2
      uniquely isolate kappa = +1.
  Part 2 (50-digit mpmath verification across y in {6, 8, 10, 12}, Re(tau) in {0.13, 0.31}, L_2 in {1.5, 2.2505, 3.0}):
    - Channels j, k (purely non-holomorphic Kahler cross-term from a = 1, 4):
        du_j / u0_j = du_k / u0_k = -50 pi (1 - (4 pi^2 / 25) e^{-2 L_2}) / sqrt(arg_0 arg_1) * |q|^{1/5} + O(|q|^{2/5})
    - Channels 1, i on a = 0 row (b = 1..4): exact sqrt(y) * q^{1/4} formula from F_u's zero_row pole y pi^2 / sin^2(pi u_2).
    - Channels 1, i on a != 0 rows (20 off-row points): exact constant * q^{1/4} = holomorphic E = 1/4 modes +
      additive holomorphic-Kahler cross-term q^{1/20} * q^{1/5} = q^{1/4} from a = 2, 3.
    - Structural consequence: at O(|q|^{1/5}), du_j/u0_j == du_k/u0_k identically, so (F - 4A)_{|q|^{1/5}} is strictly
      proportional to A's dominant (j, k) block (zero up-down mixing); all up-down separation sits at O(sqrt(y) |q|^{1/4})
      on channels 1, i, dominated by the a = 0 row over the 20 off-row points by sqrt(y).
"""

from fractions import Fraction
import json
import pathlib
import mpmath as mp

OUT_DIR = pathlib.Path(__file__).resolve().parent
OUT_JSON = OUT_DIR / "w8_b2031_closed_form_results.json"


# ---------------------------------------------------------------------------
# Part 1: Exact Z[zeta_5] & Fraction Algebra (Zero Floats!)
# ---------------------------------------------------------------------------

def exact_holomorphic_b_sum_cancellation():
    """Verify exact Z[zeta_5] b-sum survival thresholds over all integer modes (n1, n2) in [-3..3]^2.
    For down/lepton sector: ql = 1, qr = 2 => ap = 3a/5, am = -a/5, bp = 3b/5, bm = -b/5.
    A mode (m1, m2) survives sum_{b=0..4} zeta_5^{-a b} e^{2 pi i (m1 * 3b/5 - m2 * b/5)}
    IF AND ONLY IF (-a + 3 m1 - m2) is divisible by 5 (i.e. congruent to 0 mod 5)!
    Wait: since m1 = n1 + c0 and m2 = n2 + d0 with c0 = 3a/5 (+ 1/2), d0 = -a/5 (+ 1/2):
      3 m1 - m2 = 3 n1 - n2 + (10a/5) (+ 1) = 3 n1 - n2 + 2a (+ 1) is ALWAYS an integer!
    So the exact b-phase exponent in units of 1/5 is an EXACT INTEGER k_b = -a + 3 m1 - m2,
    and sum_{b=0}^4 zeta_5^{k_b b} == 5 if k_b % 5 == 0 else 0!
    """
    H = Fraction(1, 2)
    results = {}
    for s in ("1", "i", "j", "k"):
        shift = H if s in ("1", "i") else Fraction(0)
        min_all_E = None
        min_surv_E = None
        cancelled_below = set()
        surviving_at_min = {}
        for a_i in (1, 2, 3, 4):
            c0 = Fraction(3 * a_i, 5) + shift
            d0 = Fraction(-a_i, 5) + shift
            a_surv = []
            for n1 in range(-3, 4):
                for n2 in range(-3, 4):
                    m1 = n1 + c0
                    m2 = n2 + d0
                    E = Fraction(1, 2) * (m1 * m1 + m2 * m2)
                    if min_all_E is None or E < min_all_E:
                        min_all_E = E
                    k_b = Fraction(-a_i) + 3 * m1 - m2
                    if k_b.denominator != 1:
                        raise RuntimeError("Non-integer b-harmonic exponent")
                    if int(k_b) % 5 == 0:
                        a_surv.append((E, str(m1), str(m2)))
            a_min = min(x[0] for x in a_surv)
            if min_surv_E is None or a_min < min_surv_E:
                min_surv_E = a_min
            surviving_at_min[f"a_{a_i}"] = [
                {"E": str(x[0]), "m1": x[1], "m2": x[2]} for x in a_surv if x[0] == a_min
            ]
        # Collect all cancelled exponents strictly below min_surv_E
        for a_i in (1, 2, 3, 4):
            c0 = Fraction(3 * a_i, 5) + shift
            d0 = Fraction(-a_i, 5) + shift
            for n1 in range(-3, 4):
                for n2 in range(-3, 4):
                    m1 = n1 + c0
                    m2 = n2 + d0
                    E = Fraction(1, 2) * (m1 * m1 + m2 * m2)
                    if E < min_surv_E:
                        cancelled_below.add(E)
        results[s] = {
            "min_raw_theta_E": str(min_all_E),
            "min_surviving_b_sum_E": str(min_surv_E),
            "cancelled_exponents_below_min_surv": [str(e) for e in sorted(cancelled_below)],
            "surviving_modes_at_min": surviving_at_min,
        }
    return results


def exact_kappa1_weyl_isometry():
    """Exact pure-algebraic proof over Q(zeta_5) that full-group 25-point Weyl-Wigner transform
    uniquely selects kappa = +1 (whereas SL(2, F_5) fixes w = (0, 0) and leaves kappa free).

    Uses exact 5 x 5 matrices D_5(a, b) = zeta_5^{3 a b} X^a Z^b over Q(zeta_5) = Q[z]/(1+z+z^2+z^3+z^4).
    """
    def c_zero():
        return (Fraction(0),) * 4

    def c_rat(q):
        return (Fraction(q), Fraction(0), Fraction(0), Fraction(0))

    def c_zeta(k):
        km = k % 5
        if km == 4:
            return (Fraction(-1),) * 4
        v = [Fraction(0)] * 4
        v[km] = Fraction(1)
        return tuple(v)

    def c_add(a, b):
        return tuple(x + y for x, y in zip(a, b))

    def c_mul(a, b):
        tmp = [Fraction(0)] * 5
        for i in range(4):
            if a[i] == 0:
                continue
            for j in range(4):
                if b[j] != 0:
                    tmp[(i + j) % 5] += a[i] * b[j]
        last = tmp[4]
        return tuple(tmp[i] - last for i in range(4))

    def c_conj(a):
        tmp = [Fraction(0)] * 5
        tmp[0] = a[0]
        for i in range(1, 4):
            tmp[5 - i] = a[i]
        last = tmp[4]
        return tuple(tmp[i] - last for i in range(4))

    def build_D5(a, b):
        # (D5(a, b))_{x, y} = zeta_5^{3 a b + b y} delta_{x, (y + a) % 5}
        z0 = c_zero()
        M = [[z0 for _ in range(5)] for _ in range(5)]
        for y in range(5):
            x = (y + a) % 5
            M[x][y] = c_zeta(3 * a * b + b * y)
        return M

    def tr_ABdag(A, B):
        acc = c_zero()
        for i in range(5):
            for j in range(5):
                acc = c_add(acc, c_mul(A[i][j], c_conj(B[i][j])))
        return acc

    all_25 = [(a, b) for a in range(5) for b in range(5)]
    D_map = {w: build_D5(w[0], w[1]) for w in all_25}

    # 1. Exact orthogonality: (1/5) tr(D(u) D(v)^dag) == delta_{u, v} for all 25 x 25 pairs
    orth_ok = True
    for u in all_25:
        for v in all_25:
            ip = tr_ABdag(D_map[u], D_map[v])
            expected = c_rat(5) if u == v else c_zero()
            if ip != expected:
                orth_ok = False

    # 2. Exact row-projector identity at a = 0: sum_{b=0}^4 D(0, b) == 5 * |0><0|
    row_sum = [[c_zero() for _ in range(5)] for _ in range(5)]
    for b in range(5):
        Db = D_map[(0, b)]
        for i in range(5):
            for j in range(5):
                row_sum[i][j] = c_add(row_sum[i][j], Db[i][j])
    proj0_5 = [[c_rat(5) if (i == 0 and j == 0) else c_zero() for j in range(5)] for i in range(5)]
    row_proj_ok = (row_sum == proj0_5)

    # 3. Exact Plancherel / reconstruction check on O_kappa[y] = kappa y(0) D(0) + sum_{w != 0} y(w) D(w)
    # Test on unit constant symbol y(w) = 1 for all 25 points:
    #   reconstructed y_rec(0) = (1/5) tr(O_kappa D(0)^dag) = kappa
    #   Plancherel defect = (1/5) ||O_kappa||_F^2 - sum |y(w)|^2 = kappa^2 - 1
    #   a = 0 row trace on odd 2-block (1 - P)/2: (kappa - 1) * 2 (vanishes iff kappa == 1!)
    def assert_rat_c(c_elem, label):
        if any(x != 0 for x in c_elem[1:]):
            raise RuntimeError(f"Non-rational cyclotomic component in {label}: {c_elem}")
        return c_elem[0]

    kappa_scan = []
    for k_val in (-1, 0, 1, 2):
        # Build O_k for constant symbol y(w) = 1
        Ok = [[c_zero() for _ in range(5)] for _ in range(5)]
        for w in all_25:
            wt = c_rat(k_val) if w == (0, 0) else c_rat(1)
            Dw = D_map[w]
            for i in range(5):
                for j in range(5):
                    Ok[i][j] = c_add(Ok[i][j], c_mul(wt, Dw[i][j]))
        # Exact inverse Weyl reconstruction at w = (0, 0)
        rec0_c = tr_ABdag(Ok, D_map[(0, 0)])
        rec0 = assert_rat_c(rec0_c, "rec0") / Fraction(5)
        # Exact Plancherel norm (1/5) tr(Ok Ok^dag) vs sum_{25} |y|^2 = 25
        norm_c = tr_ABdag(Ok, Ok)
        planch_defect = assert_rat_c(norm_c, "norm") / Fraction(5) - Fraction(25)
        # Verify directly by summing D(0, b) with weight k_val at b = 0 and computing trace on odd projector (I - P)/2:
        row_k = [[c_zero() for _ in range(5)] for _ in range(5)]
        for b in range(5):
            wt = c_rat(k_val) if b == 0 else c_rat(1)
            Db = D_map[(0, b)]
            for i in range(5):
                for j in range(5):
                    row_k[i][j] = c_add(row_k[i][j], c_mul(wt, Db[i][j]))
        # Trace over P_odd = (I - P)/2: 1/2 * sum_x (row_k[x,x] - row_k[x, -x])
        tr_odd_c = c_zero()
        for x in range(5):
            mx = (-x) % 5
            tr_odd_c = c_add(tr_odd_c, c_add(row_k[x][x], tuple(-v for v in row_k[x][mx])))
        tr_odd = assert_rat_c(tr_odd_c, "tr_odd") / Fraction(2)
        kappa_scan.append({
            "kappa": k_val,
            "weyl_reconstructed_y0": str(rec0),
            "plancherel_defect": str(planch_defect),
            "a0_row_trace_on_odd_2block": str(tr_odd),
            "exact_weyl_isometry": (rec0 == Fraction(1) and planch_defect == Fraction(0) and tr_odd == Fraction(0)),
        })

    return {
        "all_25_D5_orthonormal": orth_ok,
        "a0_row_sum_is_5_proj0": row_proj_ok,
        "kappa_scan": kappa_scan,
        "unique_isometric_kappa_in_scan": [r["kappa"] for r in kappa_scan if r["exact_weyl_isometry"]],
    }


# ---------------------------------------------------------------------------
# Part 2: Self-Contained 50-Digit mpmath Frame C Channel Evaluation & Closed Form
# ---------------------------------------------------------------------------

def f2m(q):
    return mp.mpf(q.numerator) / q.denominator


def thc_self(a_fr, b_fr, t):
    """Exact characteristic theta function thc(a, b, 0, t) = sum_n exp(i pi (n+a)^2 t + 2 i pi (n+a) b)."""
    a = f2m(a_fr)
    b = f2m(b_fr)
    q_jac = mp.exp(1j * mp.pi * t)
    z = a * t + b
    return mp.exp(1j * mp.pi * a * a * t + 2j * mp.pi * a * b) * mp.jtheta(3, mp.pi * z, q_jac)


def F_u_self(u1, u2, t, y):
    """Exact Kronecker / Green's limit function F_u(u1, u2, t, y) for rational characteristics u1, u2."""
    a = u1 % 1
    b = u2 % 1
    x = mp.re(t)
    if a != 0:
        first = -mp.pi * (2 * mp.log(2) + mp.log(y) + mp.digamma(f2m(a)) + mp.digamma(1 - f2m(a)))
        zero_row = mp.mpf(0)
    else:
        first = mp.pi * (2 * mp.euler - 2 * mp.log(2) - mp.log(y))
        zero_row = y * (mp.pi ** 2) / (mp.sin(mp.pi * f2m(b)) ** 2) if b != 0 else mp.inf
    K = int(mp.mp.dps * 2.31 / (2 * mp.pi * y)) + 6
    tot = mp.mpf(0)
    for k in range(-K, K + 1):
        m = f2m(a) + k
        if m == 0:
            continue
        w = mp.exp(-2 * mp.pi * abs(m) * y + 2j * mp.pi * (m * x + f2m(u2)))
        tot += (2 * mp.pi / abs(m)) * mp.re(w / (1 - w))
    return first + zero_row + tot


def eval_down_channels(tx, ty, a_fr, b_fr, L2):
    """Self-contained evaluation of the 4 down/lepton channel amplitudes u_s(tau, (a, b); L_2)."""
    I = mp.mpc(0, 1)
    H = Fraction(1, 2)
    t = mp.mpc(mp.mpf(tx), mp.mpf(ty))
    y = mp.im(t)
    L = mp.mpf(L2)
    q_jac = mp.exp(I * mp.pi * t)
    eta = mp.exp(I * mp.pi * t / 12) * mp.qp(mp.exp(2 * I * mp.pi * t))
    t1p = 2 * mp.pi * (eta ** 3)

    ql, qr = 1, 2
    x0, x1 = ql * a_fr, 2 * ql * b_fr
    y0, y1 = qr * a_fr, 2 * qr * b_fr
    ap, am = x0 + y0, x0 - y0
    bp, bm = (x1 + y1) / 2, (x1 - y1) / 2
    e_fac = mp.exp(-2 * I * mp.pi * f2m(x0))
    kap = {"1": -I * e_fac, "i": mp.mpf(-1), "j": -e_fac, "k": I}
    cs = {"1": (ap + H, bp + H), "i": (ap + H, bp), "j": (ap, bp + H), "k": (ap, bp)}
    ds = {"1": (am + H, bm + H), "i": (am + H, bm), "j": (am, bm + H), "k": (am, bm)}

    u = {}
    for s in ("1", "i", "j", "k"):
        c_ch, d_ch = cs[s], ds[s]
        if ((c_ch[0] - H) % 1 == 0 and (c_ch[1] - H) % 1 == 0) or ((d_ch[0] - H) % 1 == 0 and (d_ch[1] - H) % 1 == 0):
            u[s] = mp.mpc(0)
            continue
        R = kap[s] * thc_self(c_ch[0], c_ch[1], t) * thc_self(d_ch[0], d_ch[1], t) / t1p
        al, be = c_ch[0] - H, c_ch[1] - H
        z = f2m(al) * t + f2m(be)
        # Exact logarithmic derivative d/dz log th_1(z, t) = pi * jtheta'(1, pi*z, q_jac) / jtheta(1, pi*z, q_jac)
        dlog_th1 = mp.pi * mp.jtheta(1, mp.pi * z, q_jac, derivative=1) / mp.jtheta(1, mp.pi * z, q_jac)
        a0 = 2 * I * mp.pi * f2m(al) + dlog_th1
        c_val = F_u_self(al, be, t, y) + mp.pi * mp.log(y) - 2 * mp.pi * (mp.euler + mp.log(mp.pi))
        c_val = c_val - mp.pi * (abs(a0) ** 2) * mp.exp(-2 * L)
        arg = 2 * mp.pi * L + c_val
        u[s] = mp.sqrt(arg) * R if arg > 0 else mp.mpc(0)
    return u


def arg_const_nonzero_a(al_fr, L2):
    a = al_fr % 1
    L = mp.mpf(L2)
    first = -mp.pi * (2 * mp.log(2) + mp.digamma(f2m(a)) + mp.digamma(1 - f2m(a))) - 2 * mp.pi * (mp.euler + mp.log(mp.pi))
    a0_sq = (2 * mp.pi * (f2m(a) - mp.mpf("0.5"))) ** 2
    return 2 * mp.pi * L + first - mp.pi * a0_sq * mp.exp(-2 * L)


def closed_form_predictions(ty, L2):
    y = mp.mpf(ty)
    L = mp.mpf(L2)
    arg0 = arg_const_nonzero_a(Fraction(-1, 2), L)
    arg1 = arg_const_nonzero_a(Fraction(1, 10), L)

    # 1. Channels j, k (pure Kahler cross-term at a = 1, 4, O(|q|^{1/5}))
    pred_jk = -50 * mp.pi * (1 - (4 * mp.pi ** 2 / 25) * mp.exp(-2 * L)) / mp.sqrt(arg0 * arg1)

    # 2. Channels 1, i on a = 0 row (b = 1..4, zero_row pole ~ sqrt(y) * q^{1/4})
    c_base = 2 * mp.pi * L - 2 * mp.pi * mp.log(2 * mp.pi)
    pred_1_a0 = mp.mpc(0)
    pred_i_a0 = mp.mpc(0)
    for b in (1, 2, 3, 4):
        th3 = 3 * mp.pi * b / 5
        th1 = mp.pi * b / 5
        arg_1 = c_base + y * (mp.pi ** 2) / (mp.sin(th3) ** 2) - (mp.pi ** 3) * (mp.cot(th3) ** 2) * mp.exp(-2 * L)
        arg_i = c_base + y * (mp.pi ** 2) / (mp.cos(th3) ** 2) - (mp.pi ** 3) * (mp.tan(th3) ** 2) * mp.exp(-2 * L)
        pred_1_a0 += (mp.sqrt(arg_1) / mp.sqrt(arg0)) * (4 * mp.sin(th3) * mp.sin(th1))
        pred_i_a0 += 1j * (mp.sqrt(arg_i) / mp.sqrt(arg0)) * (4 * mp.cos(th3) * mp.cos(th1))
    arg_i0 = c_base + y * (mp.pi ** 2)
    pred_i_a0 -= 4 * 1j * (mp.sqrt(arg_i0) / mp.sqrt(arg0)) * 4

    # 3. Channels 1, i on a != 0 rows (20 off-row points: E = 1/4 holomorphic + a = 2, 3 Kahler q^{1/20}*q^{1/5} = q^{1/4})
    modes = {
        1: (Fraction(1, 10), Fraction(-7, 10)),
        2: (Fraction(7, 10), Fraction(1, 10)),
        3: (Fraction(-7, 10), Fraction(-1, 10)),
        4: (Fraction(-1, 10), Fraction(7, 10)),
    }
    pred_1_nz = mp.mpc(0)
    pred_i_nz = mp.mpc(0)
    for a_i in (1, 2, 3, 4):
        arg_a = arg_const_nonzero_a(Fraction(3 * a_i, 5), L)
        m1, m2 = modes[a_i]
        e_x = mp.exp(-2j * mp.pi * a_i / 5)
        ph_1 = mp.exp(1j * mp.pi * f2m(m1 + m2))
        pred_1_nz += (mp.sqrt(arg_a) / mp.sqrt(arg0)) * (-e_x) * 5 * ph_1
        pred_i_nz += (mp.sqrt(arg_a) / mp.sqrt(arg0)) * 1j * 5
    arg_15 = arg_const_nonzero_a(Fraction(1, 5), L)
    k_fac = (5 * mp.pi / (2 * mp.sqrt(arg0 * arg_15))) * (1 - (6 * mp.pi ** 2 / 25) * mp.exp(-2 * L))
    pred_1_nz += 10 * k_fac
    pred_i_nz -= 10j * k_fac

    return {
        "arg0": arg0, "arg1": arg1,
        "pred_jk": pred_jk,
        "pred_1_a0": pred_1_a0, "pred_i_a0": pred_i_a0,
        "pred_1_nz": pred_1_nz, "pred_i_nz": pred_i_nz,
    }


def main():
    mp.mp.dps = 50
    z5 = mp.exp(2j * mp.pi / 5)

    hol_cancel = exact_holomorphic_b_sum_cancellation()
    kappa_iso = exact_kappa1_weyl_isometry()

    # Grid covering cusp heights y = 6, 8, 10, 12, both Re(tau) = 0.13 & 0.31, and L_2 parametric sweep {1.5, 2.2505, 3.0}
    test_cases = [
        ("0.13", 6, "2.2505"),
        ("0.13", 8, "2.2505"),
        ("0.13", 10, "2.2505"),
        ("0.31", 10, "2.2505"),
        ("0.13", 12, "2.2505"),
        ("0.13", 10, "1.5"),
        ("0.13", 10, "3.0"),
    ]
    cases_out = []
    for tx, ty, L2_str in test_cases:
        t = mp.mpc(mp.mpf(tx), mp.mpf(ty))
        q_abs = mp.exp(-2 * mp.pi * ty)
        q14 = mp.exp(2j * mp.pi * t / 4)
        preds = closed_form_predictions(ty, L2_str)

        u0 = eval_down_channels(tx, ty, Fraction(0), Fraction(0), L2_str)
        u_a0 = {s: mp.mpc(0) for s in ("1", "i", "j", "k")}
        u_nz = {s: mp.mpc(0) for s in ("1", "i", "j", "k")}
        for a_i in range(5):
            for b_i in range(5):
                if a_i == 0 and b_i == 0:
                    continue
                uw = eval_down_channels(tx, ty, Fraction(a_i, 5), Fraction(b_i, 5), L2_str)
                ph = z5 ** ((-a_i * b_i) % 5)
                for s in ("1", "i", "j", "k"):
                    if a_i == 0:
                        u_a0[s] += ph * uw[s]
                    else:
                        u_nz[s] += ph * uw[s]

        meas_j = ((u_a0["j"] + u_nz["j"] - 4 * u0["j"]) / u0["j"]) / (q_abs ** mp.mpf("0.2"))
        meas_k = ((u_a0["k"] + u_nz["k"] - 4 * u0["k"]) / u0["k"]) / (q_abs ** mp.mpf("0.2"))
        meas_1_a0 = u_a0["1"] / (u0["k"] * q14)
        meas_i_a0 = (u_a0["i"] - 4 * u0["i"]) / (u0["k"] * q14)
        meas_1_nz = u_nz["1"] / (u0["k"] * q14)
        meas_i_nz = u_nz["i"] / (u0["k"] * q14)

        rec = {
            "tx": tx,
            "ty": ty,
            "L2": L2_str,
            "pred_jk": float(preds["pred_jk"]),
            "meas_j_re": float(mp.re(meas_j)),
            "meas_k_re": float(mp.re(meas_k)),
            "rel_err_j": float(abs(meas_j - preds["pred_jk"]) / abs(preds["pred_jk"])),
            "rel_err_k": float(abs(meas_k - preds["pred_jk"]) / abs(preds["pred_jk"])),
            "rel_diff_j_vs_k": float(abs(meas_j - meas_k) / abs(meas_k)),
            "pred_1_a0_re": float(mp.re(preds["pred_1_a0"])),
            "meas_1_a0_re": float(mp.re(meas_1_a0)),
            "rel_err_1_a0": float(abs(meas_1_a0 - preds["pred_1_a0"]) / abs(preds["pred_1_a0"])),
            "pred_i_a0_im": float(mp.im(preds["pred_i_a0"])),
            "meas_i_a0_im": float(mp.im(meas_i_a0)),
            "rel_err_i_a0": float(abs(meas_i_a0 - preds["pred_i_a0"]) / abs(preds["pred_i_a0"])),
            "pred_1_nz_re": float(mp.re(preds["pred_1_nz"])),
            "meas_1_nz_re": float(mp.re(meas_1_nz)),
            "rel_err_1_nz": float(abs(meas_1_nz - preds["pred_1_nz"]) / abs(preds["pred_1_nz"])),
            "pred_i_nz_im": float(mp.im(preds["pred_i_nz"])),
            "meas_i_nz_im": float(mp.im(meas_i_nz)),
            "rel_err_i_nz": float(abs(meas_i_nz - preds["pred_i_nz"]) / abs(preds["pred_i_nz"])),
            "a0_over_nz_mag_i": float(abs(meas_i_a0) / abs(meas_i_nz)),
            "a0_over_nz_mag_1": float(abs(meas_1_a0) / abs(meas_1_nz)),
        }
        cases_out.append(rec)

    results = {
        "schema": "agy-w8-b2031-closed-form/1",
        "data_free": "0 of 19",
        "holomorphic_b_sum_cancellation": hol_cancel,
        "kappa1_weyl_isometry": kappa_iso,
        "cusp_verification_cases": cases_out,
    }
    OUT_JSON.write_text(json.dumps(results, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print("AGY-W8 SELF-CONTAINED B2031 F(tau) - 4 A(tau) CLOSED-FORM PRODUCER (0 OF 19)")
    print(f"Exact holomorphic b-sum min surviving E: j={hol_cancel['j']['min_surviving_b_sum_E']}, k={hol_cancel['k']['min_surviving_b_sum_E']}, 1={hol_cancel['1']['min_surviving_b_sum_E']}, i={hol_cancel['i']['min_surviving_b_sum_E']}")
    print(f"Exact Weyl-Wigner 25-pt isometry: ortho={kappa_iso['all_25_D5_orthonormal']} row_proj={kappa_iso['a0_row_sum_is_5_proj0']} unique_kappa={kappa_iso['unique_isometric_kappa_in_scan']}")
    for r in cases_out:
        print(
            f"  tau={r['tx']}+{r['ty']:2d}i L2={r['L2']:6s} | pred_jk={r['pred_jk']:+.6f} | "
            f"err_jk=({r['rel_err_j']:.2e},{r['rel_err_k']:.2e}) err_a0=({r['rel_err_1_a0']:.2e},{r['rel_err_i_a0']:.2e}) "
            f"err_nz=({r['rel_err_1_nz']:.2e},{r['rel_err_i_nz']:.2e}) | |a0/nz|_i={r['a0_over_nz_mag_i']:.2f}"
        )
    print(f"Wrote {OUT_JSON}")


if __name__ == "__main__":
    main()
