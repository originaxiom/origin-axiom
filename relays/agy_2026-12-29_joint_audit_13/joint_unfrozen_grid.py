"""Unfrozen joint-constraint audit across (N, D, k, algebra, matter rule, signature, Rule 5).

Grid 1: Exact integer/rational sweep over N = 1..9 (even and odd), even D = 2..16,
        k = 0..N turned letters, even_half vs. all_products_self_opposite, multiplet
        signs, and algebras su(N), u(N)_0, u(N)_sym, so(2N). Two-tier reporting.
Grid 2: Explicit Clifford matrices Cl(t, D - t + 3) across even D = 2..16 and
        t = 0..min(3, D), computing bilinear (C, y_D, t_bilin) and antilinear reality
        (B, eta, eps_B, t_real) directly from matrices with Mezzadri Haar checks.
Grid 3: Exact r-state zero-weight singlet counts (r = 1..4) for even_half at N = 3, 5, 7,
        unfrozen P-981 sound-world head-cost audit, and Rule 5 Level 0/1/2 count sensitivity.

Data-free. 0 of 19.
"""
from __future__ import annotations

import itertools
import json
import math
from collections import Counter
from fractions import Fraction
from pathlib import Path

import numpy as np


OUT_PATH = Path(__file__).resolve().parent / "joint_unfrozen_grid.json"


# ---------------------------------------------------------------------------
# Grid 1: Exact unfrozen (N, D, matter_rule, k, algebra) sweep
# ---------------------------------------------------------------------------

def deterministic_cartan_vectors(N: int, traceless: bool) -> list[tuple[int, ...]]:
    """Twelve deterministic integer vectors spanning the Cartan space with wide prime spread."""
    if traceless and N == 1:
        return []
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89]
    vecs: list[tuple[int, ...]] = []
    # Seeded deterministic mix of positive/negative integers
    for idx in range(12):
        if traceless:
            raw = [((-1) ** (idx + j)) * primes[(idx * 3 + j * 2) % len(primes)] for j in range(N - 1)]
            raw.append(-sum(raw))
        else:
            if idx == 0:
                raw = [1] * N  # pure trace direction
            elif idx == 1:
                raw = [1] + [0] * (N - 1)  # single coordinate
            else:
                raw = [((-1) ** (idx + j)) * primes[(idx * 3 + j * 2) % len(primes)] for j in range(N)]
        vecs.append(tuple(raw))
    return vecs


def middle_sign(N: int) -> int:
    """For even N: symmetry sign (+1 or -1) of the complement pairing on N/2-letter products."""
    assert N % 2 == 0
    a = tuple(range(N // 2))
    b = tuple(range(N // 2, N))

    def perm_sign(p: tuple[int, ...]) -> int:
        inv = sum(1 for i in range(N) for j in range(i + 1, N) if p[i] > p[j])
        return -1 if (inv % 2) else 1

    return perm_sign(a + b) * perm_sign(b + a)


def state_weights(N: int, subsets: list[tuple[int, ...]], algebra: str) -> list[tuple[int, ...]]:
    """Exact integer weight vectors for each subset under the chosen algebra."""
    out: list[tuple[int, ...]] = []
    for s in subsets:
        sset = set(s)
        if algebra == "su":
            # Project onto traceless Cartan: N * (2*1_{i in s} - 1) - sum_j (2*1_{j in s} - 1)
            q_raw = [2 * (i in sset) - 1 for i in range(N)]
            tot = sum(q_raw)
            out.append(tuple(N * a - tot for a in q_raw))
        elif algebra == "u_0":
            out.append(tuple(1 if i in sset else 0 for i in range(N)))
        elif algebra in ("u_sym", "so2N"):
            out.append(tuple(2 * (i in sset) - 1 for i in range(N)))
        else:
            raise ValueError(algebra)
    return out


def power_sums_vanish(
    subsets: list[tuple[int, ...]],
    hands: list[int],
    N: int,
    D: int,
    algebra: str,
    vecs: list[tuple[int, ...]],
) -> bool:
    """Exact integer check of all power sums p = D/2 + 1, D/2 - 1, ... down to 0 or 1."""
    top = D // 2 + 1
    powers = list(range(top, -1, -2))
    # For u_0 weights are {0, 1}, for su/u_sym/so2N weights are {+-1}
    if algebra == "u_0":
        w_coords = [tuple(1 if i in s else 0 for i in range(N)) for s in subsets]
    else:
        w_coords = [tuple(2 * (i in s) - 1 for i in range(N)) for s in subsets]

    for p in powers:
        if p == 0:
            if sum(hands) != 0:
                return False
            continue
        if not vecs:
            continue
        for x in vecs:
            s_val = 0
            for h, q in zip(hands, w_coords):
                dot = sum(a * b for a, b in zip(q, x))
                s_val += h * (dot ** p)
            if s_val != 0:
                return False
    return True


def net_charged_count(
    subsets: list[tuple[int, ...]],
    hands: list[int],
    N: int,
    D: int,
    algebra: str,
    self_opposite: bool,
) -> int:
    """Exact count of net charged states that do not cancel in pairs."""
    weights = state_weights(N, subsets, algebra)
    if self_opposite:
        # Complement pairs {S, S^c} are identified as one real mode.
        # In 4 | D: S and S^c have opposite hands and opposite charges -> identified into one mode of charge q(S).
        # Wait: when self_opposite holds, h(S^c) = (-1)^k h(S) = t_D h(S):
        #   - For 4 | D (t_D = -1): h(S^c) = -h(S), so the two hands carry opposite charges and are identified.
        #     Write all modes as one hand: each pair {S, S^c} contributes ONE state with charge q(S) if h(S)>0 else -q(S).
        #     Cancellation in 4 | D: charge q cancels -q of the same hand.
        #   - For D = 2 mod 4 (t_D = +1): h(S^c) = +h(S), so S and S^c have the same hand and opposite charges.
        #     In D = 2 mod 4 opposite hand cancels same charge (real mode carries +/- pair of charges).
        seen: set[frozenset[int]] = set()
        if D % 4 == 0:
            counts: Counter[tuple[int, ...]] = Counter()
            for s, h, q in zip(subsets, hands, weights):
                fs = frozenset(s)
                comp = frozenset(range(N)) - fs
                if fs in seen or comp in seen:
                    continue
                seen.add(fs)
                seen.add(comp)
                # Represent the identified real mode in the +1 hand
                q_eff = q if h > 0 else tuple(-a for a in q)
                counts[q_eff] += 1
            return sum(
                max(0, c - counts[tuple(-a for a in q)])
                for q, c in counts.items()
                if any(q)
            )
        else:
            # D = 2 mod 4: pair {S, S^c} has unordered charge pair {q, -q} and definite hand h(S) = h(S^c).
            # Opposite hands with the same unordered charge pair cancel.
            pair_hands: Counter[tuple[tuple[int, ...], tuple[int, ...]]] = Counter()
            for s, h, q in zip(subsets, hands, weights):
                fs = frozenset(s)
                comp = frozenset(range(N)) - fs
                if fs in seen or comp in seen:
                    continue
                seen.add(fs)
                seen.add(comp)
                if not any(q):
                    continue
                nq = tuple(-a for a in q)
                key = (q, nq) if q <= nq else (nq, q)
                pair_hands[key] += h
            return sum(abs(v) for v in pair_hands.values())
    else:
        # Complex field (even_half):
        if D % 4 == 0:
            # Write every state in the +1 hand: (q, +1) -> q, (q, -1) -> -q; then q cancels -q.
            counts = Counter()
            for h, q in zip(hands, weights):
                q_eff = q if h > 0 else tuple(-a for a in q)
                counts[q_eff] += 1
            return sum(
                max(0, c - counts[tuple(-a for a in q)])
                for q, c in counts.items()
                if any(q)
            )
        else:
            # D = 2 mod 4: charge conjugation preserves hand ((q, +) <-> (-q, +)), so both
            # (q, -) and (-q, -) cancel (q, +). Group by unordered pair {q, -q} and sum hands.
            pair_h: Counter[tuple[tuple[int, ...], tuple[int, ...]]] = Counter()
            for h, q in zip(hands, weights):
                if not any(q):
                    continue
                nq = tuple(-a for a in q)
                key = (q, nq) if q <= nq else (nq, q)
                pair_h[key] += h
            return sum(abs(v) for v in pair_h.values())


def run_grid1(bilin_by_D: dict[int, tuple[int, int]]) -> dict:
    # Precompute Cartan test vectors
    vecs_traceless = {N: deterministic_cartan_vectors(N, True) for N in range(1, 10)}
    vecs_full = {N: deterministic_cartan_vectors(N, False) for N in range(1, 10)}

    # 1A. Even half, su(N), N = 1..9, D = 2..16, k = 0..N (no extra multiplet signs)
    eh_su_sound: list[list[int]] = []
    eh_su_line12_sound: list[list[int]] = []
    eh_su_even_N_sound: list[list[int]] = []
    eh_su_fail_counts: Counter[str] = Counter()
    eh_su_web_rule_odd_checked = 0
    eh_su_web_rule_odd_mismatches = 0

    for N in range(1, 10):
        even_subs = [s for r in range(0, N + 1, 2) for s in itertools.combinations(range(N), r)]
        for D in range(2, 17, 2):
            for k in range(N + 1):
                hands = [(-1) ** sum(1 for i in s if i < k) for s in even_subs]
                sums_ok = power_sums_vanish(even_subs, hands, N, D, "su", vecs_traceless[N])
                charged = net_charged_count(even_subs, hands, N, D, "su", self_opposite=False)
                if N in (3, 5, 7, 9):
                    eh_su_web_rule_odd_checked += 1
                    u = k if (k % 2 == (D // 2 + 1) % 2) else (N - k)
                    rule_pred = u > (D // 2 + 1)
                    if sums_ok != rule_pred:
                        eh_su_web_rule_odd_mismatches += 1
                if sums_ok and charged > 0:
                    eh_su_sound.append([N, D, k, charged])
                    if k in (0, N):
                        eh_su_line12_sound.append([N, D, k, charged])
                    if N % 2 == 0:
                        eh_su_even_N_sound.append([N, D, k, charged])
                else:
                    reason = (
                        "empty_and_bad_sums" if (not sums_ok and charged == 0)
                        else ("bad_sums" if not sums_ok else "no_charged_remainder")
                    )
                    eh_su_fail_counts[reason] += 1

    # 1B. All products self-opposite, su(N), N = 1..9, D = 2..16, unfrozen k = 0..N
    so_su_sound: list[list[int]] = []
    so_su_line12_sound: list[list[int]] = []
    so_su_fail_counts: Counter[str] = Counter()
    so_total_cases = 0
    so_compat_n1 = 0
    so_compat_nge2_tested = 0
    so_compat_nge2_mismatches = 0

    for N in range(1, 10):
        all_subs = [s for r in range(N + 1) for s in itertools.combinations(range(N), r)]
        for D in range(2, 17, 2):
            y_D, t_D = bilin_by_D[D]
            even_N_ok = (N % 2 == 1) or (-y_D * middle_sign(N) == 1)
            for k in range(N + 1):
                so_total_cases += 1
                turn_ok = (t_D * ((-1) ** k) == 1)
                if not (even_N_ok and turn_ok):
                    so_su_fail_counts["no_compatible_self_opposite_action"] += 1
                    continue
                hands = [(-1) ** sum(1 for i in s if i < k) for s in all_subs]
                sums_ok = power_sums_vanish(all_subs, hands, N, D, "su", vecs_traceless[N])
                charged = net_charged_count(all_subs, hands, N, D, "su", self_opposite=True)
                if N == 1:
                    so_compat_n1 += 1
                else:
                    so_compat_nge2_tested += 1
                    rule_pred = k > (D // 2 + 1)
                    if sums_ok != rule_pred:
                        so_compat_nge2_mismatches += 1
                if sums_ok and charged > 0:
                    so_su_sound.append([N, D, k, charged])
                    if k in (0, N):
                        so_su_line12_sound.append([N, D, k, charged])
                else:
                    reason = (
                        "empty_and_bad_sums" if (not sums_ok and charged == 0)
                        else ("bad_sums" if not sums_ok else "no_charged_remainder")
                    )
                    so_su_fail_counts[reason] += 1

    # 1C. Algebra comparison (su(N), u(N)_0, u(N)_sym, so(2N)) with line 12 (k in {0, N}) and unfrozen k
    algebra_line12_D4: dict[str, dict] = {}
    algebra_unfrozen_N5: dict[str, list[list[int]]] = {}
    u0_N5_D4_sums: dict[str, int] = {}

    for alg in ("su", "u_0", "u_sym", "so2N"):
        d4_sound_Ns = []
        for N in range(1, 10):
            even_subs = [s for r in range(0, N + 1, 2) for s in itertools.combinations(range(N), r)]
            hands = [1] * len(even_subs)  # k = 0 (equivalent to k = N on even products)
            vecs = vecs_traceless[N] if alg == "su" else vecs_full[N]
            sums_ok = power_sums_vanish(even_subs, hands, N, 4, alg, vecs)
            charged = net_charged_count(even_subs, hands, N, 4, alg, self_opposite=False)
            if sums_ok and charged > 0:
                d4_sound_Ns.append(N)
            if alg == "u_0" and N == 5:
                u0_N5_D4_sums = {
                    "p1_sum_trace_dir": sum(len(s) for s in even_subs),
                    "p3_sum_trace_dir": sum(len(s) ** 3 for s in even_subs),
                }
        algebra_line12_D4[alg] = {"D": 4, "sound_N_even_half_k0": d4_sound_Ns}

        # N = 5 unfrozen (D, k) for even_half under each algebra
        even5 = [s for r in range(0, 6, 2) for s in itertools.combinations(range(5), r)]
        vecs5 = vecs_traceless[5] if alg == "su" else vecs_full[5]
        surv = []
        for D in range(2, 11, 2):
            for k in range(6):
                hands = [(-1) ** sum(1 for i in s if i < k) for s in even5]
                if power_sums_vanish(even5, hands, 5, D, alg, vecs5):
                    ch = net_charged_count(even5, hands, 5, D, alg, self_opposite=False)
                    if ch > 0:
                        surv.append([D, k, ch])
        algebra_unfrozen_N5[alg] = surv

    # 1D. Multiplet-sign freedom check for even_half, N = 5, D in {2, 4, 6}, su(5)
    even5 = [s for r in range(0, 6, 2) for s in itertools.combinations(range(5), r)]
    mult_sign_D: dict[str, list[list]] = {}
    for D in (2, 4, 6):
        hits = []
        for k in range(6):
            for s2, s4 in itertools.product((1, -1), repeat=2):
                s_map = {0: 1, 2: s2, 4: s4}
                hands = [s_map[len(s)] * ((-1) ** sum(1 for i in s if i < k)) for s in even5]
                if power_sums_vanish(even5, hands, 5, D, "su", vecs_traceless[5]):
                    ch = net_charged_count(even5, hands, 5, D, "su", self_opposite=False)
                    if ch > 0:
                        hits.append([k, [1, s2, s4], ch])
        mult_sign_D[str(D)] = hits

    # Deduplicated (N, D) summaries
    eh_l12_pairs = sorted({(row[0], row[1]) for row in eh_su_line12_sound})
    so_l12_pairs = sorted({(row[0], row[1]) for row in so_su_line12_sound})
    eh_unfrozen_N5_D = sorted({row[1] for row in eh_su_sound if row[0] == 5})
    so_unfrozen_N5_D = sorted({row[1] for row in so_su_sound if row[0] == 5})

    return {
        "even_half_su_line12_pairs": [list(p) for p in eh_l12_pairs],
        "self_opposite_su_line12_pairs": [list(p) for p in so_l12_pairs],
        "even_half_su_first_by_N": list(eh_l12_pairs[0]),
        "even_half_su_first_by_D": list(min(eh_l12_pairs, key=lambda p: (p[1], p[0]))),
        "self_opposite_su_first_by_N": list(so_l12_pairs[0]),
        "self_opposite_su_first_by_D": list(min(so_l12_pairs, key=lambda p: (p[1], p[0]))),
        "even_half_su_unfrozen_N5_D": eh_unfrozen_N5_D,
        "self_opposite_su_unfrozen_N5_D": so_unfrozen_N5_D,
        "even_half_su_unfrozen_sound": eh_su_sound,
        "even_half_su_even_N_unfrozen_sound": eh_su_even_N_sound,
        "even_half_su_fail_counts": dict(sorted(eh_su_fail_counts.items())),
        "even_half_web_rule_odd_checked": eh_su_web_rule_odd_checked,
        "even_half_web_rule_odd_mismatches": eh_su_web_rule_odd_mismatches,
        "self_opposite_su_unfrozen_sound": so_su_sound,
        "self_opposite_su_fail_counts": dict(sorted(so_su_fail_counts.items())),
        "self_opposite_total_cases_scanned": so_total_cases,
        "self_opposite_compatible_N1_cases": so_compat_n1,
        "self_opposite_compatible_Nge2_tested": so_compat_nge2_tested,
        "self_opposite_compatible_Nge2_mismatches": so_compat_nge2_mismatches,
        "algebra_line12_D4": algebra_line12_D4,
        "u0_N5_D4_sums": u0_N5_D4_sums,
        "algebra_unfrozen_N5": algebra_unfrozen_N5,
        "even_half_N5_multiplet_signs": mult_sign_D,
    }


# ---------------------------------------------------------------------------
# Grid 2: Explicit Clifford matrices Cl(t, D - t + 3) across unfrozen signatures
# ---------------------------------------------------------------------------

def build_euclid_gammas_monomial(d_odd: int) -> list[tuple[np.ndarray, np.ndarray]]:
    """Exact 1-sparse monomial representation (col_idx, val) of Cl(0, d_odd) matrices.

    Matrix M has M[row, col_idx[row]] = val[row] (every other entry strictly zero).
    Product (M1 @ M2) has col = c2[c1], val = v1 * v2[c1], exact for all dimensions up to 512.
    """
    m = (d_odd - 1) // 2
    dim = 1 << m
    rows = np.arange(dim, dtype=np.int64)
    G: list[tuple[np.ndarray, np.ndarray]] = []
    for k in range(m):
        bit = 1 << (m - 1 - k)
        # Prefix Z sign: (-1)^(popcount of bits strictly above k)
        hi_mask = ((1 << m) - 1) ^ ((1 << (m - k)) - 1)
        # Compute parity of (rows & hi_mask)
        z_sign = np.ones(dim, dtype=np.complex128)
        for j in range(k):
            jb = 1 << (m - 1 - j)
            z_sign = np.where((rows & jb) != 0, -z_sign, z_sign)
        # X at position k: flips bit
        c_x = rows ^ bit
        v_x = z_sign.copy()
        G.append((c_x, v_x))
        # Y at position k: flips bit, multiplies by -i if row bit==0 (0->1 entry is -i), +i if row bit==1 (1->0 entry is +i)
        c_y = rows ^ bit
        v_y = z_sign * np.where((rows & bit) == 0, -1j, 1j)
        G.append((c_y, v_y))
    # Final matrix: Z^{\otimes m}
    z_all = np.ones(dim, dtype=np.complex128)
    for j in range(m):
        jb = 1 << (m - 1 - j)
        z_all = np.where((rows & jb) != 0, -z_all, z_all)
    G.append((rows.copy(), z_all))
    return G


def _mono_mul(a: tuple[np.ndarray, np.ndarray], b: tuple[np.ndarray, np.ndarray]) -> tuple[np.ndarray, np.ndarray]:
    return (b[0][a[0]], a[1] * b[1][a[0]])


def _mono_T(a: tuple[np.ndarray, np.ndarray]) -> tuple[np.ndarray, np.ndarray]:
    inv_c = np.empty_like(a[0])
    inv_c[a[0]] = np.arange(len(a[0]), dtype=np.int64)
    return (inv_c, a[1][inv_c])


def _mono_H(a: tuple[np.ndarray, np.ndarray]) -> tuple[np.ndarray, np.ndarray]:
    c_t, v_t = _mono_T(a)
    return (c_t, v_t.conj())


def _mono_conj(a: tuple[np.ndarray, np.ndarray]) -> tuple[np.ndarray, np.ndarray]:
    return (a[0], a[1].conj())


def _mono_scale(s: complex, a: tuple[np.ndarray, np.ndarray]) -> tuple[np.ndarray, np.ndarray]:
    return (a[0], s * a[1])


def _mono_eq(a: tuple[np.ndarray, np.ndarray], b: tuple[np.ndarray, np.ndarray]) -> bool:
    return bool(np.array_equal(a[0], b[0]) and np.allclose(a[1], b[1], atol=1e-12))


def _mono_to_dense(a: tuple[np.ndarray, np.ndarray]) -> np.ndarray:
    n = len(a[0])
    M = np.zeros((n, n), dtype=np.complex128)
    M[np.arange(n), a[0]] = a[1]
    return M


def build_euclid_gammas(d_odd: int) -> list[np.ndarray]:
    """Dense Hermitian matrices for Cl(0, d_odd), matching the exact monomial construction."""
    return [_mono_to_dense(m) for m in build_euclid_gammas_monomial(d_odd)]


def clifford_invariants_matrix(D: int, t_neg: int) -> tuple[int, int, int, int]:
    """Return (y_D, t_bilin, eps_B, t_real) directly from explicit Cl(t_neg, D - t_neg + 3) matrices."""
    d_tot = D + 3
    G_euc = build_euclid_gammas_monomial(d_tot)
    dim = len(G_euc[0][0])
    I_m = (np.arange(dim, dtype=np.int64), np.ones(dim, dtype=np.complex128))

    G = [_mono_scale(1j, G_euc[a]) if a < t_neg else G_euc[a] for a in range(d_tot)]

    # Exact Clifford anticommutation sanity checks across ALL pairs (a, b)
    for a in range(d_tot):
        sq = -1.0 if a < t_neg else 1.0
        assert _mono_eq(_mono_mul(G[a], G[a]), _mono_scale(sq, I_m))
        for b in range(a + 1, d_tot):
            assert _mono_eq(_mono_mul(G[a], G[b]), _mono_scale(-1.0, _mono_mul(G[b], G[a])))

    # 1. Bilinear charge conjugation C: C G_a C^{-1} = sigma G_a^T
    sym_flags = [_mono_eq(g, _mono_T(g)) for g in G]
    C = None
    for sigma in (1, -1):
        for keep in (True, False):
            cand = I_m
            for g, is_sym in zip(G, sym_flags):
                if is_sym == keep:
                    cand = _mono_mul(cand, g)
            cand_inv = _mono_H(cand)
            if all(_mono_eq(_mono_mul(_mono_mul(cand, g), cand_inv), _mono_scale(sigma, _mono_T(g))) for g in G):
                C = cand
                break
        if C is not None:
            break
    assert C is not None
    CG0 = _mono_mul(C, G[0])
    y_D = 1 if _mono_eq(_mono_T(CG0), CG0) else -1
    assert all(_mono_eq(_mono_T(_mono_mul(C, g)), _mono_scale(y_D, _mono_mul(C, g))) for g in G)

    # Spatial turn on last 3 directions: T = i * G[-3] G[-2] G[-1], T^2 = +I
    T = _mono_scale(1j, _mono_mul(_mono_mul(G[-3], G[-2]), G[-1]))
    assert _mono_eq(_mono_mul(T, T), I_m)
    TT = _mono_T(T)
    t_bilin = 1 if _mono_eq(_mono_mul(_mono_mul(TT, CG0), T), CG0) else -1
    assert all(_mono_eq(_mono_mul(_mono_mul(TT, _mono_mul(C, g)), T), _mono_scale(t_bilin, _mono_mul(C, g))) for g in G[:-3])
    assert all(_mono_eq(_mono_mul(_mono_mul(TT, _mono_mul(C, g)), T), _mono_scale(-t_bilin, _mono_mul(C, g))) for g in G[-3:])

    # 2. Antilinear reality B: B G_a^* B^{-1} = eta G_a
    real_flags = [_mono_eq(g, _mono_conj(g)) for g in G]
    B = None
    for eta in (1, -1):
        for keep in (True, False):
            cand = I_m
            for g, is_real in zip(G, real_flags):
                if is_real == keep:
                    cand = _mono_mul(cand, g)
            cand_inv = _mono_H(cand)
            if all(_mono_eq(_mono_mul(_mono_mul(cand, _mono_conj(g)), cand_inv), _mono_scale(eta, g)) for g in G):
                B = cand
                break
        if B is not None:
            break
    assert B is not None
    BBc = _mono_mul(B, _mono_conj(B))
    eps_B = int(round(BBc[1][0].real))
    assert _mono_eq(BBc, _mono_scale(eps_B, I_m))

    B_inv = _mono_H(B)
    BT = _mono_mul(_mono_mul(B, _mono_conj(T)), B_inv)
    t_real = 1 if _mono_eq(BT, T) else -1
    assert _mono_eq(BT, _mono_scale(t_real, T))

    return y_D, t_bilin, eps_B, t_real


def mezzadri_haar_unitary(n: int, rng: np.random.Generator) -> np.ndarray:
    z = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / math.sqrt(2.0)
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    return q * (d / np.abs(d))[np.newaxis, :]


def run_grid2() -> dict:
    # Own spin Cl(0, 3) has eps_own = -1 (quaternionic: SU(2) spin-1/2), computed from matrices directly
    X = np.array([[0, 1], [1, 0]], dtype=complex)
    Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
    Z = np.array([[1, 0], [0, -1]], dtype=complex)
    G3 = [X, Y, Z]
    B_own = Y  # Y G_a^* Y^{-1} = -G_a for X, Y, Z
    assert all(np.allclose(B_own @ g.conj() @ B_own.conj().T, -g, atol=1e-12) for g in G3)
    eps_own = int(round((B_own @ B_own.conj())[0, 0].real))  # -1

    rows: list[dict] = []
    y_D_t_invariance_ok = True
    t_bilin_t_invariance_ok = True
    eps_B_mod8_mismatches = 0

    # Real spinor survival table for (N, D, t) where total real structure R = B_spin x B_own x B_let has R^2 = +1
    # Note: for N letters, B_+ has B_+ B_+^* = (-1)^(N(N-1)/2) and B_- has B_- B_-^* = (-1)^(N(N+1)/2).
    # For odd N: B_+^2 and B_-^2 have opposite signs? Check: N(N-1)/2 vs N(N+1)/2 differ by N (odd -> opposite signs!)
    # For even N: N(N-1)/2 and N(N+1)/2 differ by N (even -> SAME sign (-1)^(N/2)!).
    # Wait: B_+ has eta_+ = (-1)^(N-1), B_- has eta_- = (-1)^N; for a single spin in all D+3+2N directions (B2097),
    # one fixed reality sign applies to all gammas; for letters treated separately, both B_+ and B_- are checked!
    real_tables_by_t: dict[str, dict[str, list[int]]] = {str(t): {} for t in range(4)}

    for D in range(2, 17, 2):
        y_ref, tb_ref, _, _ = clifford_invariants_matrix(D, 0)
        for t_neg in range(min(4, D + 1)):
            y_D, t_bilin, eps_B, t_real = clifford_invariants_matrix(D, t_neg)
            if y_D != y_ref:
                y_D_t_invariance_ok = False
            if t_bilin != tb_ref:
                t_bilin_t_invariance_ok = False

            # Algebraic Pin/Cl(t, s) Bott periodicity for odd d = s + t:
            # Signature delta = (s - t) mod 8 = (D + 3 - 2*t_neg) mod 8.
            # On Cl(t, s) (t negative, s positive), irreducible complex spinor is real (+1) for delta in {1, 7} mod 8
            # and quaternionic (-1) for delta in {3, 5} mod 8!
            delta = (D + 3 - 2 * t_neg) % 8
            expected_eps_B = 1 if delta in (1, 7) else -1
            if eps_B != expected_eps_B:
                eps_B_mod8_mismatches += 1

            # Check single unified spinor in Cl(t_neg, D - t_neg + 3 + 2N) (B2097 setting) AND with own spin beside
            # Unified spinor has s_tot - t_tot = (D + 3 - 2*t_neg + 2*N) mod 8
            unified_real_Ns = []
            unified_with_own_real_Ns = []
            for N in range(1, 10):
                delta_tot = (D + 3 - 2 * t_neg + 2 * N) % 8
                eps_tot = 1 if delta_tot in (1, 7) else -1
                if eps_tot == 1:
                    unified_real_Ns.append(N)
                if eps_tot * eps_own == 1:
                    unified_with_own_real_Ns.append(N)

            # Separate letter pairing (even N has fixed B_+^2 = B_-^2 = (-1)^(N/2); odd N has both signs available)
            sep_real_even_Ns = [
                N for N in range(2, 10, 2) if (eps_B * eps_own * ((-1) ** (N // 2))) == 1
            ]

            rows.append({
                "D": D,
                "t_neg": t_neg,
                "s_pos": D - t_neg + 3,
                "s_minus_t_mod8": delta,
                "y_D": y_D,
                "t_bilin": t_bilin,
                "eps_B": eps_B,
                "eps_B_with_own_spin": eps_B * eps_own,
                "t_real": t_real,
                "unified_real_Ns": unified_real_Ns,
                "unified_with_own_real_Ns": unified_with_own_real_Ns,
                "separate_real_even_Ns": sep_real_even_Ns,
            })
            real_tables_by_t[str(t_neg)][str(D)] = sep_real_even_Ns

    # Mezzadri Haar unitary basis-scrambling check on Cl(t, D - t + 3) for D in {2, 4, 6}, t in {0, 1, 2}
    rng = np.random.default_rng(9772026)
    haar_max_err = 0.0
    haar_checks = 0
    for D in (2, 4, 6):
        for t_neg in (0, 1, 2):
            G_euc = build_euclid_gammas(D + 3)
            G = [1j * G_euc[a] if a < t_neg else G_euc[a].copy() for a in range(D + 3)]
            dim = G[0].shape[0]
            U = mezzadri_haar_unitary(dim, rng)
            G_scr = [U @ g @ U.conj().T for g in G]
            # Find B and C in original basis, transform by congruence U B U^T and U^* C U^\dagger
            y_orig, tb_orig, eps_orig, tr_orig = clifford_invariants_matrix(D, t_neg)
            # Re-fetch B explicitly in original frame
            real_flags = [bool(np.allclose(g, g.conj(), atol=1e-12)) for g in G]
            B_orig = None
            eta_orig = 0
            for eta in (1, -1):
                for keep in (True, False):
                    cand = np.eye(dim, dtype=complex)
                    for g, is_r in zip(G, real_flags):
                        if is_r == keep:
                            cand = cand @ g
                    if all(np.allclose(cand @ g.conj() @ cand.conj().T, eta * g, atol=1e-12) for g in G):
                        B_orig, eta_orig = cand, eta
                        break
                if B_orig is not None:
                    break
            assert B_orig is not None
            B_scr = U @ B_orig @ U.T
            T_scr = 1j * (G_scr[-3] @ G_scr[-2] @ G_scr[-1])
            err1 = float(np.linalg.norm(B_scr @ B_scr.conj() - eps_orig * np.eye(dim)))
            err2 = float(max(np.linalg.norm(B_scr @ g.conj() @ B_scr.conj().T - eta_orig * g) for g in G_scr))
            err3 = float(np.linalg.norm(B_scr @ T_scr.conj() @ B_scr.conj().T - tr_orig * T_scr))
            haar_max_err = max(haar_max_err, err1, err2, err3)
            haar_checks += 1

    # Compare t = 0 vs t = 1 vs t = 2 survival tables explicitly
    t0_eq_t1 = (real_tables_by_t["0"] == real_tables_by_t["1"])
    t1_eq_t2 = (real_tables_by_t["1"] == real_tables_by_t["2"])
    t0_eq_t2 = (real_tables_by_t["0"] == real_tables_by_t["2"])

    return {
        "eps_own_spin_Cl03": eps_own,
        "y_D_invariant_across_t": y_D_t_invariance_ok,
        "t_bilin_invariant_across_t": t_bilin_t_invariance_ok,
        "eps_B_mod8_mismatches": eps_B_mod8_mismatches,
        "haar_checks_count": haar_checks,
        "haar_max_err": haar_max_err,
        "separate_real_even_Ns_by_t": real_tables_by_t,
        "t0_equals_t1_table": t0_eq_t1,
        "t1_equals_t2_table": t1_eq_t2,
        "t0_equals_t2_table": t0_eq_t2,
        "rows": rows,
    }


# ---------------------------------------------------------------------------
# Grid 3: r-state zero-weight singlets, unfrozen P-981 head-cost, Rule 5 levels
# ---------------------------------------------------------------------------

def count_neutral_singlets(N: int, r_states: int, algebra: str) -> int:
    """Exact Weyl-character count of trivial irreps in (even_half)^{tensor r_states}.

    Uses the exact Weyl denominator identity:
        m_0(U) = sum_{w in W} det(w) * mult_U(rho - w(rho)),
    pruning only branches where some coordinate of rho - w(rho) falls outside the
    exact support bounds of U (zero approximation).
    """
    fam = [tuple(2 * (i in s) - 1 for i in range(N)) for m in range(0, N + 1, 2) for s in itertools.combinations(range(N), m)]
    tot: Counter[tuple[int, ...]] = Counter({(0,) * N: 1})
    for _ in range(r_states):
        nxt: Counter[tuple[int, ...]] = Counter()
        for q, cnt in tot.items():
            for w in fam:
                nxt[tuple(a + b for a, b in zip(q, w))] += cnt
        tot = nxt

    if algebra == "su":
        # Project to traceless coordinates Q_i = N*q_i - sum(q); roots are 2*N*(e_i - e_j),
        # so 2*rho_su = (N-1, N-3, ..., -(N-1)) * N -> rho_su_i = N * (N - 1 - 2*i)
        proj: Counter[tuple[int, ...]] = Counter()
        for q, cnt in tot.items():
            sq = sum(q)
            proj[tuple(N * a - sq for a in q)] += cnt
        max_abs = max(abs(a) for q in proj for a in q) if proj else 0
        rho = [N * (N - 1 - 2 * i) for i in range(N)]
        used = [False] * N
        total = 0

        def dfs_sn(pos: int, inv_parity: int, cur_q: list[int]) -> None:
            nonlocal total
            if pos == N:
                cnt = proj.get(tuple(cur_q), 0)
                if cnt:
                    total += (-cnt if inv_parity else cnt)
                return
            inv_step = 0
            for j in range(N):
                if used[j]:
                    continue
                val = rho[pos] - rho[j]
                if abs(val) <= max_abs:
                    used[j] = True
                    cur_q.append(val)
                    dfs_sn(pos + 1, inv_parity ^ (inv_step & 1), cur_q)
                    cur_q.pop()
                    used[j] = False
                inv_step += 1

        dfs_sn(0, 0, [])
        return int(total)

    elif algebra == "u_sym":
        # Trivial under SU(N) AND U(1)_sym (sum(q) == 0). Roots are 2*(e_i - e_j), rho_i = N - 1 - 2*i.
        sub = Counter({q: cnt for q, cnt in tot.items() if sum(q) == 0})
        if not sub:
            return 0
        max_abs = max(abs(a) for q in sub for a in q)
        rho = [N - 1 - 2 * i for i in range(N)]
        used = [False] * N
        total = 0

        def dfs_usym(pos: int, inv_parity: int, cur_q: list[int]) -> None:
            nonlocal total
            if pos == N:
                cnt = sub.get(tuple(cur_q), 0)
                if cnt:
                    total += (-cnt if inv_parity else cnt)
                return
            inv_step = 0
            for j in range(N):
                if used[j]:
                    continue
                val = rho[pos] - rho[j]
                if abs(val) <= max_abs:
                    used[j] = True
                    cur_q.append(val)
                    dfs_usym(pos + 1, inv_parity ^ (inv_step & 1), cur_q)
                    cur_q.pop()
                    used[j] = False
                inv_step += 1

        dfs_usym(0, 0, [])
        return int(total)

    elif algebra == "so2N":
        # D_N positive roots are 2*(e_i - e_j) and 2*(e_i + e_j) for i < j;
        # half-sum rho_i = 2 * (N - 1 - i). Weyl group: signed permutations with even sign flips.
        max_abs = r_states
        rho = [2 * (N - 1 - i) for i in range(N)]
        used = [False] * N
        total = 0

        def dfs_dn(pos: int, inv_parity: int, neg_parity: int, cur_q: list[int]) -> None:
            nonlocal total
            if pos == N:
                if neg_parity == 0:
                    cnt = tot.get(tuple(cur_q), 0)
                    if cnt:
                        total += (-cnt if inv_parity else cnt)
                return
            inv_step = 0
            for j in range(N):
                if used[j]:
                    continue
                rj = rho[j]
                # Try +rj and (if rj != 0) -rj; if rj == 0, sign flip flips neg_parity without changing value!
                if rj == 0:
                    val = rho[pos]
                    if abs(val) <= max_abs:
                        used[j] = True
                        cur_q.append(val)
                        # Both +0 and -0 are distinct elements of W(D_N) fixing parity: try both!
                        dfs_dn(pos + 1, inv_parity ^ (inv_step & 1), neg_parity, cur_q)
                        dfs_dn(pos + 1, inv_parity ^ (inv_step & 1), neg_parity ^ 1, cur_q)
                        cur_q.pop()
                        used[j] = False
                else:
                    for sgn, np_flip in ((1, 0), (-1, 1)):
                        val = rho[pos] - sgn * rj
                        if abs(val) <= max_abs:
                            used[j] = True
                            cur_q.append(val)
                            dfs_dn(pos + 1, inv_parity ^ (inv_step & 1), neg_parity ^ np_flip, cur_q)
                            cur_q.pop()
                            used[j] = False
                inv_step += 1

        dfs_dn(0, 0, 0, [])
        return int(total)
    else:
        raise ValueError(algebra)


def run_grid3(grid1: dict) -> dict:
    # 1. Exact r-state zero-weight singlets for N = 3, 5 (and r = 1..4 for N = 5; r = 1..4 for N = 3; r = 1..3 for N = 7)
    singlets: dict[str, dict[str, list[int]]] = {}
    for N, max_r in ((3, 4), (5, 4), (7, 2)):
        singlets[str(N)] = {}
        for alg in ("su", "u_sym", "so2N"):
            singlets[str(N)][alg] = [count_neutral_singlets(N, r, alg) for r in range(1, max_r + 1)]

    # 2. Unfrozen P-981 head-cost comparison f_c(N) = c * 2^(N-1) - (N^2 - 1) across N = 2..9
    # Directly derived from Grid 1 (for c >= 1/4, f_c(N) is strictly increasing for all N >= 7).
    set_all = list(range(2, 10))
    set_eh_D4 = sorted({p[0] for p in grid1["even_half_su_line12_pairs"] if p[1] == 4})
    set_so_unfrozen_D = sorted({p[0] for p in grid1["self_opposite_su_line12_pairs"]})
    set_eh_unfrozen_k = sorted({row[0] for row in grid1["even_half_su_unfrozen_sound"]})

    c_values = [
        ("1/4", Fraction(1, 4)),
        ("1/2", Fraction(1, 2)),
        ("51/100", Fraction(51, 100)),
        ("7/8", Fraction(7, 8)),
        ("1", Fraction(1, 1)),
        ("3/2", Fraction(3, 2)),
        ("3", Fraction(3, 1)),
        ("5", Fraction(5, 1)),
    ]
    p981_table = []
    for label, c in c_values:
        def best_n(ns: list[int]) -> int:
            return min(ns, key=lambda n: (c * (1 << (n - 1)) - (n * n - 1), n))
        p981_table.append({
            "c": label,
            "best_all_N": best_n(set_all),
            "best_even_half_D4": best_n(set_eh_D4),
            "best_self_opposite_any_D": best_n(set_so_unfrozen_D),
            "best_even_half_unfrozen_k": best_n(set_eh_unfrozen_k),
        })
    # Exact pairwise crossovers where f_c(n1) == f_c(n2):
    # c * (2^(n2-1) - 2^(n1-1)) == (n2^2 - 1) - (n1^2 - 1)
    def crossover(n1: int, n2: int) -> Fraction:
        return Fraction((n2 * n2 - 1) - (n1 * n1 - 1), (1 << (n2 - 1)) - (1 << (n1 - 1)))

    crossover_4_vs_5 = crossover(4, 5)  # 9/8
    crossover_5_vs_6 = crossover(5, 6)  # 11/16
    crossover_6_vs_7 = crossover(6, 7)  # 13/32
    crossover_5_vs_7 = crossover(5, 7)  # 1/2
    c_half_vals = {n: Fraction(1, 2) * (1 << (n - 1)) - (n * n - 1) for n in set_eh_D4}
    c_half_min = min(c_half_vals.values())
    c_half_tied_eh_D4 = sorted(n for n, v in c_half_vals.items() if v == c_half_min)

    # 3. Rule 5 threshold sensitivity across the canonical elementary clause ledger (B2128 section 3)
    # Each elementary clause has explicit boolean properties:
    #   (id, in_ours, in_plain, collapses_under_pairwise_L1, absorbed_by_B2130_alike, reduced_domain_under_L2_orient)
    clause_ledger = [
        ("L1_dims_spin",        True,  True,  False, False, False),
        ("L2_letters",          True,  True,  False, False, False),
        ("L3_force",            True,  True,  False, True,  False),
        ("L4_five_sums",        True,  True,  False, False, False),
        ("L4_hand",             True,  True,  True,  False, False),
        ("L5_nothing_else",     True,  True,  False, False, False),
        ("L11_half",            True,  True,  False, False, False),
        ("L6_exchange",         True,  False, True,  False, False),
        ("L7_space_still",      True,  False, False, False, False),
        ("L8a_closed_odd",      True,  False, True,  False, False),
        ("L8b_order2_no_axis",  True,  False, False, True,  False),
        ("L9_own_spin",         True,  False, True,  False, False),
        ("L10_direction",       True,  False, False, False, True),
        ("L12_points_alike",    True,  False, False, True,  False),
        ("L13_sign",            True,  True,  False, False, False),
        ("L14_two_letters",     True,  True,  False, False, False),
        ("P_three_copies",      False, True,  False, False, True),
    ]

    def eval_threshold(use_L1_collapse: bool, use_L2_orient: bool, use_B2130: bool) -> dict:
        ours_kept: list[str] = []
        plain_kept: list[str] = []
        ours_l2_reduced: list[str] = []
        plain_l2_reduced: list[str] = []
        ours_collapsed_L1 = 0
        plain_collapsed_L1 = 0
        ours_absorbed_B2130 = 0
        for cid, in_o, in_p, col_l1, abs_b, red_l2 in clause_ledger:
            if in_o:
                if use_L2_orient and red_l2:
                    ours_l2_reduced.append(cid)
                if use_L1_collapse and col_l1:
                    ours_collapsed_L1 += 1
                elif use_B2130 and abs_b:
                    ours_absorbed_B2130 += 1
                else:
                    ours_kept.append(cid)
            if in_p and not use_B2130:
                if use_L2_orient and red_l2:
                    plain_l2_reduced.append(cid)
                if use_L1_collapse and col_l1:
                    plain_collapsed_L1 += 1
                else:
                    plain_kept.append(cid)
        if ours_collapsed_L1 > 0:
            ours_kept.append("ONE_not_cancel_by_twos")
        if ours_absorbed_B2130 > 0:
            ours_kept.append("ONE_B2130_alike")
        if plain_collapsed_L1 > 0:
            plain_kept.append("ONE_not_cancel_by_twos")
        return {
            "ours_count": len(ours_kept),
            "plain_count": None if use_B2130 else len(plain_kept),
            "plain_status": "refused_for_3_plain_copies_under_one_force_and_L5" if use_B2130 else "sound",
            "ours_collapsed_into_L1": ours_collapsed_L1,
            "ours_absorbed_into_B2130": ours_absorbed_B2130,
            "ours_l2_domain_reduced_clauses": sorted(ours_l2_reduced),
            "plain_l2_domain_reduced_clauses": None if use_B2130 else sorted(plain_l2_reduced),
            "mult_1_and_2_excluded_by_orientation": len(ours_l2_reduced) > 0,
            "ours_lines": sorted(ours_kept),
            "plain_lines": None if use_B2130 else sorted(plain_kept),
        }

    level_counts = {
        "level_0_consistent_allows_paired": eval_threshold(False, False, False),
        "level_1_pairwise_non_cancelling_B2128": eval_threshold(True, False, False),
        "level_2_orientation_sensitive_ge3": eval_threshold(True, True, False),
        "level_1_plus_B2130_indistinguishability": eval_threshold(True, False, True),
    }

    return {
        "r_state_neutral_singlets": singlets,
        "p981_unfrozen_sets": {
            "all_N": set_all,
            "even_half_D4": set_eh_D4,
            "self_opposite_any_D": set_so_unfrozen_D,
            "even_half_unfrozen_k": set_eh_unfrozen_k,
        },
        "p981_crossover_4_vs_5": str(crossover_4_vs_5),
        "p981_crossover_5_vs_6": str(crossover_5_vs_6),
        "p981_crossover_6_vs_7": str(crossover_6_vs_7),
        "p981_crossover_5_vs_7": str(crossover_5_vs_7),
        "p981_c_half_tied_even_half_D4": c_half_tied_eh_D4,
        "p981_c_half_min_value": str(c_half_min),
        "p981_unfrozen_table": p981_table,
        "rule5_threshold_sensitivity": level_counts,
    }


def main() -> None:
    g2 = run_grid2()
    bilin_by_D = {
        row["D"]: (row["y_D"], row["t_bilin"])
        for row in g2["rows"]
        if row["t_neg"] == 0
    }
    g1 = run_grid1(bilin_by_D)
    g3 = run_grid3(g1)
    results = {
        "grid1_unfrozen_NDk_algebra": g1,
        "grid2_unfrozen_signature": g2,
        "grid3_singlets_p981_rule5": g3,
    }
    OUT_PATH.write_text(json.dumps(results, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
