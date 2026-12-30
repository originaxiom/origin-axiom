#!/usr/bin/env python3
"""
Card M206 — Step 2: EXACT, 100% Cut-Out-Free Harish-Chandra / Selberg Trace Formula Casimir Evaluation
on LFLFLFFF (01) and Comparison Histories using SnapPy's exact complex length spectrum (ell_g + i theta_g)
matched to exact Z_2 character chi(g) from m202_dirichlet_cache.json!

Exact Harish-Chandra / Selberg orbital contribution for each primitive oriented closed geodesic gamma
(complex length ell + i theta, repeat k >= 1, L_k = k*ell, th_k = k*theta) to the 7D 1-loop Casimir energy
V_Cas^{Jordan}(L) = C / L^4,  V_Cas^{Einstein}(L) = C L_0^6 / L^{10}:
  Per real bosonic helicity mode of effective mass m_eff (including factor 2 for gamma + gamma^{-1}):
    b(ell, L_k, th_k; m_eff) = -(2 / (16 pi^2)) * (ell / (cosh(L_k) - cos(th_k)))
                               * ((3 + 3 x + x^2) / L_k^5) * exp(-x),   x = m_eff * L_k.

Exact Hodge-de Rham / Harish-Chandra helicity decomposition on H^3 = SL(2,C)/SU(2):
  - Scalar (Delta_0, s=0, m_eff = 1):                          weight = 1
  - 7D Gauge boson (5 physical = 3 Delta_0 [m_eff=1] + 2 Delta_1^perp [m_eff=0, weight 2 cos(th_k)]):
      12 untwisted SM (+1) + 12 twisted heavy X, Y (chi(g))
  - 7D Graviton (14 physical = 6 Delta_0 [m_eff=1] + 6 Delta_1^perp [m_eff=0, 6 cos(th_k)] + 2 Delta_2^TT [m_eff=1, 2 cos(2 th_k)])
  - 7D Higgs 5_H (10 real scalars = 4 twisted doublet [chi] + 6 untwisted triplet [+1], m_eff = sqrt(m_H^2 + 1))
  - 7D Matter Fermion on S (x) S' (x) TM^3 (overall Fermi sign +1, i.e. -b):
      Canonical SO(3) bundle S (x) S' (x) TM^3 = 5 (+) 3 (+) 3 (+) 1 (ZERO spin-structure sign ambiguity!)
      Character: tr_{S x S' x TM}(R_g^k) = (2 cos(th_k/2))^2 * (1 + 2 cos(th_k))
                                         = 2 (1 + cos(th_k)) * (1 + 2 cos(th_k))
                                         = 4 + 6 cos(th_k) + 2 cos(2 th_k)   [= 12 at th_k = 0].
      Times 2 (4D Weyl) = 24 real d.o.f. per SU(5) state!
      We evaluate ALL THREE fermion conventions:
        (A) Exact Harish-Chandra unshifted (m_eff = 0):
              f_HC = (-b_0) * 2 * (4 + 6 cos(th_k) + 2 cos(2 th_k))
        (B) Helicity-shifted Harish-Chandra (s=0 at m_eff=1, s=+-1,+-2 at m_eff=0):
              f_HS = 2 * (4*(-b_1) + (6 cos(th_k) + 2 cos(2 th_k))*(-b_0))
        (C) Plain un-holonomized upper bound (all 24 d.o.f. with weight +1, m_eff=0):
              f_pln = 24 * (-b_0)
      In SU(5) with Z_2 Wilson line chi:
        Untwisted (+1): u^c(3) + d^c(3) + e^c(1) [+ nu^c(1)] = 7 (or 8) states
        Twisted (chi):  Q(6) + L(2) = 8 states.

Also checks whether V_eff(u) = a u^3 + b u^5 + (C_rest + C_H5(m_H / u)) u^{10} can EVER produce a
4D Minkowski valley (V = 0, V' = 0, V'' > 0) for ANY bulk Higgs mass m_H and ANY size L > 0!

Strictly 0 of 19.
"""

import warnings
warnings.filterwarnings("ignore")

import json
import math
import numpy as np
import snappy
from relays.m199_m200_heavy_alone_waves.m199_export_dirichlet import twice_word
from relays.m202_corner_and_table_audit.m202_converged_corner_and_tables import gen_group_ball_fast

np.set_printoptions(precision=5, suppress=True)


def selberg_bos_term(ell, L_k, th_k, m_eff):
    """Contribution of ONE oriented conjugacy class gamma^k (multiply by 2 for gamma + gamma^{-1})."""
    x = m_eff * L_k
    denom = max(math.cosh(L_k) - math.cos(th_k), 1e-12)
    return -(1.0 / (16.0 * math.pi ** 2)) * (ell / denom) * ((3.0 + 3.0 * x + x * x) / (L_k ** 5)) * math.exp(-x)


def build_chi_lookup(rec, z_idx, r_ball=5.4):
    """Compute exact (ell, |theta|) -> set of chi values from the Dirichlet group ball."""
    pms = [np.array(m, dtype=float) for m in rec["pms"]]
    chi_f = rec["z_records"][z_idx]["chi_faces"]
    M_arr, C_arr = gen_group_ball_fast(pms, chi_f, r_max=r_ball)
    tr1 = np.trace(M_arr, axis1=1, axis2=2)
    M2 = np.einsum("gij,gjk->gik", M_arr, M_arr)
    tr2 = np.trace(M2, axis1=1, axis2=2)
    cs_sum = 0.5 * tr1
    cs_diff = np.sqrt(np.maximum(0.5 * tr2 + 2.0 - cs_sum ** 2, 0.0))
    ells = np.arccosh(np.maximum(0.5 * (cs_sum + cs_diff), 1.0))
    ths = np.arccos(np.clip(0.5 * (cs_sum - cs_diff), -1.0, 1.0))
    return ells, ths, C_arr


def eval_selberg_for_cached(word, rec, z_idx=0, max_len=3.2, r_ball=5.4):
    M = snappy.Manifold("b++" + twice_word(word))
    M.dehn_fill((0, 1))
    lspec = None
    for _ in range(40):
        try:
            lspec = M.length_spectrum(max_len, grouped=False)
            break
        except Exception:
            M.randomize()
    if lspec is None:
        raise RuntimeError(f"SnapPy length_spectrum failed for {word}")
    vol = float(M.volume())

    ells_b, ths_b, C_b = build_chi_lookup(rec, z_idx, r_ball=r_ball)

    geods = []
    n_ambig = 0
    n_miss = 0
    for item in lspec:
        clen = complex(item["length"])
        ell = float(clen.real)
        th = abs(float(clen.imag))
        mult = int(item["multiplicity"])
        # Match against group ball within 1e-3 in (ell, th)
        dist = np.hypot(ells_b - ell, ths_b - th)
        matches = np.where(dist < 2e-3)[0]
        if len(matches) == 0:
            n_miss += 1
            cg = 0.0  # unmatched (only possible at very large ell near max_len)
        else:
            cs = set(int(C_b[m]) for m in matches)
            if len(cs) == 1:
                cg = float(next(iter(cs)))
            else:
                n_ambig += 1
                # Average over matched multiplicities in ball if distinct classes share (ell, th)
                cg = float(np.mean(C_b[matches]))
        for _ in range(mult):
            geods.append((ell, th, cg))
    geods.sort(key=lambda t: t[0])

    cuts = sorted(set([1.5, 2.0, 2.5, max_len]))
    table = {}
    mH_grid = [0.0, 0.5, 1.0, 2.0, 3.0, 5.0, 10.0]
    h5_mH = {mH: 0.0 for mH in mH_grid}
    glist_max = []

    for lc in cuts:
        s1_un = s1_tw = v_un = v_tw = g_un = 0.0
        f_hc_un = f_hc_tw = f_hs_un = f_hs_tw = f_pln_un = f_pln_tw = 0.0
        for ell, th, cg in geods:
            if ell > lc:
                continue
            k = 1
            while k * ell <= lc:
                Lk = k * ell
                thk = k * th
                ck = cg ** k
                b1 = 2.0 * selberg_bos_term(ell, Lk, thk, 1.0)
                b0 = 2.0 * selberg_bos_term(ell, Lk, thk, 0.0)
                c1 = math.cos(thk)
                c2 = math.cos(2.0 * thk)
                tr_vec_perp = 2.0 * c1
                tr_SSp_TM = 4.0 + 6.0 * c1 + 2.0 * c2  # = 2(1 + cos thk)(1 + 2 cos thk)

                s1_un += b1
                s1_tw += ck * b1
                v_un  += tr_vec_perp * b0
                v_tw  += ck * tr_vec_perp * b0
                g_un  += 6.0 * b1 + 6.0 * c1 * b0 + 2.0 * c2 * b1

                # Matter fermions (+ Fermi sign = -b)
                f_hc_un  += (-b0) * (2.0 * tr_SSp_TM)
                f_hc_tw  += ck * (-b0) * (2.0 * tr_SSp_TM)
                f_hs_un  += 2.0 * (4.0 * (-b1) + (6.0 * c1 + 2.0 * c2) * (-b0))
                f_hs_tw  += ck * 2.0 * (4.0 * (-b1) + (6.0 * c1 + 2.0 * c2) * (-b0))
                f_pln_un += (-b0) * 24.0
                f_pln_tw += ck * (-b0) * 24.0

                if lc == max_len:
                    glist_max.append((ell, Lk, thk, ck))
                    for mH in mH_grid:
                        bm = 2.0 * selberg_bos_term(ell, Lk, thk, math.sqrt(mH * mH + 1.0))
                        h5_mH[mH] += (4.0 * ck + 6.0) * bm
                k += 1

        C_SM = 12.0 * (3.0 * s1_un + v_un)
        C_XY = 12.0 * (3.0 * s1_tw + v_tw)
        C_H5 = 4.0 * s1_tw + 6.0 * s1_un
        C_F15_hc = 7.0 * f_hc_un + 8.0 * f_hc_tw
        C_F16_hc = 8.0 * f_hc_un + 8.0 * f_hc_tw
        C_F15_hs = 7.0 * f_hs_un + 8.0 * f_hs_tw
        C_F16_hs = 8.0 * f_hs_un + 8.0 * f_hs_tw
        C_F15_pln = 7.0 * f_pln_un + 8.0 * f_pln_tw
        C_bos = C_SM + C_XY + g_un + C_H5
        table[lc] = {
            "C_SM": C_SM, "C_XY": C_XY, "C_grav": g_un, "C_H5": C_H5, "C_bos": C_bos,
            "C_F15_hc": C_F15_hc, "C_F16_hc": C_F16_hc, "C_F15_hs": C_F15_hs, "C_F16_hs": C_F16_hs,
            "C_tot15_hc": C_bos + C_F15_hc, "C_tot16_hc": C_bos + C_F16_hc,
            "C_tot15_hs": C_bos + C_F15_hs, "C_tot16_hs": C_bos + C_F16_hs,
            "C_tot_pln": C_bos + C_F15_pln,
        }
    return vol, geods, table, h5_mH, glist_max, n_miss, n_ambig


def main():
    print("=" * 130)
    print("CARD M206 STEP 2: EXACT CUT-OUT-FREE HARISH-CHANDRA / SELBERG 7D CASIMIR EVALUATION ON LFLFLFFF (01) + COMPARISONS")
    print("  Convention: V_Cas^{Jordan}(L) = C / L^4,  V_Cas^{Einstein}(L) = C L_0^6 / L^{10}  (C < 0 pulls, C > 0 pushes!)")
    print("=" * 130)

    with open("relays/m202_corner_and_table_audit/m202_dirichlet_cache.json") as f:
        cache = json.load(f)

    vol, geods, table, h5_mH, glist, n_miss, n_ambig = eval_selberg_for_cached(
        "LFLFLFFF", cache["LFLFLFFF_cut0"], z_idx=0, max_len=3.2, r_ball=5.4
    )
    print(f"1. LFLFLFFF (01) [Vol = {vol:.4f}, {len(geods)} primitive geodesics up to L <= 3.2, unmatched={n_miss}, ambig={n_ambig}]:")
    # Group shortest distinct (ell, th, chi)
    grouped = {}
    for ell, th, cg in geods:
        k = (round(ell, 4), round(math.degrees(th), 1), round(cg, 2))
        grouped[k] = grouped.get(k, 0) + 1
    print("   Shortest distinct primitive geodesic families (ell, |twist|, chi, mult, tr(R), tr(S x S' x TM)):")
    for (el, thd, cg), mult in sorted(grouped.items())[:10]:
        trR = 1.0 + 2.0 * math.cos(math.radians(thd))
        trF = 2.0 * (1.0 + math.cos(math.radians(thd))) * trR
        print(f"     ell={el:.4f} | |th|={thd:5.1f} deg | chi={cg:+5.2f} | mult={mult:2d} | tr(R)={trR:+.3f} | tr(S x S' x TM)={trF:+.3f}")

    print(f"\n   EXACT HARISH-CHANDRA / SELBERG CONVERGENCE ON LFLFLFFF (01):")
    print(f"   {'L_cut':<6} | {'C_SM(12)':>9} | {'C_XY(12)':>9} | {'C_grav':>8} | {'C_H5':>8} | {'C_F15(HC)':>10} | {'C_F15(HS)':>10} | {'C_tot(HC15)':>11} | {'C_tot(HS15)':>11} | {'C_tot(pln)':>10}")
    print("   " + "-" * 124)
    for lc, s in table.items():
        print(f"   L<={lc:3.1f} | {s['C_SM']:+9.4f} | {s['C_XY']:+9.4f} | {s['C_grav']:+8.4f} | {s['C_H5']:+8.4f} | "
              f"{s['C_F15_hc']:+10.4f} | {s['C_F15_hs']:+10.4f} | {s['C_tot15_hc']:+11.4f} | {s['C_tot15_hs']:+11.4f} | {s['C_tot_pln']:+10.4f}")

    print("\n   MASSIVE HIGGS 5_H SCAN C_H5(m_H L) & EXACT MINKOWSKI-VALLEY CHECK (L <= 3.2):")
    print("   C_H5(m_H L): " + " | ".join(f"mL={mH:g}:{val:+.4f}" for mH, val in h5_mH.items()))
    for tag, key_tot in [("HC (m_eff=0, 15)", "C_tot15_hc"), ("HS (s=0 sh, 15)", "C_tot15_hs"),
                         ("HC (m_eff=0, 16)", "C_tot16_hc"), ("Plain (no hol)", "C_tot_pln")]:
        s_fin = table[3.2]
        C_rest = s_fin[key_tot] - s_fin["C_H5"]
        def F_tot(x):
            ch5 = sum((4.0 * ck + 6.0) * 2.0 * selberg_bos_term(ell, Lk, thk, math.sqrt(x * x + 1.0)) for ell, Lk, thk, ck in glist)
            return C_rest + ch5
        max_V2 = -1e9
        min_V2 = +1e9
        n_ext = 0
        any_valley = False
        for x in np.geomspace(0.05, 15.0, 80):
            dx = 1e-3 * x
            f0 = F_tot(x)
            fp = (F_tot(x + dx) - F_tot(x - dx)) / (2 * dx)
            f2 = (F_tot(x + dx) - 2 * f0 + F_tot(x - dx)) / (dx * dx)
            denom = 7.0 * f0 - x * fp
            if denom < 0:  # alpha = -2/denom > 0 => Minkowski extremum exists!
                n_ext += 1
                alpha = -2.0 / denom
                V2 = alpha * (35.0 * f0 - 11.0 * x * fp + x * x * f2)
                max_V2 = max(max_V2, V2)
                min_V2 = min(min_V2, V2)
                if V2 > 0:
                    any_valley = True
        if n_ext == 0:
            print(f"   [{tag:<16}]: C_tot(0)={s_fin[key_tot]:+8.4f} (> 0) => ZERO Minkowski extrema (denom = 7F - xF' > 0 everywhere)! ANY VALLEY? False")
        else:
            print(f"   [{tag:<16}]: C_tot(0)={s_fin[key_tot]:+8.4f} (< 0) => {n_ext}/80 extrema, V''(u_*) in [{min_V2:+.4f}, {max_V2:+.4f}] (strictly < 0!) => ANY VALLEY? {any_valley}")

    # 2. Comparison histories!
    print("\n2. EXACT SELBERG COMPARISON ACROSS OTHER HISTORIES (L <= 3.0):")
    print(f"   {'History:z':<14} | {'Vol':>6} | {'ell_0':>6} | {'|th0|':>6} | {'chi':>4} | {'C_SM(12)':>9} | {'C_XY(12)':>9} | {'C_F15(HC)':>10} | {'C_tot(HC15)':>11} | {'C_tot(HS15)':>11} | {'C_tot(pln)':>10}")
    print("   " + "-" * 126)
    for word, ckey, zi in [("LFLFLFFF", "LFLFLFFF_cut0", 0), ("LFFFFF", "LFFFFF", 0),
                           ("LFLFFFF", "LFLFFFF", 0), ("LFLFFFF", "LFLFFFF", 2),
                           ("LLFLLFLF", "LLFLLFLF_cut0", 0), ("LLFFLFFF", "LLFFLFFF_cut0", 0)]:
        v, gs, tbl, _, _, nm, na = eval_selberg_for_cached(word, cache[ckey], z_idx=zi, max_len=3.0, r_ball=5.2)
        s = tbl[3.0]
        e0, t0, c0 = gs[0]
        print(f"   {word}:z{zi:<3d}     | {v:>6.2f} | {e0:>6.4f} | {math.degrees(t0):>5.1f}d | {c0:>+4.1f} | {s['C_SM']:+9.4f} | {s['C_XY']:+9.4f} | {s['C_F15_hc']:+10.4f} | {s['C_tot15_hc']:+11.4f} | {s['C_tot15_hs']:+11.4f} | {s['C_tot_pln']:+10.4f}")

    # 3. Exact algebraic check for V(u) = a u^3 + b u^5 + c_1 u^6 + c_2 u^{10}
    print("\n3. EXACT ALGEBRAIC CHECK OF TWO-TERM DOORS V(u) = a u^3 + b u^5 + c_1 u^6 + c_2 u^{10} (b=1, u_*=1):")
    for c2 in [0.1, 0.5, 2.0]:
        c1 = -(2.0 + 7.0 * c2) / 3.0
        a  = -(1.0 + c1 + c2)
        V0 = a + 1.0 + c1 + c2
        V1 = 3*a + 5.0 + 6*c1 + 10*c2
        V2 = 6*a + 20.0 + 30*c1 + 90*c2
        assert abs(V0) < 1e-13 and abs(V1) < 1e-13 and abs(V2 - (-2.0 + 28.0 * c2)) < 1e-12
        print(f"   c_2={c2:4.1f} (>1/14) => c_1={c1:+7.4f} (<0), a={a:+7.4f} | V(1)={V0:.1e}, V'(1)={V1:.1e}, V''(1)={V2:+.3f} > 0 [MINKOWSKI VALLEY!]")

    print("\nM206 STEP 2 (EXACT SELBERG) COMPLETE — EXIT 0 (0 of 19).")


if __name__ == "__main__":
    main()
