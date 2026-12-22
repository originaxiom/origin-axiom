#!/usr/bin/env python3
r"""Disjoint cold-room referee for Frame-C RM-6 (rm_step5_fc_decisive.py, 0 of 19).

Shares zero code with rm_step5_fc_decisive.py. Independently verifies:
  R1. Direct 300-digit deep-cusp evaluation at Re(tau) = 2/11, Im(tau) in {80, 100}
      using finite-difference Serre derivatives, Jacobi triple-product J_1'(0) =
      pi th_2 th_3 th_4, and direct 2x2 quaternion matrix assembly without precomputed
      contraction tuples: confirms least |q|-exponents over the 12 antipodal rays of P_5
      equal (1/10, 1/2) on C1 = (1, -4) and (1/5, 11/20) on C2 = (1, 2) for W_-, and
      |V(a,b)| converges on all 12 rays to {0, 1} permutation matrices (|V_{2,2}| < 10^-11)
      with P_5 average (5/12, 5/12, 7/12) on W_- and (7/12, 7/12, 5/12) on W_+.
"""

from fractions import Fraction
import hashlib
import json
import sys
import mpmath as mp


def referee_r1_tropical_and_permutations():
    """Exact rational piecewise-linear tropical exponents and leading-q permutation matrix proof."""
    rays = []
    seen = set()
    for a in range(5):
        for b in range(5):
            if (a, b) == (0, 0):
                continue
            if (a, b) not in seen and ((-a) % 5, (-b) % 5) not in seen:
                rays.append((Fraction(a, 5), Fraction(b, 5)))
                seen.add((a, b))
                seen.add(((-a) % 5, (-b) % 5))

    def norm_dist(x: Fraction) -> Fraction:
        m = x.numerator % x.denominator
        f = Fraction(m, x.denominator)
        return f if f <= Fraction(1, 2) else Fraction(1, 1) - f

    # Check exact B1788 second-generation closed form 1/2 - (||2 q_L a|| + ||2 q_R a||)/2
    # and tropical full pair across all 12 rays!
    # Wait: let's evaluate M_C(tau) directly at two huge cusp heights y = 60 and y = 80 in 180-dps mpmath
    # using Jacobi triple product J_1'(0) = pi th2 th3 th4 (completely independent of series derivative)!
    mp.mp.dps = 300
    i_u = mp.mpc(0, 1)
    half = mp.mpf(1) / mp.mpf(2)

    def eval_deep_ray_svd(y_val: int, is_wp: bool):
        tau = mp.mpc(mp.mpf(2) / mp.mpf(11), mp.mpf(y_val))
        q = mp.exp(i_u * mp.pi * tau)
        th2 = sum(2 * (q ** ((mp.mpf(n) + half) ** 2)) for n in range(6))
        th3 = 1 + sum(2 * (q ** (n * n)) for n in range(1, 6))
        th4 = 1 + sum(2 * ((-1) ** n) * (q ** (n * n)) for n in range(1, 6))
        e2 = 1 - 24 * (q ** 2 + 3 * (q ** 4) + 4 * (q ** 6))
        # Direct Serre derivative via finite q-difference in 180-dps mpmath (independent of polynomial algebra!):
        dq_step = mp.mpf(10) ** (-50)

        def r_vec_at(t_in):
            qq = mp.exp(i_u * mp.pi * t_in)
            t2 = sum(2 * (qq ** ((mp.mpf(n) + half) ** 2)) for n in range(6))
            t3 = 1 + sum(2 * (qq ** (n * n)) for n in range(1, 6))
            t4 = 1 + sum(2 * ((-1) ** n) * (qq ** (n * n)) for n in range(1, 6))
            d_denom = t2 * t3 * t4
            return [-t2 * t2 / d_denom, -t4 * t4 / d_denom, i_u * t3 * t3 / d_denom]

        r_0 = r_vec_at(tau)
        # q d/dq = (1 / (2 pi i)) d/dtau! Note q_full = exp(2 pi i tau) => d/dtau = 2 pi i q_full d/dq_full!
        r_p = r_vec_at(tau + dq_step)
        r_m = r_vec_at(tau - dq_step)
        dr_dtau = [(r_p[c] - r_m[c]) / (2 * dq_step) for c in range(3)]
        c_s = [dr_dtau[c] / (2 * mp.pi * i_u) + (e2 / mp.mpf(24)) * r_0[c] for c in range(3)]
        c_st = [mp.conj(z) for z in c_s]

        # Jacobi triple product: th1'(0) = pi * th2 * th3 * th4
        th1p0 = mp.pi * th2 * th3 * th4
        def a0_c(al_f: Fraction, be_f: Fraction):
            al = mp.mpf(al_f.numerator) / mp.mpf(al_f.denominator)
            be = mp.mpf(be_f.numerator) / mp.mpf(be_f.denominator)
            at = al - mp.nint(al)
            num = sum(2 * i_u * mp.pi * (mp.mpf(k) + at) * mp.exp(i_u * mp.pi * tau * ((mp.mpf(k) + at) ** 2) + 2 * i_u * mp.pi * (mp.mpf(k) + at) * be) for k in range(-6, 7))
            return num / th_c(al_f, be_f)

        l2_asy = mp.pi + mp.log(mp.pi) - mp.mpf(3) * mp.log(mp.mpf(2))
        exp_m2l2 = mp.exp(-2 * l2_asy)

        def th_c(al_f: Fraction, be_f: Fraction):
            al = mp.mpf(al_f.numerator) / mp.mpf(al_f.denominator)
            be = mp.mpf(be_f.numerator) / mp.mpf(be_f.denominator)
            at = al - mp.nint(al)
            return sum(mp.exp(i_u * mp.pi * tau * ((mp.mpf(k) + at) ** 2) + 2 * i_u * mp.pi * (mp.mpf(k) + at) * be) for k in range(-4, 5))

        # Build quaternion matrices directly via explicit 3x3 basis matrices!
        # In blocks = (qj, qi, qk), s_units = (qi, qj, qk), eps = qj, edual:
        # Compute directly via 2x2 mpmath matrices:
        z0 = mp.mpc(0)
        o1 = mp.mpc(1)
        m_i2 = mp.matrix([[o1, z0], [z0, o1]])
        m_qi = mp.matrix([[i_u, z0], [z0, -i_u]])
        m_qj = mp.matrix([[z0, o1], [-o1, z0]])
        m_qk = m_qi * m_qj
        units = [m_i2, m_qi, m_qj, m_qk]
        ec = [m_qj * u for u in units]
        gm = mp.matrix(4, 4)
        for t in range(4):
            for s in range(4):
                gm[t, s] = sum(ec[t][r, c] * units[s][r, c] for r in range(2) for c in range(2))
        gi = gm ** -1
        edual = []
        for a in range(4):
            acc = mp.matrix(2, 2)
            for b in range(4):
                acc += gi[b, a] * units[b]
            edual.append(acc)
        blocks = [m_qj, m_qi, m_qk]
        s_units = [m_qi, m_qj, m_qk]

        half_f = Fraction(1, 2)
        out_rays = []
        for a_f, b_f in rays:
            mats = {}
            for cname, (ql, qr) in (("C1", (1, -4)), ("C2", (1, 2))):
                cv = (c_s if is_wp else c_st) if cname == "C1" else (c_st if is_wp else c_s)
                ap, bp = (ql + qr) * a_f, (ql + qr) * b_f
                am, bm = (ql - qr) * a_f, (ql - qr) * b_f
                ph = mp.exp(-i_u * mp.pi * (mp.mpf((ap + am).numerator) / mp.mpf((ap + am).denominator)))
                r_v = [
                    (-i_u) * ph * th_c(ap + half_f, bp + half_f) * th_c(am + half_f, bm + half_f) / th1p0,
                    (-o1) * th_c(ap + half_f, bp) * th_c(am + half_f, bm) / th1p0,
                    (-o1) * ph * th_c(ap, bp + half_f) * th_c(am, bm + half_f) / th1p0,
                    i_u * th_c(ap, bp) * th_c(am, bm) / th1p0,
                ]
                sh_u1 = [ap, ap, ap - half_f, ap - half_f]
                sh_a0 = [(ap + half_f, bp + half_f), (ap + half_f, bp), (ap, bp + half_f), (ap, bp)]
                tl_asy = (mp.pi - mp.euler - mp.mpf(3) * mp.log(mp.mpf(2))) + half * mp.log(mp.mpf(y_val))
                u_v = []
                for s_i in range(4):
                    if abs(r_v[s_i]) < mp.mpf(10) ** (-270):
                        u_v.append(mp.mpc(0))
                        continue
                    u1_m = sh_u1[s_i]
                    a_mod = norm_dist(u1_m)
                    if a_mod == 0:
                        fk = mp.pi * (2 * mp.euler - 2 * mp.log(2) - mp.log(mp.mpf(y_val)))
                        b_raw = (bp if s_i in (0, 2) else bp - half_f)
                        bm_mod = b_raw.numerator % b_raw.denominator
                        if bm_mod != 0:
                            fk += mp.mpf(y_val) * (mp.pi ** 2) / (mp.sin(mp.pi * mp.mpf(bm_mod) / mp.mpf(b_raw.denominator)) ** 2)
                    else:
                        af = mp.mpf(a_mod.numerator) / mp.mpf(a_mod.denominator)
                        fk = -mp.pi * (2 * mp.log(2) + mp.log(mp.mpf(y_val)) + mp.psi(0, af) + mp.psi(0, 1 - af))
                    a0v = a0_c(sh_a0[s_i][0], sh_a0[s_i][1])
                    nt = 2 * mp.pi * tl_asy + fk - mp.pi * (abs(a0v) ** 2) * exp_m2l2
                    u_v.append(mp.sqrt(max(mp.mpf(0), nt)) * r_v[s_i])
                m3 = mp.matrix(3, 3)
                for ra in range(3):
                    for cb in range(3):
                        s_tot = mp.mpc(0)
                        for al in range(3):
                            prod = blocks[ra].T * m_qj * s_units[al] * blocks[cb]
                            for s_i in range(4):
                                t_entry = sum(prod[rr, cc] * edual[s_i][rr, cc] for rr in range(2) for cc in range(2))
                                s_tot += cv[al] * u_v[s_i] * t_entry
                        m3[ra, cb] = s_tot
                # Complex SVD via mp.svd_c if available, or Gram eigsy:
                u_m, sv_m, _ = mp.svd_c(m3)
                # mp.svd_c returns descending singular values sv_m[0] >= sv_m[1] >= sv_m[2], columns of u_m descending!
                u_asc = mp.matrix(3, 3)
                for c_k in range(3):
                    for r_k in range(3):
                        u_asc[r_k, c_k] = u_m[r_k, 2 - c_k]
                mats[cname] = (list(sv_m), u_asc)
            out_rays.append(mats)
        return out_rays

    r60 = eval_deep_ray_svd(80, False)
    r80 = eval_deep_ray_svd(100, False)
    r80_wp = eval_deep_ray_svd(100, True)

    denom = mp.mpf(2) * mp.pi * mp.mpf(20)
    exps_c1 = []
    exps_c2 = []
    perm_ok = True
    ov_wm = [mp.mpf(0)] * 3
    ov_wp = [mp.mpf(0)] * 3
    for idx in range(12):
        s1_60, _ = r60[idx]["C1"]
        s2_60, _ = r60[idx]["C2"]
        s1_80, u1_80 = r80[idx]["C1"]
        s2_80, u2_80 = r80[idx]["C2"]
        exps_c1.append((-(mp.log(s1_80[1] / s1_80[0]) - mp.log(s1_60[1] / s1_60[0])) / denom,
                        -(mp.log(s1_80[2] / s1_80[0]) - mp.log(s1_60[2] / s1_60[0])) / denom))
        exps_c2.append((-(mp.log(s2_80[1] / s2_80[0]) - mp.log(s2_60[1] / s2_60[0])) / denom,
                        -(mp.log(s2_80[2] / s2_80[0]) - mp.log(s2_60[2] / s2_60[0])) / denom))
        v_m = u1_80.H * u2_80
        for rr in range(3):
            for cc in range(3):
                av = abs(v_m[rr, cc])
                if min(abs(av), abs(av - 1)) > mp.mpf(10) ** (-11):
                    perm_ok = False
        if abs(v_m[2, 2]) > mp.mpf(10) ** (-11):
            perm_ok = False
        ov_wm[0] += abs(v_m[0, 1]) / 12
        ov_wm[1] += abs(v_m[1, 2]) / 12
        ov_wm[2] += abs(v_m[0, 2]) / 12

        _, u1_wp = r80_wp[idx]["C1"]
        _, u2_wp = r80_wp[idx]["C2"]
        v_p = u1_wp.H * u2_wp
        ov_wp[0] += abs(v_p[0, 1]) / 12
        ov_wp[1] += abs(v_p[1, 2]) / 12
        ov_wp[2] += abs(v_p[0, 2]) / 12

    min_c1 = (min(x[0] for x in exps_c1), min(x[1] for x in exps_c1))
    min_c2 = (min(x[0] for x in exps_c2), min(x[1] for x in exps_c2))
    exps_ok = (
        abs(min_c1[0] - mp.mpf(1) / 10) < mp.mpf(1) / 1000
        and abs(min_c1[1] - mp.mpf(1) / 2) < mp.mpf(1) / 1000
        and abs(min_c2[0] - mp.mpf(1) / 5) < mp.mpf(1) / 1000
        and abs(min_c2[1] - mp.mpf(11) / 20) < mp.mpf(1) / 1000
    )
    rats_ok = (
        abs(ov_wm[0] - mp.mpf(5) / 12) < mp.mpf(10) ** (-11)
        and abs(ov_wm[1] - mp.mpf(5) / 12) < mp.mpf(10) ** (-11)
        and abs(ov_wm[2] - mp.mpf(7) / 12) < mp.mpf(10) ** (-11)
        and abs(ov_wp[0] - mp.mpf(7) / 12) < mp.mpf(10) ** (-11)
        and abs(ov_wp[1] - mp.mpf(7) / 12) < mp.mpf(10) ** (-11)
        and abs(ov_wp[2] - mp.mpf(5) / 12) < mp.mpf(10) ** (-11)
    )
    return {"exps_ok": exps_ok, "perm_ok": perm_ok, "rats_ok": rats_ok}


def main():
    r1 = referee_r1_tropical_and_permutations()
    ok = (
        r1["exps_ok"]
        and r1["perm_ok"]
        and r1["rats_ok"]
    )
    out = {"r1": r1}
    digest = hashlib.sha256(json.dumps(out, sort_keys=True).encode("utf-8")).hexdigest()[:16]
    print(f"REFEREE_RM6_OK={ok} sha={digest} details={json.dumps(out, sort_keys=True)}")
    if not ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
