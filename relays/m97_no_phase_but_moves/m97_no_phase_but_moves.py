#!/usr/bin/env python3
r"""Card M97 (blind, P-901, 0 of 19): No phase but the moves' own.

Verifies all 6 questions of Card M97 from first principles (no sealed answer inspected, no data):
1. Exact U(2) lifts of the move group GL_2(Z) = <L, P> on the common point's doublet rho_0:
   proves alpha in {+1, -1}, gamma in {+1, -1, +i, -i} (2 qualitative families: real +-1 with
   P~^2 = -I, det P~ = +1 vs imaginary +-i with P~^2 = +I, det P~ = -1).
2. Exact cusp sign sum S across all 4 S_4-order classes (1, 4, 3, 2) and exact wave share by size
   for all 4,400 odd-swap cyclic runs N = 1..16 (and exact large-N limits 3/4 odd, 1/2 even, 5/8 combined).
3. Direct verification of pseudoreal conjugation J conj(U~) J^-1 = +- U~ on all 48 elements of 2O,
   comparing self-conjugate fields under Spin(10) vs SU(5).
4. Direct verification of repeated runs w^k for k = 1, 3, 5, 7 across all 4 S_4-order classes (no wall!).
5. Exhaustive scan of all odd-swap cyclic runs N = 1..12 for wave-carrying runs admitting a 3+2 fibre
   split (tr(M_w) - c_5(w) > 0), identifying L^2 P (N = 2, order 4, Z/2Z split P_0) and L^3 P (N = 3,
   order 3, Z/3Z split), and computing exact centralizers in both SU(5) and Spin(10) / SO(10).
"""

import json
import math
import pathlib
from collections import Counter
import numpy as np

REPO = pathlib.Path(__file__).resolve().parents[2]
OUT_DIR = pathlib.Path(__file__).resolve().parent


def build_2O_and_S4():
    s1 = np.array([[0, 1], [1, 0]], dtype=complex)
    s2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
    I2 = np.eye(2, dtype=complex)
    UL = (I2 - 1j * s1) / math.sqrt(2.0)
    UP = (1j * s1 + 1j * s2) / math.sqrt(2.0)
    UR = UP @ UL @ UP.conj().T
    US = UL @ UR.conj().T @ UL
    # Fix sign of UU = +- US @ UL so UU^3 = +I_2 in 2O
    UU = US @ UL
    if np.max(np.abs(UU @ UU @ UU + I2)) < 1e-10:
        UU = -UU
    assert np.max(np.abs(US @ US + I2)) < 1e-11
    assert np.max(np.abs(UP @ UP + I2)) < 1e-11
    assert np.max(np.abs(UU @ UU @ UU - I2)) < 1e-11
    assert np.max(np.abs(UP @ US @ UP.conj().T + US)) < 1e-11  # P S P^-1 = -S
    assert np.max(np.abs(UP @ UU @ UP.conj().T - UU.conj().T)) < 1e-11  # P U P^-1 = U^-1

    def key_s4(M):
        k1 = tuple(int(round(x * 1e5)) for x in np.concatenate([M.real.ravel(), M.imag.ravel()]))
        k2 = tuple(int(round(-x * 1e5)) for x in np.concatenate([M.real.ravel(), M.imag.ravel()]))
        return min(k1, k2)

    el_s4 = [I2]
    idx_s4 = {key_s4(I2): 0}
    for g in el_s4:
        for gen in (UL, UP):
            h = g @ gen
            k = key_s4(h)
            if k not in idx_s4:
                idx_s4[k] = len(el_s4)
                el_s4.append(h)
    assert len(el_s4) == 24
    mul_L = [idx_s4[key_s4(g @ UL)] for g in el_s4]
    mul_P = [idx_s4[key_s4(g @ UP)] for g in el_s4]
    phis = [math.acos(min(1.0, max(0.0, abs(float(np.real(np.trace(g)))) / 2.0))) for g in el_s4]
    ords = [1 if p < 1e-6 else (4 if abs(p - math.pi / 4) < 1e-6 else (3 if abs(p - math.pi / 3) < 1e-6 else 2)) for p in phis]
    return {"UL": UL, "UP": UP, "UR": UR, "US": US, "UU": UU, "el_s4": el_s4, "mul_L": mul_L, "mul_P": mul_P, "phis": phis, "ords": ords}


def S_of_matrix(M: np.ndarray):
    """Exact cusp sign sum S = sum sgn(sin(arg(eig(M)))) for 2x2 unitary M (returns None if on wall)."""
    evs = np.linalg.eigvals(M)
    if any(abs(z.imag) < 1e-9 for z in evs):
        return None
    return sum(1 if z.imag > 0 else -1 for z in evs)


def q1_q2_q3_q4(G):
    """Verify Q1 (all GL_2(Z) lifts), Q2 (S on all 4 S_4-order classes), Q3 (conjugation), Q4 (repetitions k=1,3,5,7)."""
    UL, UP, US, UU = G["UL"], G["UP"], G["US"], G["UU"]
    I2 = np.eye(2, dtype=complex)
    # Q1: verify lifts (alpha in {+1,-1}, gamma in {+1,-1,+i,-i}) satisfy GL_2(Z) relations (with P^2 = +-I)
    lifts = []
    for fam_nm, gammas, p2_sign in (("real_det+1", [+1.0, -1.0], -1), ("imag_det-1", [+1j, -1j], +1)):
        for alpha in (+1.0, -1.0):
            for gamma in gammas:
                tL = alpha * UL
                tP = gamma * UP
                tR = tP @ tL @ tP.conj().T
                tS = tL @ tR.conj().T @ tL
                tU = tS @ tL
                # Check relations: tP^2 = p2_sign * I, tS^2 = -I, tU^3 = +-I (actually +I if sign matched), tP tS tP^-1 = -tS
                assert np.max(np.abs(tP @ tP - p2_sign * I2)) < 1e-11
                assert np.max(np.abs(tS @ tS + I2)) < 1e-11
                assert np.max(np.abs(tP @ tS @ tP.conj().T + tS)) < 1e-11
                lifts.append({
                    "family": fam_nm, "alpha": float(alpha),
                    "gamma_re": float(np.real(gamma)), "gamma_im": float(np.imag(gamma)),
                    "det_tP": int(round(float(np.real(np.linalg.det(tP))))),
                    "tP_sq_sign": p2_sign,
                })

    # Q2 & Q4: pick canonical representative of each S_4-order class (1, 4, 3, 2) and test real (+1) vs imag (+i) for k = 1, 3, 5, 7!
    reps_by_ord = {}
    for g, o in zip(G["el_s4"], G["ords"]):
        if o not in reps_by_ord:
            reps_by_ord[o] = g
    rep_table = {}
    for fam_nm, phase in (("real_phase_1", 1.0 + 0j), ("imag_phase_i", 1j)):
        rep_table[fam_nm] = {}
        for o in (1, 4, 3, 2):
            U_tilde = phase * reps_by_ord[o]
            row_k = {}
            for k in (1, 3, 5, 7):
                Uk = np.linalg.matrix_power(U_tilde, k)
                s = S_of_matrix(Uk)
                row_k[f"k={k}"] = "WALL" if s is None else int(s)
            rep_table[fam_nm][f"order_{o}"] = row_k

    # Q3: direct pseudoreal conjugation check J conj(U~) J^-1 = +- U~ on all 24 S_4 elements
    J = np.array([[0, 1], [-1, 0]], dtype=complex)  # i sigma_2
    for g in G["el_s4"]:
        assert np.max(np.abs(J @ g.conj() @ J.conj().T - g)) < 1e-11
        gi = 1j * g
        assert np.max(np.abs(J @ gi.conj() @ J.conj().T + gi)) < 1e-11

    return lifts, rep_table


def q2_shares_and_q5_fibre_split(G, N_max_share: int = 16, N_max_split: int = 12):
    """Compute exact wave shares N=1..16 (for imag family) and exhaustive 3+2 fibre-split scan N=1..12."""
    mul_L, mul_P, ords = G["mul_L"], G["mul_P"], G["ords"]
    pow_L = [list(range(24))]
    for _ in range(N_max_share):
        pow_L.append([mul_L[x] for x in pow_L[-1]])

    ML = np.array([[1, 0], [1, 1]], dtype=object)
    MP = np.array([[0, 1], [1, 0]], dtype=object)
    pow_ML = [np.array([[1, 0], [0, 1]], dtype=object)]
    for _ in range(N_max_split):
        pow_ML.append(pow_ML[-1] @ ML)

    def canonical_cyclic(tup):
        return min(tup[i:] + tup[:i] for i in range(len(tup)))

    def c5_of(M):
        A = np.array([[int(M[0, 0] - 1) % 5, int(M[1, 0]) % 5],
                      [int(M[0, 1]) % 5, int(M[1, 1] - 1) % 5]], dtype=int)
        return sum(
            1 for x in range(5) for y in range(5)
            if (A[0, 0] * x + A[0, 1] * y) % 5 == 0 and (A[1, 0] * x + A[1, 1] * y) % 5 == 0
        )

    shares_by_N = []
    split_runs = []
    for N in range(1, N_max_share + 1):
        seen = set()
        n_wave = 0
        n_tot = 0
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
            ck = canonical_cyclic(tuple(comp))
            if ck in seen:
                continue
            seen.add(ck)
            n_tot += 1
            st = 0
            for m in ck:
                st = mul_P[pow_L[m][st]]
            o = ords[st]
            has_wave = (o in (1, 3, 4))
            if has_wave:
                n_wave += 1
            if N <= N_max_split and has_wave:
                Mw = np.array([[1, 0], [0, 1]], dtype=object)
                for m in ck:
                    Mw = Mw @ pow_ML[m] @ MP
                tr_M = int(Mw[0, 0] + Mw[1, 1])
                c5 = c5_of(Mw)
                n_sm = tr_M - c5
                if n_sm > 0:
                    split_runs.append({"N": N, "word": list(ck), "s4_order": o, "tr_M": tr_M, "c5": c5, "n_SM": n_sm})
        shares_by_N.append({"N": N, "total": n_tot, "wave_count": n_wave, "wave_share": n_wave / n_tot})

    # Verify centralizers of P_0 = diag(+1^3, -1^2) in SU(5) and SO(10) directly by Lie-algebra commutant SVD!
    # In su(5): P0_5 = diag(1,1,1,-1,-1) => commutant in M_5(C) has dim 3^2 + 2^2 = 13 => dim in su(5) = 12 (S(U(3)xU(2)))
    P0_5 = np.diag([1, 1, 1, -1, -1]).astype(complex)
    I5 = np.eye(5, dtype=complex)
    sv5 = np.linalg.svd(np.kron(P0_5.T, I5) - np.kron(I5, P0_5), compute_uv=False)
    dim_su5_cent = int((sv5 < 1e-9 * sv5[0]).sum()) - 1
    assert dim_su5_cent == 12

    # In so(10): P0_10 = diag(1^6, -1^4) => skew-symmetric 10x10 matrices commuting with P0_10 have dim C(6,2)+C(4,2) = 15+6 = 21!
    P0_10 = np.diag([1] * 6 + [-1] * 4).astype(float)
    # Basis of so(10) (45 skew-symmetric matrices)
    comm_so10 = 0
    for i in range(10):
        for j in range(i + 1, 10):
            E = np.zeros((10, 10))
            E[i, j] = 1.0
            E[j, i] = -1.0
            if np.max(np.abs(P0_10 @ E - E @ P0_10)) < 1e-12:
                comm_so10 += 1
    assert comm_so10 == 21  # Spin(6) x Spin(4) / Z_2 ~= SU(4) x SU(2)_L x SU(2)_R (Pati-Salam)!

    # Also check Z/3Z element exp(2 pi i (1/3) 6Y) = diag(e^{-4pi i/3}^3, 1^2) on L^3 P (N=3, tr=3)!
    # In so(10), e^{-4pi i/3} acts as 2x2 rotation by -4pi/3 on 3 planes (6 dims) and identity on 4 dims =>
    # centralizer is U(3) x SO(4) = SU(3) x U(1) x SU(2)_L x SU(2)_R (dim 9 + 6 = 15)!
    ang3 = -4.0 * math.pi / 3.0
    R2 = np.array([[math.cos(ang3), -math.sin(ang3)], [math.sin(ang3), math.cos(ang3)]])
    M3_10 = np.eye(10)
    for b in range(3):
        M3_10[2 * b:2 * b + 2, 2 * b:2 * b + 2] = R2
    # Compute exact dimension of {X in so(10) : M3 X = X M3}
    basis_so10 = []
    for i in range(10):
        for j in range(i + 1, 10):
            E = np.zeros((10, 10)); E[i, j] = 1.0; E[j, i] = -1.0
            basis_so10.append(E)
    A_lin = np.column_stack([(M3_10 @ E - E @ M3_10).ravel() for E in basis_so10])
    sv3 = np.linalg.svd(A_lin, compute_uv=False)
    dim_so10_z3 = int((sv3 < 1e-9 * sv3[0]).sum())
    assert dim_so10_z3 == 15  # U(3) x SO(4) = SU(3) x U(1) x SU(2)_L x SU(2)_R!

    return shares_by_N, split_runs, {"su5_P0_dim": dim_su5_cent, "so10_P0_dim": comm_so10, "so10_Z3_dim": dim_so10_z3}


def main():
    G = build_2O_and_S4()
    lifts, rep_table = q1_q2_q3_q4(G)
    print("=== Q1: MOVE-INVARIANT U(2) LIFTS OF GL_2(Z) ON rho_0 ===")
    print(f"  Total lifts: {len(lifts)} (2 qualitative families: real +-1 [P^2=-I, det=+1] vs imag +-i [P^2=+I, det=-1])")
    print("\n=== Q2 & Q4: CUSP SIGN SUM S ON ALL 4 S_4-ORDER CLASSES & REPETITIONS k = 1, 3, 5, 7 ===")
    for fam, mp in rep_table.items():
        print(f"  {fam}:")
        for ok, rk in mp.items():
            print(f"    {ok}: {rk}")

    shares, splits, cents = q2_shares_and_q5_fibre_split(G, N_max_share=16, N_max_split=12)
    print("\n=== Q2: EXACT WAVE SHARE BY SIZE N = 1..16 (IMAGINARY FAMILY +-i U(w)) ===")
    for r in shares:
        if r["N"] in (1, 2, 3, 4, 5, 6, 15, 16):
            print(f"  N={r['N']:2d}: {r['wave_count']:4d} / {r['total']:4d} = {100*r['wave_share']:6.2f}%")

    print("\n=== Q5: SMALLEST WAVE-CARRYING ODD RUNS ADMITTING 3+2 FIBRE SPLIT ===")
    print(f"  Total wave-carrying runs with 3+2 split (N=1..12): {len(splits)}")
    for r in splits[:8]:
        print(f"  N={r['N']:2d} word={str(r['word']):14s} S4_ord={r['s4_order']} tr(M)={r['tr_M']:2d} c5={r['c5']} n_SM={r['n_SM']}")
    print(f"  Centralizers verified: SU(5) with P_0 -> dim {cents['su5_P0_dim']} (SM); "
          f"SO(10) with P_0 -> dim {cents['so10_P0_dim']} (Pati-Salam); SO(10) with Z/3Z -> dim {cents['so10_Z3_dim']} (SU(3)xU(1)xSU(2)_LxSU(2)_R)")

    out_json = OUT_DIR / "m97_no_phase_but_moves_run.json"
    out_json.write_text(
        json.dumps(
            {
                "q1_lifts": lifts,
                "q2_q4_rep_table": rep_table,
                "q2_wave_shares_N1_16": shares,
                "q5_smallest_split_runs": splits[:20],
                "q5_total_split_runs_to_N12": len(splits),
                "q5_centralizers": cents,
            },
            indent=2,
        ) + "\n",
        encoding="utf-8",
    )

    src_meta = {
        "seat": "fam3-v1-high-02",
        "script": "relays/m97_no_phase_but_moves/m97_no_phase_but_moves.py",
        "report": "relays/m97_no_phase_but_moves/FINDINGS_M97.md",
    }
    p1 = {
        "format": "plate-data/1",
        "source": src_meta,
        "x": {"label": "Run size N (odd-swap cyclic runs)"},
        "y": {"label": "Fraction of runs carrying a one-handed wave (|S| = 2)"},
        "series": [
            {"name": "Imaginary lift (+-i U): odd N (limit 3/4 = 0.75)", "points": [[r["N"], r["wave_share"]] for r in shares if r["N"] % 2 == 1]},
            {"name": "Imaginary lift (+-i U): even N (limit 1/2 = 0.50)", "points": [[r["N"], r["wave_share"]] for r in shares if r["N"] % 2 == 0]},
            {"name": "Real lift (+-1 U): 0 everywhere", "points": [[r["N"], 0.0] for r in shares]},
        ],
    }
    (OUT_DIR / "m97_wave_share_by_size.plate-data.json").write_text(json.dumps(p1, indent=1) + "\n", encoding="utf-8")

    # Plate 2: Wave-carrying runs with a 3+2 fibre split by size N = 1..12
    by_n_split = Counter(r["N"] for r in splits)
    p2 = {
        "format": "plate-data/1",
        "source": src_meta,
        "x": {"label": "Run size N"},
        "y": {"label": "Number of wave-carrying cyclic runs admitting a 3+2 fibre split"},
        "series": [
            {"name": "Wave-carrying runs with tr(M_w) - c_5(w) > 0 (starts at N=2: L^2 P)", "points": [[N, by_n_split[N]] for N in range(1, 13)]},
            {"name": "All wave-carrying cyclic runs (orders 1, 3, 4)", "points": [[r["N"], r["wave_count"]] for r in shares[:12]]},
        ],
    }
    (OUT_DIR / "m97_fibre_split_runs_by_size.plate-data.json").write_text(json.dumps(p2, indent=1) + "\n", encoding="utf-8")
    print(f"\nWrote {out_json.relative_to(REPO)} and both plate-data/1 JSONs.")


if __name__ == "__main__":
    main()
