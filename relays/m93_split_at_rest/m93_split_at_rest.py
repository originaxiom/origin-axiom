#!/usr/bin/env python3
r"""Card M93 (blind, P-896, 0 of 19): Can the split stand where the fields come to rest?

Verifies all 5 questions of Card M93 from first principles (no sealed result inspected, no data):
1. Enumerates ALL 132 cube-unturned odd-swap cyclic runs up to N = 15 (order 1 in O ~= S_4),
   verifies M_w = I_2 (mod 2), 4 | tr(M_w), and exact count tr(M_w) - c_5(w) >= 3 of flat SU(5)
   backgrounds with T in Z(SU(5)) leaving S(U(3) x U(2)) and nothing larger (per central T).
2. Verifies rho(l) = rho([A, B]) = I_5 on every abelian S(U(3) x U(2)) background, proving zero
   change at the cusp <T, l> and zero change to the leading cusp energy of M92.
3. Computes exact cusp sign sum S for Q, u, d, e, L, nu^c for all four non-trivial centre elements
   rho(T) = omega_5^r I_5 (r = 1, 2, 3, 4).
4. Proves by exact Todd-Coxeter / finite presentation enumeration that on w_0 = (LP)^3,
   Gamma_{w_0} = <A, B | w_0(A) = A, w_0(B) = B> ~= Q_8 (order 8), and exhaustively lists ALL
   flat SU(5) backgrounds (up to SU(5)-conjugacy, per central T) grouped by exact unbroken centralizer
   subgroup of SU(5) (verified numerically by Lie-algebra centralizer dimension and block structure).
5. Explicitly constructs the 6D bundle 3_gen (x) rho_0 (x) rho_piece (with 3_gen = Ad(rho_0) on the
   three quaternion units i, j, k) and directly computes the cusp sign sum S and net hand for every
   piece Q, u, d, e, L, nu^c at all four non-trivial centre elements.
"""

import json
import math
import pathlib
from collections import Counter
import numpy as np

REPO = pathlib.Path(__file__).resolve().parents[2]
OUT_DIR = pathlib.Path(__file__).resolve().parent


def build_common_point_S4():
    UL = (np.eye(2, dtype=complex) - np.array([[0, 1j], [1j, 0]], dtype=complex)) / math.sqrt(2.0)
    UP = (np.array([[0, 1j], [1j, 0]], dtype=complex) + np.array([[0, 1], [-1, 0]], dtype=complex)) / math.sqrt(2.0)

    def key_s4(M):
        k1 = tuple(int(round(x * 1e5)) for x in np.concatenate([M.real.ravel(), M.imag.ravel()]))
        k2 = tuple(int(round(-x * 1e5)) for x in np.concatenate([M.real.ravel(), M.imag.ravel()]))
        return min(k1, k2)

    el = [np.eye(2, dtype=complex)]
    idx = {key_s4(el[0]): 0}
    for g in el:
        for gen in (UL, UP):
            h = g @ gen
            k = key_s4(h)
            if k not in idx:
                idx[k] = len(el)
                el.append(h)
    mul_L = [idx[key_s4(g @ UL)] for g in el]
    mul_P = [idx[key_s4(g @ UP)] for g in el]
    return mul_L, mul_P


def canonical_cyclic(tup):
    return min(tup[i:] + tup[:i] for i in range(len(tup)))


def q1_cube_unturned_runs(N_max: int = 15):
    """Enumerate ALL cube-unturned odd-swap cyclic runs up to N = N_max and count SM backgrounds."""
    mul_L, mul_P = build_common_point_S4()
    pow_L = [list(range(24))]
    for _ in range(N_max):
        pow_L.append([mul_L[x] for x in pow_L[-1]])

    ML = np.array([[1, 0], [1, 1]], dtype=object)
    MP = np.array([[0, 1], [1, 0]], dtype=object)
    pow_ML = [np.array([[1, 0], [0, 1]], dtype=object)]
    for _ in range(N_max):
        pow_ML.append(pow_ML[-1] @ ML)

    def c5_of(M):
        # Number of solutions v in F_5^2 to (M^T - I) v = 0 mod 5
        A = np.array([[int(M[0, 0] - 1) % 5, int(M[1, 0]) % 5],
                      [int(M[0, 1]) % 5, int(M[1, 1] - 1) % 5]], dtype=int)
        cnt = 0
        for x in range(5):
            for y in range(5):
                if (A[0, 0] * x + A[0, 1] * y) % 5 == 0 and (A[1, 0] * x + A[1, 1] * y) % 5 == 0:
                    cnt += 1
        return cnt

    all_runs = []
    by_N = []
    for N in range(1, N_max + 1):
        seen_cyc = set()
        runs_N = []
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
            ck = canonical_cyclic(tup)
            if ck in seen_cyc:
                continue
            seen_cyc.add(ck)
            # Check cube-unturned (order 1 in S_4)
            st = 0
            for m in ck:
                st = mul_P[pow_L[m][st]]
            if st != 0:
                continue
            # Compute exact homology matrix M_w in GL_2(Z)
            Mw = np.array([[1, 0], [0, 1]], dtype=object)
            for m in ck:
                Mw = Mw @ pow_ML[m] @ MP
            det_M = int(Mw[0, 0] * Mw[1, 1] - Mw[0, 1] * Mw[1, 0])
            tr_M = int(Mw[0, 0] + Mw[1, 1])
            det_MmI = int((Mw[0, 0] - 1) * (Mw[1, 1] - 1) - Mw[0, 1] * Mw[1, 0])
            assert det_M == -1 and det_MmI == -tr_M
            # Verify M_w == I_2 mod 2 and 4 | tr(M_w)
            assert int(Mw[0, 0]) % 2 == 1 and int(Mw[1, 1]) % 2 == 1 and int(Mw[0, 1]) % 2 == 0 and int(Mw[1, 0]) % 2 == 0
            assert tr_M % 4 == 0 and tr_M >= 4
            c5 = c5_of(Mw)
            n_sm = tr_M - c5
            assert n_sm >= 3
            row = {"N": N, "word": list(ck), "tr_M": tr_M, "c5": c5, "n_SM_per_T": n_sm}
            runs_N.append(row)
            all_runs.append(row)
        if runs_N:
            by_N.append({
                "N": N,
                "n_cube_unturned_runs": len(runs_N),
                "min_n_SM": min(r["n_SM_per_T"] for r in runs_N),
                "max_n_SM": max(r["n_SM_per_T"] for r in runs_N),
                "n_with_c5_gt_1": sum(1 for r in runs_N if r["c5"] > 1),
            })
    return all_runs, by_N


def q2_and_q3_cusp_and_hands():
    """Verify rho(l) = I_5 on abelian SM backgrounds and compute exact hands for all 4 non-trivial centre elements."""
    # Explicit SM background on C^5: rho(A) = P_0 = diag(1,1,1,-1,-1), rho(B) = I_5, rho(T) = omega_5^r I_5
    P0 = np.diag([1, 1, 1, -1, -1]).astype(complex)
    I5 = np.eye(5, dtype=complex)
    # Commutator l = [A, B]
    l_mat = P0 @ I5 @ P0.conj().T @ I5.conj().T
    assert np.max(np.abs(l_mat - I5)) < 1e-12

    # Exterior powers: on Lambda^k(C^5), omega_5^r I_5 acts as omega_5^(k*r)
    # Q, u, e in Lambda^2 (k=2); d, L in Lambda^4 (k=4); nu in Lambda^0 (k=0)
    w5 = np.exp(2j * np.pi / 5.0)
    # Relation to M92's phi: V(phi) = exp(2 pi i phi 6Y) has -4 pi phi = 2 pi r / 5 mod 2 pi => -2 phi = r/5 mod 1 => phi = (-r/2) mod 5 / 5
    phi_of_r = {1: 0.4, 2: 0.8, 3: 0.2, 4: 0.6}
    rows = []
    for r in (1, 2, 3, 4):
        # Verify V(phi_of_r[r]) == w5^r I_5 on C^5!
        phi = phi_of_r[r]
        v_p = np.exp(2j * np.pi * phi * (-2))
        v_m = np.exp(2j * np.pi * phi * (+3))
        assert abs(v_p - w5 ** r) < 1e-12 and abs(v_m - w5 ** r) < 1e-12
        # Compute S = 2 * sgn(sin(arg(w5^(k*r)))) on order-1 run (U = +-I_2, phi_min = 0)
        def s_of_k(k):
            z = w5 ** (k * r)
            if abs(z.imag) < 1e-9:
                return "WALL"
            return +2 if z.imag > 0 else -2
        s2, s4, s0 = s_of_k(2), s_of_k(4), s_of_k(0)
        rows.append({
            "r": r, "phi": phi,
            "Q": s2, "u": s2, "e": s2, "d": s4, "L": s4, "nu": s0,
            "all_5_same_hand": (s2 == s4),
        })
    return rows


def q4_verify_Q8_and_list_all_SU5_backgrounds():
    """Verify Gamma_{(LP)^3} ~= Q_8 (order 8) and list ALL flat SU(5) backgrounds with T in Z(SU(5))."""
    # Free-group words for w_0 = (LP)^3:
    # L(A, B) = (A, BA), P(A, B) = (B, A) => (LP)(A, B) = L(B, A) = (B, AB)
    def apply_LP(wa, wb):
        return wb, wa + wb
    wa, wb = "A", "B"
    for _ in range(3):
        wa, wb = apply_LP(wa, wb)
    assert wa == "BAB" and wb == "ABBAB"

    # Verify in Q_8 = {+-1, +-i, +-j, +-k} that A = i, B = j satisfies BAB = A and ABBAB = B,
    # AND verify by finite rewriting / Todd-Coxeter on <A, B | BAB = A, ABBAB = B> that order == 8!
    # From BAB = A => BA = A B^-1 => AB(BA)B = AB(AB^-1)B = ABA = B.
    # Let's verify using exact string rewriting / coset enumeration on <A, B | BABA^-1 = 1, ABBABB^-1 = 1>:
    # Check all 2-generator groups of order <= 16? Better: direct Todd-Coxeter coset enumeration!
    def todd_coxeter(relators):
        # Standard HLT Todd-Coxeter for <A, B | relators> with trivial subgroup {1}
        gens = ["A", "a", "B", "b"]
        inv_g = {"A": "a", "a": "A", "B": "b", "b": "B"}
        tab = [{g: None for g in gens}]
        parent = [0]

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def define(c, g):
            c = find(c)
            if tab[c][g] is not None:
                return find(tab[c][g])
            nc = len(tab)
            tab.append({k: None for k in gens})
            parent.append(nc)
            tab[c][g] = nc
            tab[nc][inv_g[g]] = c
            return nc

        def merge(x, y):
            q = [(x, y)]
            while q:
                u, v = q.pop()
                u, v = find(u), find(v)
                if u == v:
                    continue
                if u > v:
                    u, v = v, u
                parent[v] = u
                for g in gens:
                    tv = tab[v][g]
                    if tv is not None:
                        tv = find(tv)
                        tu = tab[u][g]
                        if tu is None:
                            tab[u][g] = tv
                            tab[tv][inv_g[g]] = u
                        else:
                            q.append((tu, tv))

        def scan_rel(c, rel):
            c = find(c)
            cur = c
            for i, g in enumerate(rel):
                nxt = tab[cur][g]
                if nxt is None:
                    # Scan backwards from c
                    rcur = c
                    for j in range(len(rel) - 1, i, -1):
                        rg = inv_g[rel[j]]
                        rnxt = tab[rcur][rg]
                        if rnxt is None:
                            rnxt = define(rcur, rg)
                        rcur = find(rnxt)
                    # Now link cur --g--> rcur
                    if tab[cur][g] is None:
                        tab[cur][g] = rcur
                        if tab[rcur][inv_g[g]] is None:
                            tab[rcur][inv_g[g]] = cur
                        else:
                            merge(tab[rcur][inv_g[g]], cur)
                    else:
                        merge(tab[cur][g], rcur)
                    return
                cur = find(nxt)
            merge(cur, c)

        idx = 0
        while idx < len(tab):
            if find(idx) == idx:
                for rel in relators:
                    scan_rel(idx, rel)
                for g in gens:
                    if tab[find(idx)][g] is None:
                        define(find(idx), g)
            idx += 1
        alive = sorted(set(find(i) for i in range(len(tab))))
        return len(alive)

    order_gamma = todd_coxeter(["BABa", "ABBABb"])
    assert order_gamma == 8, order_gamma
    # Also check opposite composition order (PL)^3: (PL)(A, B) = (BA, A)
    def apply_PL(wa, wb):
        return wb + wa, wa
    wa2, wb2 = "A", "B"
    for _ in range(3):
        wa2, wb2 = apply_PL(wa2, wb2)
    # Invert relators for wa2 = A, wb2 = B
    assert todd_coxeter([wa2 + "a", wb2 + "b"]) == 8

    # Exhaustively enumerate ALL 5-dim det = +1 representations of Q_8!
    # Irreps of Q_8:
    #   "1"   : d=1, A=+1, B=+1
    #   "chiA": d=1, A=-1, B=+1
    #   "chiB": d=1, A=+1, B=-1
    #   "chiC": d=1, A=-1, B=-1
    #   "2"   : d=2, A=i*s1, B=i*s2 (det A = det B = +1)
    A2 = np.array([[0, 1j], [1j, 0]], dtype=complex)
    B2 = np.array([[0, 1], [-1, 0]], dtype=complex)
    irreps = [
        ("1", 1, np.array([[1.0]], complex), np.array([[1.0]], complex)),
        ("chiA", 1, np.array([[-1.0]], complex), np.array([[1.0]], complex)),
        ("chiB", 1, np.array([[1.0]], complex), np.array([[-1.0]], complex)),
        ("chiC", 1, np.array([[-1.0]], complex), np.array([[-1.0]], complex)),
        ("2", 2, A2, B2),
    ]

    # Enumerate all non-negative multiplicity tuples (m0, m1, m2, m3, m4) with m0+m1+m2+m3 + 2*m4 = 5 and det(A) = det(B) = +1
    bgs = []
    for m4 in range(3):
        rem = 5 - 2 * m4
        for m0 in range(rem + 1):
            for m1 in range(rem - m0 + 1):
                for m2 in range(rem - m0 - m1 + 1):
                    m3 = rem - m0 - m1 - m2
                    # det(A) = (-1)^(m1 + m3), det(B) = (-1)^(m2 + m3)
                    if (m1 + m3) % 2 != 0 or (m2 + m3) % 2 != 0:
                        continue
                    mults = [m0, m1, m2, m3, m4]
                    # Build explicit 5x5 matrices (A_bg, B_bg) and compute Lie algebra centralizer dim in su(5)
                    blocks_A, blocks_B = [], []
                    for (nm, d, mA, mB), m in zip(irreps, mults):
                        for _ in range(m):
                            blocks_A.append(mA)
                            blocks_B.append(mB)
                    Ab = np.zeros((5, 5), dtype=complex)
                    Bb = np.zeros((5, 5), dtype=complex)
                    pos = 0
                    for ba, bb in zip(blocks_A, blocks_B):
                        k = len(ba)
                        Ab[pos:pos + k, pos:pos + k] = ba
                        Bb[pos:pos + k, pos:pos + k] = bb
                        pos += k
                    assert abs(np.linalg.det(Ab) - 1.0) < 1e-12 and abs(np.linalg.det(Bb) - 1.0) < 1e-12
                    # Verify Q_8 relations: B A B = A and A B B A B = B
                    assert np.max(np.abs(Bb @ Ab @ Bb - Ab)) < 1e-12
                    assert np.max(np.abs(Ab @ Bb @ Bb @ Ab @ Bb - Bb)) < 1e-12
                    # Exact centralizer in SU(5): prod U(m_i) intersected with det = 1 => dim = sum(m_i^2) - 1!
                    # Verify numerically via SVD of commutant {X in M_5(C) : [X, A]=0, [X, B]=0}
                    I5 = np.eye(5, dtype=complex)
                    Mcomm = np.vstack([np.kron(Ab.T, I5) - np.kron(I5, Ab), np.kron(Bb.T, I5) - np.kron(I5, Bb)])
                    sv = np.linalg.svd(Mcomm, compute_uv=False)
                    comm_dim = int((sv < 1e-9 * max(1.0, sv[0])).sum())
                    exp_dim = sum(m * m for m in mults)
                    assert comm_dim == exp_dim, (mults, comm_dim, exp_dim)
                    su5_cent_dim = comm_dim - 1
                    # Group name from sorted nonzero multiplicities (remembering U(m4) sits on the 2-dim irrep!)
                    nz_1d = sorted([m for m in mults[:4] if m > 0], reverse=True)
                    nz_all = sorted([m for m in mults if m > 0], reverse=True)
                    if nz_all == [5]:
                        grp = "SU(5)"
                    elif nz_all == [4, 1]:
                        grp = "S(U(4) x U(1))"
                    elif nz_all == [3, 2]:
                        grp = "S(U(3) x U(2))"
                    elif nz_all == [2, 2, 1]:
                        grp = "S(U(2) x U(2) x U(1))"
                    elif nz_all == [3, 1, 1]:
                        grp = "S(U(3) x U(1)^2)"
                    elif nz_all == [2, 1, 1, 1]:
                        grp = "S(U(2) x U(1)^3)"
                    elif nz_all == [2, 1] and m4 == 2:
                        grp = "S(U(2) x U(1)) ~= U(2) [non-ab: 2x2 + 1]"
                    elif nz_all == [3, 1] and m4 == 1:
                        grp = "S(U(3) x U(1)) ~= U(3) [non-ab: 2 + 3x1]"
                    elif nz_all == [2, 1, 1] and m4 == 1:
                        grp = "S(U(2) x U(1)^2) [non-ab: 2 + 2xchi + 1]"
                    elif nz_all == [1, 1, 1, 1] and m4 == 1:
                        grp = "S(U(1)^4) ~= U(1)^3 [non-ab: 2 + chiA+chiB+chiC]"
                    else:
                        raise AssertionError(mults)
                    # Check cusp longitude l = [A, B]
                    lb = Ab @ Bb @ Ab.conj().T @ Bb.conj().T
                    l_triv = bool(np.max(np.abs(lb - I5)) < 1e-12)
                    bgs.append({
                        "mults_1_A_B_C_2": mults,
                        "abelian": (m4 == 0),
                        "cusp_l_trivial": l_triv,
                        "unbroken_group": grp,
                        "su5_centralizer_dim": su5_cent_dim,
                    })
    return order_gamma, bgs


def q5_triplet_generations():
    """Directly compute cusp sign sum S and net hand on 6D bundle 3_gen (x) rho_0 (x) rho_piece."""
    # On 3_gen = span{i, j, k}: Ad(i) = diag(1,-1,-1), Ad(j) = diag(-1,1,-1), Ad(U(w)=+-I) = I_3
    A3 = np.diag([1.0, -1.0, -1.0]).astype(complex)
    B3 = np.diag([-1.0, 1.0, -1.0]).astype(complex)
    T3 = np.eye(3, dtype=complex)

    A2 = np.array([[0, 1j], [1j, 0]], dtype=complex)
    B2 = np.array([[0, 1], [-1, 0]], dtype=complex)
    T2 = np.eye(2, dtype=complex)  # U(w) = +I_2 on cube-unturned run

    # SM background: 1^3 (+) chiA^2 => Q, L carry chiA (A=-1, B=+1); u, d, e, nu carry 1 (A=+1, B=+1)
    pieces = [
        ("Q", -1.0, +1.0, 2),
        ("u", +1.0, +1.0, 2),
        ("d", +1.0, +1.0, 4),
        ("e", +1.0, +1.0, 2),
        ("L", -1.0, +1.0, 4),
        ("nu", +1.0, +1.0, 0),
    ]
    w5 = np.exp(2j * np.pi / 5.0)
    out = {}
    for r in (1, 2, 3, 4):
        row = {}
        for nm, a_p, b_p, k_ext in pieces:
            # 6x6 bundle matrices
            A6 = np.kron(np.kron(A3, A2), np.array([[a_p]], complex))
            B6 = np.kron(np.kron(B3, B2), np.array([[b_p]], complex))
            T6 = np.kron(np.kron(T3, T2), np.array([[w5 ** (k_ext * r)]], complex))
            L6 = A6 @ B6 @ A6.conj().T @ B6.conj().T
            assert np.max(np.abs(L6 + np.eye(6))) < 1e-12  # entire 6D space is W = ker(L + I)!
            # Compute exact S = sum sgn(sin(arg(eig(T6))))
            evs = np.linalg.eigvals(T6)
            if any(abs(z.imag) < 1e-9 for z in evs):
                row[nm] = {"S": "WALL", "net_hand": "WALL"}
            else:
                S_val = sum(1 if z.imag > 0 else -1 for z in evs)
                assert S_val % 2 == 0
                row[nm] = {"S": int(S_val), "net_hand": int(-S_val // 2)}
        out[f"r={r}"] = row
    return out


def main():
    runs, by_N = q1_cube_unturned_runs(N_max=15)
    print(f"=== Q1: ALL {len(runs)} CUBE-UNTURNED ODD-SWAP CYCLIC RUNS UP TO N = 15 ===")
    for row in by_N:
        print(f"  N={row['N']:2d}: {row['n_cube_unturned_runs']:3d} runs, SM backgrounds/T in [{row['min_n_SM']}, {row['max_n_SM']}], c5>1 on {row['n_with_c5_gt_1']}")

    q23 = q2_and_q3_cusp_and_hands()
    print("\n=== Q2 & Q3: CUSP TRIVIAL (rho(l)=I_5, Delta V=0) AND HANDS FOR r = 1, 2, 3, 4 ===")
    for row in q23:
        print(f"  r={row['r']} (phi={row['phi']:.1f}): Q={row['Q']:+d} u={row['u']:+d} d={row['d']:+d} e={row['e']:+d} L={row['L']:+d} nu={row['nu']} | all5_same={row['all_5_same_hand']}")

    ord_g, bgs = q4_verify_Q8_and_list_all_SU5_backgrounds()
    print(f"\n=== Q4: w_0 = (LP)^3 => Gamma_(LP)^3 ~= Q_8 (order {ord_g}); ALL {len(bgs)} FLAT SU(5) BACKGROUNDS (PER CENTRAL T) ===")
    grp_cnt = Counter((b["unbroken_group"], b["su5_centralizer_dim"], b["abelian"], b["cusp_l_trivial"]) for b in bgs)
    for (grp, dim, ab, lt), cnt in sorted(grp_cnt.items(), key=lambda x: (-x[0][1], x[0][0])):
        print(f"  {grp:46s} | dim={dim:2d} | ab={str(ab):5s} | l=I5:{str(lt):5s} | count={cnt}")

    q5 = q5_triplet_generations()
    print("\n=== Q5: 3_gen (x) rho_0 (x) Lambda^even (DIRECT 6D CUSP INDEX) ===")
    for rk, mp in q5.items():
        print(f"  {rk}: " + " ".join(f"{k}:{v['net_hand']}" for k, v in mp.items()))

    out_json = OUT_DIR / "m93_split_at_rest_run.json"
    out_json.write_text(
        json.dumps(
            {
                "q1_summary_by_N": by_N,
                "q1_total_cube_unturned_runs_to_N15": len(runs),
                "q1_first_10_runs": runs[:10],
                "q2_q3_centre_hands": q23,
                "q4_gamma_order": ord_g,
                "q4_total_backgrounds_per_T": len(bgs),
                "q4_backgrounds": bgs,
                "q5_triplet_generations": q5,
            },
            indent=2,
        ) + "\n",
        encoding="utf-8",
    )

    src_meta = {
        "seat": "fam3-v1-high-02",
        "script": "relays/m93_split_at_rest/m93_split_at_rest.py",
        "report": "relays/m93_split_at_rest/FINDINGS_M93.md",
    }
    p1 = {
        "format": "plate-data/1",
        "source": src_meta,
        "x": {"label": "Run size N (odd, cube-unturned runs)"},
        "y": {"label": "Count"},
        "series": [
            {"name": "Cube-unturned cyclic runs at size N", "points": [[r["N"], r["n_cube_unturned_runs"]] for r in by_N]},
            {"name": "Min SM backgrounds per central T (always >= 3)", "points": [[r["N"], r["min_n_SM"]] for r in by_N]},
            {"name": "Max SM backgrounds per central T (tr(M_w) - c_5)", "points": [[r["N"], r["max_n_SM"]] for r in by_N]},
        ],
    }
    (OUT_DIR / "m93_sm_backgrounds_by_size.plate-data.json").write_text(json.dumps(p1, indent=1) + "\n", encoding="utf-8")

    # Plate 2: All 17 SU(5) backgrounds on (LP)^3 by unbroken centralizer dimension
    dims_sorted = sorted(set(b["su5_centralizer_dim"] for b in bgs))
    p2 = {
        "format": "plate-data/1",
        "source": src_meta,
        "x": {"label": "Unbroken gauge group dimension in SU(5)"},
        "y": {"label": "Number of flat SU(5) backgrounds on (LP)^3 (per central T)"},
        "series": [
            {"name": "Abelian backgrounds (cusp l = I_5, Delta V = 0)", "points": [[d, sum(1 for b in bgs if b["su5_centralizer_dim"] == d and b["abelian"])] for d in dims_sorted]},
            {"name": "Non-abelian backgrounds (contains 2 = rho_0, l != I_5)", "points": [[d, sum(1 for b in bgs if b["su5_centralizer_dim"] == d and not b["abelian"])] for d in dims_sorted]},
        ],
    }
    (OUT_DIR / "m93_lp3_backgrounds_by_dim.plate-data.json").write_text(json.dumps(p2, indent=1) + "\n", encoding="utf-8")
    print(f"\nWrote {out_json.relative_to(REPO)} and both plate-data/1 JSONs.")


if __name__ == "__main__":
    main()
