#!/usr/bin/env python3
"""The six-valued angle (M82; P-974): which one-dimensional weights of the moves without the exchange
tell a closed history from its mirror or its reverse, what happens to them when the exchange is let
back in, and which tones the sum over all closed histories keeps with them.

Producer, Room 2. Writes six_angles_results.json next to this file. Deterministic.
<l, r> = PSL(2, Z) = <S, U | S^2 = U^3 = 1>, S = ab, U = bc, l = U^-1 S, r = U S (notation of
relays/agy_2026-12-28_which_way_round_weights/). The one sum of B2124 section 2 is the Mayer
operator with weight M_n = rho(l)^-n rho(b), here in a Taylor basis at 1 with Hurwitz zeta values.
Expectations committed first: EXPECTATIONS_SIX.md. Data-free; 0 of 19.
"""
import os

os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")

import cmath
import json
import math
from pathlib import Path

import mpmath as mp
import numpy as np

mp.mp.dps = 20
HERE = Path(__file__).resolve().parent
LMAX = 12
PI = math.pi
ML = np.array([[1, 1], [0, 1]], dtype=np.int64)
MR = np.array([[1, 0], [1, 1]], dtype=np.int64)


def fmt(x, digits=7):
    return float(f"{x:.{digits}e}")


# ----------------------------------------------------------------- words
def lyndon_words(nmax):
    out, w = [], [-1]
    while w:
        w[-1] += 1
        m = len(w)
        if 0 in w and 1 in w:
            out.append(tuple(w))
        while len(w) < nmax:
            w.append(w[-m])
        while w and w[-1] == 1:
            w.pop()
    return out


def canon(w):
    return min(w[i:] + w[:i] for i in range(len(w)))


def int_word(w):
    m = np.eye(2, dtype=np.int64)
    for x in w:
        m = m @ (ML if x == 0 else MR)
    return m


def size(w):
    t = int(np.trace(int_word(w)))
    return 2.0 * math.acosh(0.5 * t)


# ----------------------------------------------------------------- the six angles from the relations
def six_angles():
    rows = []
    for s_val in (1, -1):
        for j in range(3):
            u_val = cmath.exp(2j * PI * j / 3)
            chi_l = s_val / u_val            # l = U^-1 S
            chi_r = u_val * s_val            # r = U S
            k = int(round((cmath.phase(chi_l) / (PI / 3)))) % 6
            rows.append({"chi_S": s_val, "j": j, "k": k,
                         "chi_l_minus_exp": fmt(abs(chi_l - cmath.exp(1j * PI * k / 3))),
                         "chi_r_minus_conj_chi_l": fmt(abs(chi_r - chi_l.conjugate()))})
    return rows


# ----------------------------------------------------------------- the two-dimensional weight with the exchange
def induced(k):
    z = cmath.exp(1j * PI * k / 3)
    s_val = 1.0 if k % 2 == 0 else -1.0       # chi_k(S): l = U^-1 S, chi_k(l) = z
    u_val = s_val / z                         # chi_k(U) = chi_k(S) / chi_k(l)
    swap = np.array([[0, 1], [1, 0]], dtype=complex)
    rho_s = np.diag([s_val, s_val]).astype(complex)          # b S b = S
    rho_u = np.diag([u_val, np.conj(u_val)])                  # b U b = U^-1
    rho_b = swap
    rho_a = rho_s @ rho_b                                     # a = S b
    rho_c = rho_b @ rho_u                                     # c = b U
    return rho_a, rho_b, rho_c


def relation_error(a, b, c):
    e = np.eye(a.shape[0])
    return float(max(np.max(np.abs(x)) for x in (a @ a - e, b @ b - e, c @ c - e,
                                                    np.linalg.matrix_power(a @ b, 2) - e,
                                                    np.linalg.matrix_power(b @ c, 3) - e)))


# ----------------------------------------------------------------- the one sum (Mayer), Taylor basis at 1
def matrix_order(m, cap=24):
    e = np.eye(m.shape[0])
    cur = e.copy()
    for k in range(1, cap + 1):
        cur = cur @ m
        if np.max(np.abs(cur - e)) < 1e-10:
            return k
    raise ValueError("order")


def mayer(s, n_ord, rho_l, rho_b):
    d = rho_l.shape[0]
    period = matrix_order(rho_l)
    s_mp = mp.mpc(s)
    p_mp = mp.mpf(period)
    linv = rho_l.conj().T
    g, cur = [], np.eye(d, dtype=complex)
    for _ in range(period):
        cur = cur @ linv
        g.append(cur @ rho_b)
    max_t = 2 * n_ord - 2
    z = np.zeros((max_t + 1, d, d), dtype=complex)
    for r in range(1, period + 1):
        shift = mp.mpf(r + 1) / p_mp
        for t in range(max_t + 1):
            arg = 2 * s_mp + t
            z[t] += complex(mp.power(p_mp, -arg) * mp.zeta(arg, shift)) * g[r - 1]
    binom = np.zeros((n_ord, n_ord))
    for k in range(n_ord):
        binom[k, 0] = 1.0
        for m in range(1, k + 1):
            binom[k, m] = binom[k - 1, m - 1] + binom[k - 1, m]
    two_s = complex(2.0 * s)
    cmat = np.zeros((n_ord, n_ord), dtype=complex)
    for m in range(n_ord):
        cmat[0, m] = 1.0
        for j in range(1, n_ord):
            cmat[j, m] = cmat[j - 1, m] * (-(two_s + float(m + j - 1)) / float(j))
    bs = np.zeros((n_ord, n_ord))
    for k in range(n_ord):
        for m in range(k + 1):
            bs[m, k] = ((-1.0) ** (k - m)) * binom[k, m]
    idx = np.add.outer(np.arange(n_ord), np.arange(n_ord))
    blocks = np.einsum("jmab,mk->jkab", cmat[:, :, None, None] * z[idx], bs)
    return blocks.transpose(0, 2, 1, 3).reshape(n_ord * d, n_ord * d)


def dets(s, n_ord, rho_l, rho_b):
    m = mayer(s, n_ord, rho_l, rho_b)
    e = np.eye(m.shape[0])
    return complex(np.linalg.det(e - m)), complex(np.linalg.det(e + m))


def refine(s0, side, n_ord, rho_l, rho_b):
    def f(sv):
        dm, dp = dets(sv, n_ord, rho_l, rho_b)
        return dm if side == "minus" else dp
    sa, sb = complex(s0), complex(s0) + 0.004j
    fa, fb = f(sa), f(sb)
    for _ in range(20):
        if abs(fb - fa) < 1e-18:
            break
        sc = sb - fb * (sb - sa) / (fb - fa)
        sa, fa = sb, fb
        sb, fb = sc, f(sc)
        if abs(fb) < 1e-13 and abs(sb - sa) < 1e-11:
            break
    return sb, abs(fb)


def scan_minima(rho_l, rho_b, r_lo, r_hi, step, n_ord):
    old_dps = mp.mp.dps
    mp.mp.dps = 15
    rs = np.arange(r_lo, r_hi + 1e-9, step)
    vm, vp = [], []
    for r in rs:
        dm, dp = dets(complex(0.5, float(r)), n_ord, rho_l, rho_b)
        vm.append(abs(dm))
        vp.append(abs(dp))
    mp.mp.dps = old_dps
    out = {"minus": [], "plus": []}
    for side, v in (("minus", vm), ("plus", vp)):
        for i in range(1, len(v) - 1):
            if v[i] < v[i - 1] and v[i] < v[i + 1]:
                out[side].append(float(rs[i]))
    return out


def winding(rho_l, rho_b, x0, x1, y0, y1, nx, ny, n_ord):
    old_dps = mp.mp.dps
    mp.mp.dps = 15
    pts = [complex(x0 + (x1 - x0) * k / nx, y0) for k in range(nx)]
    pts += [complex(x1, y0 + (y1 - y0) * k / ny) for k in range(ny)]
    pts += [complex(x1 - (x1 - x0) * k / nx, y1) for k in range(nx)]
    pts += [complex(x0, y1 - (y1 - y0) * k / ny) for k in range(ny)]
    pts.append(pts[0])
    vals = [dets(p, n_ord, rho_l, rho_b) for p in pts]
    mp.mp.dps = old_dps
    res = {}
    for i, side in enumerate(("minus", "plus")):
        ang, worst = 0.0, 0.0
        for a_, b_ in zip(vals[:-1], vals[1:]):
            da = cmath.phase(b_[i] / a_[i])
            ang += da
            worst = max(worst, abs(da))
        res[side] = {"winding": fmt(ang / (2 * PI)), "largest_step_radians": fmt(worst)}
    return res


def haar_unitary(n, rng):
    z = (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) / math.sqrt(2.0)
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    return q * (d / np.abs(d))[None, :]


def history_peaks(lmax=16, cut=10.5, width=4.2):
    words = lyndon_words(lmax)
    data = [(size(w), w.count(0) - w.count(1)) for w in words]
    grid = np.linspace(0.5, 9.5, 361)
    out = {}
    max_imag = 0.0
    for k in (1, 2):
        amp = np.zeros_like(grid, dtype=complex)
        for ell, ph in data:
            m = 1
            while m * ell <= cut:
                ml = m * ell
                wt = (ell / (2.0 * math.sinh(0.5 * ml))) * math.exp(-0.5 * (ml / width) ** 2) * cmath.exp(1j * PI * k * m * ph / 3.0)
                amp += wt * np.cos(grid * ml)
                m += 1
        max_imag = max(max_imag, float(np.max(np.abs(amp.imag))))
        re_amp = amp.real
        peaks = [(float(grid[i]), float(re_amp[i])) for i in range(1, len(grid) - 1)
                 if re_amp[i] > re_amp[i - 1] and re_amp[i] > re_amp[i + 1] and re_amp[i] > 1.0]
        peaks.sort(key=lambda p: -p[1])
        out[str(k)] = [[round(p, 3), round(a, 3)] for p, a in peaks[:8]]
    return {"max_letters": lmax, "primitive_classes": len(words), "cut": cut, "width": width,
            "max_abs_imag": fmt(max_imag), "peaks": out}


def main():
    out = {}
    # S1
    out["six_angles"] = six_angles()
    # words and S2-S4
    prim = lyndon_words(LMAX)
    phi = {w: w.count(0) - w.count(1) for w in prim}
    s2 = s4 = 0.0
    mirror_rows = []
    for k in range(6):
        z = cmath.exp(1j * PI * k / 3)
        heard_num = heard_int = pairs = 0
        for w in prim:
            val = 1 + 0j
            for x in w:
                val *= z if x == 0 else z.conjugate()
            s2 = max(s2, abs(val - cmath.exp(1j * PI * k * phi[w] / 3)))
            rv = 1 + 0j
            for x in reversed(w):
                rv *= z if x == 0 else z.conjugate()
            s4 = max(s4, abs(val - rv))
            mw = tuple(1 - x for x in w)
            if canon(mw) != canon(w):
                pairs += 1
                mv = 1 + 0j
                for x in mw:
                    mv *= z if x == 0 else z.conjugate()
                heard_num += int(abs(val - mv) > 1e-9)
                heard_int += int((k * phi[w]) % 3 != 0)
        mirror_rows.append({"k": k, "classes_whose_mirror_is_another_class": pairs,
                            "told_from_mirror_numerically": heard_num, "told_by_3_not_dividing_k_phi": heard_int})
    out["histories"] = {"max_letters": LMAX, "primitive_classes": len(prim),
                        "max_product_minus_formula": fmt(s2), "max_reverse_difference": fmt(s4),
                        "mirror": mirror_rows}
    # S5
    s5 = {"odd": 0.0, "even_minus_2cos": 0.0, "mirror": 0.0, "relations": 0.0}
    for k in range(6):
        ra, rb, rc = induced(k)
        s5["relations"] = max(s5["relations"], relation_error(ra, rb, rc))
        rl = rc @ ra
        rr = rb @ rl @ rb
        for w in prim:
            m = np.eye(2, dtype=complex)
            for x in w:
                m = m @ (rl if x == 0 else rr)
            mm = np.eye(2, dtype=complex)
            for x in w:
                mm = mm @ (rr if x == 0 else rl)
            t = complex(np.trace(m))
            s5["even_minus_2cos"] = max(s5["even_minus_2cos"], abs(t - 2 * math.cos(PI * k * phi[w] / 3)))
            s5["mirror"] = max(s5["mirror"], abs(t - complex(np.trace(mm))))
            for odd in (m @ rb, rb @ m, m @ ra, rc @ m):
                s5["odd"] = max(s5["odd"], abs(complex(np.trace(odd))))
    out["with_the_exchange"] = {key: fmt(v) for key, v in s5.items()}
    # S6
    sizes = {w: size(w) for w in prim}
    s6 = {"imag": 0.0, "k_vs_6_minus_k": 0.0}
    sums = {}
    for k in range(6):
        z = cmath.exp(1j * PI * k / 3)
        tot = sum((z ** phi[w]) * math.exp(-(sizes[w] / 6.0) ** 2) for w in prim)
        sums[k] = tot
        s6["imag"] = max(s6["imag"], abs(tot.imag))
    for k in range(6):
        s6["k_vs_6_minus_k"] = max(s6["k_vs_6_minus_k"], abs(sums[k] - sums[(6 - k) % 6]))
    out["sum_over_histories"] = {key: fmt(v) for key, v in s6.items()}

    # S7-S9: the one sum
    one_sum = {}
    weights = {
        0: (np.array([[1.0 + 0j]]), np.array([[1.0 + 0j]])),
        3: (np.array([[-1.0 + 0j]]), np.array([[1.0 + 0j]])),
    }
    for k in (1, 2):
        ra, rb, rc = induced(k)
        weights[k] = (rc @ ra, rb)
    rng_pts = [complex(0.5, 0.3 + 0.37 * i) for i in range(20)]
    rng_basis = np.random.default_rng(20261228)
    for k in (1, 2):
        rl, rb = weights[k]
        u2 = haar_unitary(2, rng_basis)
        rl_sc, rb_sc = u2 @ rl @ u2.conj().T, u2 @ rb @ u2.conj().T
        worst = 0.0
        worst_sc = 0.0
        for p in rng_pts:
            for n_ord in (24, 32):
                dm, dp = dets(p, n_ord, rl, rb)
                worst = max(worst, abs(dm - dp))
        for p in rng_pts[:6]:
            dm, dp = dets(p, 24, rl_sc, rb_sc)
            dm0, _ = dets(p, 24, rl, rb)
            worst_sc = max(worst_sc, abs(dm - dp), abs(dm - dm0))
        seeds = scan_minima(rl, rb, 0.05, 7.6, 0.06, 24)
        tones = []
        for side in ("minus", "plus"):
            for r0 in seeds[side]:
                s24, res24 = refine(complex(0.5, r0), side, 24, rl, rb)
                s32, res32 = refine(s24, side, 32, rl, rb)
                if res32 < 1e-6 and abs(s32.real - 0.5) < 1e-4 and 0.05 < s32.imag < 7.6:
                    s40, res40 = refine(s32, side, 40, rl, rb)
                    if not any(t["side"] == side and abs(t["r_40"] - s40.imag) < 1e-3 for t in tones):
                        tones.append({"side": side, "r_24": fmt(s24.imag, 9), "r_32": fmt(s32.imag, 9),
                                      "r_40": fmt(s40.imag, 9), "re_minus_half_40": fmt(abs(s40.real - 0.5)),
                                      "re_minus_half_32": fmt(abs(s32.real - 0.5)), "residual_32": fmt(res32),
                                      "residual_40": fmt(res40),
                                      "truncation_difference": fmt(abs(s32 - s24)),
                                      "truncation_difference_32_40": fmt(abs(s40 - s32))})
        tones.sort(key=lambda t: (t["side"], t["r_40"]))
        real_axis = []
        for sv in np.linspace(0.505, 1.0, 25):
            dm, dp = dets(complex(float(sv), 0.0), 24, rl, rb)
            real_axis.append(min(abs(dm), abs(dp)))
        one_sum[str(k)] = {"max_det_minus_minus_det_plus": fmt(worst),
                           "max_det_diff_scrambled_basis": fmt(worst_sc),
                           "tones": tones,
                           "winding": winding(rl, rb, 0.55, 1.05, 0.1, 7.5, 12, 160, 24),
                           "winding_on_line": winding(rl, rb, 0.45, 0.55, 0.1, 7.5, 12, 200, 24),
                           "smallest_abs_det_on_real_axis": fmt(min(real_axis))}
    for k, seeds in ((0, [("plus", 9.533)]), (3, [("minus", 3.703), ("plus", 5.879)])):
        rl, rb = weights[k]
        tones = []
        for side, r0 in seeds:
            s24, res24 = refine(complex(0.5, r0), side, 24, rl, rb)
            s32, res32 = refine(s24, side, 32, rl, rb)
            s40, res40 = refine(s32, side, 40, rl, rb)
            tones.append({"side": side, "r_24": fmt(s24.imag, 9), "r_32": fmt(s32.imag, 9),
                          "r_40": fmt(s40.imag, 9), "re_minus_half_40": fmt(abs(s40.real - 0.5)),
                          "re_minus_half_32": fmt(abs(s32.real - 0.5)), "residual_32": fmt(res32),
                          "residual_40": fmt(res40),
                          "truncation_difference": fmt(abs(s32 - s24)),
                          "truncation_difference_32_40": fmt(abs(s40 - s32))})
        one_sum[str(k)] = {"tones": tones}
    out["one_sum"] = one_sum
    out["history_peaks"] = history_peaks()
    (HERE / "six_angles_results.json").write_text(json.dumps(out, indent=1, sort_keys=True) + "\n")
    print(json.dumps(out["histories"]["mirror"]))
    print(out["with_the_exchange"], out["sum_over_histories"])
    for k, v in one_sum.items():
        print(k, [(t["side"], t["r_32"], t["truncation_difference"]) for t in v["tones"]],
              v.get("max_det_minus_minus_det_plus"), v.get("winding"), v.get("smallest_abs_det_on_real_axis"))


if __name__ == "__main__":
    main()
