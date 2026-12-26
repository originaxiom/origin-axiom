#!/usr/bin/env python3
"""
Independent Standalone Audit for Card M169 (chat1 A174 strict count, P-943, P-948).
Zero imports from main or peer scripts. Strictly 0 of 19 (zero empirical data).

Tests:
  T1: Exhaustive binary Fine-Wilf census for 2 <= |x| + |y| <= 14 (exact bijection with
      {A_1, A_2}-tree rooted at {(a,b), (b,a)}, exact 2*phi(N) count, 142 up to N=15).
  T2: Exhaustive 3-letter alphabet {a,b,c}* check for 2 <= N <= 10: proves 0 pairs
      using all 3 letters achieve first_diff == N - 2 (A174 genuinely forces |Sigma|=2!).
  T3: Per-length-pair (m, n) maximization for gcd(m, n) > 1: proves exact d_max(m, n)
      and counts non-Sturmian pairs that enter when maximizing per-(m,n) instead of
      globally over fixed total length N = m + n.
  T4: Non-free monoid counterexample (D_infty = <a, b | a^2 = b^2 = 1>): proves
      hidden freeness assumption.
  T5: Prefix vs. Suffix orientation check: proves A174 selects {(x, xy), (yx, y)} and
      rejects {(x, yx), (xy, y)}.
  T6: Exact SL_2(Z) determinant obstruction: every word in {A_1, A_2}* up to length 12
      (8,191 words) has det == +1; neither P nor the tick LP (det = -1) can be built
      without adding P as a genuine act.
  T7: State-count coverage check: A174 pairs have gcd(|x|,|y|) == 1 only, missing
      non-coprime state vectors (2,2), (4,2), (3,3), etc.
"""

from math import gcd
from collections import defaultdict
import numpy as np

def euler_phi(n: int) -> int:
    return sum(1 for k in range(1, n + 1) if gcd(k, n) == 1)

def first_diff(s1: str, s2: str) -> int:
    """Return index of first character where s1 != s2, or -1 if s1 == s2."""
    for i, (c1, c2) in enumerate(zip(s1, s2)):
        if c1 != c2:
            return i
    return -1

def generate_A1_A2_pairs(max_N: int):
    """Generate all pairs (x, y) reachable from {(a,b), (b,a)} via A_1(x,y)=(x,xy) and A_2(x,y)=(yx,y)."""
    found = set()
    stack = [("a", "b"), ("b", "a")]
    while stack:
        x, y = stack.pop()
        if len(x) + len(y) > max_N or (x, y) in found:
            continue
        found.add((x, y))
        for nx, ny in [(x, x + y), (y + x, y)]:
            if len(nx) + len(ny) <= max_N and (nx, ny) not in found:
                stack.append((nx, ny))
    return found

def main():
    print("=" * 82)
    print("M169 INDEPENDENT AUDIT OF chat1 A174 ('WHO WAS FIRST', Fine-Wilf / de Luca-Mignosi)")
    print("=" * 82)

    # ------------------------------------------------------------------
    # T1: Exhaustive binary census 2 <= N <= 14 + exact check of N=15 count
    # ------------------------------------------------------------------
    print("\n--- T1: EXHAUSTIVE BINARY CENSUS (2 <= |x|+|y| <= 14) ---")
    gen14 = generate_A1_A2_pairs(14)
    gen15 = generate_A1_A2_pairs(15)
    found_by_N = defaultdict(set)
    # Enumerate ALL binary pairs (x, y) with |x|>=1, |y|>=1, |x|+|y| = N <= 14:
    # A pair (x, y) with |x| = m, |y| = N - m is encoded by a bitstring of length N plus split m in 1..N-1!
    for N in range(2, 15):
        for mask in range(1 << N):
            s = "".join('a' if (mask >> k) & 1 == 0 else 'b' for k in range(N))
            for m in range(1, N):
                x, y = s[:m], s[m:]
                # xy = s, yx = y + x
                yx = y + x
                d = first_diff(s, yx)
                if d == N - 2:
                    found_by_N[N].add((x, y))

    all_found14 = set().union(*found_by_N.values())
    print(f"  Exact bijection (exhaustive N<=14 == {{A_1, A_2}} tree): {all_found14 == gen14}")
    assert all_found14 == gen14
    cum = 0
    for N in range(2, 15):
        cnt = len(found_by_N[N])
        exp = 2 * euler_phi(N)
        cum += cnt
        assert cnt == exp
        if N <= 10 or N >= 13:
            print(f"    N={N:2d}: {cnt:3d} pairs (2*phi({N})={exp:3d}), cumulative={cum:3d}")
    # Also verify EVERY pair in gen15 satisfies first_diff == N - 2, and count = 142
    for x, y in gen15:
        assert first_diff(x + y, y + x) == len(x) + len(y) - 2
    print(f"  Generated {{A_1, A_2}} pairs up to N=15: {len(gen15)} (2*sum phi(2..15) = {sum(2*euler_phi(n) for n in range(2,16))}, matches A174's 142!)")
    assert len(gen15) == 142

    # Verify that NO binary pair ever achieves first_diff == N - 1 (impossible since xy and yx have same letter counts!)
    impossible_Nm1 = 0
    for N in range(2, 13):
        for mask in range(1 << N):
            s = "".join('a' if (mask >> k) & 1 == 0 else 'b' for k in range(N))
            for m in range(1, N):
                if first_diff(s, s[m:] + s[:m]) == N - 1:
                    impossible_Nm1 += 1
    print(f"  Binary pairs with first_diff == N - 1 (N<=12): {impossible_Nm1} (exact 0)")
    assert impossible_Nm1 == 0

    # ------------------------------------------------------------------
    # T2: Exhaustive 3-letter alphabet {a, b, c}* up to N = 10
    # ------------------------------------------------------------------
    print("\n--- T2: EXHAUSTIVE 3-LETTER ALPHABET {a,b,c}* CHECK (2 <= N <= 10) ---")
    three_letter_hits = 0
    two_letter_hits_in_3 = 0
    for N in range(2, 11):
        # Iterate base-3 strings of length N
        total = 3 ** N
        for code in range(total):
            v = code
            chars = []
            for _ in range(N):
                chars.append("abc"[v % 3])
                v //= 3
            s = "".join(chars)
            # Only check strings that contain all 3 letters for three_letter_hits
            distinct = len(set(s))
            if distinct < 2:
                continue
            for m in range(1, N):
                if first_diff(s, s[m:] + s[:m]) == N - 2:
                    if distinct == 3:
                        three_letter_hits += 1
                    else:
                        two_letter_hits_in_3 += 1
    # Expected 2-letter hits in {a,b,c}*: C(3,2) = 3 pairs of letters * (sum_{N=2..10} 2*phi(N))
    exp_2_in_3 = 3 * sum(2 * euler_phi(n) for n in range(2, 11))
    print(f"  Pairs using ALL 3 letters with first_diff == N - 2 (N<=10): {three_letter_hits} (EXACT 0!)")
    print(f"  Pairs using 2 of 3 letters with first_diff == N - 2 (N<=10): {two_letter_hits_in_3} (expected 3 * {exp_2_in_3//3} = {exp_2_in_3})")
    assert three_letter_hits == 0
    assert two_letter_hits_in_3 == exp_2_in_3

    # ------------------------------------------------------------------
    # T3: Per-length-pair (m, n) maximization when gcd(m, n) > 1 (HIDDEN QUANTIFIER H3!)
    # ------------------------------------------------------------------
    print("\n--- T3: PER-(m,n) MAXIMIZATION WHEN gcd(m, n) > 1 (NON-STURMIAN LEAKAGE) ---")
    print(f"  {'(m,n)':>7} | {'g=gcd':>5} | {'N-2':>4} | {'d_max(m,n)':>10} | {'N-g-1':>5} | {'# non-Sturmian pairs':>20} | Example pair (x, y)")
    print("  " + "-" * 82)
    for N in range(4, 13):
        for m in range(1, N):
            n = N - m
            g = gcd(m, n)
            if g == 1 or m > n:
                continue
            dmax = -1
            achievers = []
            for mask in range(1 << N):
                s = "".join('a' if (mask >> k) & 1 == 0 else 'b' for k in range(N))
                d = first_diff(s, s[m:] + s[:m])
                if d > dmax:
                    dmax = d
                    achievers = [(s[:m], s[m:])]
                elif d == dmax:
                    achievers.append((s[:m], s[m:]))
            # None of these can be in gen14 (since gcd(m,n)>1)!
            non_sturm = [p for p in achievers if p not in gen14]
            assert len(non_sturm) == len(achievers) and len(non_sturm) > 0
            ex = non_sturm[0]
            print(f"  ({m:2d},{n:2d}) | {g:5d} | {N-2:4d} | {dmax:10d} | {N-g-1:5d} | {len(non_sturm):20d} | {ex}")

    # ------------------------------------------------------------------
    # T4: Non-free monoid counterexample (D_infty = <a, b | a^2 = b^2 = 1>)
    # ------------------------------------------------------------------
    print("\n--- T4: NON-FREE MONOID COUNTEREXAMPLE D_infty = <a, b | a^2 = b^2 = 1> ---")
    def reduce_Dinf(w: str) -> str:
        st = []
        for ch in w:
            if st and st[-1] == ch:
                st.pop()
            else:
                st.append(ch)
        return "".join(st)

    # Take x = "aba", y = "b":
    # In free monoid: xy = "abab", yx = "baba" (differ at index 0, NOT Sturmian!).
    # In D_infty: red(xy) = "abab", red(yx) = "baba" (still non-commuting);
    # Now take x = "ab", y = "ba":
    # In free monoid: xy = "abba", yx = "baab" (non-commuting, differ at 0).
    # In D_infty: red(xy) = "", red(yx) = "" -> THEY COMMUTE!
    # Now take x = "a", y = "aba":
    # In free monoid: xy = "aaba", yx = "abaa" (agree on 1, N-2=2 -> NOT Sturmian!).
    # In D_infty: red(xy) = "ba", red(yx) = "ab" -> reduced lengths 2, differ at 0 (length 2 - 2 = 0 = maximal for reduced length 2!)
    # EVEN SHARPER: take non-Sturmian x = "a", y = "aab" (contains 'aa', NOT Sturmian? Wait: a, aab IS Sturmian: A1^2(a,b)=(a,aab)!
    # Take non-Sturmian x = "aa" (trivial in D_infty!), y = "ab": in free monoid xy="aaab", yx="abaa"; in D_infty xy="ab"=yx!
    # Take non-Sturmian x = "aba", y = "ab" -> in free monoid: xy="abaab", yx="ababa" (first_diff=3=5-2 -> IS Sturmian? Check: A2(a,ab)=(aba,ab)! Yes!).
    # Take non-Sturmian x = "aab", y = "bab": in free monoid xy="aabbab", yx="babaab" (first_diff=0);
    # in D_infty: red(x)="b", red(y)="bab", red(xy)="babb"="ba", red(yx)="babb"="ba"? Wait: b + bab = bbab = ab; bab + b = ba!
    # Look! x="aab", y="bab" is NOT Sturmian (has 'aa' and 'bb'?), yet in D_infty red(xy)="ab" != "ba"=red(yx) (length 2, differ at index 0 = len - 2)!
    x_d, y_d = "aab", "bab"
    assert (x_d, y_d) not in gen14
    r_xy = reduce_Dinf(x_d + y_d)
    r_yx = reduce_Dinf(y_d + x_d)
    print(f"  Non-Sturmian pair (x='{x_d}', y='{y_d}'): in free monoid first_diff(xy,yx)={first_diff(x_d+y_d, y_d+x_d)} (not N-2=4);")
    print(f"  In D_infty: red(xy)='{r_xy}' != '{r_yx}'=red(yx), first_diff(red(xy), red(yx)) = {first_diff(r_xy, r_yx)} == len(red)-2!")
    assert r_xy != r_yx and first_diff(r_xy, r_yx) == len(r_xy) - 2

    # ------------------------------------------------------------------
    # T5: Prefix vs. Suffix orientation check (H4)
    # ------------------------------------------------------------------
    print("\n--- T5: PREFIX VS. SUFFIX ORIENTATION CHECK ---")
    # A1(a,b)=(a,ab), A2(a,b)=(ba,b) -> prefix agreement N-2
    # Mirror B1(a,b)=(a,ba), B2(a,b)=(ab,b) -> suffix agreement N-2, FAILS prefix!
    for name, (x, y) in [("A1(a,b)=(a,ab)", ("a", "ab")),
                         ("A2(a,b)=(ba,b)", ("ba", "b")),
                         ("B1(a,b)=(a,ba)", ("a", "ba")),
                         ("B2(a,b)=(ab,b)", ("ab", "b"))]:
        N = len(x) + len(y)
        dp = first_diff(x + y, y + x)
        ds = first_diff((x + y)[::-1], (y + x)[::-1])
        print(f"  {name:<16}: prefix_diff={dp} (need {N-2}), suffix_diff={ds} (need {N-2})")
    assert first_diff("a" + "ba", "ba" + "a") == 0  # B1 fails prefix!
    assert first_diff(("a" + "ba")[::-1], ("ba" + "a")[::-1]) == 1  # B1 passes suffix!

    # ------------------------------------------------------------------
    # T6: Exact SL_2(Z) determinant obstruction for P and LP (H6)
    # ------------------------------------------------------------------
    print("\n--- T6: EXACT SL_2(Z) DETERMINANT OBSTRUCTION FOR EXCHANGE P AND TICK LP ---")
    # Action on length/count vectors (|x|, |y|)^T (or abelianized records):
    #   A_1(x, y) = (x, xy)  =>  M_A1 = [[1, 0], [1, 1]], det = +1
    #   A_2(x, y) = (yx, y)  =>  M_A2 = [[1, 1], [0, 1]], det = +1
    #   P(x, y)   = (y, x)   =>  M_P  = [[0, 1], [1, 0]], det = -1
    #   Tick LP              =>  M_LP = [[0, 1], [1, 1]], det = -1
    M_A1 = np.array([[1, 0], [1, 1]], dtype=np.int64)
    M_A2 = np.array([[1, 1], [0, 1]], dtype=np.int64)
    M_P  = np.array([[0, 1], [1, 0]], dtype=np.int64)
    M_LP = M_A1 @ M_P
    assert round(np.linalg.det(M_A1)) == 1
    assert round(np.linalg.det(M_A2)) == 1
    assert round(np.linalg.det(M_P))  == -1
    assert round(np.linalg.det(M_LP)) == -1

    # Exhaustively check ALL 8,191 words in {A_1, A_2}* of length 0..12
    total_words = 0
    neg_det_words = 0
    for L in range(0, 13):
        for mask in range(1 << L):
            M = np.eye(2, dtype=np.int64)
            for k in range(L):
                M = M @ (M_A1 if ((mask >> k) & 1 == 0) else M_A2)
            total_words += 1
            if round(np.linalg.det(M)) != 1:
                neg_det_words += 1
    print(f"  Checked all {total_words} words in {{A_1, A_2}}* (len 0..12): det != +1 count = {neg_det_words}")
    print(f"  det(P) = {round(np.linalg.det(M_P)):+d}, det(LP) = {round(np.linalg.det(M_LP)):+d} -> UNREACHABLE without P as an act!")
    assert neg_det_words == 0

    # ------------------------------------------------------------------
    # T7: State-count coverage obstruction (H5)
    # ------------------------------------------------------------------
    print("\n--- T7: STATE-COUNT COVERAGE OBSTRUCTION ---")
    non_coprime_in_A174 = [(x, y) for (x, y) in gen15 if gcd(len(x), len(y)) != 1]
    print(f"  A174 pairs up to N=15 with gcd(|x|, |y|) > 1: {len(non_coprime_in_A174)} (exact 0; misses (2,2), (4,2), (3,3), ...)")
    assert len(non_coprime_in_A174) == 0

    print("\n" + "=" * 82)
    print("ALL M169 AUDIT TESTS T1-T7 PASSED CLEANLY.")
    print("=" * 82)

if __name__ == "__main__":
    main()
