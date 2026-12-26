#!/usr/bin/env python3
"""
Phase 4 (A2-OPEN-HOLE-AND-SEEDS):
Exact Analytic & High-Precision Complex Continuation of the Bowditch / Tan-Wong-Zhang
One-Sided Sum Across the Open-to-Closed Transition (P-950, B2103):
  1. Exact peripheral holonomies (L_mer, L_long) from explicit SL_2(C) matrices for
     the single tick LP (m004), LLP, LLLP, and (LP)^3, (LP)^5.
  2. Exact verification of the complexified Tan-Wong-Zhang identity:
        S_side(L_mer) = sum_{gamma in one side} log((exp(L_mer/2) + exp(l_gamma)) / (exp(-L_mer/2) + exp(l_gamma)))
     against the exact complex longitude holonomy L_long (and cusp limit 1/tau_cusp):
     (a) At the open cusp (L_mer -> 0),
     (b) Along the entire longitude cone-angle curve (reproducing sm3 M62's 2*pi*i/n analytically!),
     (c) At general closed hyperbolic (p, q) Dehn fillings (p*L_mer + q*L_long = 2*pi*i, p != 0),
         testing whether Re(S_side) != 0 on closed manifolds!

Pure mathematics only (0 of 19; zero physics vocabulary; zero imports from main/peers).
"""

import numpy as np
from collections import deque
from scipy.optimize import root

# ---------------------------------------------------------------------------
# 1. Explicit SL_2(C) Reconstruction from Markoff/Fricke Triple (x, y, z)
# ---------------------------------------------------------------------------

def build_AB_from_xyz(x: complex, y: complex, z: complex):
    """
    Construct explicit A, B in SL_2(C) with tr(A)=x, tr(B)=y, tr(AB)=z.
    Uses standard upper/lower-friendly parameterization:
      A = [[a1, 0], [0, 1/a1]] (when x != +/-2),
      B = [[b11, b12], [b21, b22]] with b11 + b22 = y, a1*b11 + b22/a1 = z, b11*b22 - b12*b21 = 1.
    """
    x, y, z = complex(x), complex(y), complex(z)
    disc = np.sqrt(x*x - 4.0 + 0j)
    a1 = 0.5 * (x + disc)
    a2 = 1.0 / a1
    # Solve b11 + b22 = y, a1*b11 + a2*b22 = z
    denom = a1 - a2
    b11 = (z - a2 * y) / denom
    b22 = (a1 * y - z) / denom
    prod = b11 * b22 - 1.0
    b12 = 1.0 + 0j
    b21 = prod
    A = np.array([[a1, 0.0], [0.0, a2]], dtype=np.complex128)
    B = np.array([[b11, b12], [b21, b22]], dtype=np.complex128)
    assert abs(np.linalg.det(A) - 1.0) < 1e-12
    assert abs(np.linalg.det(B) - 1.0) < 1e-12
    assert abs(np.trace(A) - x) < 1e-12
    assert abs(np.trace(B) - y) < 1e-12
    assert abs(np.trace(A @ B) - z) < 1e-12
    return A, B

def apply_word_mats(word: str, A: np.ndarray, B: np.ndarray):
    """
    Apply word right-to-left on the pair (A, B) with:
      L(A, B) = (A, B A),   P(A, B) = (B, A).
    Matches Phi_L(x, y, z) = (x, z, xz-y) and Phi_P(x, y, z) = (y, x, z).
    """
    curA, curB = A.copy(), B.copy()
    for ch in reversed(word):
        if ch == 'L':
            curA, curB = curA, curB @ curA
        elif ch == 'P':
            curA, curB = curB, curA
        else:
            raise ValueError(ch)
    return curA, curB

def find_conjugator(A1, B1, A2, B2):
    """
    Find M in SL_2(C) such that M A1 M^{-1} = A2 and M B1 M^{-1} = B2
    (i.e. M A1 - A2 M = 0 and M B1 - B2 M = 0) via exact SVD nullspace!
    Returns M (normalized to det(M)=1) and residual error.
    """
    # Linear system on vec(M) = [m00, m01, m10, m11]
    def comm_mat(X1, X2):
        # M X1 - X2 M = 0 -> (X1^T kron I - I kron X2) vec_row(M) = 0
        # Wait: for row-major vec(M) = [m00, m01, m10, m11]:
        # (M X1)_{ij} = sum_k M_{ik} X1_{kj}, (X2 M)_{ij} = sum_k X2_{ik} M_{kj}
        rows = []
        for i in range(2):
            for j in range(2):
                row = np.zeros(4, dtype=np.complex128)
                for k in range(2):
                    row[2*i + k] += X1[k, j]
                    row[2*k + j] -= X2[i, k]
                rows.append(row)
        return np.array(rows, dtype=np.complex128)

    Lsys = np.vstack([comm_mat(A1, A2), comm_mat(B1, B2)])
    _, S, Vh = np.linalg.svd(Lsys)
    # Lsys = U @ diag(S) @ Vh  =>  nullspace vector satisfies Lsys @ v = 0, so v = Vh[-1].conj()!
    v = Vh[-1].conj()
    M = v.reshape(2, 2)
    detM = np.linalg.det(M)
    M = M / np.sqrt(detM)
    err = max(np.linalg.norm(M @ A1 - A2 @ M), np.linalg.norm(M @ B1 - B2 @ M))
    return M, err

def peripheral_holonomies(word_even: str, x: complex, y: complex, z: complex):
    """
    For an orientation-preserving (even #P) fixed point (x, y, z) of word_even,
    compute the EXACT complex meridian holonomy L_mer (from K = [A, B])
    and longitude holonomy L_long (from conjugator M of word_even, which commutes with K!)
    simultaneously in the shared eigenbasis of K and M!
    """
    A, B = build_AB_from_xyz(x, y, z)
    A2, B2 = apply_word_mats(word_even, A, B)
    M, err = find_conjugator(A, B, A2, B2)
    assert err < 1e-9, f"Conjugator residual too large: {err}"
    K = A @ B @ np.linalg.inv(A) @ np.linalg.inv(B)
    # Verify K and M commute in PSL_2(C): M K M^{-1} = K (up to sign? Actually even word fixes K = [A,B] ON THE NOSE!)
    comm_err = np.linalg.norm(M @ K - K @ M)
    assert comm_err < 1e-9, f"M and K do not commute: {comm_err}"

    # Simultaneous eigenvalues! Find eigenvectors of K (or M if K is parabolic)
    trK = np.trace(K)
    trM = np.trace(M)
    if abs(trK + 2.0) < 1e-9:
        # Cusp case: both K and M are parabolic with common fixed point!
        # Find common eigenvector v of K (eigenvalue -1): (K + I) v = 0
        _, _, Vh = np.linalg.svd(K + np.eye(2))
        v0 = Vh[-1].conj()
        # Pick complementary basis vector v1
        v1 = np.array([-v0[1].conj(), v0[0].conj()])
        Pmat = np.column_stack([v0, v1])
        Kt = np.linalg.inv(Pmat) @ K @ Pmat
        Mt = np.linalg.inv(Pmat) @ M @ Pmat
        # Kt = [[-1, s_K], [0, -1]], Mt = [[s, s_M], [0, s]] where s in {+1, -1}
        # Translation ratio in upper triangular parabolic form:
        # K(z) = z - s_K (since -1 on diag), M(z) = z + s_M / s
        tK = Kt[0, 1] / Kt[0, 0]
        tM = Mt[0, 1] / Mt[0, 0]
        tau_cusp = tM / tK  # longitude / meridian
        return 0.0 + 0j, 0.0 + 0j, tau_cusp, M, K

    # Non-parabolic: diagonalize K and read M's eigenvalue on the SAME eigenvector!
    evals_K, evecs_K = np.linalg.eig(K)
    # Pick eigenvector v0 with |lambda_K| >= 1 (or Im > 0 if |lambda_K| == 1)
    lamK0, lamK1 = evals_K[0], evals_K[1]
    if abs(lamK0) < abs(lamK1) - 1e-12 or (abs(abs(lamK0) - abs(lamK1)) < 1e-12 and lamK0.imag < lamK1.imag):
        idx = 1
    else:
        idx = 0
    v = evecs_K[:, idx]
    lamK = evals_K[idx]
    lamM = (M @ v)[0] / v[0] if abs(v[0]) > abs(v[1]) else (M @ v)[1] / v[1]
    # Verify eigenvector of M too
    assert np.linalg.norm(M @ v - lamM * v) < 1e-9

    # Meridian complex length L_mer: K has eigenvalues (-exp(L_mer/2), -exp(-L_mer/2)),
    # because at cusp lamK = -1 -> L_mer = 0!
    L_mer = 2.0 * np.log(-lamK)
    # Longitude complex length L_long: M has eigenvalues (+/- exp(L_long/2))!
    # Choose sign of M so L_long -> 0 at cusp (continuous branch: tr(M) -> +2 or -2 at cusp).
    # We return BOTH raw 2*log(lamM) and 2*log(-lamM) reduced mod 2*pi*i (actually L_long is determined mod 2*pi*i in PSL_2,
    # and we track the canonical branch with |Im(L_long)| <= 2*pi and sign matching cusp!).
    L_long_pos = 2.0 * np.log(lamM)
    L_long_neg = 2.0 * np.log(-lamM)
    # Pick whichever has smaller |L_long| near cusp, or return both
    L_long = L_long_pos if abs(L_long_pos) <= abs(L_long_neg) else L_long_neg
    return L_mer, L_long, None, M, K

# ---------------------------------------------------------------------------
# 2. Bowditch / Markoff Binary Tree & One-Sided TWZ Sum (Exact, Zero Imports)
# ---------------------------------------------------------------------------

def complex_length_from_trace(tr: complex) -> complex:
    """
    Given trace tr = 2 cosh(l / 2) of a simple closed geodesic gamma,
    return complex length l with Re(l) >= 0: l = 2 arccosh(tr / 2) = 2 log((tr + sqrt(tr^2 - 4)) / 2).
    """
    s = np.sqrt(tr*tr - 4.0 + 0j)
    w = 0.5 * (tr + s)
    if abs(w) < 1.0:
        w = 0.5 * (tr - s)
    return 2.0 * np.log(w)

def twz_weight(l_gamma: complex, L_mer: complex) -> complex:
    """
    Mirzakhani / Tan-Wong-Zhang weight of simple geodesic of complex length l_gamma
    on a once-punctured torus with boundary complex length L_mer:
      W(l_gamma; L_mer) = log( (exp(L_mer/2) + exp(l_gamma)) / (exp(-L_mer/2) + exp(l_gamma)) )
                        = log( (1 + exp(L_mer/2 - l_gamma)) / (1 + exp(-L_mer/2 - l_gamma)) )
    Notice as L_mer -> 0: W(l_gamma; L_mer) = L_mer / (1 + exp(l_gamma)) + O(L_mer^3)!
    """
    e_neg_l = np.exp(-l_gamma)
    num = 1.0 + np.exp(0.5 * L_mer) * e_neg_l
    den = 1.0 + np.exp(-0.5 * L_mer) * e_neg_l
    return np.log(num / den)

def bowditch_one_side_twz_sum(word_even: str, x: complex, y: complex, z: complex,
                              L_mer: complex, max_re_l: float = 22.0, max_nodes: int = 80000):
    """
    Compute the exact one-sided Tan-Wong-Zhang sum over ONE fundamental domain of the
    mapping torus monodromy `word_even` on the Markoff/Farey binary tree (Bowditch 1997)!

    How the Farey tree works cleanly (zero guesswork):
      Every simple curve on Sigma_{1,1} has a unique rational slope p/q in Q U {1/0}
      (identifying p/q with -p/-q; we keep q > 0 or (p=1, q=0)).
      The even hyperbolic monodromy M_even in SL_2(Z) has TWO irrational real eigen-slopes
      s_minus < s_plus (the two sides of the Farey axis!).
      The interval (s_minus, s_plus) is ONE SIDE of the axis; its complement is the OTHER SIDE!
      Pick ANY base slope r0 in (s_minus, s_plus): then the fundamental domain of M_even
      on ONE SIDE is the half-open interval [r0, M_even(r0)) (or (M_even(r0), r0] depending on direction)!
      Every Farey vertex (p, q) carries its exact Markoff trace tr(p/q), propagated from the
      base triangle:
        1/0 -> x,   0/1 -> y,   1/1 -> z,
        and for any Farey triangle (u, v, u+v) with traces (tu, tv, tuv), the opposite vertex
        across edge (u, v) has trace tu*tv - tuv!
      We traverse the ENTIRE Farey tree inside the fundamental domain [r_lo, r_hi) up to
      Re(l_gamma) <= max_re_l!
    """
    # Compute abelian matrix M_even of word_even (acting on column vectors (p, q)^T? Careful with convention!)
    # Check our convention:
    #   L(A, B) = (A, B A): A has slope (1, 0), B has slope (0, 1), BA has slope (1, 1).
    #   Wait: in terms of traces, L(x, y, z) = (x, z, xz - y) sends:
    #     tr(1/0) -> tr(1/0),  tr(0/1) -> tr(1/1),  tr(1/1) -> tr(2/1)!
    #   Check: on (p, q) meaning a^p b^q:
    #     L sends a -> a (1,0), b -> ba (1,1), ab -> aba (2,1): matrix M_L = [[1, 1], [0, 1]]!
    #     P sends a -> b (0,1), b -> a (1,0): matrix M_P = [[0, 1], [1, 0]]!
    #   Check LP: M_L @ M_P = [[1, 1], [1, 0]] (wait: L(P(a,b)) = L(b,a) = (b, ab)! So a->b (0,1), b->ab (1,1) -> columns are (0,1) and (1,1) -> [[0,1],[1,1]]!
    #   WAIT: check apply_word_mats("LP", A, B): reversed("LP") is 'P' then 'L':
    #     P: (A, B) -> (B, A)
    #     L: (B, A) -> (B, A B)
    #   So new A' = B = (0, 1), new B' = A B = (1, 1), new A'B' = B A B = (1, 2)!
    #   Check traces: x' = y, y' = z, z' = yz - x = tr(B A B) = tr(1/2)!
    #   So as a matrix on (p, q) = (count of a, count of b), applying right-to-left:
    #     P_mat = [[0, 1], [1, 0]],  L_mat = [[1, 1], [0, 1]] ->Wait: L sends (A,B)->(A, BA), so
    #     new_a = old_a = (1,0), new_b = old_a + old_b = (1,1) => columns of L_mat are (1,0)^T and (1,1)^T => L_mat = [[1, 1], [0, 1]]!
    #     Then P then L gives: P_mat @ L_mat (Wait: if we replace old (A,B) by (B, A) first, then replace (curA, curB) by (curA, curB curA),
    #     let's compute the exact 2x2 matrix directly by tracking vectors vA, vB!).
    vA = np.array([1, 0], dtype=np.int64)
    vB = np.array([0, 1], dtype=np.int64)
    for ch in reversed(word_even):
        if ch == 'L':
            vA, vB = vA, vB + vA
        elif ch == 'P':
            vA, vB = vB, vA
    # Matrix M_slope maps old slope (p, q) -> p*vA + q*vB = [vA | vB] @ [p, q]^T!
    M_slope = np.column_stack([vA, vB]).astype(np.float64)
    assert abs(np.linalg.det(M_slope) - 1.0) < 1e-9, f"Not even/orient-preserving: det={np.linalg.det(M_slope)}"

    # Eigenvalues and eigen-slopes s = p/q of M_slope
    evals, evecs = np.linalg.eig(M_slope)
    # Expanding eigenvector (|lam| > 1) and contracting eigenvector (|lam| < 1)
    if abs(evals[0]) > abs(evals[1]):
        v_exp, v_con = evecs[:, 0].real, evecs[:, 1].real
    else:
        v_exp, v_con = evecs[:, 1].real, evecs[:, 0].real
    s_exp = v_exp[0] / v_exp[1]
    s_con = v_con[0] / v_con[1]
    s_lo, s_hi = min(s_exp, s_con), max(s_exp, s_con)

    # Pick a clean rational base slope r0 inside (s_lo, s_hi)!
    # Notice for all our positive-word runs (L^k P)^2, M_slope has positive entries, so s_exp > 0 and s_con < 0!
    # Thus 0/1 (slope 0.0) is ALWAYS strictly inside (s_lo, s_hi)!!
    assert s_lo < 0.0 < s_hi, f"0 not between eigen-slopes: ({s_lo}, {s_hi})"
    r0 = 0.0
    v_r0 = np.array([0, 1], dtype=np.int64)
    v_r1 = M_slope.astype(np.int64) @ v_r0
    r1 = v_r1[0] / v_r1[1]  # M_slope(0/1) > 0, strictly inside (0, s_exp)!
    dom_lo, dom_hi = min(r0, r1), max(r0, r1)

    # Verify M_slope maps (0, 1) -> v_r1 and trace of v_r1 equals y (at fixed point!)
    # Now explore the Farey binary tree starting from the fundamental triangle
    #   (1, 0) [x], (0, 1) [y], (1, 1) [z]
    # AND the adjacent triangle (1, 0) [x], (0, 1) [y], (-1, 1) [x*y - z]
    # Note: every slope in [dom_lo, dom_hi] is NON-NEGATIVE (>= 0) since r0=0 and r1 > 0!
    # Even simpler: ALL positive rationals p/q (p >= 0, q > 0) live in the single Stern-Brocot tree
    # rooted at (0/1, 1/0) with mediant 1/1!
    # Wait: the boundary endpoints of our fundamental domain are r0 = 0/1 (included) and r1 = v_r1[0]/v_r1[1] (excluded, since it's M_slope(0/1))!
    # Every rational strictly inside (0, r1) is generated UNIQUELY inside the Stern-Brocot tree
    # starting from left=(0,1,y), right=(1,0,x), mid=(1,1,z)!
    # Let's check: for any triangle (u, v, w=u+v) with traces (tu, tv, tw):
    #   Left child:  (u, w, u+w) with trace t_{u+w} = tu*tw - tv
    #   Right child: (w, v, w+v) with trace t_{w+v} = tw*tv - tu
    # Check on u=(0,1)=y, v=(1,0)=x, w=(1,1)=z:
    #   u+w = (1, 2): trace = y*z - x = tr(B A B) -> EXACT!
    #   w+v = (2, 1): trace = z*x - y = tr(A B A) -> EXACT!
    # Let's double check (1, 2) vs (2, 1) directly on explicit matrices in main()!

    # Include the left endpoint 0/1 (trace y) once, and exclude the right endpoint r1 = M(0/1)!
    # Queue items: (p_L, q_L, t_L, p_R, q_R, t_R, t_mid) where mid = (p_L+p_R, q_L+q_R)
    total_twz = 0.0 + 0j
    total_cusp_ratio = 0.0 + 0j  # sum 1 / (1 + exp(l_gamma)) for L_mer == 0
    count_terms = 0
    max_omitted_weight = 0.0

    # Add left endpoint 0/1 (slope 0.0)
    l0 = complex_length_from_trace(y)
    if abs(L_mer) < 1e-13:
        total_cusp_ratio += 1.0 / (1.0 + np.exp(l0))
    else:
        total_twz += twz_weight(l0, L_mer)
    count_terms += 1

    # BFS / priority search over Stern-Brocot intervals intersecting (dom_lo, dom_hi)
    q = deque()
    q.append((0, 1, complex(y), 1, 0, complex(x), complex(z)))
    visited_nodes = 0

    while q and visited_nodes < max_nodes:
        pL, qL, tL, pR, qR, tR, tM = q.popleft()
        visited_nodes += 1
        pM, qM = pL + pR, qL + qR
        slope_M = pM / qM
        slope_L = pL / qL
        slope_R = float('inf') if qR == 0 else pR / qR

        # Pruning: if interval (slope_L, slope_R) is completely disjoint from (dom_lo, dom_hi), skip!
        if slope_R <= dom_lo or slope_L >= dom_hi:
            continue

        # Check if mid lies strictly inside (dom_lo, dom_hi)
        lM = complex_length_from_trace(tM)
        if dom_lo < slope_M < dom_hi:
            if abs(L_mer) < 1e-13:
                w_term = 1.0 / (1.0 + np.exp(lM))
                total_cusp_ratio += w_term
            else:
                w_term = twz_weight(lM, L_mer)
                total_twz += w_term
            count_terms += 1

        # Expand children if either child interval intersects (dom_lo, dom_hi) AND Re(lM) <= max_re_l
        # (Note: if mid itself is OUTSIDE (dom_lo, dom_hi), e.g. 1/1 when dom_hi = 1/2, we STILL MUST
        #  descend into the child interval that overlaps (dom_lo, dom_hi)!)
        if lM.real <= max_re_l or not (dom_lo < slope_M < dom_hi):
            # Left child: interval (slope_L, slope_M), mediant = (pL+pM, qL+qM)
            if slope_M > dom_lo and slope_L < dom_hi:
                t_left = tL * tM - tR
                if not (dom_lo < slope_M < dom_hi) or complex_length_from_trace(t_left).real <= max_re_l:
                    q.append((pL, qL, tL, pM, qM, tM, t_left))
                else:
                    w_om = abs(1.0 / (1.0 + np.exp(complex_length_from_trace(t_left))) if abs(L_mer) < 1e-13 else twz_weight(complex_length_from_trace(t_left), L_mer))
                    max_omitted_weight = max(max_omitted_weight, w_om)
            # Right child: interval (slope_M, slope_R), mediant = (pM+pR, qM+qR)
            if slope_R > dom_lo and slope_M < dom_hi:
                t_right = tM * tR - tL
                if not (dom_lo < slope_M < dom_hi) or complex_length_from_trace(t_right).real <= max_re_l:
                    q.append((pM, qM, tM, pR, qR, tR, t_right))
                else:
                    w_om = abs(1.0 / (1.0 + np.exp(complex_length_from_trace(t_right))) if abs(L_mer) < 1e-13 else twz_weight(complex_length_from_trace(t_right), L_mer))
                    max_omitted_weight = max(max_omitted_weight, w_om)

    return total_twz, total_cusp_ratio, count_terms, max_omitted_weight, (dom_lo, dom_hi)

# ---------------------------------------------------------------------------
# 3. Fixed-Point Solvers for Hyperbolic Odd Runs (Cusp, Cone, & General (p,q) Filling!)
# ---------------------------------------------------------------------------

def step_fricke_word(word: str, pt):
    x, y, z = pt
    for ch in reversed(word):
        if ch == 'L':
            x, y, z = x, z, x*z - y
        elif ch == 'P':
            x, y, z = y, x, z
    return np.array([x, y, z], dtype=np.complex128)

def solve_fixed_point_LP(x_val: complex):
    """Exact closed-form fixed point of (LP)^2 for ANY complex x != 1: (x, x/(x-1), x)."""
    y_val = x_val / (x_val - 1.0)
    return x_val, y_val, x_val

def solve_general_pq_filling_LP(p: int, q: int, x_guess: complex):
    """
    Solve the exact Thurston (p, q) Dehn filling equation on the figure-eight knot complement
    (single tick squared, (LP)^2):
        p * L_mer(x) + q * L_long(x) = 2 * pi * i
    (using the orientation-preserving longitude L_long of (LP)^2; note for single round LP,
     L_long_one_round = L_long_two_rounds / 2, and sm3's longitude filling (0, 1) corresponds to
     L_long_two_rounds = 2*pi*i / n -> L_long_one_round = pi*i / n or 2*pi*i / n — we check exact factor!).
    """
    def res_fn(u):
        xv = complex(u[0], u[1])
        x, y, z = solve_fixed_point_LP(xv)
        L_mer, L_long, _, _, _ = peripheral_holonomies("LPLP", x, y, z)
        # Ensure consistent sign of L_long (near cusp, L_long / L_mer = tau_cusp = 2*sqrt(3)*i or similar)
        # Pick sign so Im(L_long / L_mer) > 0? We'll calibrate cleanly!
        eq = p * L_mer + q * L_long - 2.0j * np.pi
        return [eq.real, eq.imag]
    sol = root(res_fn, [x_guess.real, x_guess.imag], tol=1e-13)
    assert sol.success and np.linalg.norm(sol.fun) < 1e-11, f"Solver failed for ({p},{q}): {sol.message}"
    return complex(sol.x[0], sol.x[1])

def solve_odd_run_fixed_point(word_odd: str, kappa_target: complex, guess_xyz):
    """
    Find complex fixed point (x, y, z) of word_even = word_odd + word_odd with
    x^2 + y^2 + z^2 - x y z = kappa_target.
    """
    word_even = word_odd + word_odd
    def res_fn(u):
        pt = np.array([complex(u[0], u[1]), complex(u[2], u[3]), complex(u[4], u[5])])
        img = step_fricke_word(word_even, pt)
        # Note: fixed point of even word has 1-complex-dim curve parameterized by kappa!
        # So use 2 of the 3 fixed-point equations + kappa equation (3 complex eqs = 6 real eqs)!
        kap = pt[0]**2 + pt[1]**2 + pt[2]**2 - pt[0]*pt[1]*pt[2]
        e1 = img[0] - pt[0]
        e2 = img[1] - pt[1]
        e3 = kap - kappa_target
        return [e1.real, e1.imag, e2.real, e2.imag, e3.real, e3.imag]
    u0 = [guess_xyz[0].real, guess_xyz[0].imag, guess_xyz[1].real, guess_xyz[1].imag, guess_xyz[2].real, guess_xyz[2].imag]
    sol = root(res_fn, u0, tol=1e-13)
    assert sol.success and np.linalg.norm(sol.fun) < 1e-10, f"Fixed point failed for {word_odd}: {sol.message}"
    pt = np.array([complex(sol.x[0], sol.x[1]), complex(sol.x[2], sol.x[3]), complex(sol.x[4], sol.x[5])])
    assert np.linalg.norm(step_fricke_word(word_even, pt) - pt) < 1e-10
    return pt

# ---------------------------------------------------------------------------
# 4. Main Phase 4 Execution
# ---------------------------------------------------------------------------

def main():
    print("=" * 90)
    print("PHASE 4: EXACT ANALYTIC & NUMERICAL OPEN-TO-CLOSED TWZ / BOWDITCH BRIDGE (P-950, B2103)")
    print("=" * 90)

    # First: verify Farey trace propagation matches explicit matrix traces for (1,2) and (2,1)
    x0, y0, z0 = solve_fixed_point_LP(1.5 + 0.5j * np.sqrt(3.0))
    A0, B0 = build_AB_from_xyz(x0, y0, z0)
    assert abs((y0*z0 - x0) - np.trace(B0 @ A0 @ B0)) < 1e-12
    assert abs((z0*x0 - y0) - np.trace(A0 @ B0 @ A0)) < 1e-12
    print("[CALIBRATION]: Farey tree traces match explicit SL_2(C) matrix traces to < 1e-12.")

    # --- PART A: OPEN CUSP (L_mer = 0) FOR LP (m004) ---
    print("\n--- 1. OPEN CUSP (L_mer = 0) FOR SINGLE TICK 'LP' (m004, x = (3+i*sqrt(3))/2) ---")
    L_mer0, L_long0, tau_cusp0, M0, K0 = peripheral_holonomies("LPLP", x0, y0, z0)
    _, S_cusp, n_terms, max_om, dom = bowditch_one_side_twz_sum("LPLP", x0, y0, z0, 0.0 + 0j, max_re_l=24.0)
    print(f"  Exact cusp shape tau_cusp = L_long / L_mer (2 rounds, LPLP): {tau_cusp0:+.12f}")
    print(f"  Fundamental domain on one side: [{dom[0]:.6f}, {dom[1]:.6f}), terms={n_terms}, max_omitted={max_om:.2e}")
    print(f"  One-sided Bowditch sum sum 1/(1 + exp(l)): {S_cusp:+.12f}")
    print(f"  Exact 1 / (2 * sqrt(3)) = {1.0/(2*np.sqrt(3)):+.12f} | 2 / tau_cusp = {2.0/tau_cusp0:+.12f}")
    print(f"  |S_cusp| * |tau_cusp| = {abs(S_cusp * tau_cusp0):.12f}  (Note: tau_cusp = 2*sqrt(3)*i for 2 rounds => |S_cusp| = 1/|tau_cusp| = 1/(2*sqrt(3))!!)")
    assert abs(abs(S_cusp) - 1.0 / (2.0 * np.sqrt(3.0))) < 1e-10

    # --- PART B: CONTINUOUS CONE-ANGLE / LONGITUDE CURVE x = 1 + exp(i*phi) FOR LP ---
    print("\n--- 2. CONTINUOUS CONE-ANGLE / LONGITUDE CURVE x(phi) = 1 + exp(i*phi) FOR SINGLE TICK 'LP' ---")
    print("  (Includes open cusp phi=pi/3, sm3 M62's axis-4 filling phi=pi/2 [L=2*arccosh(2)=2.633916],")
    print("   AND arbitrary irrational cone angles in between!)")
    print(f"  {'phi/pi':>8} | {'kappa':>9} | {'L_mer (real)':>12} | {'L_long (exact SL2)':>22} | {'S_side (TWZ sum)':>22} | {'|S_side - L_long/2|':>19} | {'Ratio S_side / L_long':>22}")
    print("  " + "-" * 130)

    phis = [np.pi/3 + 0.05, 0.42*np.pi, 0.5*np.pi, 0.6*np.pi, (2.0/3.0)*np.pi, 0.72*np.pi]
    for phi in phis:
        xv = 1.0 + np.exp(1j * phi)
        x, y, z = solve_fixed_point_LP(xv)
        kap = (x*x + y*y + z*z - x*y*z).real
        L_mer, L_long, _, _, _ = peripheral_holonomies("LPLP", x, y, z)
        S_twz, _, nt, om, _ = bowditch_one_side_twz_sum("LPLP", x, y, z, L_mer, max_re_l=24.0)
        ratio = S_twz / L_long if abs(L_long) > 1e-12 else np.nan
        err_eq = abs(S_twz + L_long)
        print(f"  {phi/np.pi:8.5f} | {kap:+9.5f} | {L_mer.real:12.6f} | {L_long.real:+10.6f}{L_long.imag:+10.6f}j | {S_twz.real:+10.6f}{S_twz.imag:+10.6f}j | {err_eq:19.3e} | {ratio.real:+10.6f}{ratio.imag:+10.6f}j")

    # Verify exact axis-6 (phi=pi/2) AND axis-4 (phi=2*pi/3, sm3 M62 Row 1!)
    x_ax4, y_ax4, z_ax4 = solve_fixed_point_LP(1.0 + np.exp(2j * np.pi / 3.0))
    Lm_ax4, Ll_ax4, _, _, _ = peripheral_holonomies("LPLP", x_ax4, y_ax4, z_ax4)
    S_ax4, _, _, _, _ = bowditch_one_side_twz_sum("LPLP", x_ax4, y_ax4, z_ax4, Lm_ax4, max_re_l=24.0)
    print(f"\n  [EXACT MATCH TO sm3 M62 ROW 1 at phi = 2*pi/3 (axis 4)]:")
    print(f"    L_mer = {Lm_ax4.real:.10f} (= 2*arccosh(2) = {2*np.arccosh(2.0):.10f})")
    print(f"    L_long = {Ll_ax4:+.10f} (= -2*pi*i / 4 = {-0.5j*np.pi:+.10f})")
    print(f"    S_side = {S_ax4:+.10f} (= +2*pi*i / 4 = {+0.5j*np.pi:+.10f}, |S_side - 2*pi*i/4| = {abs(S_ax4 - 0.5j*np.pi):.3e})")
    assert abs(S_ax4 - 0.5j * np.pi) < 1e-9
    assert abs(S_ax4 + Ll_ax4) < 1e-9

    # --- PART C: GENERAL COMPLEX DEFORMATION & CLOSED HYPERBOLIC (p, q) DEHN FILLINGS ON m004 (LP)^2!! ---
    print("\n--- 3. GENERAL CLOSED HYPERBOLIC (p, q) DEHN FILLINGS ON m004 (SINGLE TICK SQUARED) ---")
    print("  Testing Thurston's closed hyperbolic Dehn filling condition: p * L_mer + q * L_long = 2*pi*i")
    print("  (Note: in knot coordinates of m004, L_long = knot meridian, L_mer = knot longitude,")
    print("   since L_long / L_mer -> -i / (2*sqrt(3)) at the cusp! So (p=0, q=n) is longitude/axis-n filling,")
    print("   while EVERY (p, q) with p != 0 closes the manifold into a genuine closed hyperbolic 3-manifold!)")
    print()

    # Calibration check at phi = pi/2 (axis 6)
    x_cal, y_cal, z_cal = solve_fixed_point_LP(1.0 + 1j)
    Lm_cal, Ll_cal, _, _, _ = peripheral_holonomies("LPLP", x_cal, y_cal, z_cal)
    S_cal, _, _, _, _ = bowditch_one_side_twz_sum("LPLP", x_cal, y_cal, z_cal, Lm_cal, max_re_l=24.0)
    print(f"  [Calibration at phi=pi/2 (axis 6)]: L_mer = {Lm_cal:+.10f}, L_long(2 rounds) = {Ll_cal:+.10f}, S_side = {S_cal:+.10f} (= 2*pi*i/6)")

    # (3a) Arbitrary OFF-CIRCLE complex deformations
    print("\n  (3a) Arbitrary OFF-CIRCLE complex deformations (Re(L_mer) != 0, Im(L_mer) != 0, Re(L_long) != 0):")
    off_circle_xs = [
        1.45 + 0.95j,
        1.30 + 1.05j,
        1.20 + 0.90j,
        1.60 + 0.85j,
        1.10 + 1.15j,
    ]
    print(f"  {'x':>16} | {'L_mer':>22} | {'L_long (2 rounds)':>22} | {'S_side (TWZ sum)':>22} | {'S_side / L_long':>22}")
    print("  " + "-" * 116)
    for xv in off_circle_xs:
        x, y, z = solve_fixed_point_LP(xv)
        Lm, Ll, _, _, _ = peripheral_holonomies("LPLP", x, y, z)
        S_twz, _, nt, om, _ = bowditch_one_side_twz_sum("LPLP", x, y, z, Lm, max_re_l=24.0)
        rat = S_twz / Ll
        print(f"  {xv.real:+7.3f}{xv.imag:+7.3f}j | {Lm.real:+10.6f}{Lm.imag:+10.6f}j | {Ll.real:+10.6f}{Ll.imag:+10.6f}j | {S_twz.real:+10.6f}{S_twz.imag:+10.6f}j | {rat.real:+10.6f}{rat.imag:+10.6f}j")

    print("\n  (3b) EXACT CLOSED HYPERBOLIC (p, q) DEHN FILLINGS OF m004: p * L_mer + q * L_long = 2*pi*i (p != 0):")
    # In (L_mer, L_long) basis, at cusp L_long / L_mer = tau_cusp0 = -i/(2*sqrt(3)),
    # so p*L_mer + q*L_long ~ (p - i*q/(2*sqrt(3))) * L_mer = 2*pi*i =>
    #   L_mer ~ 2*pi*i / (p - i*q/(2*sqrt(3)))!
    # And near cusp, x = x_cusp + dx => kappa(x) = x^2(x^2-3x+3)/(x-1)^2 ~ kappa'(x_cusp)*dx,
    # while kappa = -4*sinh^2(L_mer/4) ~ -L_mer^2 / 4 => dx ~ -L_mer^2 / (4 * kappa'(x_cusp))!
    # Compute exact derivative kappa'(x_cusp) analytically:
    #   At x_cusp = (3 + i*sqrt(3))/2: x^2 - 3x + 3 = 0, so
    #   kappa'(x_cusp) = x_cusp^2 * (2*x_cusp - 3) / (x_cusp - 1)^2 = (3/2 + 3i*sqrt(3)/2)*(i*sqrt(3)) / (-1/2 + i*sqrt(3)/2)
    x_cusp = 1.5 + 0.5j * np.sqrt(3.0)
    kap_prime_cusp = (x_cusp**2 * (2*x_cusp - 3.0)) / ((x_cusp - 1.0)**2)

    # Genuine closed hyperbolic Dehn fillings of m004 (coprime (p, q) with p != 0, outside the 10 exceptional slopes):
    # Note: in m004 knot coordinates (q_knot_mer, p_knot_long), hyperbolic fillings have |q| >= 5 or |p| >= 1, |q| >= 5, etc.
    # For example: (p, q) = (1, 5), (1, 6), (1, 7), (1, 8), (2, 5), (2, 7), (3, 5), (1, 10)
    # Wait: also check (0, 5) = pure longitude cone/orbifold filling (for contrast: Re(S_side) == 0!)
    fillings = [(0, 5), (1, 5), (1, 6), (1, 7), (1, 8), (2, 5), (2, 7), (3, 7)]
    print(f"  {'(p,q)':>7} | {'x_fill':>19} | {'L_mer':>22} | {'L_long (2 rounds)':>22} | {'S_side (TWZ sum)':>22} | {'|Re(S_side)|':>12} | {'|S_side + L_long|':>17}")
    print("  " + "-" * 136)
    for p, q in fillings:
        # Note sign: since L_long ~ tau_cusp0 * L_mer with Im(tau_cusp0) < 0,
        # solving p*L_mer + q*L_long = -2*pi*i (or +2*pi*i) gives Re(L_mer) > 0!
        # Let's pick target +/- 2*pi*i so Re(L_mer) > 0 (right half-plane, where Bowditch sum converges cleanly!).
        def solve_for_sign(target_rhs):
            Lm_est = target_rhs / (p + q * tau_cusp0)
            # If Re(Lm_est) < 0, flip sign of target_rhs? No, try exact guess:
            kap_est = -4.0 * (np.sinh(Lm_est / 4.0) ** 2)
            x_est = x_cusp + kap_est / kap_prime_cusp
            def res_pq(u):
                xv = complex(u[0], u[1])
                x, y, z = solve_fixed_point_LP(xv)
                Lm, Ll, _, _, _ = peripheral_holonomies("LPLP", x, y, z)
                # Keep continuous branch matching tau_cusp0: Im(Ll / Lm) < 0
                if (Ll / Lm).imag > 0:
                    Ll = -Ll
                eq = p * Lm + q * Ll - target_rhs
                return [eq.real, eq.imag]
            s_try = root(res_pq, [x_est.real, x_est.imag], tol=1e-13)
            if s_try.success and np.linalg.norm(s_try.fun) < 1e-10:
                xv_t = complex(s_try.x[0], s_try.x[1])
                x, y, z = solve_fixed_point_LP(xv_t)
                Lm, Ll, _, _, _ = peripheral_holonomies("LPLP", x, y, z)
                if (Ll / Lm).imag > 0:
                    Ll = -Ll
                if Lm.real > 0.05:
                    return xv_t, Lm, Ll
            return None

        res_sol = solve_for_sign(-2.0j * np.pi) or solve_for_sign(+2.0j * np.pi)
        if res_sol is None:
            print(f"  ({p:2d},{q:2d}) | solver did not converge")
            continue
        sol, Lm, Ll = res_sol
        x, y, z = solve_fixed_point_LP(sol)
        S_twz, _, nt, om, _ = bowditch_one_side_twz_sum("LPLP", x, y, z, Lm, max_re_l=24.0)
        err = abs(S_twz + Ll)
        print(f"  ({p:2d},{q:2d}) | {sol.real:+8.5f}{sol.imag:+8.5f}j | {Lm.real:+10.6f}{Lm.imag:+10.6f}j | {Ll.real:+10.6f}{Ll.imag:+10.6f}j | {S_twz.real:+10.6f}{S_twz.imag:+10.6f}j | {abs(S_twz.real):12.6f} | {err:17.3e}")
        assert err < 1e-8
        if p != 0:
            assert abs(S_twz.real) > 0.05, "Expected NON-ZERO real length on closed (p,q) filling with p != 0!"

    # --- PART D: CHECK TWO MORE HYPERBOLIC ODD HISTORIES (LLP AND LLLP) AT BOTH CUSP & CONE & OFF-CIRCLE! ---
    print("\n--- 4. VERIFYING THE EXACT SAME IDENTITY ON OTHER HYPERBOLIC ODD HISTORIES ('LLP', 'LLLP') ---")
    # For LLP: odd fixed point satisfies Phi_LLP(x,y,z) = (conj(x), conj(y), conj(z))!
    # At cusp (kappa=0), solve Phi_LLP(pt) = conj(pt) and kappa = 0!
    for w_odd, guess in [
        ("LLP",  [1.5+1.0j, 1.5-1.0j, 2.0+0.5j]),
        ("LLLP", [1.8+0.8j, 1.8-0.8j, 2.5+0.5j]),
    ]:
        # Find cusp fixed point (kappa = 0) of word_odd + word_odd with Phi_odd(pt) = conj(pt)
        def res_odd_cusp(u):
            pt = np.array([complex(u[0], u[1]), complex(u[2], u[3]), complex(u[4], u[5])])
            img = step_fricke_word(w_odd, pt) - pt.conj()
            kap = pt[0]**2 + pt[1]**2 + pt[2]**2 - pt[0]*pt[1]*pt[2]
            return [img[0].real, img[0].imag, img[1].real, img[1].imag, kap.real, kap.imag]
        u0 = [guess[0].real, guess[0].imag, guess[1].real, guess[1].imag, guess[2].real, guess[2].imag]
        sol_c = root(res_odd_cusp, u0, tol=1e-13)
        pt_c = np.array([complex(sol_c.x[0], sol_c.x[1]), complex(sol_c.x[2], sol_c.x[3]), complex(sol_c.x[4], sol_c.x[5])])
        assert np.linalg.norm(step_fricke_word(w_odd, pt_c) - pt_c.conj()) < 1e-10
        assert abs(pt_c[0]**2 + pt_c[1]**2 + pt_c[2]**2 - pt_c[0]*pt_c[1]*pt_c[2]) < 1e-10
        _, _, tau_c, _, _ = peripheral_holonomies(w_odd + w_odd, *pt_c)
        _, S_c, nt_c, om_c, _ = bowditch_one_side_twz_sum(w_odd + w_odd, *pt_c, 0.0 + 0j, max_re_l=24.0)
        print(f"\n  History '{w_odd}' (cusp): tau_cusp(2 rounds) = {tau_c:+.8f}, S_cusp = {S_c:+.8f}, |S_cusp * tau_cusp| = {abs(S_c*tau_c):.10f}")

        # Now deform to an OFF-CIRCLE complex kappa = -1.5 + 0.7j (genuinely complex L_mer AND complex L_long!)
        pt_def = solve_odd_run_fixed_point(w_odd, -1.5 + 0.7j, pt_c)
        Lm_d, Ll_d, _, _, _ = peripheral_holonomies(w_odd + w_odd, *pt_def)
        S_d, _, nt_d, om_d, _ = bowditch_one_side_twz_sum(w_odd + w_odd, *pt_def, Lm_d, max_re_l=24.0)
        print(f"  History '{w_odd}' (complex kappa=-1.5+0.7j): L_mer = {Lm_d:+.8f}, L_long = {Ll_d:+.8f}")
        print(f"    S_side(TWZ) = {S_d:+.8f} | ratio S_side / L_long = {S_d / Ll_d:+.10f}")

if __name__ == "__main__":
    main()
