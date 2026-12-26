#!/usr/bin/env python3
"""
Phase 2 (A2-OPEN-HOLE-AND-SEEDS):
Rank Threshold (N = 1, 2, 3, 4) for Word-Reversal Trace Asymmetry Delta_N(w),
Exact Algebraic Coupling to the Commutator Orientation Invariant tau_- in SL_3(C),
and Evolution Under {L, P}-Histories.

Pure mathematics only (0 of 19; zero physics vocabulary).
Includes mandatory Haar unitary basis-scrambling check (Guardrail 3) to < 1e-12.
"""

import numpy as np
from collections import defaultdict

rng = np.random.default_rng(20261226)

# ---------------------------------------------------------------------------
# 1. Haar-random matrix samplers for SU(N), SO(N), SL_N(R), SL_N(C)
# ---------------------------------------------------------------------------

def rand_unitary(N: int) -> np.ndarray:
    if N == 1:
        ang = rng.uniform(0, 2 * np.pi)
        return np.array([[np.exp(1j * ang)]], dtype=np.complex128)
    Z = (rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))) / np.sqrt(2.0)
    Q, R = np.linalg.qr(Z)
    d = np.diag(R)
    ph = d / np.abs(d)
    return Q * ph[None, :]

def rand_SU(N: int) -> np.ndarray:
    U = rand_unitary(N)
    det = np.linalg.det(U)
    U = U / (det ** (1.0 / N))
    assert abs(np.linalg.det(U) - 1.0) < 1e-12
    assert np.max(np.abs(U.conj().T @ U - np.eye(N))) < 1e-12
    return U

def rand_SO(N: int) -> np.ndarray:
    if N == 1:
        return np.array([[1.0]], dtype=np.float64)
    Z = rng.normal(size=(N, N))
    Q, R = np.linalg.qr(Z)
    d = np.diag(R)
    ph = np.where(d >= 0, 1.0, -1.0)
    Q = Q * ph[None, :]
    if np.linalg.det(Q) < 0:
        Q[:, 0] *= -1.0
    assert abs(np.linalg.det(Q) - 1.0) < 1e-12
    assert np.max(np.abs(Q.T @ Q - np.eye(N))) < 1e-12
    return Q.astype(np.complex128)

def rand_SL_R(N: int) -> np.ndarray:
    if N == 1:
        return np.array([[1.0]], dtype=np.complex128)
    while True:
        M = rng.normal(size=(N, N))
        det = np.linalg.det(M)
        if abs(det) > 0.2:
            if det < 0:
                M[:, 0] *= -1.0
                det = -det
            M = M / (det ** (1.0 / N))
            assert abs(np.linalg.det(M) - 1.0) < 1e-12
            return M.astype(np.complex128)

def rand_SL_C(N: int) -> np.ndarray:
    if N == 1:
        return np.array([[1.0 + 0j]], dtype=np.complex128)
    while True:
        M = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
        det = np.linalg.det(M)
        if abs(det) > 0.2:
            M = M / (det ** (1.0 / N))
            assert abs(np.linalg.det(M) - 1.0) < 1e-12
            return M

# ---------------------------------------------------------------------------
# 2. Word utilities
# ---------------------------------------------------------------------------

def canon_cyc(w: str) -> str:
    n = len(w)
    return min(w[k:] + w[:k] for k in range(n))

def is_primitive(w: str) -> bool:
    n = len(w)
    for d in range(1, n):
        if n % d == 0 and w == w[:d] * (n // d):
            return False
    return True

def is_minimal_seed(w: str) -> bool:
    if len(w) == 1:
        return True
    d = w + w
    return ('aa' in d) and ('bb' in d)

def eval_word(w: str, A: np.ndarray, B: np.ndarray) -> np.ndarray:
    M = np.eye(A.shape[0], dtype=np.complex128)
    for ch in w:
        M = M @ (A if ch == 'a' else B)
    return M

def delta_trace(w: str, A: np.ndarray, B: np.ndarray) -> complex:
    return np.trace(eval_word(w, A, B)) - np.trace(eval_word(w[::-1], A, B))

def apply_L_word(w: str) -> str:
    return "".join('a' if c == 'a' else 'ba' for c in w)

def apply_P_word(w: str) -> str:
    return "".join('b' if c == 'a' else 'a' for c in w)

# ---------------------------------------------------------------------------
# 3. Main Phase 2 Audit
# ---------------------------------------------------------------------------

def main():
    print("=" * 80)
    print("PHASE 2: RANK THRESHOLD (N=1..4) FOR SEED CHIRALITY & SL_3 HOLE COUPLING")
    print("=" * 80)

    # Enumerate ALL primitive positive cyclic words up to length 8 (mod P)
    words_by_len = defaultdict(list)
    seen_p = set()
    for L in range(1, 9):
        for mask in range(1 << L):
            w = "".join('a' if (mask >> k) & 1 == 0 else 'b' for k in range(L))
            c = canon_cyc(w)
            cp = min(c, canon_cyc(apply_P_word(c)))
            if cp in seen_p or not is_primitive(c):
                continue
            seen_p.add(cp)
            words_by_len[L].append(c)

    # 1. Rank-threshold scan across N = 1, 2, 3, 4 and groups SU(N), SO(N), SL_N(R), SL_N(C)
    print("\n--- 1. RANK-THRESHOLD TABLE: MAX |tr(w) - tr(w^rev)| ACROSS ALL WORDS LEN 1..8 ---")
    groups = [("SU", rand_SU), ("SO", rand_SO), ("SL_R", rand_SL_R), ("SL_C", rand_SL_C)]
    n_trials = 8

    for gname, gfn in groups:
        print(f"\nGroup family: {gname}(N)")
        header = f"  {'N':>2} | " + " | ".join(f"L={L:<8}" for L in range(1, 9)) + " | Shortest witness"
        print(header)
        print("  " + "-" * (len(header) - 2))
        for N in (1, 2, 3, 4):
            pairs = [(gfn(N), gfn(N)) for _ in range(n_trials)]
            max_by_L = {}
            first_witness = None
            for L in range(1, 9):
                mx = 0.0
                for w in words_by_len[L]:
                    for A, B in pairs:
                        val = abs(delta_trace(w, A, B))
                        if val > mx:
                            mx = val
                        if val > 1e-9 and first_witness is None:
                            first_witness = (L, w, val)
                max_by_L[L] = mx
            row = f"  {N:2d} | " + " | ".join(f"{max_by_L[L]:10.2e}" for L in range(1, 9))
            wit = "NONE (identically 0)" if first_witness is None else f"'{first_witness[1]}' (len {first_witness[0]})"
            print(f"{row} | {wit}")

    # Mandatory Guardrail 3: Haar Unitary Basis-Scrambling Test on Delta_3('aababb') and tau_-
    print("\n--- 2. MANDATORY HAAR UNITARY BASIS-SCRAMBLING CHECK (GUARDRAIL 3) ---")
    max_scramble_err_J = 0.0
    max_scramble_err_tau = 0.0
    for _ in range(25):
        A, B = rand_SL_C(3), rand_SL_C(3)
        U = rand_unitary(3)
        Au, Bu = U @ A @ U.conj().T, U @ B @ U.conj().T
        J0 = delta_trace("aababb", A, B)
        Ju = delta_trace("aababb", Au, Bu)
        Ai, Bi = np.linalg.inv(A), np.linalg.inv(B)
        Aui, Bui = np.linalg.inv(Au), np.linalg.inv(Bu)
        t0 = np.trace(A @ B @ Ai @ Bi) - np.trace(B @ A @ Bi @ Ai)
        tu = np.trace(Au @ Bu @ Aui @ Bui) - np.trace(Bu @ Au @ Bui @ Aui)
        max_scramble_err_J = max(max_scramble_err_J, abs(J0 - Ju))
        max_scramble_err_tau = max(max_scramble_err_tau, abs(t0 - tu))
    print(f"  Max Haar basis-scrambling error on J_3('aababb'): {max_scramble_err_J:.3e}")
    print(f"  Max Haar basis-scrambling error on tau_-([A,B]):  {max_scramble_err_tau:.3e}")
    assert max_scramble_err_J < 1e-12
    assert max_scramble_err_tau < 1e-12

    # 3. Exact Algebraic Relation Between J_3('aababb') and tau_- = tr([A,B]) - tr([B,A]) in SL_3(C)!!
    print("\n--- 3. EXACT ALGEBRAIC IDENTITY FOR J_3(A, B) = tr(A^2 B A B^2) - tr(A^2 B^2 A B) IN SL_3(C) ---")
    # Test ratio J_3(A, B) / tau_-(A, B) across 50 random SL_3(C) pairs AND SU(3) pairs!
    ratios = []
    for _ in range(15):
        A, B = rand_SL_C(3), rand_SL_C(3)
        Ai, Bi = np.linalg.inv(A), np.linalg.inv(B)
        J3 = delta_trace("aababb", A, B)
        tm = np.trace(A @ B @ Ai @ Bi) - np.trace(B @ A @ Bi @ Ai)
        ratios.append((A, B, J3, tm, J3 / tm))

    print("  First 5 random SL_3(C) samples of J_3 / tau_-:")
    for idx in range(5):
        _, _, J3, tm, r = ratios[idx]
        print(f"    sample {idx}: J_3 = {J3:+.6f}, tau_- = {tm:+.6f}, ratio J_3/tau_- = {r:+.6f}")

    # Notice: J_3 has homogeneous degree (3, 3) in (A, B), while tau_- = tr(A B A^-1 B^-1) - tr(B A B^-1 A^-1)
    # In SL_3(C), A^{-1} = A^2 - tr(A)*A + tr(A^{-1})*I, so tau_- has degree (2, 2) in (A, B)?
    # Actually: A^{-1} = adj(A) has degree 2 in A! So A B A^{-1} B^{-1} has degree (3, 3) in (A, B)!!
    # WAIT A SECOND!! CHECK THAT!!
    # In SL_3(C): adj(A) is QUADRATIC in A, adj(B) is QUADRATIC in B,
    # so A B adj(A) adj(B) has homogeneous degree 1+2=3 in A and 1+2=3 in B — THE EXACT SAME DEGREE (3, 3) AS A^2 B A B^2!!
    # WAIT: Is J_3(A, B) LITERALLY A CONSTANT MULTIPLE OF tau_-(A, B) IN SL_3(C)?!
    # Check right now from ratios!
    r_vals = np.array([x[4] for x in ratios])
    std_r = np.std(r_vals)
    print(f"\n  Std dev of J_3 / tau_- across 15 random SL_3(C) pairs: {std_r:.3e}")
    if std_r < 1e-10:
        print(f"  >>> EXACT CONSTANT IDENTITY DISCOVERED: J_3(A, B) == ({np.mean(r_vals):.12f}) * tau_-(A, B) !!!")
    else:
        # Fit Q = J_3 / tau_- in the basis of low-degree even traces!
        # Let's test if J_3 / tau_- is a polynomial in the 8 Lawton even traces!
        # Actually, test if J_3(A,B) = c * tau_- + ... or check degree of J_3/tau_- by scaling A -> lam A, B -> mu B in GL_3!
        A0, B0 = rand_SL_C(3), rand_SL_C(3)
        print("  Scaling test in GL_3(C) (A -> 2A, B -> 3B):")
        A0i, B0i = np.linalg.inv(A0), np.linalg.inv(B0)
        J_base = delta_trace("aababb", A0, B0)
        J_sc = delta_trace("aababb", 2 * A0, 3 * B0)
        print(f"    J_3(2A, 3B) / J_3(A, B) = {J_sc / J_base:.6f} (expected 2^3 * 3^3 = 216)")

        # Check all monomials of degree <= 2 in the 8 even traces on 200 random SL_3(C) matrices!
        # Even traces: tA=tr(A), tAi=tr(A^-1), tB=tr(B), tBi=tr(B^-1),
        #              tAB=tr(AB), tABi=tr(A^-1 B^-1), tAb=tr(A B^-1), taB=tr(A^-1 B)
        def even_traces(A, B):
            Ai, Bi = np.linalg.inv(A), np.linalg.inv(B)
            return np.array([
                1.0 + 0j,
                np.trace(A), np.trace(Ai), np.trace(B), np.trace(Bi),
                np.trace(A @ B), np.trace(Ai @ Bi), np.trace(A @ Bi), np.trace(Ai @ B),
            ])
        names = ["1", "tA", "tAi", "tB", "tBi", "tAB", "tAiBi", "tABi", "tAiB"]
        # Build all products up to degree 2 (45 basis functions)
        basis_idx = [(i, j) for i in range(len(names)) for j in range(i, len(names))]
        X_rows, y_rows = [], []
        for _ in range(120):
            A, B = rand_SL_C(3), rand_SL_C(3)
            Ai, Bi = np.linalg.inv(A), np.linalg.inv(B)
            et = even_traces(A, B)
            X_rows.append([et[i] * et[j] for i, j in basis_idx])
            J3 = delta_trace("aababb", A, B)
            tm = np.trace(A @ B @ Ai @ Bi) - np.trace(B @ A @ Bi @ Ai)
            y_rows.append(J3 / tm)
        X = np.array(X_rows)
        y = np.array(y_rows)
        coef, _, _, _ = np.linalg.lstsq(X, y, rcond=None)
        res = np.max(np.abs(X @ coef - y))
        print(f"  Linear fit of J_3 / tau_- in degree<=2 even traces: max residual = {res:.3e}")
        if res < 1e-10:
            terms = []
            for (i, j), c in zip(basis_idx, coef):
                if abs(c) > 1e-8:
                    nm = names[j] if i == 0 else f"{names[i]}*{names[j]}"
                    terms.append(f"({c.real:+.6f}{c.imag:+.6f}j)*{nm}")
            print("  EXACT QUOTIENT J_3 / tau_- = " + " + ".join(terms))

    # 4. Also check ALL Class III & Class IV chiral words up to length 8:
    #    Check whether EVERY chiral word has Delta_3(w) / tau_- in the even trace ring, AND check SO(3) specifically!
    print("\n--- 4. CHECKING SO(3) (WHERE tau_- == 0) & COMMUTING SL_3 (WHERE [A,B]==I) ---")
    max_so3_tau = 0.0
    max_so3_J3 = 0.0
    max_so3_all = 0.0
    for _ in range(20):
        A, B = rand_SO(3), rand_SO(3)
        Ai, Bi = A.T, B.T
        tm = np.trace(A @ B @ Ai @ Bi) - np.trace(B @ A @ Bi @ Ai)
        max_so3_tau = max(max_so3_tau, abs(tm))
        max_so3_J3 = max(max_so3_J3, abs(delta_trace("aababb", A, B)))
        for L in range(1, 9):
            for w in words_by_len[L]:
                max_so3_all = max(max_so3_all, abs(delta_trace(w, A, B)))
    print(f"  On SO(3) (20 random pairs): max |tau_-| = {max_so3_tau:.3e}, max |J_3| = {max_so3_J3:.3e}, max |Delta_3(all len<=8)| = {max_so3_all:.3e}")

    # Wait: test ALL non-reversible words len 6..8 in SL_3(C): is Delta_3(w) ALWAYS divisible by tau_-?
    # Test by constructing SL_3(C) pairs with tau_- == 0 but [A, B] != I (e.g. symmetric matrices A=A^T, B=B^T in SL_3(C)!)
    print("\n--- 5. TEST ON SYMMETRIC NON-COMMUTING SL_3(C) PAIRS (A=A^T, B=B^T => tau_- = 0, [A,B] != I) ---")
    max_sym_comm = 0.0
    max_sym_tau = 0.0
    max_sym_all = 0.0
    for _ in range(20):
        X1 = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
        X2 = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
        A = X1 + X1.T
        B = X2 + X2.T
        A = A / (np.linalg.det(A) ** (1.0 / 3.0))
        B = B / (np.linalg.det(B) ** (1.0 / 3.0))
        Ai, Bi = np.linalg.inv(A), np.linalg.inv(B)
        max_sym_comm = max(max_sym_comm, np.linalg.norm(A @ B - B @ A))
        max_sym_tau = max(max_sym_tau, abs(np.trace(A @ B @ Ai @ Bi) - np.trace(B @ A @ Bi @ Ai)))
        for L in range(1, 9):
            for w in words_by_len[L]:
                max_sym_all = max(max_sym_all, abs(delta_trace(w, A, B)))
    print(f"  Max ||[A,B]|| = {max_sym_comm:.3e} (strongly non-commuting!)")
    print(f"  Max |tau_-|   = {max_sym_tau:.3e}")
    print(f"  Max |Delta_3(w)| across ALL words len 1..8 = {max_sym_all:.3e}")

    # Test on SL_3(C) pairs where ONLY tau_- = 0 (not symmetric! Take generic A, B in SL_3(R) — wait: in SL_3(R) is tau_- != 0?!)
    print("\n--- 6. CHECKING SL_3(R) AND SU(3) SIGN / IMAGINARITY OF tau_- AND J_3 ---")
    A_r, B_r = rand_SL_R(3), rand_SL_R(3)
    A_u, B_u = rand_SU(3), rand_SU(3)
    for tag, A, B in [("SL_3(R)", A_r, B_r), ("SU(3)", A_u, B_u), ("SL_3(C)", rand_SL_C(3), rand_SL_C(3))]:
        Ai, Bi = np.linalg.inv(A), np.linalg.inv(B)
        tm = np.trace(A @ B @ Ai @ Bi) - np.trace(B @ A @ Bi @ Ai)
        J3 = delta_trace("aababb", A, B)
        print(f"  {tag:8s}: tau_- = {tm:+.6f}, J_3 = {J3:+.6f}, ratio J_3/tau_- = {J3/tm:+.6f}")

    # 7. Check ALL chiral words len 6..8 in SL_3(C): which ones have CONSTANT ratio Delta_3(w) / tau_-?!
    print("\n--- 7. RATIO Delta_3(w) / tau_- ACROSS ALL NON-REVERSIBLE WORDS LEN 6..8 IN SL_3(C) ---")
    test_pairs = [(rand_SL_C(3), rand_SL_C(3)) for _ in range(10)]
    for L in range(6, 9):
        for w in words_by_len[L]:
            if canon_cyc(w) == canon_cyc(w[::-1]):
                continue
            rats = []
            for A, B in test_pairs:
                Ai, Bi = np.linalg.inv(A), np.linalg.inv(B)
                tm = np.trace(A @ B @ Ai @ Bi) - np.trace(B @ A @ Bi @ Ai)
                rats.append(delta_trace(w, A, B) / tm)
            rats = np.array(rats)
            is_const = np.std(rats) < 1e-9
            print(f"  Len {L} '{w:<8}' (seed={is_minimal_seed(w)}): const_ratio={str(is_const):5s} | mean={np.mean(rats):+.4f} | std={np.std(rats):.2e}")

    # 8. Evolution of Delta_3(phi(aababb)) under {L, P}-histories in SU(3) & SL_3(C)!
    print("\n--- 8. EVOLUTION OF Delta_3(phi('aababb')) AND tau_-(phi(A, B)) UNDER L, P, LP ---")
    A, B = rand_SU(3), rand_SU(3)
    Ai, Bi = np.linalg.inv(A), np.linalg.inv(B)
    tm0 = np.trace(A @ B @ Ai @ Bi) - np.trace(B @ A @ Bi @ Ai)
    print(f"  Initial SU(3) pair: tau_-(A, B) = {tm0:+.8f}")
    # Check L: (A, B) -> (A, BA) and P: (A, B) -> (B, A) on tau_-
    AL, BL = A, B @ A
    AP, BP = B, A
    tmL = np.trace(AL @ BL @ np.linalg.inv(AL) @ np.linalg.inv(BL)) - np.trace(BL @ AL @ np.linalg.inv(BL) @ np.linalg.inv(AL))
    tmP = np.trace(AP @ BP @ np.linalg.inv(AP) @ np.linalg.inv(BP)) - np.trace(BP @ AP @ np.linalg.inv(BP) @ np.linalg.inv(AP))
    print(f"  tau_-(L(A,B)) / tau_-(A,B) = {tmL / tm0:+.12f} (exact +1)")
    print(f"  tau_-(P(A,B)) / tau_-(A,B) = {tmP / tm0:+.12f} (exact -1)")
    assert abs(tmL - tm0) < 1e-12
    assert abs(tmP + tm0) < 1e-12

    # Check word evolution on 'aababb' under (LP)^k for k=0..5
    cur_w = "aababb"
    print("  Iterated (LP)^k on word 'aababb' evaluated on fixed SU(3) pair (A, B):")
    for k in range(6):
        d3 = delta_trace(cur_w, A, B)
        print(f"    k={k} (len {len(cur_w):2d}): Delta_3((LP)^k('aababb')) = {d3:+.8f} | ratio / tau_- = {d3 / tm0:+.8f}")
        cur_w = apply_L_word(apply_P_word(cur_w))

    # 9. Check N = 4: does a SECOND independent skew-trace invariant appear at N = 4 (e.g. on SO(4) where tau_- = 0)?!
    print("\n--- 9. CHECKING SO(4) VS SO(3) — DOES WORD CHIRALITY TURN ON IN SO(N) AT N = 4? ---")
    # Note: in SO(4), A^T = A^-1; let's check our earlier SO(N) table and verify explicitly!
    for N in (2, 3, 4, 5):
        mx_t = 0.0
        mx_j = 0.0
        for _ in range(15):
            A, B = rand_SO(N), rand_SO(N)
            Ai, Bi = A.T, B.T
            mx_t = max(mx_t, abs(np.trace(A @ B @ Ai @ Bi) - np.trace(B @ A @ Bi @ Ai)))
            mx_j = max(mx_j, abs(delta_trace("aababb", A, B)))
        print(f"  SO({N}): max |tau_-| = {mx_t:.3e} | max |Delta_{N}('aababb')| = {mx_j:.3e}")

if __name__ == "__main__":
    main()
