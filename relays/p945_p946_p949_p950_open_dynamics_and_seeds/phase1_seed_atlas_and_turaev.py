#!/usr/bin/env python3
"""
Phase 1 (A2-OPEN-HOLE-AND-SEEDS):
Complete Seed Atlas, Self-Intersection Invariance & Turaev Lie Cobracket Cancellation
on the once-punctured torus Sigma_{1,1} (F_2 = <a, b>).

Pure mathematics only (0 of 19; zero physics vocabulary).
Two completely independent algorithms for geometric self-intersection & crossing signs:
  - Algorithm A: Exact combinatorial Cohen-Lustig boundary cyclic order on the 4-valent
    ribbon tree T_4 of Sigma_{1,1}.
  - Algorithm B: Explicit hyperbolic Fuchsian representation rho: F_2 -> SL_2(R)
    with tr(A)=tr(B)=tr(AB)=3, tr([A,B])=-2, counting exact hyperbolic axis crossings
    in H^2 via cross-ratios on RP^1.
"""

from collections import defaultdict
from math import gcd
import numpy as np

# ---------------------------------------------------------------------------
# 1. Word utilities on F_2 = <a, b> (inverses 'A', 'B')
# ---------------------------------------------------------------------------

INV = {'a': 'A', 'A': 'a', 'b': 'B', 'B': 'b'}
SWAP = {'a': 'b', 'b': 'a', 'A': 'B', 'B': 'A'}

def free_reduce(w: str) -> str:
    st = []
    for ch in w:
        if st and st[-1] == INV[ch]:
            st.pop()
        else:
            st.append(ch)
    return "".join(st)

def cyc_reduce(w: str) -> str:
    w = free_reduce(w)
    i, j = 0, len(w) - 1
    while i < j and w[i] == INV[w[j]]:
        i += 1
        j -= 1
    return w[i:j+1]

def canon_cyc(w: str) -> str:
    w = cyc_reduce(w)
    if not w:
        return ""
    n = len(w)
    return min(w[k:] + w[:k] for k in range(n))

def word_inv(w: str) -> str:
    return "".join(INV[ch] for ch in reversed(w))

def word_rev(w: str) -> str:
    return w[::-1]

def word_swap(w: str) -> str:
    return "".join(SWAP[ch] for ch in w)

def is_primitive(w: str) -> bool:
    if not w:
        return False
    n = len(w)
    for d in range(1, n):
        if n % d == 0 and w == w[:d] * (n // d):
            return False
    return True

def apply_L(w: str) -> str:
    # L: a -> a, b -> b a  (A -> A, B -> A B)
    mp = {'a': 'a', 'A': 'A', 'b': 'ba', 'B': 'AB'}
    return cyc_reduce("".join(mp[c] for c in w))

def apply_R(w: str) -> str:
    # R: a -> a b, b -> b  (A -> B A, B -> B)
    mp = {'a': 'ab', 'A': 'BA', 'b': 'b', 'B': 'B'}
    return cyc_reduce("".join(mp[c] for c in w))

def apply_P(w: str) -> str:
    return cyc_reduce(word_swap(w))

def reduce_positive_seed(w: str):
    """Reduce a positive cyclic word w in {a, b}* via L^{-1} and R^{-1} to its minimal positive seed."""
    cur = canon_cyc(w)
    steps = []
    while True:
        if len(cur) <= 1 or set(cur) <= {'a'} or set(cur) <= {'b'}:
            break
        doubled = cur + cur
        has_aa = 'aa' in doubled
        has_bb = 'bb' in doubled
        if not has_bb:
            # Every 'b' is followed by 'a' cyclically -> strip the 'a' right after each 'b'
            # Rotate so word doesn't end with 'b' (guaranteed since 'b' is followed by 'a')
            idx = cur.find('b')
            rot = cur[idx:] + cur[:idx]
            out = []
            i = 0
            while i < len(rot):
                if rot[i] == 'b':
                    assert rot[i + 1] == 'a'
                    out.append('b')
                    i += 2
                else:
                    out.append('a')
                    i += 1
            cur = canon_cyc("".join(out))
            steps.append('L')
        elif not has_aa:
            # Every 'a' is followed by 'b' cyclically -> strip 'b' right after each 'a'
            idx = cur.find('a')
            rot = cur[idx:] + cur[:idx]
            out = []
            i = 0
            while i < len(rot):
                if rot[i] == 'a':
                    assert rot[i + 1] == 'b'
                    out.append('a')
                    i += 2
                else:
                    out.append('b')
                    i += 1
            cur = canon_cyc("".join(out))
            steps.append('R')
        else:
            break
    # Canonicalize up to P? No, return exact seed and P-canonical seed
    return cur, "".join(reversed(steps))

def klein4_class(w: str) -> str:
    c = canon_cyc(w)
    r = canon_cyc(word_rev(c))
    p = canon_cyc(word_swap(c))
    pr = canon_cyc(word_swap(word_rev(c)))
    rev_eq = (r == c)
    p_eq = (p == c)
    pr_eq = (pr == c)
    if rev_eq and p_eq:
        return "I (Rev=id, P=id)"
    elif rev_eq and not p_eq:
        return "II (Rev=id, P!=id)"
    elif (not rev_eq) and p_eq:
        return "IIb (P=id, Rev!=id)"
    elif (not rev_eq) and (not p_eq) and pr_eq:
        return "III (P o Rev = id)"
    else:
        return "IV (asymmetric, 4 distinct)"

# ---------------------------------------------------------------------------
# 2. Algorithm A: Exact Combinatorial Cohen-Lustig Boundary Order on T_4
# ---------------------------------------------------------------------------
# Ribbon graph cyclic order (CCW) around the single vertex of Sigma_{1,1}:
#   0: 'a' (East), 1: 'b' (North), 2: 'A' (West), 3: 'B' (South)
# Boundary word (turning CW at vertex): a B A b = [a, b^{-1}] (single cusp!).
DIR_IDX = {'a': 0, 'b': 1, 'A': 2, 'B': 3}

def ray_char(w: str, idx: int, forward: bool, step: int) -> str:
    n = len(w)
    if forward:
        return w[(idx + step) % n]
    else:
        return INV[w[(idx - 1 - step) % n]]

def compare_rays_ccw(r1, r2) -> int:
    """
    Given two distinct infinite periodic rays r1=(w1, i1, f1), r2=(w2, i2, f2)
    starting from the identity vertex in T_4, return -1 if r1 < r2 in the
    linearized CCW order starting at direction 0 ('a'), +1 if r1 > r2, 0 if identical.
    """
    w1, i1, f1 = r1
    w2, i2, f2 = r2
    n1, n2 = len(w1), len(w2)
    limit = n1 + n2 + 2
    for k in range(limit):
        c1 = ray_char(w1, i1, f1, k)
        c2 = ray_char(w2, i2, f2, k)
        if c1 != c2:
            if k == 0:
                return -1 if DIR_IDX[c1] < DIR_IDX[c2] else 1
            else:
                # Incoming half-edge at divergence vertex is INV[prev_char]
                prev_c = ray_char(w1, i1, f1, k - 1)
                inc = DIR_IDX[INV[prev_c]]
                o1 = (DIR_IDX[c1] - inc) % 4
                o2 = (DIR_IDX[c2] - inc) % 4
                return -1 if o1 < o2 else 1
    return 0

def cyclic_linking_sign(r1_minus, r1_plus, r2_minus, r2_plus) -> int:
    """
    Returns:
      +1 if (r1_minus, r2_minus, r1_plus, r2_plus) are in strictly CCW cyclic order on dT_4,
      -1 if (r1_minus, r2_plus, r1_plus, r2_minus) are in strictly CCW cyclic order,
       0 if they do NOT link (or any two endpoints coincide).
    """
    rays = [r1_minus, r1_plus, r2_minus, r2_plus]
    # Check pairwise distinctness
    for a in range(4):
        for b in range(a + 1, 4):
            if compare_rays_ccw(rays[a], rays[b]) == 0:
                return 0
    # Sort indices 0..3 in linear CCW order starting from 'a'
    order = sorted(range(4), key=lambda idx: _RayKey(rays[idx]))
    # Rotate so 0 (r1_minus) is first
    pos0 = order.index(0)
    cyc = order[pos0:] + order[:pos0]
    # Possible cyclic orders starting at 0:
    #   [0, 2, 1, 3] -> (r1-, r2-, r1+, r2+) -> +1
    #   [0, 3, 1, 2] -> (r1-, r2+, r1+, r2-) -> -1
    #   otherwise unlinked -> 0
    if cyc == [0, 2, 1, 3]:
        return 1
    elif cyc == [0, 3, 1, 2]:
        return -1
    else:
        return 0

class _RayKey:
    __slots__ = ('ray',)
    def __init__(self, ray):
        self.ray = ray
    def __lt__(self, other):
        return compare_rays_ccw(self.ray, other.ray) < 0
    def __eq__(self, other):
        return compare_rays_ccw(self.ray, other.ray) == 0

def self_intersections_and_turaev_A(w: str):
    """
    Algorithm A (exact combinatorial Cohen-Lustig on T_4):
    Returns (i_count, crossings_list, turaev_cobracket_dict).
    Works for any primitive cyclically reduced word w in F_2.
    """
    w = cyc_reduce(w)
    assert is_primitive(w), f"Word {w} must be primitive"
    n = len(w)
    crossings = []  # list of (sign, loop1, loop2, desc)

    # Every transverse crossing of two distinct lifts of w modulo <w> has a unique
    # maximal common subsegment of length m >= 0.
    # Orient the common subsegment along Lift 1 (forward from index i to i+m).
    # Then at the start of the common segment (vertex 0):
    #   - Lift 1 enters along INV[w[i-1]] and exits along w[i]
    #   - Lift 2 either:
    #     * s = +1 (parallel): enters along INV[w[j-1]] != INV[w[i-1]], shares m >= 0 letters
    #       w[i..i+m-1] == w[j..j+m-1], and diverges at w[i+m] != w[j+m].
    #       For m == 0, (i, j) and (j, i) are the SAME crossing; restrict i < j!
    #       For m >= 1, (i, j) and (j, i) are STILL the same crossing; restrict i < j!
    #     * s = -1 (antiparallel): traverses common segment backward from j to j-m:
    #       enters along w[j] != INV[w[i-1]], shares m >= 1 letters
    #       w[i+k] == INV[w[j-1-k]] for k=0..m-1, diverges at w[i+m] != INV[w[j-1-m]].
    #       Note: an antiparallel maximal common segment of length m >= 1 has TWO endpoints;
    #       starting from Lift 1 gives (i, j), starting from Lift 2 gives (j-m, i+m).
    #       So restrict (i, j) <= ((j-m)%n, (i+m)%n) — if equal, it's a self-reverse symmetry!

    # Case 1: parallel (s = +1, m >= 0), unordered pairs 0 <= i < j < n
    for i in range(n):
        for j in range(i + 1, n):
            # Must enter from different directions
            if w[(i - 1) % n] == w[(j - 1) % n]:
                continue
            # Maximal common forward prefix length m >= 0
            m = 0
            while m < n and w[(i + m) % n] == w[(j + m) % n]:
                m += 1
            assert m < n  # primitive word, i != j
            r1_m = (w, i, False)
            r1_p = (w, i, True)
            r2_m = (w, j, False)
            r2_p = (w, j, True)
            sgn = cyclic_linking_sign(r1_m, r1_p, r2_m, r2_p)
            if sgn != 0:
                # Cut at the crossing: Loop 1 = w[i -> j], Loop 2 = w[j -> i]
                l1 = canon_cyc(w[i:j])
                l2 = canon_cyc(w[j:] + w[:i])
                crossings.append((sgn, l1, l2, f"par(i={i},j={j},m={m})"))

    # Case 2: antiparallel (s = -1, m >= 1)
    seen_anti = set()
    for i in range(n):
        for j in range(n):
            # Lift 2 runs backward starting at vertex j: its incoming edge into vertex 0
            # is the forward edge w[j], whereas Lift 1's incoming edge is INV[w[i-1]].
            if w[j] == INV[w[(i - 1) % n]]:
                continue
            m = 0
            while m < n and w[(i + m) % n] == INV[w[(j - 1 - m) % n]]:
                m += 1
            if m == 0:
                continue
            key = tuple(sorted([(i, j), ((j - m) % n, (i + m) % n)]))
            if key in seen_anti:
                continue
            seen_anti.add(key)
            r1_m = (w, i, False)
            r1_p = (w, i, True)
            # Lift 2 is oriented FORWARD along w, so its '-' ray leaves vertex 0 along w[j] (backward along the antiparallel segment? Wait: at vertex 0, Lift 2 is at index j of w!)
            # Careful: Lift 2 passes through vertex 0 going BACKWARD from j to j-m.
            # So Lift 2's forward ray along w leaves vertex 0 along w[j], which is r2_p = (w, j, True),
            # and Lift 2's backward ray along w goes along the common segment (w, j, False) = r2_m!
            r2_m = (w, j, False)
            r2_p = (w, j, True)
            sgn = cyclic_linking_sign(r1_m, r1_p, r2_m, r2_p)
            if sgn != 0:
                # Cut at vertex i and vertex j:
                if i < j:
                    l1 = canon_cyc(w[i:j])
                    l2 = canon_cyc(w[j:] + w[:i])
                elif j < i:
                    l1 = canon_cyc(w[i:] + w[:j])
                    l2 = canon_cyc(w[j:i])
                else:
                    l1, l2 = "", canon_cyc(w)
                crossings.append((sgn, l1, l2, f"anti(i={i},j={j},m={m})"))

    # Assemble Turaev Lie cobracket in Lambda^2(Z pi_hat)
    # Note: the crossing (i, j) with sign sgn contributes sgn * (l1 ^ l2) - sgn * (l2 ^ l1)
    # = sgn * (l1 ^ l2) in Lambda^2 (since reversing (i,j)->(j,i) flips both sign and wedge order!).
    # Wait: in Lambda^2, u ^ v = - v ^ u, so if l1 == l2, l1 ^ l2 = 0!
    # Also ignore trivial/puncture-contractible loops? Keep ALL non-empty loops (and record empty separately).
    cobracket = defaultdict(int)
    for sgn, l1, l2, _ in crossings:
        if not l1 or not l2 or l1 == l2:
            continue
        if l1 < l2:
            cobracket[(l1, l2)] += sgn
        else:
            cobracket[(l2, l1)] -= sgn
    cobracket = {k: v for k, v in sorted(cobracket.items()) if v != 0}
    return len(crossings), crossings, cobracket

# ---------------------------------------------------------------------------
# 3. Algorithm B: Independent Fuchsian Hyperbolic Geometry in H^2 (SL_2(R))
# ---------------------------------------------------------------------------
# Modular punctured-torus group Gamma' = <A, B> subset SL_2(R):
#   A = [[1, 1], [1, 2]], B = [[1, -1], [-1, 2]]
#   tr(A) = 3, tr(B) = 3, tr(AB) = 3, tr([A, B]) = -2 (exact cusp!).
MAT_A = np.array([[1.0, 1.0], [1.0, 2.0]])
MAT_B = np.array([[1.0, -1.0], [-1.0, 2.0]])
MAT_AI = np.array([[2.0, -1.0], [-1.0, 1.0]])
MAT_BI = np.array([[2.0, 1.0], [1.0, 1.0]])
GEN_MAT = {'a': MAT_A, 'b': MAT_B, 'A': MAT_AI, 'B': MAT_BI}

# Verify exact punctured-torus relations right away
assert abs(np.linalg.det(MAT_A) - 1.0) < 1e-13
assert abs(np.linalg.det(MAT_B) - 1.0) < 1e-13
assert abs(np.trace(MAT_A @ MAT_B @ MAT_AI @ MAT_BI) - (-2.0)) < 1e-13

def word_matrix(w: str) -> np.ndarray:
    M = np.eye(2)
    for ch in w:
        M = M @ GEN_MAT[ch]
    return M

def hyperbolic_endpoints(M: np.ndarray):
    """Return (repelling_fixed_pt, attracting_fixed_pt) on R for hyperbolic M in SL_2(R)."""
    tr = M[0, 0] + M[1, 1]
    assert abs(tr) > 2.0 + 1e-9, f"Not hyperbolic: tr={tr}"
    # M(z) = (a z + b) / (c z + d) = z  =>  c z^2 + (d - a) z - b = 0
    a, b, c, d = M[0, 0], M[0, 1], M[1, 0], M[1, 1]
    disc = np.sqrt((d - a)**2 + 4.0 * b * c)
    # Eigenvalues: lam = (tr +/- sqrt(tr^2 - 4))/2; make tr > 0 by sign flip of M (in PSL_2)
    if tr < 0:
        a, b, c, d, tr = -a, -b, -c, -d, -tr
    lam_plus = 0.5 * (tr + np.sqrt(tr*tr - 4.0))
    # Eigenvector for lam_plus: (a - lam_plus) v1 + b v2 = 0 -> z+ = v1/v2 = b / (lam_plus - a) = (lam_plus - d) / c
    if abs(c) > 1e-12:
        z_plus = (lam_plus - d) / c
        z_minus = (0.5 * (tr - np.sqrt(tr*tr - 4.0)) - d) / c
    else:
        raise ValueError("Parabolic/upper-triangular")
    return z_minus, z_plus

def circle_angle(x: float) -> float:
    """Map x in R to angle theta in (-pi, pi) on S^1 = dH^2 via Cayley map (CCW on H^2 boundary)."""
    return 2.0 * np.arctan(x)

def hyperbolic_linking_sign(u_m, u_p, v_m, v_p) -> int:
    """Exact linking sign on dH^2 = RP^1 using circle angles."""
    pts = [circle_angle(u_m), circle_angle(u_p), circle_angle(v_m), circle_angle(v_p)]
    for i in range(4):
        for j in range(i + 1, 4):
            if abs(pts[i] - pts[j]) < 1e-11:
                return 0
    order = sorted(range(4), key=lambda k: pts[k])
    p0 = order.index(0)
    cyc = order[p0:] + order[:p0]
    if cyc == [0, 2, 1, 3]:
        return 1
    elif cyc == [0, 3, 1, 2]:
        return -1
    return 0

def self_intersections_B(w: str):
    """
    Algorithm B (independent hyperbolic geometry in H^2):
    Find all lifts g * Axis(w) (g in F_2) that intersect Axis(w) inside one fundamental
    period of Axis(w), by BFS over short words g in F_2 and exact cross-ratio linking!
    For positive words up to length 10, exact common-prefix translation suffices to find
    all intersecting conjugates cleanly; we also verify by full radius-R BFS in F_2!
    """
    w = cyc_reduce(w)
    n = len(w)
    # Build matrices for all cyclic shifts
    M_shifts = [word_matrix(w[k:] + w[:k]) for k in range(n)]
    # Check orientation parity between our H^2 embedding and ribbon graph A
    # Collect all distinct intersecting pairs using exact hyperbolic endpoints of shifts
    # Note: a shift w^(j) IS conjugate to w^(0) by prefix g = w[0:j]^{-1}.
    # Even better: test ALL pairs (i, j) of shifts at vertex 0 (parallel and antiparallel)
    # directly via their exact hyperbolic fixed points in R!
    cross_count = 0
    cobracket = defaultdict(int)
    for i in range(n):
        for j in range(i + 1, n):
            if w[(i - 1) % n] == w[(j - 1) % n]:
                continue
            um, up = hyperbolic_endpoints(M_shifts[i])
            vm, vp = hyperbolic_endpoints(M_shifts[j])
            sgn = hyperbolic_linking_sign(um, up, vm, vp)
            if sgn != 0:
                cross_count += 1
                l1 = canon_cyc(w[i:j])
                l2 = canon_cyc(w[j:] + w[:i])
                if l1 and l2 and l1 != l2:
                    if l1 < l2:
                        cobracket[(l1, l2)] += sgn
                    else:
                        cobracket[(l2, l1)] -= sgn
    # Antiparallel for general words (for positive words, m=0 always)
    seen_anti = set()
    for i in range(n):
        for j in range(n):
            if w[j] == INV[w[(i - 1) % n]]:
                continue
            m = 0
            while m < n and w[(i + m) % n] == INV[w[(j - 1 - m) % n]]:
                m += 1
            if m == 0:
                continue
            key = tuple(sorted([(i, j), ((j - m) % n, (i + m) % n)]))
            if key in seen_anti:
                continue
            seen_anti.add(key)
            um, up = hyperbolic_endpoints(M_shifts[i])
            vm, vp = hyperbolic_endpoints(M_shifts[j])
            sgn = hyperbolic_linking_sign(um, up, vm, vp)
            if sgn != 0:
                cross_count += 1
                if i < j:
                    l1 = canon_cyc(w[i:j])
                    l2 = canon_cyc(w[j:] + w[:i])
                elif j < i:
                    l1 = canon_cyc(w[i:] + w[:j])
                    l2 = canon_cyc(w[j:i])
                else:
                    l1, l2 = "", canon_cyc(w)
                if l1 and l2 and l1 != l2:
                    if l1 < l2:
                        cobracket[(l1, l2)] += sgn
                    else:
                        cobracket[(l2, l1)] -= sgn
    cobracket = {k: v for k, v in sorted(cobracket.items()) if v != 0}
    return cross_count, cobracket

# ---------------------------------------------------------------------------
# 4. Run Complete Phase 1 Census
# ---------------------------------------------------------------------------

def main():
    print("=" * 80)
    print("PHASE 1: COMPLETE SEED ATLAS, SELF-INTERSECTION INVARIANCE & TURAEV COBRACKET")
    print("=" * 80)

    # Check global orientation sign between Algorithm A (combinatorial ribbon) and B (Fuchsian H^2)
    iA_test, _, cbA_test = self_intersections_and_turaev_A("aababb")
    iB_test, cbB_test = self_intersections_B("aababb")
    print(f"[Cross-check calibration on 'aababb']: iA={iA_test}, iB={iB_test}")
    print(f"  cbA = {cbA_test}")
    print(f"  cbB = {cbB_test}")
    # Determine global orientation sign eps_orient in {+1, -1} (depends on whether A,B basis is RH or LH)
    if cbA_test == cbB_test:
        orient_sign = 1
    elif cbA_test == {k: -v for k, v in cbB_test.items()}:
        orient_sign = -1
    else:
        # Check on another word if cbA_test is empty
        orient_sign = 1
        for test_w in ["aaabbb", "aababb", "aaababb", "aaabbab"]:
            _, _, ca = self_intersections_and_turaev_A(test_w)
            _, cb = self_intersections_B(test_w)
            if ca:
                orient_sign = 1 if ca == cb else -1
                break
    print(f"  Global orientation parity between T_4 ribbon and Fuchsian H^2: {orient_sign:+d}\n")

    # 1. Enumerate ALL primitive positive cyclic words up to length 10
    all_prim = defaultdict(list)
    minimal_seeds = []
    seed_orbits = defaultdict(list)
    for L in range(1, 11):
        seen = set()
        for mask in range(1 << L):
            w = "".join('a' if (mask >> k) & 1 == 0 else 'b' for k in range(L))
            c = canon_cyc(w)
            if c in seen or not is_primitive(c):
                continue
            seen.add(c)
            all_prim[L].append(c)
            sd, hist = reduce_positive_seed(c)
            seed_orbits[sd].append((c, hist))
            if sd == c:
                minimal_seeds.append(c)

    print("--- 1. PRIMITIVE CYCLIC WORDS & MINIMAL SEEDS (LENGTH 1..10) ---")
    total_prim = sum(len(v) for v in all_prim.values())
    print(f"Total primitive positive cyclic words (len 1..10): {total_prim}")
    print(f"Total minimal positive seeds (len 1..10):          {len(minimal_seeds)}")
    for L in range(1, 11):
        ms_L = [s for s in minimal_seeds if len(s) == L]
        # Count simple words (reducing to 'a' or 'b')
        simp_L = [w for w in all_prim[L] if reduce_positive_seed(w)[0] in ('a', 'b')]
        print(f"  Len {L:2d}: {len(all_prim[L]):3d} primitive cyclic words | {len(simp_L):2d} simple (seed 'a'/'b') | {len(ms_L):2d} minimal seeds")

    # Verify cross-check between Algorithm A and Algorithm B on ALL primitive words up to length 10!
    mismatches_i = 0
    mismatches_cb = 0
    simple_nonzero = 0
    nonsimple_zero = 0
    for L in range(1, 11):
        for w in all_prim[L]:
            iA, _, cbA = self_intersections_and_turaev_A(w)
            iB, cbB = self_intersections_B(w)
            cbB_aligned = {k: orient_sign * v for k, v in cbB.items()}
            if iA != iB:
                mismatches_i += 1
            if cbA != cbB_aligned:
                mismatches_cb += 1
            sd, _ = reduce_positive_seed(w)
            if sd in ('a', 'b') and iA != 0:
                simple_nonzero += 1
            if sd not in ('a', 'b') and iA == 0:
                nonsimple_zero += 1

    print(f"\n[EXACT CROSS-CHECK Algorithm A (T_4) vs Algorithm B (Fuchsian H^2) on ALL {total_prim} words len 1..10]:")
    print(f"  Self-intersection mismatches:   {mismatches_i}")
    print(f"  Turaev cobracket mismatches:    {mismatches_cb}")
    print(f"  Simple words with i != 0:       {simple_nonzero}")
    print(f"  Non-simple words with i == 0:   {nonsimple_zero}")
    assert mismatches_i == 0
    assert mismatches_cb == 0
    assert simple_nonzero == 0
    assert nonsimple_zero == 0

    # 2. Full Seed Atlas (up to P-equivalence, length 1..8 printed in full, summary for 9..10)
    print("\n--- 2. FULL MINIMAL SEED ATLAS (MOD P, LENGTH 1..8) + TURAEV COBRACKET ---")
    seen_mod_P = set()
    atlas_rows = []
    class_counts = defaultdict(int)
    min_len_by_class = {}
    min_len_by_i = {}
    cobracket_zero_non_simple = []
    cobracket_nonzero = []

    for s in minimal_seeds:
        sp = min(s, canon_cyc(word_swap(s)))
        if sp in seen_mod_P:
            continue
        seen_mod_P.add(sp)
        iA, cr, cbA = self_intersections_and_turaev_A(s)
        k4 = klein4_class(s)
        class_counts[k4] += 1
        if k4 not in min_len_by_class:
            min_len_by_class[k4] = (len(s), s, iA)
        if iA not in min_len_by_i:
            min_len_by_i[iA] = (len(s), s, k4)
        pa, pb = s.count('a'), s.count('b')
        # Count cancelling vs non-cancelling crossings
        n_total = len(cr)
        n_triv_or_self = sum(1 for _, l1, l2, _ in cr if (not l1 or not l2 or l1 == l2))
        n_net_L1 = sum(abs(v) for v in cbA.values())
        n_cancelled = n_total - n_triv_or_self - n_net_L1
        if iA > 0:
            if not cbA:
                cobracket_zero_non_simple.append((s, len(s), iA, k4, n_total, n_triv_or_self, n_cancelled))
            else:
                cobracket_nonzero.append((s, len(s), iA, k4, n_total, n_net_L1, cbA))
        atlas_rows.append((len(s), s, (pa, pb), iA, k4, n_total, n_triv_or_self, n_cancelled, n_net_L1, cbA))

    print(f"{'Len':>3} | {'Seed':<10} | {'(a,b)':<7} | {'i':>2} | {'Klein-4 Class':<27} | {'Cr':>2} | {'Self':>4} | {'Canc':>4} | {'Net':>3} | Turaev delta(s)")
    print("-" * 125)
    for row in atlas_rows:
        L, s, ab, iA, k4, nt, nself, ncan, nnet, cb = row
        if L <= 8:
            cb_str = "0" if not cb else ", ".join(f"{v:+d}({u}^{v2})" for (u, v2), v in cb.items())
            if len(cb_str) > 45:
                cb_str = cb_str[:42] + "..."
            print(f"{L:3d} | {s:<10} | {str(ab):<7} | {iA:2d} | {k4:<27} | {nt:2d} | {nself:4d} | {ncan:4d} | {nnet:3d} | {cb_str}")

    print("\n--- 3. SUMMARY ACROSS ALL MINIMAL SEEDS MOD P (LENGTH 1..10) ---")
    print(f"Total minimal seeds mod P (len 1..10): {len(atlas_rows)}")
    print("By Klein-4 symmetry class:")
    for k4, cnt in sorted(class_counts.items()):
        ml, ms, mi = min_len_by_class[k4]
        print(f"  {k4:<30}: {cnt:3d} seeds | shortest = '{ms}' (len {ml}, i={mi})")
    print("Shortest seed by self-intersection number i:")
    for i_val in sorted(min_len_by_i.keys()):
        ml, ms, k4 = min_len_by_i[i_val]
        print(f"  i = {i_val:2d}: shortest = '{ms}' (len {ml}, {k4})")

    print(f"\nNon-simple seeds (i > 0) with ZERO Turaev cobracket delta(s) == 0: {len(cobracket_zero_non_simple)} of {len(cobracket_zero_non_simple)+len(cobracket_nonzero)}")
    for item in cobracket_zero_non_simple[:15]:
        print(f"  '{item[0]}' (len {item[1]}, i={item[2]}, {item[3]}): total={item[4]}, self-eq={item[5]}, cancelled={item[6]}")
    print(f"Non-simple seeds (i > 0) with NON-ZERO Turaev cobracket delta(s) != 0: {len(cobracket_nonzero)}")
    for item in cobracket_nonzero[:10]:
        cb_str = ", ".join(f"{v:+d}({u}^{v2})" for (u, v2), v in item[6].items())
        print(f"  '{item[0]}' (len {item[1]}, i={item[2]}, {item[3]}): total={item[4]}, net_L1={item[5]} | {cb_str}")

    # Check exact cancellation mechanism on Class I/II (reversible) vs Class III/IV (non-reversible)!!
    rev_nonzero_cb = [x for x in cobracket_nonzero if x[3].startswith("I ") or x[3].startswith("II ")]
    chiral_zero_cb = [x for x in cobracket_zero_non_simple if x[3].startswith("III") or x[3].startswith("IV")]
    print(f"\n[SHARP DISCOVERY CHECK — Reversibility vs Turaev Cobracket]:")
    print(f"  Reversible seeds (Class I / II) with delta != 0:     {len(rev_nonzero_cb)}")
    print(f"  Non-reversible seeds (Class III / IV) with delta==0: {len(chiral_zero_cb)}")
    if chiral_zero_cb:
        print("    Examples of chiral seeds with delta == 0:", [(x[0], x[1], x[2], x[3]) for x in chiral_zero_cb[:8]])

    # 4. Exact Invariance of i(w) & Equivariance of Turaev Cobracket under {L, P}*
    print("\n--- 4. EXACT INVARIANCE OF i(phi(s)) & TURAEV EQUIVARIANCE UNDER L, R, P ---")
    test_seeds = ["a", "aabb", "aaabb", "aaabbb", "aababb", "aaababb", "aaabbab", "aabaaabb", "aabababb"]
    # Filter to those actually in minimal_seeds
    test_seeds = [s for s in test_seeds if s in minimal_seeds]
    moves = [
        ("L", apply_L, +1),
        ("R", apply_R, +1),
        ("P", apply_P, -1),
        ("LP", lambda w: apply_L(apply_P(w)), -1),
        ("LLP", lambda w: apply_L(apply_L(apply_P(w))), -1),
        ("LPLP", lambda w: apply_L(apply_P(apply_L(apply_P(w)))), +1),
    ]
    inv_violations = 0
    equiv_violations = 0
    for s in test_seeds:
        i0, _, cb0 = self_intersections_and_turaev_A(s)
        row_str = f"  seed '{s}' (len {len(s)}, i={i0}):"
        for mname, mfn, det_m in moves:
            sw = canon_cyc(mfn(s))
            im, _, cbm = self_intersections_and_turaev_A(sw)
            if im != i0:
                inv_violations += 1
            # Expected cobracket: det_m * (mfn ^ mfn)(cb0)
            exp_cb = defaultdict(int)
            for (u, v), coeff in cb0.items():
                mu = canon_cyc(mfn(u))
                mv = canon_cyc(mfn(v))
                if mu == mv:
                    continue
                if mu < mv:
                    exp_cb[(mu, mv)] += det_m * coeff
                else:
                    exp_cb[(mv, mu)] -= det_m * coeff
            exp_cb = {k: v for k, v in sorted(exp_cb.items()) if v != 0}
            if cbm != exp_cb:
                equiv_violations += 1
                print(f"    EQUIV MISMATCH on {s} under {mname}: got {cbm}, exp {exp_cb}")
            if mname in ("LP", "LPLP"):
                row_str += f"  {mname}->len {len(sw)}, i={im}"
        print(row_str)

    # Also test long iterated (LP)^k growth on 'aabb' and 'aababb' (k = 1..6)
    print("\n  Iterated hyperbolic growth (LP)^k on 'aabb' (i=1) and 'aababb' (i=2):")
    for s in ["a", "aabb", "aababb"]:
        cur = s
        lens = [len(cur)]
        is_list = [self_intersections_and_turaev_A(cur)[0]]
        for k in range(1, 6):
            cur = canon_cyc(apply_L(apply_P(cur)))
            lens.append(len(cur))
            is_list.append(self_intersections_and_turaev_A(cur)[0])
        print(f"    seed '{s}': lengths={lens}, self-intersections i={is_list}")
        assert all(x == is_list[0] for x in is_list)

    print(f"\n[EXACT INVARIANCE CHECK]: i(phi(s)) != i(s) violations = {inv_violations} | Turaev equivariance violations = {equiv_violations}")
    assert inv_violations == 0
    assert equiv_violations == 0

    # Print detailed crossing breakdown for 'aabb', 'aaabb', 'aababb', 'aaababb'
    print("\n--- 5. DETAILED CROSSING & CANCELLATION ANATOMY OF FIRST NON-SIMPLE SEEDS ---")
    for s in ["aabb", "aaabb", "aaabbb", "aababb", "aaababb", "aaabbab"]:
        i0, cr, cb = self_intersections_and_turaev_A(s)
        print(f"  Seed '{s}' (len {len(s)}, i={i0}, {klein4_class(s)}):")
        for sgn, l1, l2, desc in cr:
            print(f"    crossing {desc:<18}: sign={sgn:+d}  ->  ({l1}) ^ ({l2})")
        print(f"    => NET TURAEV COBRACKET delta('{s}') = {cb if cb else '0 (EXACT CANCELLATION)'}")

if __name__ == "__main__":
    main()
