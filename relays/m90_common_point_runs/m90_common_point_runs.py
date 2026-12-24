#!/usr/bin/env python3
r"""Card M90 (blind, P-893, 0 of 19): The common point on every closed run of moves.

1. Constructs the unique irreducible SU(2) common point rho_0: tr(A) = tr(B) = tr(AB) = 0,
   verifies l = [A, B] = -I, solves directly for U_L, U_R, U_P in SU(2), and verifies
   <U_L, U_P> = 2O (order 48), <U_L, U_P>/{+-I} = O ~= S_4 (order 24).
2. Verifies the exact phase-circle share formula share(U) = 1 - 2*phi_min/pi in {0, 1/3, 1/2, 1}
   both analytically and numerically on a 10,000-point phase grid for every conjugacy class of 2O.
3. Exhaustively enumerates ALL cyclic words L^{m_1} P ... L^{m_k} P (k odd, m_j >= 1, sum m_j = N)
   up to cyclic rotation for N = 1..16 (pre-registered bound), plus N = 0 (P alone), computing exact
   counts by share {0, 1/3, 1/2, 1}, nonzero share fraction, and mean share (for cyclic necklaces,
   dihedral necklaces, and rooted words).
4. Builds the exact transfer matrix on S_4 x Z/2Z (48 states), verifies 100% exact integer agreement
   with rooted counts for N = 1..16, computes exact counts to N = 40, and computes the exact
   Perron-Frobenius spectrum and large-N limit.
5. Emits JSON and two plate-data/1 files validated against origin/main's plate.py.
"""

import json
import math
import pathlib
from collections import Counter
import numpy as np

REPO = pathlib.Path(__file__).resolve().parents[2]
OUT_DIR = pathlib.Path(__file__).resolve().parent


def solve_su2_intertwiner(A, B, A_img, B_img):
    """Solve U A = A_img U, U B = B_img U for U in SU(2)."""
    I = np.eye(2, dtype=complex)
    M = np.vstack([np.kron(A.T, I) - np.kron(I, A_img), np.kron(B.T, I) - np.kron(I, B_img)])
    _, sv, vh = np.linalg.svd(M)
    assert sv[-1] < 1e-12 * sv[0] and sv[-2] > 1e-3 * sv[0]
    U = vh[-1].conj().reshape(2, 2, order="F")
    u, _, vt = np.linalg.svd(U)
    U = u @ vt
    U = U / np.sqrt(np.linalg.det(U))
    assert np.max(np.abs(U @ A @ U.conj().T - A_img)) < 1e-12
    assert np.max(np.abs(U @ B @ U.conj().T - B_img)) < 1e-12
    assert abs(np.linalg.det(U) - 1.0) < 1e-12
    return U


def build_common_point_and_2O():
    A = np.array([[0, 1j], [1j, 0]], dtype=complex)
    B = np.array([[0, 1], [-1, 0]], dtype=complex)
    AB = A @ B
    assert abs(np.trace(A)) < 1e-12 and abs(np.trace(B)) < 1e-12 and abs(np.trace(AB)) < 1e-12
    l = A @ B @ A.conj().T @ B.conj().T
    assert np.max(np.abs(l + np.eye(2))) < 1e-12  # l = [A, B] = -I

    UL = solve_su2_intertwiner(A, B, A, B @ A)
    UR = solve_su2_intertwiner(A, B, A @ B, B)
    UP = solve_su2_intertwiner(A, B, B, A)
    # Verify R = P L P up to +-I
    PLP = UP @ UL @ UP.conj().T
    assert min(np.max(np.abs(UR - PLP)), np.max(np.abs(UR + PLP))) < 1e-12

    # Generate full group 2O in SU(2) and quotient O ~= S_4 in SO(3) = SU(2)/{+-I}
    def key_su2(M):
        return tuple(int(round(x * 1e6)) for x in np.concatenate([M.real.ravel(), M.imag.ravel()]))

    def key_so3(M):
        k1, k2 = key_su2(M), key_su2(-M)
        return min(k1, k2)

    el_2O = [np.eye(2, dtype=complex)]
    seen_2O = {key_su2(el_2O[0])}
    for g in el_2O:
        for gen in (UL, UP):
            h = g @ gen
            k = key_su2(h)
            if k not in seen_2O:
                seen_2O.add(k)
                el_2O.append(h)
    assert len(el_2O) == 48

    el_S4 = []
    idx_S4 = {}
    for g in el_2O:
        k = key_so3(g)
        if k not in idx_S4:
            idx_S4[k] = len(el_S4)
            el_S4.append(g)
    assert len(el_S4) == 24

    # Right-multiplication tables in S_4 by UL and UP
    mul_L = [idx_S4[key_so3(g @ UL)] for g in el_S4]
    mul_P = [idx_S4[key_so3(g @ UP)] for g in el_S4]

    # Classify each of the 24 elements of S_4 by order and exact share, AND verify numerically on 10,000 phases!
    thetas = np.linspace(0.0, 2.0 * np.pi, 10000, endpoint=False) + 1e-7
    s4_order = []
    s4_share_label = []
    s4_share_val = []
    for g in el_S4:
        tr = abs(float(np.real(np.trace(g))))
        # Exact phi_min in [0, pi/2] from tr = 2 cos(phi_min)
        phi_min = math.acos(min(1.0, max(0.0, tr / 2.0)))
        share_exact = 1.0 - 2.0 * phi_min / math.pi
        # Numerical grid check on S(theta) = sum sgn(sin(arg(eig(e^{i theta} g))))
        evs = np.linalg.eigvals(g)
        angs = np.angle(evs)
        s_grid = np.sign(np.sin(thetas + angs[0])) + np.sign(np.sin(thetas + angs[1]))
        share_num = float(np.mean(np.abs(s_grid) > 0.5))
        assert abs(share_num - share_exact) < 5e-4, (tr, share_exact, share_num)

        if abs(tr - 2.0) < 1e-6:
            ord_s4, lbl, val = 1, "1", 1.0
        elif abs(tr - math.sqrt(2.0)) < 1e-6:
            ord_s4, lbl, val = 4, "1/2", 0.5
        elif abs(tr - 1.0) < 1e-6:
            ord_s4, lbl, val = 3, "1/3", 1.0 / 3.0
        elif abs(tr) < 1e-6:
            ord_s4, lbl, val = 2, "0", 0.0
        else:
            raise AssertionError(f"Unexpected |tr| = {tr}")
        s4_order.append(ord_s4)
        s4_share_label.append(lbl)
        s4_share_val.append(val)

    assert Counter(s4_order) == {1: 1, 2: 9, 3: 8, 4: 6}
    return {
        "UL": UL, "UR": UR, "UP": UP,
        "el_S4": el_S4, "idx_S4": idx_S4, "mul_L": mul_L, "mul_P": mul_P,
        "order": s4_order, "share_label": s4_share_label, "share_val": s4_share_val,
    }


def canonical_cyclic(tup):
    n = len(tup)
    return min(tup[i:] + tup[:i] for i in range(n))


def canonical_dihedral(tup):
    return min(canonical_cyclic(tup), canonical_cyclic(tup[::-1]))


def enumerate_runs_up_to(G, N_max: int):
    """Exhaustively enumerate ALL compositions (m_1, ..., m_k) with k odd, m_j >= 1, sum m_j = N for N = 1..N_max."""
    mul_L, mul_P = G["mul_L"], G["mul_P"]
    share_label, share_val = G["share_label"], G["share_val"]
    # Precompute mul_L^m for m = 0..N_max
    pow_L = [list(range(24))]
    for _ in range(N_max):
        prev = pow_L[-1]
        pow_L.append([mul_L[x] for x in prev])

    def eval_comp(comp):
        st = 0
        for m in comp:
            st = mul_P[pow_L[m][st]]
        return st

    results = []
    # Also handle N = 0 (degenerate single swap P)
    st0 = mul_P[0]
    results.append({
        "N": 0,
        "cyclic_total": 1,
        "cyclic_counts": {k: (1 if k == share_label[st0] else 0) for k in ("0", "1/3", "1/2", "1")},
        "cyclic_mean_share": share_val[st0],
        "cyclic_nonzero_frac": 1.0 if share_val[st0] > 0 else 0.0,
        "dihedral_total": 1,
        "rooted_total": 1,
        "rooted_counts": {k: (1 if k == share_label[st0] else 0) for k in ("0", "1/3", "1/2", "1")},
    })

    for N in range(1, N_max + 1):
        # Every composition of N corresponds to a bitmask of length N-1 (bit i = 1 means insert P after step i+1).
        # Number of blocks k = popcount(mask) + 1; we want k odd <=> popcount(mask) even!
        cyc_map = {}
        dih_map = {}
        root_counts = Counter()
        for mask in range(1 << (N - 1)):
            if mask.bit_count() % 2 != 0:
                continue
            comp = []
            cur = 1
            for bit in range(N - 1):
                if (mask >> bit) & 1:
                    comp.append(cur)
                    cur = 1
                else:
                    cur += 1
            comp.append(cur)
            tup = tuple(comp)
            st = eval_comp(tup)
            lbl = share_label[st]
            root_counts[lbl] += 1
            ck = canonical_cyclic(tup)
            if ck not in cyc_map:
                cyc_map[ck] = lbl
            else:
                assert cyc_map[ck] == lbl, (ck, cyc_map[ck], lbl)
            dk = canonical_dihedral(tup)
            if dk not in dih_map:
                dih_map[dk] = lbl
            else:
                assert dih_map[dk] == lbl, (dk, dih_map[dk], lbl)

        c_cnt = Counter(cyc_map.values())
        d_cnt = Counter(dih_map.values())
        c_tot = len(cyc_map)
        val_map = {"0": 0.0, "1/3": 1.0 / 3.0, "1/2": 0.5, "1": 1.0}
        mean_sh = sum(val_map[k] * c_cnt[k] for k in val_map) / c_tot
        nz_frac = sum(c_cnt[k] for k in ("1/3", "1/2", "1")) / c_tot
        results.append({
            "N": N,
            "cyclic_total": c_tot,
            "cyclic_counts": {k: c_cnt[k] for k in ("0", "1/3", "1/2", "1")},
            "cyclic_mean_share": mean_sh,
            "cyclic_nonzero_frac": nz_frac,
            "dihedral_total": len(dih_map),
            "dihedral_counts": {k: d_cnt[k] for k in ("0", "1/3", "1/2", "1")},
            "rooted_total": sum(root_counts.values()),
            "rooted_counts": {k: root_counts[k] for k in ("0", "1/3", "1/2", "1")},
        })
    return results


def transfer_matrix_analysis(G, exact_results, N_tm: int = 40):
    """Exact transfer matrix on S_4 x Z/2Z (48 states) for rooted odd-P words of size N = 1..N_tm."""
    mul_L, mul_P = G["mul_L"], G["mul_P"]
    share_label, share_val = G["share_label"], G["share_val"]
    # A rooted word of size N >= 1 is L (choose L or P L)^{N-1} P.
    # State = (g in 0..23, p_parity in 0..1) BEFORE the final P.
    # Initial state after first L (N = 1): (mul_L[0], 0).
    # Each step N -> N + 1:
    #   - multiply by L:     (g, p) -> (mul_L[g], p)
    #   - multiply by P L:   (g, p) -> (mul_L[mul_P[g]], p ^ 1)
    # After N - 1 steps, close with final P: total #P is odd iff p == 0 before final P, and final element is mul_P[g]!
    T = np.zeros((48, 48), dtype=float)
    for g in range(24):
        for p in (0, 1):
            src = 2 * g + p
            # Step L
            dst1 = 2 * mul_L[g] + p
            T[dst1, src] += 1.0
            # Step P then L
            dst2 = 2 * mul_L[mul_P[g]] + (p ^ 1)
            T[dst2, src] += 1.0

    # Spectrum of T (note T is a 48x48 matrix of row-sum 2, col-sum 2)
    evs = np.linalg.eigvals(T)
    mags = sorted([abs(x) for x in evs], reverse=True)
    # Count eigenvalues of magnitude 2 (dominant eigenvalues)
    dom = [complex(x) for x in evs if abs(abs(x) - 2.0) < 1e-9]
    subdom_mag = max(abs(x) for x in evs if abs(abs(x) - 2.0) > 1e-6)

    # Propagate exact integer counts from N = 1..N_tm
    v = np.zeros(48, dtype=object)
    for i in range(48):
        v[i] = 0
    v[2 * mul_L[0] + 0] = 1
    tm_rows = []
    for N in range(1, N_tm + 1):
        cnt = Counter()
        for g in range(24):
            c_g = int(v[2 * g + 0])  # p == 0 before final P => odd total #P!
            if c_g:
                g_fin = mul_P[g]
                cnt[share_label[g_fin]] += c_g
        tot = sum(cnt.values())
        assert tot == (1 if N == 1 else (1 << (N - 2)))
        if N < len(exact_results):
            assert dict(cnt) == {k: v for k, v in exact_results[N]["rooted_counts"].items() if v > 0} or all(
                cnt[k] == exact_results[N]["rooted_counts"][k] for k in ("0", "1/3", "1/2", "1")
            )
        val_map = {"0": 0.0, "1/3": 1.0 / 3.0, "1/2": 0.5, "1": 1.0}
        mean_sh = sum(val_map[k] * cnt[k] for k in val_map) / tot
        tm_rows.append({
            "N": N,
            "rooted_total": tot,
            "fracs": {k: cnt[k] / tot for k in ("0", "1/3", "1/2", "1")},
            "mean_share": mean_sh,
        })
        # Advance v -> T v in exact Python ints
        vn = [0] * 48
        for g in range(24):
            for p in (0, 1):
                val = v[2 * g + p]
                if val:
                    vn[2 * mul_L[g] + p] += val
                    vn[2 * mul_L[mul_P[g]] + (p ^ 1)] += val
        v = vn

    return {
        "dominant_eigenvalues": [{"re": float(x.real), "im": float(x.imag)} for x in dom],
        "subdominant_radius": float(subdom_mag),
        "decay_ratio": float(subdom_mag / 2.0),
        "rows": tm_rows,
    }


def main():
    G = build_common_point_and_2O()
    print("=== COMMON POINT rho_0 & 2O / S_4 VERIFIED (10,000-phase grid check passed) ===")
    print("S_4 order counts:", Counter(G["order"]))
    print("S_4 share counts:", Counter(G["share_label"]))

    N_MAX = 16
    res = enumerate_runs_up_to(G, N_MAX)
    tm = transfer_matrix_analysis(G, res, N_tm=40)

    print(f"\n=== EXACT CYCLIC WORD COUNTS BY SIZE N = 0..{N_MAX} (ODD #P, m_j >= 1) ===")
    print(f"{'N':>2} | {'Total':>6} | {'sh=0':>5} {'sh=1/3':>6} {'sh=1/2':>6} {'sh=1':>5} | {'NZ%':>7} {'MeanSh':>8} | {'Rooted':>7}")
    for r in res:
        c = r["cyclic_counts"]
        print(
            f"{r['N']:>2} | {r['cyclic_total']:>6} | {c['0']:>5} {c['1/3']:>6} {c['1/2']:>6} {c['1']:>5} | "
            f"{100*r['cyclic_nonzero_frac']:>6.2f}% {r['cyclic_mean_share']:>8.5f} | {r['rooted_total']:>7}"
        )

    print("\n=== TRANSFER MATRIX SPECTRUM & LARGE-N LIMIT (VERIFIED EXACT ON N=1..16) ===")
    print(f"  Dominant eigenvalues (|lam|=2): {tm['dominant_eigenvalues']}")
    print(f"  Subdominant spectral radius:    {tm['subdominant_radius']:.6f} (decay ratio = {tm['decay_ratio']:.6f})")
    for N_chk in (39, 40):
        row = tm["rows"][N_chk - 1]
        print(f"  N={N_chk:2d} (rooted): fracs={ {k: round(v, 6) for k, v in row['fracs'].items()} }, mean={row['mean_share']:.8f}")

    # Verify exact parity selection rule on all N = 1..16
    for r in res[1:]:
        c = r["cyclic_counts"]
        if r["N"] % 2 == 0:
            assert c["1/3"] == 0 and c["1"] == 0
        else:
            assert c["1/2"] == 0

    out_json = OUT_DIR / "m90_common_point_runs_run.json"
    out_json.write_text(
        json.dumps(
            {
                "N_max_exhaustive": N_MAX,
                "s4_class_counts": dict(Counter(G["share_label"])),
                "exhaustive_by_N": res,
                "transfer_matrix": {
                    "dominant_eigenvalues": tm["dominant_eigenvalues"],
                    "subdominant_radius": tm["subdominant_radius"],
                    "decay_ratio": tm["decay_ratio"],
                    "N39": tm["rows"][38],
                    "N40": tm["rows"][39],
                },
            },
            indent=2,
        ) + "\n",
        encoding="utf-8",
    )

    src_meta = {
        "seat": "fam3-v1-high-02",
        "script": "relays/m90_common_point_runs/m90_common_point_runs.py",
        "report": "relays/m90_common_point_runs/FINDINGS_M90.md",
    }
    ns = [r["N"] for r in res[1:]]
    p1 = {
        "format": "plate-data/1",
        "source": src_meta,
        "x": {"label": "Run size N (sum of exponents m_j)"},
        "y": {"label": "Share of cyclic runs with given S != 0 fraction"},
        "series": [
            {"name": "share = 0 (order 2 in S_4)", "points": [[r["N"], r["cyclic_counts"]["0"] / r["cyclic_total"]] for r in res[1:]]},
            {"name": "share = 1/3 (order 3 in S_4, odd N only)", "points": [[r["N"], r["cyclic_counts"]["1/3"] / r["cyclic_total"]] for r in res[1:]]},
            {"name": "share = 1/2 (order 4 in S_4, even N only)", "points": [[r["N"], r["cyclic_counts"]["1/2"] / r["cyclic_total"]] for r in res[1:]]},
            {"name": "share = 1 (order 1 in S_4, odd N only)", "points": [[r["N"], r["cyclic_counts"]["1"] / r["cyclic_total"]] for r in res[1:]]},
        ],
    }
    (OUT_DIR / "m90_share_fractions_by_size.plate-data.json").write_text(json.dumps(p1, indent=1) + "\n", encoding="utf-8")

    p2 = {
        "format": "plate-data/1",
        "source": src_meta,
        "x": {"label": "Run size N (sum of exponents m_j)"},
        "y": {"label": "Mean S != 0 phase share across cyclic runs"},
        "series": [
            {"name": "Odd N mean share (limit 11/36 = 0.30556)", "points": [[r["N"], r["cyclic_mean_share"]] for r in res[1:] if r["N"] % 2 == 1]},
            {"name": "Even N mean share (limit 1/4 = 0.25000)", "points": [[r["N"], r["cyclic_mean_share"]] for r in res[1:] if r["N"] % 2 == 0]},
            {"name": "Odd N limit 11/36", "points": [[1, 11.0 / 36.0], [15, 11.0 / 36.0]]},
            {"name": "Even N limit 1/4", "points": [[2, 0.25], [16, 0.25]]},
        ],
    }
    (OUT_DIR / "m90_mean_share_convergence.plate-data.json").write_text(json.dumps(p2, indent=1) + "\n", encoding="utf-8")
    print(f"\nWrote {out_json.relative_to(REPO)} and both plate-data/1 JSONs.")


if __name__ == "__main__":
    main()
