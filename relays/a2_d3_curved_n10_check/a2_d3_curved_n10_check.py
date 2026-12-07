#!/usr/bin/env python3
"""
Option D Stage 3A (`A2-D3-CURVED-N10-CHECK`, `0 of 19`) — Curved DR* + N=10
Lepton Splitting Dynamic Range Check & Non-Cusp Spectral Spread Audit.

Strictly 0 of 19. ZERO SM targets, ZERO RNG, Guardrail #1 & #3 enforced.
"""
import hashlib
import itertools
import json
import math
import pathlib
import time
from fractions import Fraction as Fr

import mpmath as mp
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[1]


def curved_yukawa_3x3(tau_c, a_fr, b_fr, L_val, charges_tuple, conj_read, curved: bool):
    from relays.a2_step5b_frame_c_joints_audit.a2_step5b_frame_c_joints_audit_decisive import (
        _setup_mats, _sections_mp, _e2_bf, _build_B_blocks, _contract_Y,
        _thc_mp, _is_zero_char, _F_u, _eta_bf, _f2m, UNIT_KEYS, HALF
    )
    mp.mp.dps = 30
    ctx = _setup_mats()
    I, _, _, _, _, _, ED, _ = ctx
    R_sec, DR, _, _ = _sections_mp(tau_c)
    t = mp.mpc(tau_c.real, tau_c.imag) if isinstance(tau_c, complex) else tau_c
    if curved:
        e2_star = _e2_bf(t) - 3 / (mp.pi * mp.im(t))
        c3_vec = [DR[i] - (e2_star / 48) * R_sec[i] for i in range(3)]
    else:
        c3_vec = DR

    y = mp.im(t)
    t1p = 2 * mp.pi * (_eta_bf(t) ** 3)
    q_th = mp.exp(I * mp.pi * t)
    ql, qr = charges_tuple
    x = (ql * a_fr, 2 * ql * b_fr)
    yy = (qr * a_fr, 2 * qr * b_fr)
    ap, am = x[0] + yy[0], x[0] - yy[0]
    bp, bm = (x[1] + yy[1]) / 2, (x[1] - yy[1]) / 2
    e = mp.exp(-2 * I * mp.pi * _f2m(x[0]))
    kap = {"1": -I * e, "i": mp.mpf(-1), "j": -e, "k": I}
    cs = {"1": (ap + HALF, bp + HALF), "i": (ap + HALF, bp), "j": (ap, bp + HALF), "k": (ap, bp)}
    ds = {"1": (am + HALF, bm + HALF), "i": (am + HALF, bm), "j": (am, bm + HALF), "k": (am, bm)}
    Mw = mp.zeros(2, 2)
    for s in UNIT_KEYS:
        if _is_zero_char(cs[s]) or _is_zero_char(ds[s]):
            continue
        R = kap[s] * _thc_mp(_f2m(cs[s][0]), _f2m(cs[s][1]), t) * _thc_mp(_f2m(ds[s][0]), _f2m(ds[s][1]), t) / t1p
        al, be = cs[s][0] - HALF, cs[s][1] - HALF
        z = _f2m(al) * t + _f2m(be)
        xz = mp.pi * z
        tv = mp.jtheta(1, xz, q_th)
        tdv = mp.pi * mp.jtheta(1, xz, q_th, 1)
        a0 = 2 * I * mp.pi * _f2m(al) + tdv / tv
        c_val = _F_u(al, be, t, y) + mp.pi * mp.log(y) - 2 * mp.pi * (mp.euler + mp.log(mp.pi))
        c_val = c_val - mp.pi * (abs(a0) ** 2) * mp.exp(-2 * L_val)
        arg = 2 * mp.pi * L_val + c_val
        if arg > 0:
            Mw += (mp.sqrt(arg) * R) * ED[s]
    B_blocks = _build_B_blocks(c3_vec, ctx, conj_read)
    Y_mp = _contract_Y(B_blocks, Mw)
    return np.array([[complex(Y_mp[i, j]) for j in range(3)] for i in range(3)], dtype=np.complex128)


def run_test1_curved_n10(d1_data):
    from relays.a2_d2_bridge_audit.a2_d2_bridge_audit import deterministic_u3, physical_observables
    primary = ("m004", "s447", "s560", "s136")
    tau_map = {r["name"]: (r["D2_cusp_action"]["tau_fd_re"], r["D2_cusp_action"]["tau_fd_im"]) for r in d1_data["manifolds"]}

    # Guardrail #3 check on curved N=10 s447 at L=2.0:
    tx, ty = tau_map["s447"]
    tc = mp.mpc(str(tx), str(ty))
    Yu0 = curved_yukawa_3x3(tc, Fr(1, 10), Fr(3, 10), mp.mpf("2.0"), (1, -4), True, True)
    Yd0 = curved_yukawa_3x3(tc, Fr(1, 10), Fr(3, 10), mp.mpf("2.0"), (1, 2), False, True)
    Ye0 = curved_yukawa_3x3(tc, Fr(1, 10), Fr(3, 10), mp.mpf("2.0"), (-3, 6), False, True)
    o0 = physical_observables(Yu0, Yd0, Ye0)
    UQ = deterministic_u3((0.4, -0.7, 0.2, 0.9, -0.3, 0.5))
    URu = deterministic_u3((-0.8, 0.3, 1.1, -0.5, 0.6, -0.2))
    URd = deterministic_u3((-0.3, 1.4, 0.7, -0.8, -0.4, 0.9))
    UL = deterministic_u3((0.6, -0.9, -0.3, 1.1, 0.2, 0.7))
    URe = deterministic_u3((-1.1, -0.2, 0.8, 0.3, -0.9, 0.4))
    os = physical_observables(UQ @ Yu0 @ URu.conj().T, UQ @ Yd0 @ URd.conj().T, UL @ Ye0 @ URe.conj().T)
    g3_rel_err = max(
        max(abs(a - b) / max(abs(a), 1.0) for a, b in zip(o0["su_ratios"], os["su_ratios"])),
        max(abs(a - b) / max(abs(a), 1.0) for a, b in zip(o0["sd_ratios"], os["sd_ratios"])),
        max(abs(a - b) / max(abs(a), 1.0) for a, b in zip(o0["se_ratios"], os["se_ratios"])),
        abs(o0["J_ckm"] - os["J_ckm"]) / max(abs(o0["J_ckm"]), 1.0),
    )
    assert g3_rel_err < 1e-12, f"Guardrail #3 failed on curved N=10: rel={g3_rel_err}"

    # Sweep primary roots across L in {1.0, 2.0, 4.0} & variants
    sweep = []
    for nm in primary:
        rx, ry = tau_map[nm]
        t_mp = mp.mpc(str(rx), str(ry))
        for L_v in ("1.0", "2.0", "4.0"):
            for tag, ab, curved in [
                ("N5_flat", (Fr(1, 5), Fr(2, 5)), False),
                ("N10_flat", (Fr(1, 10), Fr(3, 10)), False),
                ("N10_curved", (Fr(1, 10), Fr(3, 10)), True),
            ]:
                Yu = curved_yukawa_3x3(t_mp, ab[0], ab[1], mp.mpf(L_v), (1, -4), True, curved)
                Yd = curved_yukawa_3x3(t_mp, ab[0], ab[1], mp.mpf(L_v), (1, 2), False, curved)
                Ye = curved_yukawa_3x3(t_mp, ab[0], ab[1], mp.mpf(L_v), (-3, 6), False, curved)
                ob = physical_observables(Yu, Yd, Ye)
                sweep.append({
                    "name": nm,
                    "L": float(L_v),
                    "mode": tag,
                    "su3_1": round(ob["su_ratios"][2], 4),
                    "sd3_1": round(ob["sd_ratios"][2], 4),
                    "se3_1": round(ob["se_ratios"][2], 4),
                    "lepton_down_split_ratio": round(ob["se_ratios"][2] / ob["sd_ratios"][2], 4),
                    "V_us": round(ob["V_abs"][0][1], 5),
                    "V_cb": round(ob["V_abs"][1][2], 5),
                    "V_ub": round(ob["V_abs"][0][2], 5),
                    "J_ckm": float(f"{ob['J_ckm']:.5e}"),
                })

    # Full 10-manifold N10_curved summary at L = 2.0
    all10_n10_curved = []
    for r in d1_data["manifolds"]:
        nm = r["name"]
        rx, ry = tau_map[nm]
        t_mp = mp.mpc(str(rx), str(ry))
        Yu = curved_yukawa_3x3(t_mp, Fr(1, 10), Fr(3, 10), mp.mpf("2.0"), (1, -4), True, True)
        Yd = curved_yukawa_3x3(t_mp, Fr(1, 10), Fr(3, 10), mp.mpf("2.0"), (1, 2), False, True)
        Ye = curved_yukawa_3x3(t_mp, Fr(1, 10), Fr(3, 10), mp.mpf("2.0"), (-3, 6), False, True)
        ob = physical_observables(Yu, Yd, Ye)
        all10_n10_curved.append({
            "name": nm,
            "wall_gap": round(r["D2_cusp_action"]["mirror_wall_gap"], 6),
            "su3_1": round(ob["su_ratios"][2], 4),
            "sd3_1": round(ob["sd_ratios"][2], 4),
            "se3_1": round(ob["se_ratios"][2], 4),
            "lepton_down_split_ratio": round(ob["se_ratios"][2] / ob["sd_ratios"][2], 4),
            "V_us": round(ob["V_abs"][0][1], 5),
            "V_cb": round(ob["V_abs"][1][2], 5),
            "V_ub": round(ob["V_abs"][0][2], 5),
            "J_ckm": float(f"{ob['J_ckm']:.5e}"),
        })

    return {"guardrail3_max_u3_rel_err": float(f"{g3_rel_err:.2e}"), "primary_sweep": sweep, "all10_L2_N10_curved": all10_n10_curved}


def run_test2_noncusp_spreads(d1_data):
    # 1. D1 twisted 2T polynomial root spreads & circle dynamic range + D3 Laplacian ratios
    d1_d3_rows = []
    for r in d1_data["manifolds"]:
        nm = r["name"]
        d1 = r["D1_twisted_2T"]
        d3 = r["D3_quotient_thermo"]
        max_r_spread = None
        max_c_spread = None
        if d1["n_classes"] > 0:
            r_spreads = []
            c_spreads = []
            for c in d1["classes"]:
                if c["poly_coeffs_low_to_high"]:
                    hi_to_lo = [complex(x[0], x[1]) if isinstance(x, list) else complex(x, 0) for x in reversed(c["poly_coeffs_low_to_high"])]
                    if len(hi_to_lo) > 1:
                        rts = [abs(z) for z in np.roots(hi_to_lo) if abs(z) > 1e-12]
                        if rts:
                            r_spreads.append(max(rts) / min(rts))
                if c["circle_min_abs"] > 1e-8:
                    c_spreads.append(c["circle_max_abs"] / c["circle_min_abs"])
            if r_spreads:
                max_r_spread = round(max(r_spreads), 4)
            if c_spreads:
                max_c_spread = round(max(c_spreads), 4)
        lap_2t = [round(s["max_eig"] / s["spectral_gap"], 4) for s in d3["2T"]["spectra"]] if d3["2T"]["n_conj_classes"] else []
        lap_psl = [round(s["max_eig"] / s["spectral_gap"], 4) for s in d3["PSL(2,7)"]["spectra"]] if d3["PSL(2,7)"] and d3["PSL(2,7)"]["n_conj_classes"] else []
        d1_d3_rows.append({
            "name": nm,
            "D1_max_root_mod_ratio": max_r_spread,
            "D1_max_circle_ratio": max_c_spread,
            "D3_2T_lap_max_over_gap": max(lap_2t) if lap_2t else None,
            "D3_PSL27_lap_max_over_gap": max(lap_psl) if lap_psl else None,
        })

    # 2. L3 Markoff_Ma (n=2,3,4) and Weave_Xgen_ext_69 eigenvalue spreads directly from matrices
    # Build Weave_Xgen_ext_69 adjacency identically to a2_l_closure1.py
    words_set = set()
    for L_w in range(1, 9):
        for bits in itertools.product(("L", "R"), repeat=L_w):
            w = "".join(bits)
            if any(w == (w[:d] * (L_w // d)) for d in range(1, L_w) if L_w % d == 0):
                continue
            cw = min(w[k:] + w[:k] for k in range(L_w))
            words_set.add(cw)
    hyp_nodes = sorted(w for w in words_set if "L" in w and "R" in w)
    hidx = {w: i for i, w in enumerate(hyp_nodes)}
    nh = len(hyp_nodes)
    A_ext = np.zeros((nh, nh), dtype=float)
    def canon_rot(w): return min(w[k:] + w[:k] for k in range(len(w)))
    def is_prim(w): return not any(w == w[:d] * (len(w) // d) for d in range(1, len(w)) if len(w) % d == 0)
    for i, w in enumerate(hyp_nodes):
        for ch in ("L", "R"):
            for k in range(len(w)):
                nw = (w[k:] + w[:k]) + ch
                if is_prim(nw):
                    cn = canon_rot(nw)
                    if cn in hidx and cn != w:
                        j = hidx[cn]; A_ext[i, j] = 1.0; A_ext[j, i] = 1.0
    ev_xgen = np.sort(np.abs(np.linalg.eigvalsh(A_ext)))
    nz_xgen = ev_xgen[ev_xgen > 1e-10]
    xgen_spread = round(float(nz_xgen[-1] / nz_xgen[0]), 4)

    ma_spreads = {}
    for n in (2, 3, 4):
        mod = 3 ** n
        states = [a for a in range(1, mod) if a % 3 != 0]
        m_dim = len(states)
        idx = {a: i for i, a in enumerate(states)}
        cnt = 4 * (3 ** (n - 1))
        W = np.zeros((m_dim, m_dim), dtype=float)
        for i, a in enumerate(states):
            W[i, i] += 2 * cnt
            for b in range(1, mod):
                if b % 3 == 0:
                    continue
                for c0 in (1, 2):
                    if (a * a + b * b + c0 * c0 - 3 * a * b * c0) % 3 != 0:
                        continue
                    c = c0; p3 = 3
                    while p3 < mod:
                        F = a * a + b * b + c * c - 3 * a * b * c
                        q = (F // p3) % 3
                        c += ((q * (c % 3)) % 3) * p3
                        p3 *= 3
                    ap = (3 * b * c - a) % mod
                    W[i, idx[ap]] += 1.0
        ev_ma = np.sort(np.abs(np.linalg.eigvals(W)))
        nz_ma = ev_ma[ev_ma > 1e-8]
        ma_spreads[f"Markoff_Ma_n{n}"] = {
            "dim": m_dim,
            "lam_PF": round(float(nz_ma[-1]), 4),
            "lam_min_nz": round(float(nz_ma[0]), 4),
            "pf_over_min_nz": round(float(nz_ma[-1] / nz_ma[0]), 4),
        }

    return {
        "D1_D3_spreads": d1_d3_rows,
        "L3_Weave_Xgen_ext_69_spread": {"dim": nh, "lam_PF": round(float(nz_xgen[-1]), 6), "lam_min_nz": round(float(nz_xgen[0]), 6), "pf_over_min_nz": xgen_spread},
        "L3_Markoff_Ma_spreads": ma_spreads,
    }


def main():
    t0 = time.time()
    d1_data = json.loads((REPO / "relays/a2_d1_quantum_action/d1_quantum_action_out.json").read_text())

    print("=== TEST 1: N=10 + CURVED DR* AT ZERO-PARAMETER tau_cusp(M) ===", flush=True)
    t1 = run_test1_curved_n10(d1_data)
    print(f"  Guardrail #3 max U(3) rel err = {t1['guardrail3_max_u3_rel_err']}", flush=True)
    for row in t1["primary_sweep"]:
        if row["L"] == 2.0 or row["mode"] == "N10_curved":
            print(
                f"  {row['name']:5s} L={row['L']:3.1f} {row['mode']:10s} su3/1={row['su3_1']:9.3f} "
                f"sd3/1={row['sd3_1']:8.3f} se3/1={row['se3_1']:8.3f} e/d={row['lepton_down_split_ratio']:6.3f} "
                f"Vus={row['V_us']:.4f} Vcb={row['V_cb']:.4f} J={row['J_ckm']:.2e}",
                flush=True,
            )

    print("\n=== TEST 2: NON-CUSP OPERATOR HIERARCHY SPREADS ===", flush=True)
    t2 = run_test2_noncusp_spreads(d1_data)
    for r in t2["D1_D3_spreads"]:
        print(f"  {r['name']:5s} D1_root_ratio={r['D1_max_root_mod_ratio']}  D1_circ_ratio={r['D1_max_circle_ratio']}  D3_2T={r['D3_2T_lap_max_over_gap']}  D3_PSL27={r['D3_PSL27_lap_max_over_gap']}")
    print("  L3_Xgen_69:", t2["L3_Weave_Xgen_ext_69_spread"])
    print("  L3_Ma:", t2["L3_Markoff_Ma_spreads"])

    out = {
        "pack": "A2-D3-CURVED-N10-CHECK",
        "firewall": "0 of 19",
        "Test1_curved_N10": t1,
        "Test2_noncusp_spreads": t2,
        "seconds": round(time.time() - t0, 2),
    }
    out_bytes = (json.dumps(out, indent=2, sort_keys=True) + "\n").encode("utf-8")
    (HERE / "d3_curved_n10_out.json").write_bytes(out_bytes)
    sha = hashlib.sha256(out_bytes).hexdigest()
    (HERE / "OUTPUT_SHA256.txt").write_text(f"{sha}  d3_curved_n10_out.json\n")

    src = {
        "seat": "agy-002",
        "script": "relays/a2_d3_curved_n10_check/a2_d3_curved_n10_check.py",
        "report": "relays/a2_d3_curved_n10_check/REPORT_D3.md",
    }
    plate = {
        "format": "plate-data/1",
        "x": {"label": "cusp mirror-wall breaking gap d_wall(tau_cusp)"},
        "y": {"label": "N=10 curved DR* max up-sector ratio su_3 / su_1"},
        "series": [
            {
                "name": "all 10 comparator manifolds at L = 2.0 (N=10, curved DR*)",
                "points": [[r["wall_gap"], r["su3_1"]] for r in t1["all10_L2_N10_curved"]],
            }
        ],
        "source": src,
        "note": "Zero-parameter intrinsic tau_cusp(M) dynamic range under N=10 + curved DR* across all 10 comparator manifolds (0 of 19).",
    }
    (HERE / "d3_wall_gap_vs_n10_curved_su31_plate.json").write_text(json.dumps(plate, indent=2) + "\n")
    print(f"DONE A2-D3-CURVED-N10-CHECK in {time.time() - t0:.2f}s (sha={sha[:16]})")


if __name__ == "__main__":
    main()
