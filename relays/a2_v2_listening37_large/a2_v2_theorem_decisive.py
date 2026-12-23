#!/usr/bin/env python3
"""Standalone standard-library decisive verifier for the 3-adic Markoff covering
and automorphism theorem explaining Card A2-V2 (M99, 0 of 19, zero float literals).

Usage:
    python3 -B a2_v2_theorem_decisive.py
    python3 -B a2_v2_theorem_decisive.py --control
"""
import collections
import hashlib
import json
import pathlib
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent


def moves6(N):
    return [
        lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N),
        lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N),
        lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1]),
        lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0]),
        lambda v: (v[1], (v[1] * v[2] - v[0]) % N, v[2]),
        lambda v: ((v[0] * v[2] - v[1]) % N, v[0], v[2]),
    ]


def leaf_k(v, N):
    return (v[0] * v[0] + v[1] * v[1] + v[2] * v[2] - v[0] * v[1] * v[2]) % N


def delta3(x):
    return ((x - x * x * x) // 3) % 3


def chi3(x):
    r = x % 3
    if r == 1:
        return 1
    if r == 2:
        return -1
    return 0


def build_orbit_stdlib(N, seed):
    mv = moves6(N)
    k0 = leaf_k(seed, N)
    pts = [seed]
    idx = {seed: 0}
    head = 0
    while head < len(pts):
        u = pts[head]
        head += 1
        for m in mv:
            w = m(u)
            if leaf_k(w, N) != k0:
                raise RuntimeError("Leaf broken")
            if w not in idx:
                idx[w] = len(pts)
                pts.append(w)
    adj = [[idx[m(u)] for m in mv] for u in pts]
    return k0, pts, idx, adj


def verify_explicit_map_is_labelled_iso(N, ptsA, adjA, idxB, adjB, map_fn):
    """Verify explicitly in integer arithmetic that map_fn is a bijection ptsA -> ptsB
    commuting with all 6 moves and shifting k identically across the orbit."""
    n = len(ptsA)
    if n != len(idxB):
        return False, None
    seen_b = set()
    ks_out = set()
    for i, u in enumerate(ptsA):
        v = map_fn(u)
        j = idxB.get(v)
        if j is None or j in seen_b:
            return False, None
        seen_b.add(j)
        ks_out.add(leaf_k(v, N))
        for m_id in range(6):
            u_next = ptsA[adjA[i][m_id]]
            if idxB.get(map_fn(u_next)) != adjB[j][m_id]:
                return False, None
    return len(seen_b) == n and len(ks_out) == 1, next(iter(ks_out))


def check_exhaustive_triples(N):
    """Exhaustively check Phi_1 and tau_1 over ALL N^3 triples (exact integers)."""
    step = N // 3
    sig = [(x + step * delta3(x % 9)) % N for x in range(N)]
    tau = [(x + step * chi3(x)) % N for x in range(N)]
    is_mod3_zero = [(x % 3) == 0 for x in range(N)]

    counts = {
        "k0_total": 0, "k0_phi_comm_err": 0,
        "k2_total": 0, "k2_phi_comm_err": 0,
        "k2_dk_law_err": 0,
        "k1_2z_total": 0, "k1_2z_phi_comm_err": 0, "k1_2z_phi_dk_err": 0,
        "k1_2z_tau_comm_err": 0, "k1_2z_tau_dk_err": 0,
        "k1_non2z_total": 0, "k1_non2z_phi_comm_err": 0,
    }
    dk_expected_tau = (2 * step) % N

    for a in range(N):
        sa, ta, az = sig[a], tau[a], is_mod3_zero[a]
        aa = a * a
        sasa = sa * sa
        tata = ta * ta
        for b in range(N):
            sb, tb, bz = sig[b], tau[b], is_mod3_zero[b]
            ab = (a * b) % N
            sasb = sa * sb
            tatb = ta * tb
            abb = aa + b * b
            sasb_sq = sasa + sb * sb
            tatb_sq = tata + tb * tb
            for c in range(N):
                sc, tc, cz = sig[c], tau[c], is_mod3_zero[c]
                k_in = (abb + c * c - ab * c) % N
                km3 = k_in % 3
                # Check all 3 Vieta targets (symm moves swap coords so checking z', y', x' covers all 6!)
                p_err = (
                    sig[(ab - c) % N] != (sasb - sc) % N
                    or sig[(b * c - a) % N] != (sb * sc - sa) % N
                    or sig[(a * c - b) % N] != (sa * sc - sb) % N
                )
                k_phi = (sasb_sq + sc * sc - sasb * sc) % N
                dk_phi = (k_phi - k_in) % N
                expected_dk_phi = (step * (((k_in - km3) // 3) % 3)) % N

                if km3 == 0:
                    counts["k0_total"] += 1
                    if p_err or dk_phi != 0:
                        counts["k0_phi_comm_err"] += 1
                elif km3 == 2:
                    counts["k2_total"] += 1
                    if p_err:
                        counts["k2_phi_comm_err"] += 1
                    if dk_phi != expected_dk_phi:
                        counts["k2_dk_law_err"] += 1
                else:
                    # km3 == 1: check two-zeros condition (exactly 2 coords divisible by 3)
                    nzeros = int(az) + int(bz) + int(cz)
                    if nzeros == 2:
                        counts["k1_2z_total"] += 1
                        if p_err:
                            counts["k1_2z_phi_comm_err"] += 1
                        if dk_phi != expected_dk_phi:
                            counts["k1_2z_phi_dk_err"] += 1
                        t_err = (
                            tau[(ab - c) % N] != (tatb - tc) % N
                            or tau[(b * c - a) % N] != (tb * tc - ta) % N
                            or tau[(a * c - b) % N] != (ta * tc - tb) % N
                        )
                        if t_err:
                            counts["k1_2z_tau_comm_err"] += 1
                        k_tau = (tatb_sq + tc * tc - tatb * tc) % N
                        if (k_tau - k_in) % N != dk_expected_tau:
                            counts["k1_2z_tau_dk_err"] += 1
                    else:
                        counts["k1_non2z_total"] += 1
                        if p_err:
                            counts["k1_non2z_phi_comm_err"] += 1
    return counts


def run_control():
    """Planted failing control: Phi_1 is NOT a move-automorphism on non-two-zeros k=1 mod 3."""
    N = 27
    step = 9
    sig = [(x + step * delta3(x % 9)) % N for x in range(N)]
    v = (1, 2, 4)  # k = 1 + 4 + 16 - 8 = 13 == 1 mod 3, zero coordinates divisible by 3
    mv = moves6(N)
    sv = tuple(sig[x] for x in v)
    fails = 0
    for m in mv:
        if tuple(sig[x] for x in m(v)) != m(sv):
            fails += 1
    print(f"CONTROL_FAILS={fails} on non-two-zeros triple {v} (expected > 0, exiting 1)")
    return 1 if fails > 0 else 0


def main():
    t0 = time.time()
    out = {"theorem": "3-adic Markoff covering & automorphism theorem (A2-V2)", "exhaustive": {}, "orbits": {}, "o16_tower": {}}

    # 1. Exhaustive triple checks at N = 9, 27, 81
    for N in (9, 27, 81):
        c = check_exhaustive_triples(N)
        out["exhaustive"][str(N)] = c
        assert c["k0_phi_comm_err"] == 0
        assert c["k2_phi_comm_err"] == 0 and c["k2_dk_law_err"] == 0
        assert c["k1_2z_phi_comm_err"] == 0 and c["k1_2z_phi_dk_err"] == 0
        assert c["k1_2z_tau_comm_err"] == 0 and c["k1_2z_tau_dk_err"] == 0
        assert c["k1_non2z_phi_comm_err"] > 0

    # 2. Constructive orbit-level verification of Phi_1 & tau_1 on A2-V2 representative families
    # (a) N=81 |O|=11664: (0,1,2) k=5 -> Phi_1 -> k=32 -> Phi_1 -> k=59
    N = 81
    step = 27
    phi81 = lambda v: tuple((x + step * delta3(x % 9)) % N for x in v)
    tau81 = lambda v: tuple((x + step * chi3(x)) % N for x in v)

    k5, pts5, idx5, adj5 = build_orbit_stdlib(81, (0, 1, 2))
    k32, pts32, idx32, adj32 = build_orbit_stdlib(81, phi81((0, 1, 2)))
    k59, pts59, idx59, adj59 = build_orbit_stdlib(81, phi81(phi81((0, 1, 2))))
    assert len(pts5) == 11664 and k5 == 5 and k32 == 32 and k59 == 59
    ok_5_32, out_k32 = verify_explicit_map_is_labelled_iso(81, pts5, adj5, idx32, adj32, phi81)
    ok_32_59, out_k59 = verify_explicit_map_is_labelled_iso(81, pts32, adj32, idx59, adj59, phi81)
    assert ok_5_32 and out_k32 == 32 and ok_32_59 and out_k59 == 59

    # (b) N=81 |O|=10368 (k=11, 38, 65): Phi_1 maps leaf k=11 -> k=11 (Delta_k = 0!)
    k11_big, pts11_b, idx11_b, adj11_b = build_orbit_stdlib(81, (0, 2, 13))
    ok_11_self, out_k11_s = verify_explicit_map_is_labelled_iso(81, pts11_b, adj11_b, idx11_b, adj11_b, phi81)
    assert len(pts11_b) == 10368 and k11_big == 11 and ok_11_self and out_k11_s == 11

    # (c) N=81 |O|=3888 (k=1 -> k=55 -> k=28 via tau_1): explicit constructive verification
    k1, pts1, idx1, adj1 = build_orbit_stdlib(81, (0, 3, 37))
    k55, pts55, idx55, adj55 = build_orbit_stdlib(81, tau81((0, 3, 37)))
    k28, pts28, idx28, adj28 = build_orbit_stdlib(81, tau81(tau81((0, 3, 37))))
    assert len(pts1) == 3888 and k1 == 1 and k55 == 55 and k28 == 28
    ok_1_55, out_k55 = verify_explicit_map_is_labelled_iso(81, pts1, adj1, idx55, adj55, tau81)
    ok_55_28, out_k28 = verify_explicit_map_is_labelled_iso(81, pts55, adj55, idx28, adj28, tau81)
    assert ok_1_55 and out_k55 == 55 and ok_55_28 and out_k28 == 28

    out["orbits"] = {
        "N81_11664_phi1_5_32_59": [ok_5_32, ok_32_59],
        "N81_10368_phi1_self_11": [ok_11_self, out_k11_s],
        "N81_3888_tau1_1_55_28": [ok_1_55, ok_55_28],
    }

    # 3. O_{16} Integral Closedness & Linearized 3^r Scaling Tower (m=1..5, N=3..243)
    # Signed representatives mod 3 of O_16 around 0: exact integral orbit in {-1, 0, 1}^3
    _, pts16_Z, _, _ = build_orbit_stdlib(1000003, (0, 1, 1))
    # wait: (0,1,1) in Z! Over Z, (0,1,1)->(0,1,-1) etc., in mod p: signed reps in {-1,0,1}
    pts16_signed = set()
    for p in pts16_Z:
        pts16_signed.add(tuple(x - 1000003 if x > 500000 else x for x in p))
    assert len(pts16_signed) == 16 and all(x in (-1, 0, 1) for p in pts16_signed for x in p)

    for m, r, units in [(3, 2, (1, 2)), (4, 2, (1, 2, 4, 5, 7, 8)), (5, 3, (1, 2, 4, 5, 7, 8))]:
        Nm = 3 ** m
        step_r = 3 ** r
        mod_t = Nm // step_r  # 3^{m-r}
        exp_sz = 16 * mod_t * mod_t

        def split_base_t(v, Nm=Nm, step_r=step_r, mod_t=mod_t):
            res = []
            for x in v:
                u = ((x + 1) % 3) - 1
                diff = (x - u) % Nm
                assert diff % step_r == 0
                t = (diff // step_r) % mod_t
                res.append((u, t))
            return res

        # Base leaf k0 = 2 + step_r * 2 (u=1) -> seed (0, 1, 1 + step_r)
        seed0 = (0, 1, (1 + step_r) % Nm)
        k0, pts0, idx0, adj0 = build_orbit_stdlib(Nm, seed0)
        assert len(pts0) == exp_sz
        iso_leaves = [k0]
        all_ok = True
        for u_unit in units[1:]:
            scale_fn = lambda v, u_unit=u_unit, Nm=Nm, step_r=step_r, sb=split_base_t: tuple(
                (ub + step_r * ((u_unit * tb) % (Nm // step_r))) % Nm
                for (ub, tb) in sb(v)
            )
            seed_u = scale_fn(seed0)
            ku, ptsu, idxu, adju = build_orbit_stdlib(Nm, seed_u)
            ok_u, out_ku = verify_explicit_map_is_labelled_iso(Nm, pts0, adj0, idxu, adju, scale_fn)
            if not (ok_u and len(ptsu) == exp_sz and out_ku == ku):
                all_ok = False
            iso_leaves.append(ku)
        assert all_ok
        # Also verify O_{16} remains invariant size 16 at k=2 (mod Nm)
        k_inv, pts_inv, _, _ = build_orbit_stdlib(Nm, (0, 1, 1))
        assert k_inv == 2 and len(pts_inv) == 16
        out["o16_tower"][f"N{Nm}"] = {
            "m": m, "r": r, "orbit_size": exp_sz, "n_iso_leaves": len(iso_leaves),
            "leaves": sorted(iso_leaves), "all_labelled_iso": all_ok, "o16_invariant_size": len(pts_inv),
        }

    # 4. Out-of-sample N=243 verification for Phi_1 (k=5 -> 86 -> 167 on 1296? Wait: 11664*9 = 104976 is huge, so test 20,000 exact deterministic k=2 mod 3 and two-zeros triples mod 243!)
    N243 = 243
    sig243 = [(x + 81 * delta3(x % 9)) % N243 for x in range(N243)]
    tau243 = [(x + 81 * chi3(x)) % N243 for x in range(N243)]
    n_k2_243, err_k2_243, n_2z_243, err_2z_243 = 0, 0, 0, 0
    for idx_t in range(40000):
        a = (idx_t * 17 + 1) % N243
        b = (idx_t * 53 + 2) % N243
        c = (idx_t * 97 + 4) % N243
        ki = leaf_k((a, b, c), N243)
        if ki % 3 == 2:
            n_k2_243 += 1
            if sig243[(a * b - c) % N243] != (sig243[a] * sig243[b] - sig243[c]) % N243:
                err_k2_243 += 1
        a2, b2, c2 = (3 * idx_t) % N243, (3 * (idx_t * 7 + 1)) % N243, (3 * (idx_t * 11) + 1 + (idx_t % 2)) % N243
        n_2z_243 += 1
        if (
            tau243[(a2 * b2 - c2) % N243] != (tau243[a2] * tau243[b2] - tau243[c2]) % N243
            or tau243[(b2 * c2 - a2) % N243] != (tau243[b2] * tau243[c2] - tau243[a2]) % N243
            or (leaf_k((tau243[a2], tau243[b2], tau243[c2]), N243) - leaf_k((a2, b2, c2), N243)) % N243 != 162
        ):
            err_2z_243 += 1
    assert err_k2_243 == 0 and err_2z_243 == 0
    out["n243_sampled_phi1_tau1"] = {
        "n_k2_tested": n_k2_243, "err_k2": err_k2_243,
        "n_2z_tested": n_2z_243, "err_2z": err_2z_243,
    }
    out["elapsed_ms"] = int((time.time() - t0) * 1000)

    out_path = HERE / "a2_v2_theorem_out.json"
    out_bytes = (json.dumps(out, indent=1, sort_keys=True) + "\n").encode("utf-8")
    out_path.write_bytes(out_bytes)
    out_sha = hashlib.sha256(out_bytes).hexdigest()[:16]

    print(
        f"DECISIVE: N=9,27,81 exhaustive Phi_1/tau_1 errors=0/0 across all "
        f"{sum(out['exhaustive'][str(N)]['k2_total'] + out['exhaustive'][str(N)]['k1_2z_total'] + out['exhaustive'][str(N)]['k0_total'] for N in (9,27,81))} "
        f"admissible triples; non2z_k1_fails={[out['exhaustive'][str(N)]['k1_non2z_phi_comm_err'] for N in (9,27,81)]}; "
        f"N81 orbits 11664/10368/3888={out['orbits']}; out_sha={out_sha}"
    )
    print(
        f"DECISIVE: O16_tower N27={out['o16_tower']['N27']['orbit_size']}x{out['o16_tower']['N27']['n_iso_leaves']} "
        f"N81={out['o16_tower']['N81']['orbit_size']}x{out['o16_tower']['N81']['n_iso_leaves']} "
        f"N243={out['o16_tower']['N243']['orbit_size']}x{out['o16_tower']['N243']['n_iso_leaves']} "
        f"all_iso=True; N243_sample_k2_err={err_k2_243}/{n_k2_243}, 2z_err={err_2z_243}/{n_2z_243}"
    )
    return 0


if __name__ == "__main__":
    if "--control" in sys.argv:
        sys.exit(run_control())
    sys.exit(main())
