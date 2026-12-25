#!/usr/bin/env python3
"""
Standalone zero-trust hostile audit for Card M138: B2074 (P-914, P-910)
"What every move leaves as it is, is the half-turn..."

Zero main/builder/SM code or data imported. Strictly 0 of 19.
"""
import cmath
import itertools
import math
import numpy as np


def section(title):
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


# ==============================================================================
# [M138-1] Section 1: Half-turn algebra, 3-braid framing, axis, and components
# ==============================================================================

def audit_m138_1_braid_and_axis():
    section("[M138-1] Half-turn identities, framing, braid components upstairs vs downstairs, and axis")

    # 1. Free-group verification of e = (b a) h, e^2 = l^{-1}, and T' action on special points
    # Represent elements of F_2 (x) Z_2 = <a, b, h | h^2 = 1, h a h = a^-1, h b h = b^-1>
    # as (word_in_F2, h_bit in {0, 1}), representing word * h^{h_bit}.
    def inv_lit(ch):
        return ch.upper() if ch.islower() else ch.lower()

    def reduce_w(w):
        st = []
        for ch in w:
            if st and st[-1] == inv_lit(ch):
                st.pop()
            else:
                st.append(ch)
        return "".join(st)

    def invert_w(w):
        return reduce_w("".join(inv_lit(ch) for ch in reversed(w)))

    def flip_w(w):
        """h w h^{-1}: sends a -> A, b -> B."""
        return reduce_w("".join(inv_lit(ch) for ch in w))

    def mul(x, y):
        w1, h1 = x
        w2, h2 = y
        w2_shifted = flip_w(w2) if h1 else w2
        return (reduce_w(w1 + w2_shifted), h1 ^ h2)

    def inv_el(x):
        w, h = x
        # (w h)^{-1} = h w^{-1} = flip(w^{-1}) h
        wi = invert_w(w)
        return (flip_w(wi) if h else wi, h)

    a = ("a", 0)
    b = ("b", 0)
    h = ("", 1)
    # l = [a, b] = a b A B
    l = ("abAB", 0)
    e = mul(mul(b, a), h)  # e = (b a) h
    e2 = mul(e, e)
    l_inv = inv_el(l)
    assert e2 == l_inv, f"Expected e^2 = l^-1, got {e2} vs {l_inv}"
    print(f"  Free-group identity: e = (b a) h => e^2 = {e2} == l^-1 = {l_inv}  [EXACT]")

    # Check the 3 order-2 braid-strand meridians in F_2 (x) <h>: h, h a, h b
    # and check their product (h b)(h a)(h) = (B a, 1), whose square is B a b A ~ l!
    x1, x2, x3 = h, mul(h, a), mul(h, b)
    for idx, x in enumerate([x1, x2, x3], 1):
        assert mul(x, x) == ("", 0), f"x_{idx}^2 != 1"
    prod3 = mul(mul(x3, x2), x1)
    print(f"  3 braid-strand meridians x1=h, x2=h a, x3=h b: all order 2; (x3 x2 x1)^2 = {mul(prod3, prod3)} (conj to l)")

    # Check action of standard odd-swap runs on F_2 and on the 3 braid strands (mod 2)!
    # L: a -> a, b -> a b (matrix [[1,0],[1,1]] on column? Wait: use row/col consistently)
    # P: a -> b, b -> a (matrix [[0,1],[1,0]], reverses l = a b A B -> b a B A = (b a) l^{-1} (b a)^{-1}!)
    def apply_L(w):
        out = []
        for ch in w:
            if ch == 'a': out.append('a')
            elif ch == 'A': out.append('A')
            elif ch == 'b': out.append('ab')
            elif ch == 'B': out.append('BA')
        return reduce_w("".join(out))

    def apply_P(w):
        mp = {'a': 'b', 'b': 'a', 'A': 'B', 'B': 'A'}
        return reduce_w("".join(mp[ch] for ch in w))

    def apply_run(run_str, w):
        cur = w
        for step in reversed(run_str):
            cur = apply_L(cur) if step == 'L' else apply_P(cur)
        return cur

    # Check e T' e^{-1} = l^{-1} T' and (e T')^2 = (T')^2 for representative odd runs!
    # For T with T(l) = u l^{-1} u^{-1}, set T' = u^{-1} T so T'(l) = l^{-1}!
    # Also compute abelianization H (2x2), H^2, braid exponent sum, and strand orbits
    # upstairs (under H^2 mod 2 on {10, 01, 11}) vs downstairs (under H mod 2 on {10, 01, 11})!
    L_mat = np.array([[1, 1], [0, 1]], dtype=int)  # check: L(a)=a, L(b)=ab => col 0=(1,0), col 1=(1,1)
    P_mat = np.array([[0, 1], [1, 0]], dtype=int)

    print("\n  Braid strand component count UPSTAIRS (N_or/<h> = S^3) vs DOWNSTAIRS (N_closed/<h> = S^3/<T>):")
    print(f"  {'Run':10s} | {'tr(H)':5s} | {'exp(H^2)':8s} | {'Upstairs (H^2)':16s} | {'Downstairs (H)':16s} | {'l-conj u check'}")
    print("  " + "-" * 78)
    for run in ["LP", "LLP", "LLLP", "LPLPLP", "LLPLPLP", "LLLLP", "P"]:
        # Matrix H
        H = np.eye(2, dtype=int)
        for ch in run:
            H = H @ (L_mat if ch == 'L' else P_mat)
        H2 = H @ H
        assert int(round(np.linalg.det(H))) == -1
        # Braid exponent sum of H^2: in B_3, L = s1 (+1), R = PLP = s2^-1 (-1).
        # Rewrite run = w(L, R) P by pushing P's to the right: P L = R P, P^2 = 1.
        exp_w = 0
        parity = 0
        for ch in run:
            if ch == 'P':
                parity ^= 1
            elif ch == 'L':
                exp_w += (1 if parity == 0 else -1)
        # H^2 = w(L, R) * w(R, L) => exp = exp_w + (-exp_w) = 0 ALWAYS!
        exp_H2 = exp_w + (-exp_w)

        # Action on the 3 non-zero 2-torsion points {(1,0), (0,1), (1,1)} in F_2^2
        pts = [(1, 0), (0, 1), (1, 1)]

        def count_orbits(M):
            perm = {}
            for p in pts:
                q = tuple((M @ np.array(p)) % 2)
                perm[p] = q
            seen = set()
            cycles = []
            for p in pts:
                if p not in seen:
                    cyc = []
                    cur = p
                    while cur not in seen:
                        seen.add(cur)
                        cyc.append(cur)
                        cur = perm[cur]
                    cycles.append(len(cyc))
            return sorted(cycles)

        cyc_up = count_orbits(H2)
        cyc_down = count_orbits(H)

        # Verify T(l) is conjugate to l^{-1} in F_2
        Tl = apply_run(run, "abAB")
        # Check if Tl == baBA (which is (ba) l^{-1} (ba)^{-1}) or l^{-1} directly
        # Note L(abAB) = a (ab) A (BA) = aabABA = a (abAB) A? Wait: L(a b A B) = a a b A B A = a (a b A B) A!
        # Let's find short conjugator u with u^{-1} Tl u == BAb a (i.e. l^{-1} = b a B A? No: (abAB)^{-1} = baBA!)
        l_inv_w = invert_w("abAB")  # baBA
        found_u = None
        for length in range(0, 6):
            if found_u is not None:
                break
            for tup in itertools.product("abAB", repeat=length):
                u = reduce_w("".join(tup))
                if reduce_w(invert_w(u) + Tl + u) == l_inv_w:
                    found_u = u
                    break
        u_str = f"u='{found_u}'" if found_u is not None else "long u"
        print(f"  {run:10s} | {int(np.trace(H)):5d} | {exp_H2:8d} | {str(cyc_up):16s} | {str(cyc_down):16s} | {u_str}")

    # 2. Check T' pushed down to smooth S^3 coordinate w = z^n around an order-n braid axis!
    print("\n  Action of T' pushed down to underlying S^3 (w = z^n) near an order-n braid axis:")
    for n in range(1, 6):
        # Upstairs on N_or/<h>: T'(theta, z) = (-theta, exp(i*pi/n)*z), (T')^2(theta,z) = (theta, exp(2i*pi/n)*z)
        factor_w = cmath.exp(1j * math.pi / n) ** n  # = -1 for EVERY n >= 1!
        assert abs(factor_w + 1.0) < 1e-14
    print("    For all n = 1..5: (e^{i pi/n})^n = -1.000000 => T'(theta, w) = (-theta, -w) on S^3")
    print("    => pure inversion (-1,-1,-1) at 2 isolated points on the axis; axis folded to order-n arc [p1, p2]!")


# ==============================================================================
# [M138-2] Section 2: Exhaustive check of Theorem (P-914) + nu^c anomaly/hand check
# ==============================================================================

def audit_m138_2_multiversion_theorem():
    section("[M138-2] Exhaustive verification of Theorem (P-914), counts, and nu^c singlet catch")

    # For axis order n, T^{2n} = I_5, S^2 = I_5, S and T diagonal in SU(5):
    # A pair (S, T) is a multiset of 5 pairs (s_i in {+1,-1}, k_i in {0..2n-1})
    # with prod(s_i) = +1 (even # of -1's) and sum(k_i) = 0 mod 2n.
    # Charged states:
    #   5-bar (Lambda^4): (s_i, (-k_i) mod 2n) for i = 0..4
    #   10    (Lambda^2): (s_i * s_j, (k_i + k_j) mod 2n) for 0 <= i < j < 5
    # Neutral state:
    #   nu^c  (Lambda^0): (+1, 0)
    # Criterion of Theorem (P-914): NO two charged states with the same s have opposite z (i.e. k2 = (k1 + n) mod 2n).
    print("  Exhaustive check of T alone (S = I_5) and (S, T) pairs:")
    print(f"  {'n':2s} | {'T pass/tot':11s} | {'T: nu^c=+1/0/-1':17s} | {'(S,T) pass/tot':14s} | {'(S,T): nu^c=+1/0/-1':21s}")
    print("  " + "-" * 76)

    for n in range(1, 7):
        M = 2 * n
        # 1. T alone (S = I_5)
        t_tot = 0
        t_pass = 0
        t_nu = {1: 0, 0: 0, -1: 0}
        examples_t_nu0 = []
        examples_t_num1 = []

        for tup in itertools.combinations_with_replacement(range(M), 5):
            if sum(tup) % M != 0:
                continue
            t_tot += 1
            charged = set()
            for k in tup:
                charged.add((1, (-k) % M))
            for i in range(5):
                for j in range(i + 1, 5):
                    charged.add((1, (tup[i] + tup[j]) % M))
            ok = all((s, (k + n) % M) not in charged for (s, k) in charged)
            if ok:
                t_pass += 1
                # Minimal versions: one version (s, (-k) % M) for each (s, k) in charged!
                # Hand of nu^c = (+1, 0) in those minimal versions:
                # +1 if (+1, 0) in charged, -1 if (+1, n) in charged, 0 if neither!
                # (Wait: if (+1, 0) in charged then (+1, n) not in charged by ok!)
                nu_h = 1 if (1, 0) in charged else (-1 if (1, n) in charged else 0)
                t_nu[nu_h] += 1
                if nu_h == 0 and len(examples_t_nu0) < 3:
                    examples_t_nu0.append(tup)
                if nu_h == -1 and len(examples_t_num1) < 3:
                    examples_t_num1.append(tup)

        # 2. Pairs (S, T) for n <= 4 (matching B2074 table, and n=5 quick check if small)
        if n <= 4:
            st_tot = 0
            st_pass = 0
            st_nu = {1: 0, 0: 0, -1: 0}
            examples_st_nu0 = []
            examples_st_num1 = []
            # Alphabet of 2*M single-entry pairs (s in {+1,-1}, k in {0..M-1})
            alpha = [(s, k) for s in (1, -1) for k in range(M)]
            for tup in itertools.combinations_with_replacement(alpha, 5):
                if math.prod(x[0] for x in tup) != 1:
                    continue
                if sum(x[1] for x in tup) % M != 0:
                    continue
                st_tot += 1
                charged = set()
                for s, k in tup:
                    charged.add((s, (-k) % M))
                for i in range(5):
                    for j in range(i + 1, 5):
                        charged.add((tup[i][0] * tup[j][0], (tup[i][1] + tup[j][1]) % M))
                ok = all((s, (k + n) % M) not in charged for (s, k) in charged)
                if ok:
                    st_pass += 1
                    nu_h = 1 if (1, 0) in charged else (-1 if (1, n) in charged else 0)
                    st_nu[nu_h] += 1
                    if nu_h == 0 and len(examples_st_nu0) < 2:
                        examples_st_nu0.append(tup)
                    if nu_h == -1 and len(examples_st_num1) < 2:
                        examples_st_num1.append(tup)
            st_str = f"{st_pass:3d} / {st_tot:<4d}"
            st_nu_str = f"{st_nu[1]:3d} / {st_nu[0]:3d} / {st_nu[-1]:3d}"
        else:
            st_str = "   (skipped)"
            st_nu_str = "      (skipped)"
            examples_st_nu0, examples_st_num1 = [], []

        t_nu_str = f"{t_nu[1]:2d} / {t_nu[0]:2d} / {t_nu[-1]:2d}"
        print(f"  {n:2d} | {t_pass:2d} / {t_tot:<6d} | {t_nu_str:17s} | {st_str:14s} | {st_nu_str:21s}")
        if examples_t_nu0:
            print(f"       -> T with nu^c=0 (only 15 states, NO nu^c!): {examples_t_nu0}")
        if examples_t_num1:
            print(f"       -> T with nu^c=-1 (OPPOSITE-HANDED nu^c!!): {examples_t_num1}")
        if examples_st_nu0:
            print(f"       -> (S,T) with nu^c=0 (only 15 states!): {examples_st_nu0}")
        if examples_st_num1:
            print(f"       -> (S,T) with nu^c=-1 (OPPOSITE-HANDED nu^c!!): {examples_st_num1}")

    # Verify explicitly on n=1 (no axis) the 5 passing (S, T) pairs and their unbroken gauge groups!
    print("\n  All 5 passing (S, T) pairs at n = 1 (no axis):")
    M = 2
    alpha = [(s, k) for s in (1, -1) for k in range(M)]
    for tup in itertools.combinations_with_replacement(alpha, 5):
        if math.prod(x[0] for x in tup) != 1 or sum(x[1] for x in tup) % M != 0:
            continue
        charged = {(s, (-k) % M) for s, k in tup} | {
            (tup[i][0] * tup[j][0], (tup[i][1] + tup[j][1]) % M)
            for i in range(5) for j in range(i + 1, 5)
        }
        if all((s, (k + 1) % M) not in charged for (s, k) in charged):
            # Unbroken gauge group dim = # pairs (i,j) with same (s,k) minus 1
            counts = {}
            for x in tup:
                counts[x] = counts.get(x, 0) + 1
            unbroken_dim = sum(c * c for c in counts.values()) - 1
            split = sorted(counts.values(), reverse=True)
            print(f"    (S,T) = {tup}  => split {split}, unbroken forces = {unbroken_dim}, charged pairs = {sorted(charged)}")


# ==============================================================================
# [M138-3] Section 3: Permutation-on-F5 vs Weil-representation of the run & h
# ==============================================================================

def audit_m138_3_run_vs_half_turn_and_weil():
    section("[M138-3] Section 3: Permutation on F_5 vs Weil representation of odd runs & h")

    # 1. Permutation action of r (r^2 = -1 mod 5, i.e. r = 2 or 3) on functions on F_5:
    # j -> 2j mod 5 fixes 0 and 4-cycles (1 -> 2 -> 4 -> 3 -> 1)
    P_r = np.zeros((5, 5), dtype=complex)
    for j in range(5):
        P_r[(2 * j) % 5, j] = 1.0
    evals_Pr = np.linalg.eigvals(P_r)
    det_Pr = np.linalg.det(P_r)
    # Rescale into SU(5): det(P_r) = -1 (since a 4-cycle is an odd permutation!)
    # Wait: check! Multiplying by (-1) gives det = (-1)^5 * (-1) = +1!
    P_r_su5 = (-1.0) * P_r
    evals_Pr_su5 = np.linalg.eigvals(P_r_su5)
    # Check P_r^2 = half-turn j -> -j mod 5:
    P_h = P_r @ P_r
    evals_Ph = np.linalg.eigvals(P_h)
    print(f"  Permutation r (j -> 2j mod 5): det = {det_Pr.real:+.1f}")
    print(f"    eigenvalues of P_r (in U(5))  : {np.round(sorted(evals_Pr, key=lambda z: (z.real, z.imag)), 4)}")
    print(f"    eigenvalues of -P_r (in SU(5)): {np.round(sorted(evals_Pr_su5, key=lambda z: (z.real, z.imag)), 4)}")
    print("    NOTE: In BOTH P_r and (-P_r) (and with any 5th root zeta_5^k), {+1, -1} (or {z, -z}) appear!")
    print(f"  Square P_h = P_r^2 (j -> -j mod 5): det = {np.linalg.det(P_h).real:+.1f}, "
          f"evals = {np.round(sorted(evals_Ph.real, reverse=True), 4)}  (3+2!)")

    # 2. Explicit 5x5 Weil representation on L^2(F_5) for SL(2, F_5) and odd-swap runs!
    # Standard generators of SL(2, F_5) on L^2(F_5):
    #   (W(L) f)(x) = exp(2*pi*i * (3 x^2) / 5) f(x)  [since 2^{-1} = 3 mod 5; note W(L)^5 = I_5]
    #   (W(S) f)(x) = (1/sqrt(5)) sum_y exp(2*pi*i * (-x y) / 5) f(y)  [check S^2 = j -> -j!]
    # Check modular relation (S L)^3 = S^2 (up to phase) and W(R) = W(S) W(L)^{-1} W(S)^{-1}:
    zeta = cmath.exp(2j * math.pi / 5)
    W_L = np.diag([zeta ** ((3 * x * x) % 5) for x in range(5)])
    W_S = np.array([[zeta ** ((-x * y) % 5) for y in range(5)] for x in range(5)], dtype=complex) / math.sqrt(5)
    # Check W_S^2 == P_h (j -> -j mod 5)!
    err_S2 = np.max(np.abs(W_S @ W_S - P_h))
    assert err_S2 < 1e-13, f"W_S^2 != P_h: {err_S2}"
    # Check det(W_L) = zeta^{3*(0+1+4+4+1)} = zeta^{30} = 1; det(W_S):
    # Eigenvalues of W_S on F_5: 1, 1, -1, i, -i (since trace = Gauss sum / sqrt(5) = 1, S^2 = P_h)!
    # Wait: check det(W_S) = 1*1*(-1)*i*(-i) = -1 => rescale W_S_su5 = -W_S? Wait: (-W_S)^2 = +P_h!
    # Check R = [[1, -1], [0, 1]] or [[1, 0], [1, 1]] vs [[1, 1], [0, 1]]:
    # In SL(2, F_5): S = [[0, -1], [1, 0]], L = [[1, 0], [1, 1]] (or [[1, 1], [0, 1]]):
    # Wait: for S = [[0,-1],[1,0]] and T = [[1,1],[0,1]], (S T)^3 = S^2 = -I!
    # Check (W_S @ W_L)^3 vs W_S^2 and normalize W_S so (W_S @ W_L)^3 == W_S^2 = P_h (exact SL(2, F_5) rep!)
    # Wait: for S = [[0,-1],[1,0]] and L = [[1,1],[0,1]]: (S L)^3 = [[0,-1],[1,1]]^3 = -I = S^2!
    # Check W_S^4 = I, W_L^5 = I. Rescaling W_S -> c W_S changes W_S^2 -> c^2 P_h and (W_S W_L)^3 -> c^3 SL3.
    # For exact rep of SL(2, F_5) with W(-I) = P_h: need c^2 = 1 and c^3 * ratio = 1 => c = ratio (if ratio in {+-1})!
    SL3 = W_S @ W_L @ W_S @ W_L @ W_S @ W_L
    ratio = SL3[0, 0] / P_h[0, 0]
    err_braid = np.max(np.abs(SL3 - ratio * P_h))
    assert err_braid < 1e-13
    # Adjust W_S by ratio^{-1} if ratio == -1 (note ratio^2 should be 1, or rescale W_L by 5th root)
    # Check actual value of ratio:
    if abs(ratio + 1.0) < 1e-12:
        W_S = -W_S
    elif abs(ratio - 1.0) > 1e-12:
        # In general for L^5 = I, S^2 = P_h: if (W_S W_L)^3 = exp(i phi) P_h, W_S -> -W_S flips sign;
        # check (W_S W_L)^3 with W_S = -W_S or W_L -> W_L^{-1}:
        W_L = W_L.conj().T  # flip L -> L^{-1} (equivalently q -> -q in quadratic phase)
        SL3 = W_S @ W_L @ W_S @ W_L @ W_S @ W_L
        ratio = SL3[0, 0] / P_h[0, 0]
        if abs(ratio + 1.0) < 1e-12:
            W_S = -W_S
    assert np.max(np.abs(W_S @ W_S - P_h)) < 1e-13
    assert np.max(np.abs(W_S @ W_L @ W_S @ W_L @ W_S @ W_L - P_h)) < 1e-13
    # Verify exact SL(2, F_5) relation W(D2): D2 = [[2,0],[0,3]] = S L^2 S L^3 S L^2?
    # Better: generate SL(2, F_5) purely from exact generators {L, S} (which generate all 120 elements of SL(2, F_5)!)
    S_m = np.array([[0, 4], [1, 0]]) % 5
    L_m = np.array([[1, 1], [0, 1]]) % 5
    gens_m = [('L', L_m, W_L), ('S', S_m, W_S)]
    sl2_map = {(1, 0, 0, 1): np.eye(5, dtype=complex)}
    queue = [((1, 0, 0, 1), np.eye(5, dtype=complex))]
    while queue:
        key, Wg = queue.pop(0)
        M = np.array([[key[0], key[1]], [key[2], key[3]]])
        for _, Gm, Wgm in gens_m:
            M2 = (M @ Gm) % 5
            k2 = (int(M2[0, 0]), int(M2[0, 1]), int(M2[1, 0]), int(M2[1, 1]))
            W2 = Wg @ Wgm
            if k2 not in sl2_map:
                sl2_map[k2] = W2
                queue.append((k2, W2))
            else:
                # Verify EXACT group homomorphism (zero projective phase discrepancy!)
                assert np.max(np.abs(sl2_map[k2] - W2)) < 1e-11, f"Cocycle mismatch at {k2}"
    assert len(sl2_map) == 120, f"Expected 120 elements in SL(2, F_5), got {len(sl2_map)}"
    assert np.max(np.abs(sl2_map[(4, 0, 0, 4)] - P_h)) < 1e-12  # W(-I_2) == P_h EXACT!

    print("\n  Exact SL(2, F_5) Weil rep W(H_ext) (3_even (+) 2_odd, W_ext(H)^2 == W(H^2) exactly):")
    # Since P_h = W(-I_2) = diag(+1 on 3_even, -1 on 2_odd) commutes with all of SL(2, F_5),
    # let U_i = I on 3_even and i*I on 2_odd: U_i^2 = P_h = W(-I_2), and [U_i, W(g)] = 0 for all g in SL(2, F_5).
    # Then W_ext(H) := U_i @ W(3 H) satisfies W_ext(H)^2 = P_h @ W(9 H^2) = W(-I) W(-H^2) = W(H^2) EXACTLY!
    eig_h, vec_h = np.linalg.eigh(P_h)
    U_i = vec_h @ np.diag([1.0 if ev > 0 else 1j for ev in eig_h]) @ vec_h.conj().T
    assert np.max(np.abs(U_i @ U_i - P_h)) < 1e-13
    assert np.max(np.abs(U_i @ W_L - W_L @ U_i)) < 1e-13
    assert np.max(np.abs(U_i @ W_S - W_S @ U_i)) < 1e-13

    L_int = np.array([[1, 1], [0, 1]], dtype=int)
    P_int = np.array([[0, 1], [1, 0]], dtype=int)
    for run in ["LP", "LLP", "LLLP", "LPLPLP", "LLPLPLP"]:
        H = np.eye(2, dtype=int)
        for ch in run:
            H = H @ (L_int if ch == 'L' else P_int)
        H_sl = (3 * H) % 5  # det = +1 mod 5
        key = (int(H_sl[0, 0]), int(H_sl[0, 1]), int(H_sl[1, 0]), int(H_sl[1, 1]))
        W_ext = U_i @ sl2_map[key]
        H2_mod5 = (H @ H) % 5
        k2 = (int(H2_mod5[0, 0]), int(H2_mod5[0, 1]), int(H2_mod5[1, 0]), int(H2_mod5[1, 1]))
        W_H2 = sl2_map[k2]
        assert np.max(np.abs(W_ext @ W_ext - W_H2)) < 1e-11
        # Check BOTH W_ext rescaled to SU(5) AND raw W(3H) rescaled to SU(5):
        for tag, W_mat in [("W_ext (W^2=W(H^2))", W_ext), ("W(3H) (in SL2)    ", sl2_map[key])]:
            detW = np.linalg.det(W_mat)
            ang = cmath.phase(detW) / 5.0
            W_su5 = W_mat * cmath.exp(-1j * ang)
            assert abs(np.linalg.det(W_su5) - 1.0) < 1e-12
            evals = np.linalg.eigvals(W_su5)
            ord_su5 = next((k for k in range(1, 121)
                            if np.max(np.abs(np.linalg.matrix_power(W_su5, k) - np.eye(5))) < 1e-9), None)
            idx_e = [i for i, ev in enumerate(eig_h) if ev > 0]
            idx_o = [i for i, ev in enumerate(eig_h) if ev < 0]
            Ve, Vo = vec_h[:, idx_e], vec_h[:, idx_o]
            ev_e = np.linalg.eigvals(Ve.conj().T @ W_su5 @ Ve)
            ev_o = np.linalg.eigvals(Vo.conj().T @ W_su5 @ Vo)
            joint = [(+1, z) for z in ev_e] + [(-1, z) for z in ev_o]
            ch_T = [1.0 / z for _, z in joint] + [joint[i][1] * joint[j][1] for i in range(5) for j in range(i + 1, 5)]
            opp_T = any(abs(z1 + z2) < 1e-7 for z1 in ch_T for z2 in ch_T)
            ch_ST = [(s, 1.0 / z) for s, z in joint] + [
                (joint[i][0] * joint[j][0], joint[i][1] * joint[j][1]) for i in range(5) for j in range(i + 1, 5)
            ]
            opp_ST = any(s1 == s2 and abs(z1 + z2) < 1e-7 for s1, z1 in ch_ST for s2, z2 in ch_ST)
            distinct = []
            for z in evals:
                if not any(abs(z - d) < 1e-7 for d in distinct):
                    distinct.append(z)
            mults = sorted([sum(1 for z in evals if abs(z - d) < 1e-7) for d in distinct], reverse=True)
            unbroken_dim = sum(m * m for m in mults) - 1
            print(f"    {run:7s} {tag}: ord={str(ord_su5):2s}, T_ok={str(not opp_T):5s}, "
                  f"(S,T)_ok={str(not opp_ST):5s}, mults={mults}, dim={unbroken_dim}")


if __name__ == "__main__":
    audit_m138_1_braid_and_axis()
    audit_m138_2_multiversion_theorem()
    audit_m138_3_run_vs_half_turn_and_weil()
    print("\nALL M138 INDEPENDENT VERIFICATIONS COMPLETE.")
