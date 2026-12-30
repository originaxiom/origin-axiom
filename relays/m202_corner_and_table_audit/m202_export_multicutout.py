#!/usr/bin/env python3
"""
Card M202 — Step 1 (Pure SnapPy + NumPy):
Exports MULTIPLE distinct Dirichlet cut-outs for LFLFLFFF (01) (3 distinct randomized/basepoint cut-outs!)
plus our chiral mirror pairs (LLFFLFFF, LLFFFLFF, LFLFFFF:z0/z1) and comparison histories,
AND saves the compact JSON data file `m202_dirichlet_cache.json` to be committed and pushed on the branch!

Strictly 0 of 19.
"""

import warnings
warnings.filterwarnings("ignore")

import json
import numpy as np
import snappy
from relays.m199_m200_heavy_alone_waves.m199_export_dirichlet import (
    sm4, twice_word, places, eval_fox_ng, compute_h1_ng,
    find_z2_chars_ng, find_frame_alignment,
)


def export_one_cutout(word, kind, n_rand=0, max_tries=40):
    M = snappy.Manifold('b++' + twice_word(word))
    M.dehn_fill((0, 1))
    for _ in range(n_rand):
        M.randomize()
    D = None
    for _ in range(max_tries):
        try:
            D = M.dirichlet_domain(maximize_injectivity_radius=False, include_words=True)
            break
        except Exception:
            M.randomize()
    if D is None:
        return None
    vol = float(D.volume())
    outr = float(D.out_radius())
    pms = [sm4(pm) for pm in D.pairing_matrices()]
    pws = list(D.pairing_words())
    G = M.fundamental_group(simplify_presentation=False)
    ng = G.num_generators()
    rels = list(G.relators())
    Ls = [sm4(G.O31(chr(ord('a') + i))) for i in range(ng)]
    Ls_D, align_err = find_frame_alignment(pms, pws, Ls)
    if Ls_D is None or align_err > 1e-4:
        return None
    Hu = compute_h1_ng(rels, Ls_D, [1.0] * ng, "R31")
    u_bend_u = []
    for k in range(2):
        u_b = [Hu[4*i:4*(i+1), k] for i in range(ng)]
        u_bend_u.append([eval_fox_ng(pw, Ls_D, u_b)[0].tolist() for pw in pws])
    z_chars = find_z2_chars_ng(ng, rels)
    good_z = []
    for z_i, chi in enumerate(z_chars):
        Hs = compute_h1_ng(rels, Ls_D, chi, "R1")
        Ht = compute_h1_ng(rels, Ls_D, chi, "R31")
        if Hs.shape[1] == 1 and Ht.shape[1] == 2:
            chi_faces = []
            for pw in pws:
                c_val = 1.0
                for ch in pw:
                    c_val *= chi[ord(ch.lower()) - ord('a')]
                chi_faces.append(c_val)
            Ms_tw = [np.array([[chi[i]]]) for i in range(ng)]
            u_s = [Hs[i:i+1, 0] for i in range(ng)]
            u_step_faces = [float(eval_fox_ng(pw, Ms_tw, u_s)[0][0]) for pw in pws]
            Mt_tw = [chi[i] * Ls_D[i] for i in range(ng)]
            u_bend_t = []
            for k in range(2):
                u_b = [Ht[4*i:4*(i+1), k] for i in range(ng)]
                u_bend_t.append([eval_fox_ng(pw, Mt_tw, u_b)[0].tolist() for pw in pws])
            good_z.append({
                "z_idx": z_i,
                "chi_faces": chi_faces,
                "u_step_faces": u_step_faces,
                "u_bend_t_faces": u_bend_t,
            })
    return {
        "kind": kind, "word": word, "m_seq": places(word),
        "vol": vol, "out_radius": outr, "n_faces": len(pms), "align_err": align_err,
        "pms": [[[round(float(x), 12) for x in row] for row in pm] for pm in pms],
        "u_bend_u_faces": [[[round(float(x), 12) for x in v] for v in blk] for blk in u_bend_u],
        "z_records": [
            {
                "z_idx": zr["z_idx"],
                "chi_faces": [float(c) for c in zr["chi_faces"]],
                "u_step_faces": [round(float(x), 12) for x in zr["u_step_faces"]],
                "u_bend_t_faces": [[[round(float(x), 12) for x in v] for v in blk] for blk in zr["u_bend_t_faces"]],
            }
            for zr in good_z
        ],
    }


def main():
    print("=" * 104)
    print("CARD M202 STEP 1: MULTI-CUTOUT DIRICHLET EXPORT — 3 DISTINCT CUT-OUTS OF LFLFLFFF (01) + MIRROR PAIRS")
    print("=" * 104)
    exported = {}

    # 1. Export 3 DISTINCT cut-outs of LFLFLFFF (01) with different face counts / out_radii!
    seen_sigs = set()
    cut_idx = 0
    for trial in range(30):
        rec = export_one_cutout("LFLFLFFF", "SYM", n_rand=trial * 3)
        if rec is None or len(rec["z_records"]) != 1:
            continue
        sig = (rec["n_faces"], round(rec["out_radius"], 2))
        if sig in seen_sigs:
            continue
        seen_sigs.add(sig)
        key = f"LFLFLFFF_cut{cut_idx}"
        exported[key] = rec
        print(f"  {key:<16} | Vol={rec['vol']:.4f} | faces={rec['n_faces']:2d} | OutR={rec['out_radius']:.3f} | align={rec['align_err']:.2e} | #z={len(rec['z_records'])}")
        cut_idx += 1
        if cut_idx >= 3:
            break

    # 2. Export 2 distinct cut-outs of LLFFLFFF and 1 of its mirror LLFFFLFF, plus LFLFFFF and LFFFFF and LLFLLFLF!
    extras = [
        ("LLFFLFFF", "ASYM", 2),
        ("LLFFFLFF", "ASYM", 1),
        ("LFLFFFF",  "SYM",  1),
        ("LFFFFF",   "SYM",  1),
        ("LLFLLFLF", "SYM",  2),
    ]
    for word, kind, n_cuts in extras:
        seen_s = set()
        ci = 0
        for trial in range(25):
            rec = export_one_cutout(word, kind, n_rand=trial * 3)
            if rec is None or not rec["z_records"]:
                continue
            sig = (rec["n_faces"], round(rec["out_radius"], 2))
            if n_cuts > 1 and sig in seen_s:
                continue
            seen_s.add(sig)
            key = f"{word}_cut{ci}" if n_cuts > 1 else word
            exported[key] = rec
            print(f"  {key:<16} | Vol={rec['vol']:.4f} | faces={rec['n_faces']:2d} | OutR={rec['out_radius']:.3f} | align={rec['align_err']:.2e} | #z={len(rec['z_records'])}")
            ci += 1
            if ci >= n_cuts:
                break

    out_path = "relays/m202_corner_and_table_audit/m202_dirichlet_cache.json"
    with open(out_path, "w") as f:
        json.dump(exported, f)
    print(f"\nSaved {len(exported)} exact closed Dirichlet cut-outs to {out_path}!")


if __name__ == "__main__":
    main()
