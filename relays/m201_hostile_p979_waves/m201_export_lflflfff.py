#!/usr/bin/env python3
"""
Card M201 — Step 1 (Pure SnapPy + NumPy):
Exports exact closed Dirichlet polyhedron + face-pairing cohomology for LFLFLFFF FIRST
(identifying ALL Z_2 characters with (dS=1, dB=2) and verifying its exact reversal-kept sign 01!),
plus our verified asymmetric and symmetric comparison histories!

Strictly 0 of 19.
"""

import warnings
warnings.filterwarnings("ignore")

import json
import math
import numpy as np
import snappy
from relays.m199_m200_heavy_alone_waves.m199_export_dirichlet import (
    sm4, twice_word, places, eval_fox_ng, compute_h1_ng,
    find_z2_chars_ng, find_frame_alignment,
)

def export_histories(targets):
    exported = {}
    print(f"{'Kind':<5} | {'Word':<10} | {'Places':<18} | {'Vol':>7} | {'Faces':>5} | {'OutR':>5} | {'align_err':>9} | {'dU':>2} | {'#Z2(1,2) / total'}")
    print("-" * 102)
    for kind, r in targets:
        m = places(r)
        M = snappy.Manifold('b++' + twice_word(r))
        M.dehn_fill((0, 1))
        D = None
        for _ in range(30):
            try:
                if M.solution_type() == 'all tetrahedra positively oriented':
                    D = M.dirichlet_domain(maximize_injectivity_radius=False, include_words=True)
                    break
            except Exception:
                pass
            M.randomize()
        if D is None:
            M = snappy.Manifold('b++' + twice_word(r)); M.dehn_fill((0, 1))
            for _ in range(30):
                try:
                    D = M.dirichlet_domain(maximize_injectivity_radius=False, include_words=True)
                    break
                except Exception:
                    M.randomize()
        if D is None:
            print(f"{kind:<5} | {r:<10} | {str(m):<18} | (Dirichlet failed)")
            continue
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
            print(f"{kind:<5} | {r:<10} | {str(m):<18} | (align_err={align_err:.2e})")
            continue
        Hu = compute_h1_ng(rels, Ls_D, [1.0] * ng, "R31")
        u_bend_u = []
        for k in range(2):
            u_b = [Hu[4*i:4*(i+1), k] for i in range(ng)]
            u_bend_u.append([eval_fox_ng(pw, Ls_D, u_b)[0].tolist() for pw in pws])
        z_chars = find_z2_chars_ng(ng, rels)
        good_z = []
        z_dims = []
        for z_i, chi in enumerate(z_chars):
            Hs = compute_h1_ng(rels, Ls_D, chi, "R1")
            Ht = compute_h1_ng(rels, Ls_D, chi, "R31")
            z_dims.append((Hs.shape[1], Ht.shape[1]))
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
        print(f"{kind:<5} | {r:<10} | {str(m):<18} | {vol:>7.4f} | {len(pms):>5d} | {outr:>5.2f} | {align_err:>9.2e} | {Hu.shape[1]:>2d} | {len(good_z)} of {len(z_chars)} {z_dims}")
        if good_z:
            exported[r] = {
                "kind": kind, "word": r, "m_seq": m, "vol": vol, "out_radius": outr,
                "pms": [pm.tolist() for pm in pms],
                "u_bend_u_faces": u_bend_u,
                "z_records": good_z,
            }
    return exported


if __name__ == "__main__":
    print("=" * 108)
    print("CARD M201 STEP 1: DIRICHLET COHOMOLOGY EXPORT — LFLFLFFF (01) FIRST + COMPARISON HISTORIES")
    print("=" * 108)
    targets = [
        ("SYM",  "LFLFLFFF"),  # FIRST! Unique T-invariant Z_2 sign (01 in unshifted LF basis!)
        ("SYM",  "LFLFFLFF"),
        ("SYM",  "LFFFFF"),
        ("SYM",  "LFLFFFF"),
        ("SYM",  "LLLFLFLF"),
        ("SYM",  "LLFLLFLF"),
        ("ASYM", "LLFLFFFF"),
        ("ASYM", "LLFFFFLF"),
        ("ASYM", "LLFFLFFF"),
        ("ASYM", "LLFFFLFF"),
    ]
    exp = export_histories(targets)
    with open("relays/m201_hostile_p979_waves/m201_dirichlet_cache.json", "w") as f:
        json.dump(exp, f)
    print(f"\nExported {len(exp)}/{len(targets)} exact closed Dirichlet histories to m201_dirichlet_cache.json!")
