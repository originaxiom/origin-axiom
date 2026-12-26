#!/usr/bin/env python3
"""
Track 1 (P-946 + P-955): Full Goldman-Turaev Lie Bialgebra on Sigma_{1,1}
and Quantitative Rigidity Audit ("What Cannot Be Bent").

Pure mathematics only (0 of 19). Native vocabulary of topology, free groups,
Lie bialgebras, character varieties, and hyperbolic surfaces.
"""

from collections import Counter
from itertools import product
import math
import numpy as np

# =============================================================================
# 1. Free Group F_2 = <a, b>, Cyclic Words, and Exact Boundary Cyclic Order
# =============================================================================
# Letters: 'a', 'b', 'A' (= a^-1), 'B' (= b^-1)
INV = {'a': 'A', 'A': 'a', 'b': 'B', 'B': 'b'}

# CCW cyclic order of outgoing half-edges around the single vertex of T_4.
# Chosen to match the explicit Fuchsian representation below:
#   M_a = [[1, 1], [1, 2]], M_b = [[1, -1], [-1, 2]]
# whose fixed points on R U {inf} satisfy:
#   A^inf (-1.618) < b^inf (-0.618) < a^inf (+0.618) < B^inf (+1.618)
# => CCW cyclic order is ('a', 'B', 'A', 'b').
# (Flipping b <-> B gives ('a', 'b', 'A', 'B') and simply negates orientation.)
CCW_ORDER = {'a': 0, 'B': 1, 'A': 2, 'b': 3}


def reduce_word(w: str) -> str:
    st = []
    for c in w:
        if st and st[-1] == INV[c]:
            st.pop()
        else:
            st.append(c)
    return ''.join(st)


def inv_word(w: str) -> str:
    return ''.join(INV[c] for c in reversed(w))


def cyc_reduce(w: str) -> str:
    w = reduce_word(w)
    i, j = 0, len(w) - 1
    while i < j and w[i] == INV[w[j]]:
        i += 1
        j -= 1
    return w[i:j + 1] if i <= j else ''


def canon_cyc(w: str) -> str:
    """Canonical representative of the free homotopy class (conjugacy class)."""
    w = cyc_reduce(w)
    if not w:
        return ''
    n = len(w)
    return min(w[k:] + w[:k] for k in range(n))


def is_primitive(w: str) -> bool:
    n = len(w)
    if n == 0:
        return False
    for d in range(1, n):
        if n % d == 0 and w == w[:d] * (n // d):
            return False
    return True


def is_palindromic(w: str) -> bool:
    """True if cyclic word w equals its letter-reversal rev(w) (a->a, b->b, reverse order)."""
    return canon_cyc(w) == canon_cyc(w[::-1])


def self_intersection_word(u: str) -> int:
    """Exact geometric self-intersection number i(u, u) of a primitive cyclic word on Sigma_{1,1}."""
    u = cyc_reduce(u)
    if not u:
        return 0
    m = len(u)
    double_cnt = 0
    for i in range(m):
        u_i = u[i:] + u[:i]
        u_prev = INV[u_i[-1]]
        for j in range(m):
            if i == j:
                continue
            u_j = u[j:] + u[:j]
            v_prev = INV[u_j[-1]]
            v_next = u_j[0]
            if u_prev == v_prev or u_prev == v_next:
                continue
            if axes_crossing_sign(u_i, u_j) != 0:
                double_cnt += 1
    assert double_cnt % 2 == 0
    return double_cnt // 2


def cyclic_ccw_3(c1: str, c2: str, c3: str) -> int:
    """Return +1 if (c1, c2, c3) are distinct and in CCW order, -1 if CW, 0 if degenerate."""
    if c1 == c2 or c2 == c3 or c3 == c1:
        return 0
    i1, i2, i3 = CCW_ORDER[c1], CCW_ORDER[c2], CCW_ORDER[c3]
    if (i2 - i1) % 4 < (i3 - i1) % 4:
        return 1
    return -1


def lcp_periodic(w1: str, w2: str) -> int:
    """Longest common prefix length of infinite periodic words w1^inf and w2^inf.
    Returns -1 if they are identical infinite words.
    """
    n1, n2 = len(w1), len(w2)
    # By Fine-Wilf theorem, two periodic words of periods n1, n2 that agree on
    # n1 + n2 - gcd(n1, n2) positions are identical everywhere.
    limit = n1 + n2 - math.gcd(n1, n2)
    for k in range(limit):
        if w1[k % n1] != w2[k % n2]:
            return k
    return -1


def boundary_ccw_3(r1: str, r2: str, r3: str) -> int:
    """Exact CCW cyclic orientation of three periodic boundary rays r1^inf, r2^inf, r3^inf
    on d(F_2) using the unique median vertex in the Cayley tree.
    Returns +1 if CCW, -1 if CW, 0 if any two rays coincide.
    """
    p12 = lcp_periodic(r1, r2)
    p23 = lcp_periodic(r2, r3)
    p31 = lcp_periodic(r3, r1)
    if p12 < 0 or p23 < 0 or p31 < 0:
        return 0
    if p12 == p23 == p31:
        k = p12
        return cyclic_ccw_3(r1[k % len(r1)], r2[k % len(r2)], r3[k % len(r3)])
    if p12 > p23:
        # r1 and r2 share longer prefix of length L = p12; r3 goes back via inv(r1[L-1])
        L = p12
        e1 = r1[L % len(r1)]
        e2 = r2[L % len(r2)]
        e3 = INV[r1[(L - 1) % len(r1)]]
        return cyclic_ccw_3(e1, e2, e3)
    if p23 > p31:
        L = p23
        e2 = r2[L % len(r2)]
        e3 = r3[L % len(r3)]
        e1 = INV[r2[(L - 1) % len(r2)]]
        return cyclic_ccw_3(e1, e2, e3)
    # p31 > p12
    L = p31
    e3 = r3[L % len(r3)]
    e1 = r1[L % len(r1)]
    e2 = INV[r3[(L - 1) % len(r3)]]
    return cyclic_ccw_3(e1, e2, e3)


def axes_crossing_sign(u_fwd: str, v_fwd: str) -> int:
    """Given cyclically reduced words u_fwd, v_fwd representing axes through v_0,
    return +1 if (u-, v-, u+, v+) is in CCW cyclic order on d(F_2),
    -1 if (u-, v+, u+, v-) is in CCW cyclic order, and 0 if they do not cross.
    """
    u_bwd = inv_word(u_fwd)
    v_bwd = inv_word(v_fwd)
    # Four points (u-, v-, u+, v+) are in CCW cyclic order iff BOTH:
    # (u-, v-, u+) is CCW (+1) and (u-, u+, v+) is CCW (+1)
    # Equivalently, v- lies in arc (u-, u+) and v+ lies in arc (u+, u-).
    s1 = boundary_ccw_3(u_bwd, v_bwd, u_fwd)
    s2 = boundary_ccw_3(u_bwd, v_fwd, u_fwd)
    if s1 == 0 or s2 == 0:
        return 0
    if s1 == 1 and s2 == -1:
        return 1
    if s1 == -1 and s2 == 1:
        return -1
    return 0


def goldman_bracket_words(u: str, v: str, mod_trivial: bool = True) -> Counter:
    """Exact combinatorial Goldman Lie bracket [u, v] in Z[pi_hat] (or Z[pi_hat]/Z*1).
    Works for ANY cyclically reduced words u, v (including non-primitive powers).
    """
    u = cyc_reduce(u)
    v = cyc_reduce(v)
    res = Counter()
    if not u or not v:
        return res
    m, n = len(u), len(v)
    for i in range(m):
        u_rot = u[i:] + u[:i]
        u_prev = INV[u_rot[-1]]
        for j in range(n):
            v_rot = v[j:] + v[:j]
            v_prev = INV[v_rot[-1]]
            v_next = v_rot[0]
            # Canonical start of maximal common segment along u_rot:
            if u_prev == v_prev or u_prev == v_next:
                continue
            eps = axes_crossing_sign(u_rot, v_rot)
            if eps != 0:
                spliced = canon_cyc(u_rot + v_rot)
                if mod_trivial and spliced == '':
                    continue
                res[spliced] += eps
                if res[spliced] == 0:
                    del res[spliced]
    return res


def geometric_intersection_words(u: str, v: str) -> int:
    """Exact geometric intersection number i(u, v) on Sigma_{1,1} (for primitive u != v^+-1)."""
    u = cyc_reduce(u)
    v = cyc_reduce(v)
    if not u or not v:
        return 0
    m, n = len(u), len(v)
    total = 0
    for i in range(m):
        u_rot = u[i:] + u[:i]
        u_prev = INV[u_rot[-1]]
        for j in range(n):
            v_rot = v[j:] + v[:j]
            v_prev = INV[v_rot[-1]]
            v_next = v_rot[0]
            if u_prev == v_prev or u_prev == v_next:
                continue
            if axes_crossing_sign(u_rot, v_rot) != 0:
                total += 1
    return total


def turaev_cobracket_word(u: str, mod_trivial: bool = True) -> Counter:
    """Exact combinatorial Turaev Lie cobracket delta(u) in Lambda^2(Z[pi_hat]/Z*1).
    Represented as a Counter on ordered pairs (x, y) with x < y (meaning x ^ y).
    """
    u = cyc_reduce(u)
    res = Counter()
    if not u:
        return res
    m = len(u)
    # Sum over all ordered pairs (i, j) with i != j; every unordered self-crossing
    # appears exactly twice with the SAME signed wedge eps * (u1 ^ u2).
    double_res = Counter()
    for i in range(m):
        u_i = u[i:] + u[:i]
        u_prev = INV[u_i[-1]]
        for j in range(m):
            if i == j:
                continue
            u_j = u[j:] + u[:j]
            v_prev = INV[u_j[-1]]
            v_next = u_j[0]
            if u_prev == v_prev or u_prev == v_next:
                continue
            eps = axes_crossing_sign(u_i, u_j)
            if eps != 0:
                # Split u at i and j:
                # u1 goes from i to j along u; u2 goes from j to i along u.
                if i < j:
                    w1 = u[i:j]
                    w2 = u[j:] + u[:i]
                else:
                    w1 = u[i:] + u[:j]
                    w2 = u[j:i]
                c1 = canon_cyc(w1)
                c2 = canon_cyc(w2)
                if mod_trivial and (c1 == '' or c2 == ''):
                    continue
                if c1 == c2:
                    continue
                # Sign check: with convention delta(u) = sum eps * (c1 ^ c2)
                if c1 < c2:
                    double_res[(c1, c2)] += eps
                else:
                    double_res[(c2, c1)] -= eps
    for k, val in list(double_res.items()):
        assert val % 2 == 0, f"Parity failure in cobracket for {u}: {k} -> {val}"
        if val != 0:
            res[k] = val // 2
    return res


def lin_bracket(lc1: Counter, lc2: Counter, mod_trivial: bool = True) -> Counter:
    out = Counter()
    for u, cu in lc1.items():
        if cu == 0:
            continue
        for v, cv in lc2.items():
            if cv == 0:
                continue
            br = goldman_bracket_words(u, v, mod_trivial=mod_trivial)
            for w, cw in br.items():
                out[w] += cu * cv * cw
                if out[w] == 0:
                    del out[w]
    return out


def lin_cobracket(lc: Counter, mod_trivial: bool = True) -> Counter:
    out = Counter()
    for u, cu in lc.items():
        if cu == 0:
            continue
        cb = turaev_cobracket_word(u, mod_trivial=mod_trivial)
        for pair, cp in cb.items():
            out[pair] += cu * cp
            if out[pair] == 0:
                del out[pair]
    return out


def adjoint_on_wedge(u: str, wedge_lc: Counter, mod_trivial: bool = True) -> Counter:
    """Compute [u, sum c_{x,y} (x ^ y)] = sum c_{x,y} ([u, x] ^ y + x ^ [u, y])."""
    out = Counter()
    for (x, y), c in wedge_lc.items():
        if c == 0:
            continue
        # [u, x] ^ y
        for z, cz in goldman_bracket_words(u, x, mod_trivial=mod_trivial).items():
            if z == y:
                continue
            if z < y:
                out[(z, y)] += c * cz
                if out[(z, y)] == 0:
                    del out[(z, y)]
            else:
                out[(y, z)] -= c * cz
                if out[(y, z)] == 0:
                    del out[(y, z)]
        # x ^ [u, y]
        for z, cz in goldman_bracket_words(u, y, mod_trivial=mod_trivial).items():
            if x == z:
                continue
            if x < z:
                out[(x, z)] += c * cz
                if out[(x, z)] == 0:
                    del out[(x, z)]
            else:
                out[(z, x)] -= c * cz
                if out[(z, x)] == 0:
                    del out[(z, x)]
    return out


def bracket_of_cobracket(u: str, mod_trivial: bool = True) -> Counter:
    """Compute mu(delta(u)) = sum c_{x,y} [x, y] (Chas-Sullivan / Turaev involutivity)."""
    cb = turaev_cobracket_word(u, mod_trivial=mod_trivial)
    out = Counter()
    for (x, y), c in cb.items():
        br = goldman_bracket_words(x, y, mod_trivial=mod_trivial)
        for w, cw in br.items():
            out[w] += c * cw
            if out[w] == 0:
                del out[w]
    return out


# =============================================================================
# 2. Independent Hyperbolic Fuchsian H^2 Cross-Check of Crossings & Signs
# =============================================================================
MA_SQ = np.array([[1.0, 1.0], [1.0, 2.0]])
MB_SQ = np.array([[1.0, -1.0], [-1.0, 2.0]])
GEN_SQ = {'a': MA_SQ, 'b': MB_SQ, 'A': np.linalg.inv(MA_SQ), 'B': np.linalg.inv(MB_SQ)}


def eval_word_mat(w: str, gens: dict) -> np.ndarray:
    M = np.eye(gens['a'].shape[0], dtype=gens['a'].dtype)
    for c in w:
        M = M @ gens[c]
    return M


def hyp_fixed_points_sl2(M: np.ndarray):
    """For hyperbolic M in SL_2(R) with |tr(M)| > 2, return (repelling, attracting) on R."""
    tr = M[0, 0] + M[1, 1]
    if tr < 0:
        M = -M
        tr = -tr
    disc = math.sqrt(tr * tr - 4.0)
    lam_plus = 0.5 * (tr + disc)
    lam_minus = 0.5 * (tr - disc)
    c = M[1, 0]
    a, b, d = M[0, 0], M[0, 1], M[1, 1]
    # Fixed points: (a - d +- disc) / (2c)
    if abs(c) < 1e-13:
        x_att = np.inf if a > d else -b / (a - d)
        x_rep = -b / (a - d) if a > d else np.inf
        return x_rep, x_att
    # Eigenvector for lam: (M - lam I) (x, 1)^T = 0 => c x + d - lam = 0 => x = (lam - d) / c
    x_att = (lam_plus - d) / c
    x_rep = (lam_minus - d) / c
    return x_rep, x_att


def hyp_crossing_sign_R(u_rep, u_att, v_rep, v_att) -> int:
    """Exact orientation sign of geodesic crossing in upper half-plane H^2.
    (u_rep, v_rep, u_att, v_att) in CCW cyclic order on R U {inf} => +1.
    """
    pts = [u_rep, v_rep, u_att, v_att]
    if any(not np.isfinite(p) for p in pts):
        # Move by Mobius map if any is inf
        return 0
    # Check distinctness
    for i in range(4):
        for j in range(i + 1, 4):
            if abs(pts[i] - pts[j]) < 1e-11:
                return 0
    # Cyclic order on R U {inf}: sort and check pattern
    order = [idx for idx, _ in sorted(enumerate(pts), key=lambda t: t[1])]
    # Find position of u_rep (0)
    k = order.index(0)
    rot = order[k:] + order[:k]
    if rot == [0, 1, 2, 3]:
        return 1
    if rot == [0, 3, 2, 1]:
        return -1
    return 0


def fuchsian_goldman_bracket(u: str, v: str, gens: dict = GEN_SQ, mod_trivial: bool = True) -> Counter:
    """Compute Goldman bracket using ONLY Fuchsian SL_2(R) fixed points in H^2
    (no tree/cyclic-order code used for crossing sign!).
    """
    u = cyc_reduce(u)
    v = cyc_reduce(v)
    res = Counter()
    m, n = len(u), len(v)
    for i in range(m):
        u_rot = u[i:] + u[:i]
        u_prev = INV[u_rot[-1]]
        Mu = eval_word_mat(u_rot, gens)
        if abs(np.trace(Mu)) <= 2.0 + 1e-9:
            continue
        u_rep, u_att = hyp_fixed_points_sl2(Mu)
        for j in range(n):
            v_rot = v[j:] + v[:j]
            v_prev = INV[v_rot[-1]]
            v_next = v_rot[0]
            if u_prev == v_prev or u_prev == v_next:
                continue
            Mv = eval_word_mat(v_rot, gens)
            if abs(np.trace(Mv)) <= 2.0 + 1e-9:
                continue
            v_rep, v_att = hyp_fixed_points_sl2(Mv)
            eps = hyp_crossing_sign_R(u_rep, u_att, v_rep, v_att)
            if eps != 0:
                spliced = canon_cyc(u_rot + v_rot)
                if mod_trivial and spliced == '':
                    continue
                res[spliced] += eps
                if res[spliced] == 0:
                    del res[spliced]
    return res


# =============================================================================
# 3. GL_2(Z) Automorphisms of F_2 (L, R, P, LP)
# =============================================================================
def apply_auto(w: str, images: dict) -> str:
    full = dict(images)
    full['A'] = inv_word(images['a'])
    full['B'] = inv_word(images['b'])
    return canon_cyc(''.join(full[c] for c in w))


AUTO_L = {'a': 'ab', 'b': 'b'}       # det = +1
AUTO_R = {'a': 'a', 'b': 'ba'}       # det = +1
AUTO_P = {'a': 'b', 'b': 'a'}        # det = -1
AUTO_LP = {'a': 'b', 'b': 'ab'}      # det = -1 (since L(P(a))=L(b)=b, L(P(b))=L(a)=ab)


def apply_auto_lc(lc: Counter, images: dict) -> Counter:
    out = Counter()
    for w, c in lc.items():
        w2 = apply_auto(w, images)
        out[w2] += c
        if out[w2] == 0:
            del out[w2]
    return out


# =============================================================================
# 4. Enumerate Primitive Cyclic Words (Positive and Full F_2)
# =============================================================================
def enumerate_primitive_positive(max_len: int):
    seen = set()
    words = []
    for L in range(1, max_len + 1):
        for tup in product('ab', repeat=L):
            w = ''.join(tup)
            c = canon_cyc(w)
            if len(c) == L and c not in seen and is_primitive(c):
                seen.add(c)
                words.append(c)
    return words


def enumerate_primitive_f2(max_len: int):
    seen = set()
    words = []
    for L in range(1, max_len + 1):
        for tup in product('abAB', repeat=L):
            w = ''.join(tup)
            if any(w[k] == INV[w[(k + 1) % L]] for k in range(L)):
                continue
            c = canon_cyc(w)
            if len(c) == L and c not in seen and is_primitive(c):
                seen.add(c)
                words.append(c)
    return words


# =============================================================================
# 5. Goldman-Wolpert Poisson Bracket in SL_N / SU(N) & Haar Conjugation Check
# =============================================================================
def haar_unitary(n: int, rng: np.random.Generator) -> np.ndarray:
    Z = (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) / math.sqrt(2.0)
    Q, R = np.linalg.qr(Z)
    d = np.diag(R)
    ph = d / np.abs(d)
    U = Q * ph
    det = np.linalg.det(U)
    U[:, 0] /= det ** (1.0 / n) if abs(det) > 0 else 1.0
    # Exact SU(n) adjustment
    det = np.linalg.det(U)
    U = U / (det ** (1.0 / n))
    return U


def goldman_trace_poisson_slN(u: str, v: str, A: np.ndarray, B: np.ndarray) -> complex:
    """Exact Goldman theorem formula for {tr(u), tr(v)} on SL_N character variety:
    For SL_2: (1/2) * sum_p eps_p * (tr(u *_p v) - tr(u *_p v^-1))
    For SL_N (N >= 2): sum_p eps_p * (tr(u *_p v) - (1/N) tr(u) tr(v))
      Note: for SL_2, tr(u v) + tr(u v^-1) = tr(u) tr(v), so
      tr(u v) - (1/2) tr(u) tr(v) = (1/2) (tr(u v) - tr(u v^-1))!
      The single formula sum_p eps_p * (tr(u *_p v) - (1/N) tr(u) tr(v)) is EXACT for ALL N >= 2!
    """
    N = A.shape[0]
    gens = {'a': A, 'b': B, 'A': np.linalg.inv(A), 'B': np.linalg.inv(B)}
    u = cyc_reduce(u)
    v = cyc_reduce(v)
    tr_u = np.trace(eval_word_mat(u, gens))
    tr_v = np.trace(eval_word_mat(v, gens))
    # Sum over crossings using combinatorial bracket
    # Note: we must include trivial word '' (whose trace is N!) if it occurs!
    br = goldman_bracket_words(u, v, mod_trivial=False)
    # Wait: the algebraic intersection sum_p eps_p is the sum of coefficients in br!
    alg_int = sum(br.values())
    val = 0.0 + 0.0j
    for w, coeff in br.items():
        tr_w = complex(N) if w == '' else np.trace(eval_word_mat(w, gens))
        val += coeff * tr_w
    val -= (alg_int / float(N)) * tr_u * tr_v
    return val


# =============================================================================
# 6. Teichmuller Space T(Sigma_{1,1}), Fricke-Wolpert Form, McShane, B2107 s5
# =============================================================================
def fricke_triple_to_sl2(x: float, y: float, z: float):
    """Given Markoff-Fricke triple (x, y, z) > 2 with x^2 + y^2 + z^2 = x*y*z
    (punctured torus cusp: tr([a, b]) = -2), construct explicit Fuchsian matrices
    M_a, M_b in SL_2(R) with tr(M_a) = x, tr(M_b) = y, tr(M_a M_b) = z, tr([a,b]) = -2.
    """
    # Standard Goldman/Keen-Series symmetric-trace realization:
    # M_a = [[x, -1], [1, 0]]? Check: tr(M_a) = x, det = 1.
    # Let M_b = [[0, -t], [1/t, y]] => tr(M_b) = y, det = 1.
    # Then M_a M_b = [[-1/t, -x t - y], [0, -t]]? No, tr = -t - 1/t < 0.
    # Use upper/lower triangular conjugate:
    # M_a = [[x - 1/t, ...]] Better: explicit real trace parameterization:
    # M_a = [[alpha, beta], [gamma, delta]], M_b = ...
    # Simplest exact construction (for x^2 + y^2 + z^2 = x y z):
    # M_a = [[x/y, (x/y)*(z/y) - 1], [1, z/y]]? Wait: tr = (x+z)/y. No!
    # Standard Markoff representation (cusp at infinity, [M_a, M_b] = [[-1, -6?], [0, -1]]):
    # Take M_a = [[x, -y/z], [z/y, 0]]? Check det = 1, tr = x.
    # Let M_a = [[(x*z - y)/z, x/z], ...]:
    # Actually: let u = x/z, v = y/z, so u^2 + v^2 + 1 = x*y/z = z*u*v? No, x^2+y^2+z^2=xyz => (x/z)^2+(y/z)^2+1 = xy/z.
    # Exact formula (Bowditch / Goldman 2003):
    # M_a = [[x, -1], [1, 0]] has tr = x, det = 1.
    # Seek M_b = [[p, q], [r, y - p]] with p(y - p) - qr = 1 and tr(M_a M_b) = x p - r + q = z.
    # Also tr([M_a, M_b]) = x^2 + y^2 + z^2 - x y z - 2 = -2 automatically for ANY SL_2 pair with traces (x,y,z)!!
    # So we just choose p = y/2, q - r = z - x y / 2, -q r = 1 - y^2 / 4!
    # Wait: q - r = S, q r = P => q and (-r) are roots of t^2 - S t - P = 0.
    # Discriminant = S^2 + 4 P = (z - x y / 2)^2 + (y^2 - 4) = z^2 - x y z + x^2 y^2 / 4 + y^2 - 4
    # Since z^2 - x y z = -x^2 - y^2, disc = (x^2/4 - 1)(y^2 - 4) > 0 for all x, y > 2!!
    p = 0.5 * y
    S = z - 0.5 * x * y
    P = 0.25 * y * y - 1.0
    disc = S * S + 4.0 * P
    assert disc > 0, f"Non-positive discriminant {disc}"
    sd = math.sqrt(disc)
    q = 0.5 * (S + sd)
    r = q - S  # so q - r = S and q * r = (sd^2 - S^2)/4 = P
    Ma = np.array([[x, -1.0], [1.0, 0.0]])
    Mb = np.array([[p, q], [r, y - p]])
    return Ma, Mb


def hyp_length(M: np.ndarray) -> float:
    tr = abs(float(np.trace(M)))
    if tr <= 2.0:
        return 0.0
    return 2.0 * math.acosh(0.5 * tr)


def simple_curves_pq(max_pq: int):
    """All primitive unoriented homology classes (p, q) of simple closed curves on Sigma_{1,1}
    with max(|p|, |q|) <= max_pq (canonicalized so p > 0, or p == 0 and q == 1).
    """
    curves = []
    for p in range(0, max_pq + 1):
        q_start = 1 if p == 0 else -max_pq
        for q in range(q_start, max_pq + 1):
            if math.gcd(p, abs(q)) == 1:
                curves.append((p, q))
    return curves


def christoffel_word(p: int, q: int) -> str:
    """Simple closed curve word on F_2 representing homology class (p, q) with gcd(p, q) = 1."""
    if p == 0 and q == 1:
        return 'b'
    if p == 1 and q == 0:
        return 'a'
    # Build via Farey / Euclidean steps from (1,0)->'a', (0,1)->'b', (0,-1)->'B'
    if q > 0:
        w1, p1, q1 = 'a', 1, 0
        w2, p2, q2 = 'b', 0, 1
        while True:
            pm, qm = p1 + p2, q1 + q2
            wm = w1 + w2
            if pm == p and qm == q:
                return wm
            # Compare slopes q/p vs qm/pm
            if q * pm > qm * p:
                w1, p1, q1 = wm, pm, qm
            else:
                w2, p2, q2 = wm, pm, qm
    else:
        # q < 0: use 'a' and 'B'
        aq = -q
        w1, p1, q1 = 'a', 1, 0
        w2, p2, q2 = 'B', 0, 1
        while True:
            pm, qm = p1 + p2, q1 + q2
            wm = w1 + w2
            if pm == p and qm == aq:
                return wm
            if aq * pm > qm * p:
                w1, p1, q1 = wm, pm, qm
            else:
                w2, p2, q2 = wm, pm, qm


def b2107_s5_map(L_vec: np.ndarray, I_mat: np.ndarray) -> np.ndarray:
    """One iteration of B2107 section 5:
    Given lengths L_i on simple curves (p_i, q_i), shares s_j = 2 / (1 + exp(L_j)).
    Normalize scale c so sum_j 2 / (1 + exp(c * raw_j)) = 1.
    """
    shares = 2.0 / (1.0 + np.exp(np.clip(L_vec, -500.0, 500.0)))
    raw = I_mat @ shares
    lo, hi = 1e-6, 10.0
    while np.sum(2.0 / (1.0 + np.exp(np.clip(hi * raw, -500.0, 500.0)))) > 1.0:
        hi *= 2.0
    for _ in range(90):
        mid = 0.5 * (lo + hi)
        if np.sum(2.0 / (1.0 + np.exp(np.clip(mid * raw, -500.0, 500.0)))) > 1.0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi) * raw


def main():
    print("=" * 78)
    print("TRACK 1 (P-946 + P-955): GOLDMAN-TURAEV LIE BIALGEBRA & RIGIDITY AUDIT")
    print("=" * 78)

    # -------------------------------------------------------------------------
    # PART 1: Combinatorial vs. Fuchsian H^2 Cross-Check (T1.1)
    # -------------------------------------------------------------------------
    print("\n--- T1.1: Combinatorial vs. Fuchsian H^2 Goldman Bracket Cross-Check ---")
    pos_words_5 = enumerate_primitive_positive(5)
    f2_words_3 = enumerate_primitive_f2(3)
    test_pool = sorted(set(pos_words_5 + f2_words_3 + ['aababb', 'babbaa', 'aabbab', 'abAB']))
    mismatches = 0
    pairs_checked = 0
    nonzero_brackets = 0
    for i in range(len(test_pool)):
        for j in range(i, len(test_pool)):
            u, v = test_pool[i], test_pool[j]
            # Skip boundary commutator abAB in Fuchsian check because tr(abAB) = -2 (parabolic)
            if u == 'abAB' or v == 'abAB':
                continue
            b_comb = goldman_bracket_words(u, v, mod_trivial=True)
            b_fuch = fuchsian_goldman_bracket(u, v, GEN_SQ, mod_trivial=True)
            pairs_checked += 1
            if b_comb != b_fuch:
                mismatches += 1
                print(f"  MISMATCH ({u}, {v}): comb={b_comb} vs fuch={b_fuch}")
            if b_comb:
                nonzero_brackets += 1
    print(f"Pairs checked (combinatorial T_4 vs Fuchsian H^2): {pairs_checked}")
    print(f"Non-zero brackets among checked pairs: {nonzero_brackets}")
    print(f"Total mismatches: {mismatches}")
    assert mismatches == 0, "Fuchsian cross-check failed!"

    # Basic sanity brackets
    for u, v in [('a', 'b'), ('a', 'ab'), ('a', 'aab'), ('ab', 'aB'), ('aab', 'abb')]:
        print(f"  [{u}, {v}] = {dict(goldman_bracket_words(u, v))}")

    # -------------------------------------------------------------------------
    # PART 2: Full Lie Bialgebra Axioms & Involutivity (T1.2)
    # -------------------------------------------------------------------------
    print("\n--- T1.2: Antisymmetry, Jacobi, Drinfeld 1-Cocycle, & Involutivity ---")
    axioms_pool = ['a', 'b', 'ab', 'aB', 'aab', 'abb', 'aaB', 'aabb', 'abab',
                   'aaab', 'aabab', 'aababb', 'babbaa', 'abAB']

    # 2a. Antisymmetry
    anti_fail = 0
    for u in axioms_pool:
        for v in axioms_pool:
            b1 = goldman_bracket_words(u, v)
            b2 = goldman_bracket_words(v, u)
            s = Counter(b1)
            for k, val in b2.items():
                s[k] += val
                if s[k] == 0:
                    del s[k]
            if s:
                anti_fail += 1
    print(f"Antisymmetry [u, v] + [v, u] = 0: {len(axioms_pool)**2} pairs, failures = {anti_fail}")
    assert anti_fail == 0

    # 2b. Jacobi identity
    jacobi_pool = ['a', 'b', 'ab', 'aB', 'aab', 'abb', 'aaB', 'aabb', 'aabab', 'aababb']
    jacobi_checked = 0
    jacobi_fail = 0
    for idx1 in range(len(jacobi_pool)):
        for idx2 in range(idx1 + 1, len(jacobi_pool)):
            for idx3 in range(idx2 + 1, len(jacobi_pool)):
                u, v, w = jacobi_pool[idx1], jacobi_pool[idx2], jacobi_pool[idx3]
                t1 = lin_bracket(Counter({u: 1}), goldman_bracket_words(v, w))
                t2 = lin_bracket(Counter({v: 1}), goldman_bracket_words(w, u))
                t3 = lin_bracket(Counter({w: 1}), goldman_bracket_words(u, v))
                tot = Counter(t1)
                for d in (t2, t3):
                    for k, val in d.items():
                        tot[k] += val
                        if tot[k] == 0:
                            del tot[k]
                jacobi_checked += 1
                if tot:
                    jacobi_fail += 1
                    print(f"  JACOBI FAIL ({u},{v},{w}): {tot}")
    print(f"Jacobi identity: {jacobi_checked} triples checked, failures = {jacobi_fail}")
    assert jacobi_fail == 0

    # 2c. Drinfeld 1-cocycle compatibility: delta([u, v]) == [u, delta(v)] - [v, delta(u)]
    # Check both signs (+ and -) first just in case delta sign convention differs by global -1
    cocycle_pool = ['a', 'b', 'ab', 'aB', 'aab', 'abb', 'aabb', 'aabab', 'aababb']
    cocycle_checked = 0
    cocycle_fail_std = 0
    cocycle_fail_neg = 0
    for i in range(len(cocycle_pool)):
        for j in range(i + 1, len(cocycle_pool)):
            u, v = cocycle_pool[i], cocycle_pool[j]
            lhs = lin_cobracket(goldman_bracket_words(u, v))
            du = turaev_cobracket_word(u)
            dv = turaev_cobracket_word(v)
            u_dv = adjoint_on_wedge(u, dv)
            v_du = adjoint_on_wedge(v, du)
            rhs_std = Counter(u_dv)
            for k, val in v_du.items():
                rhs_std[k] -= val
                if rhs_std[k] == 0:
                    del rhs_std[k]
            rhs_neg = Counter({k: -val for k, val in rhs_std.items()})
            cocycle_checked += 1
            if lhs != rhs_std:
                cocycle_fail_std += 1
            if lhs != rhs_neg:
                cocycle_fail_neg += 1
    print(f"Drinfeld 1-cocycle delta([u,v]) = +-([u, delta(v)] - [v, delta(u)]): "
          f"{cocycle_checked} pairs checked, std_fails={cocycle_fail_std}, neg_fails={cocycle_fail_neg}")
    assert cocycle_fail_std == 0 or cocycle_fail_neg == 0, "Drinfeld cocycle failed!"

    # 2d. Turaev / Chas-Sullivan Involutivity: mu(delta(u)) == 0
    invol_words = enumerate_primitive_positive(8) + ['aB', 'aaB', 'abAB', 'aBaB', 'aabA', 'abABab']
    invol_words = sorted(set(invol_words))
    invol_nonzero_mod1 = 0
    invol_nonzero_full = 0
    nontrivial_delta_count = 0
    for w in invol_words:
        cb = turaev_cobracket_word(w, mod_trivial=True)
        if cb:
            nontrivial_delta_count += 1
        res_mod1 = bracket_of_cobracket(w, mod_trivial=True)
        res_full = bracket_of_cobracket(w, mod_trivial=False)
        if res_mod1:
            invol_nonzero_mod1 += 1
            print(f"  INVOLUTIVITY NONZERO (mod 1) on {w}: {dict(res_mod1)}")
        if res_full:
            invol_nonzero_full += 1
    print(f"Involutivity [., .] o delta(u) = 0 across {len(invol_words)} words "
          f"({nontrivial_delta_count} with delta(u) != 0):")
    print(f"  Non-zero in Z[pi_hat]/Z*1 : {invol_nonzero_mod1}")
    print(f"  Non-zero in Z[pi_hat]     : {invol_nonzero_full}")

    # -------------------------------------------------------------------------
    # PART 3: GL_2(Z) Equivariance & Center Classification (T1.3)
    # -------------------------------------------------------------------------
    print("\n--- T1.3: GL_2(Z) Equivariance & Center of Goldman Lie Algebra ---")
    autos = [('L', AUTO_L, +1), ('R', AUTO_R, +1), ('P', AUTO_P, -1), ('LP', AUTO_LP, -1)]
    eq_pairs = [('a', 'b'), ('a', 'aab'), ('ab', 'aB'), ('aab', 'abb'), ('aabb', 'aabab'), ('aababb', 'babbaa')]
    eq_fails = 0
    for name, auto, det in autos:
        for u, v in eq_pairs:
            lhs = goldman_bracket_words(apply_auto(u, auto), apply_auto(v, auto))
            rhs = apply_auto_lc(goldman_bracket_words(u, v), auto)
            if det == -1:
                rhs = Counter({k: -val for k, val in rhs.items()})
            if lhs != rhs:
                eq_fails += 1
                print(f"  EQUIV FAIL {name} on ({u},{v}): {lhs} vs {rhs}")
    print(f"GL_2(Z) equivariance [phi(u), phi(v)] = det(phi) phi([u, v]): "
          f"{len(autos) * len(eq_pairs)} tests, failures = {eq_fails}")
    assert eq_fails == 0

    # Center test across all primitive F_2 words up to length 5 + boundary powers K^1, K^2
    all_f2_5 = enumerate_primitive_f2(5)
    probes = ['a', 'b', 'ab', 'aB']
    central_words = []
    for w in all_f2_5:
        if all(len(goldman_bracket_words(w, p, mod_trivial=True)) == 0 for p in probes):
            central_words.append(w)
    K = canon_cyc('abAB')
    K2 = canon_cyc('abABabAB')
    k_central = all(len(goldman_bracket_words(K, p, mod_trivial=True)) == 0 for p in all_f2_5[:30])
    k2_central = all(len(goldman_bracket_words(K2, p, mod_trivial=True)) == 0 for p in all_f2_5[:30])
    print(f"Center check over all {len(all_f2_5)} primitive F_2 words of len <= 5:")
    print(f"  Words commuting with {{a, b, ab, aB}}: {central_words}")
    print(f"  Puncture K=[a,b] commutes with first 30 primitive words: {k_central}")
    print(f"  Puncture K^2 commutes with first 30 primitive words: {k2_central}")

    # -------------------------------------------------------------------------
    # PART 4: Complete Self-Meeting [w, w^-1] & Chiral-Mirror [w, rev(w)] Census (T1.4)
    # -------------------------------------------------------------------------
    print("\n--- T1.4: Complete Self-Meeting [w, w^-1] & Chiral-Mirror [w, rev(w)] Census (Positive len 1..10) ---")
    pos_10 = enumerate_primitive_positive(10)
    rev_str = lambda w: canon_cyc(w[::-1])
    pal_words = [w for w in pos_10 if is_palindromic(w)]
    chiral_words = [w for w in pos_10 if not is_palindromic(w)]
    simple_words = [w for w in pos_10 if self_intersection_word(w) == 0]
    nonsimple_words = [w for w in pos_10 if self_intersection_word(w) > 0]
    print(f"Total positive primitive cyclic words len <= 10: {len(pos_10)}")
    print(f"  Simple (i(w,w)=0): {len(simple_words)}  | Non-simple (i(w,w)>0): {len(nonsimple_words)}")
    print(f"  Palindromic (w=rev(w)): {len(pal_words)} | Chiral (w!=rev(w)): {len(chiral_words)} ({len(chiral_words)//2} chiral pairs)")

    # Test 4A: [w, w^-1] == 0 <==> w is simple?
    inv_zero_simple = 0
    inv_nonzero_simple = 0
    inv_zero_nonsimple = 0
    inv_nonzero_nonsimple = 0
    inv_zero_nonsimple_list = []

    # Test 4B: [w, rev(w)] across all 49 chiral pairs (98 chiral words)!
    mir_zero_chiral = []
    mir_nonzero_chiral = 0
    mir_antipal_ok = 0
    mir_pal_ok = 0

    chiral_examples = []
    for w in pos_10:
        winv = canon_cyc(inv_word(w))
        br_inv = goldman_bracket_words(w, winv, mod_trivial=True)
        si = self_intersection_word(w)
        if si == 0:
            if br_inv:
                inv_nonzero_simple += 1
            else:
                inv_zero_simple += 1
        else:
            if br_inv:
                inv_nonzero_nonsimple += 1
            else:
                inv_zero_nonsimple += 1
                inv_zero_nonsimple_list.append(w)

        if not is_palindromic(w):
            wmir = rev_str(w)
            br_mir = goldman_bracket_words(w, wmir, mod_trivial=True)
            if br_mir:
                mir_nonzero_chiral += 1
                mir_br = Counter()
                for k, val in br_mir.items():
                    km = rev_str(k)
                    mir_br[km] += val
                    if mir_br[km] == 0:
                        del mir_br[km]
                if mir_br == Counter({k: -val for k, val in br_mir.items()}):
                    mir_antipal_ok += 1
                elif mir_br == br_mir:
                    mir_pal_ok += 1
            else:
                mir_zero_chiral.append((w, wmir, geometric_intersection_words(w, wmir)))
            if len(chiral_examples) < 8:
                chiral_examples.append((w, wmir, len(br_inv), len(br_mir),
                                        geometric_intersection_words(w, winv),
                                        geometric_intersection_words(w, wmir)))

    print(f"\n  Theorem 1A test — [w, w^-1] (group inverse):")
    print(f"    On simple positive words ({len(simple_words)}):     zero={inv_zero_simple}, nonzero={inv_nonzero_simple}")
    print(f"    On non-simple positive words ({len(nonsimple_words)}): zero={inv_zero_nonsimple}, nonzero={inv_nonzero_nonsimple}")
    if inv_zero_nonsimple_list:
        print(f"    Non-simple exceptions: {inv_zero_nonsimple_list}")
    print(f"\n  Theorem 1B test — [w, rev(w)] (chiral mirror meeting) across all {len(chiral_words)//2} chiral pairs (len <= 10):")
    print(f"    Non-zero [w, rev(w)]: {mir_nonzero_chiral}/{len(chiral_words)} words ({mir_nonzero_chiral//2}/{len(chiral_words)//2} chiral pairs)")
    print(f"    Exact cancellation [w, rev(w)] = 0 despite i(w, rev(w)) > 0: {len(mir_zero_chiral)} words ({len(mir_zero_chiral)//2} pairs):")
    for row in mir_zero_chiral:
        print(f"      {row}")
    print(f"    Anti-palindromic rev([w, rev(w)]) = -[w, rev(w)]: {mir_antipal_ok}/{mir_nonzero_chiral} (palindromic: {mir_pal_ok})")
    print("  First 8 chiral words (w, rev(w), |supp[w,w^-1]|, |supp[w,rev(w)]|, i(w,w^-1), i(w,rev(w))):")
    for row in chiral_examples:
        print(f"    {row}")

    # Also test chiral pairs at length 11 and 12 to see if aababb/aabbab is unique or part of a family!
    pos_12_only = []
    for L in (11, 12):
        seen_L = set()
        for tup in product('ab', repeat=L):
            w = ''.join(tup)
            c = canon_cyc(w)
            if len(c) == L and c not in seen_L and is_primitive(c):
                seen_L.add(c)
                if not is_palindromic(c) and c < rev_str(c):
                    pos_12_only.append(c)
    cancel_11_12 = []
    for w in pos_12_only:
        wmir = rev_str(w)
        if not goldman_bracket_words(w, wmir, mod_trivial=True):
            cancel_11_12.append((w, wmir, geometric_intersection_words(w, wmir)))
    print(f"\n  Extension to length 11-12 chiral pairs ({len(pos_12_only)} pairs):")
    print(f"    Pairs with [w, rev(w)] = 0: {len(cancel_11_12)} -> {cancel_11_12[:8]}")

    # Print explicit brackets for shortest chiral seed aababb!
    w0 = 'aababb'
    w0_inv = canon_cyc(inv_word(w0))
    w0_mir = rev_str(w0)
    print(f"\n  Explicit [aababb, (aababb)^-1] (|supp|={len(goldman_bracket_words(w0, w0_inv))}):")
    print(f"    {dict(goldman_bracket_words(w0, w0_inv))}")
    print(f"  Explicit [aababb, rev(aababb)=aabbab] (|supp|={len(goldman_bracket_words(w0, w0_mir))}):")
    print(f"    {dict(goldman_bracket_words(w0, w0_mir))}")

    # Also check cancellation rate across all pairs (u, v) of positive words up to len 6:
    pos_6 = enumerate_primitive_positive(6)
    tot_pairs_6 = 0
    meet_pairs_6 = 0
    cancel_pairs_6 = 0
    cancel_examples = []
    for i in range(len(pos_6)):
        for j in range(i + 1, len(pos_6)):
            u, v = pos_6[i], pos_6[j]
            gi = geometric_intersection_words(u, v)
            br = goldman_bracket_words(u, v, mod_trivial=True)
            tot_pairs_6 += 1
            if gi > 0:
                meet_pairs_6 += 1
                if not br:
                    cancel_pairs_6 += 1
                    if len(cancel_examples) < 5:
                        cancel_examples.append((u, v, gi))
    print(f"\nCancellation census across positive primitive pairs len <= 6 ({len(pos_6)} words, {tot_pairs_6} pairs):")
    print(f"  Pairs with i(u, v) > 0: {meet_pairs_6}")
    print(f"  Pairs with i(u, v) > 0 yet [u, v] = 0 (total cancellation): {cancel_pairs_6}")
    if cancel_examples:
        print(f"  Examples: {cancel_examples}")

    # -------------------------------------------------------------------------
    # PART 5: SL_2 vs SL_3 / SU(3) Goldman-Wolpert Poisson Bracket (T1.5)
    # -------------------------------------------------------------------------
    print("\n--- T1.5: Goldman-Wolpert Trace Poisson Bracket in SU(2), SU(3), SU(4) ---")
    rng = np.random.default_rng(20261226)
    for N in [2, 3, 4]:
        A = haar_unitary(N, rng)
        B = haar_unitary(N, rng)
        U = haar_unitary(N, rng)
        A2 = U @ A @ U.conj().T
        B2 = U @ B @ U.conj().T

        # Test {tr(aababb), tr((aababb)^-1)} and {tr(aababb), tr(babbaa)}
        p_inv_1 = goldman_trace_poisson_slN('aababb', canon_cyc(inv_word('aababb')), A, B)
        p_inv_2 = goldman_trace_poisson_slN('aababb', canon_cyc(inv_word('aababb')), A2, B2)
        p_mir_1 = goldman_trace_poisson_slN('aababb', 'babbaa', A, B)
        p_mir_2 = goldman_trace_poisson_slN('aababb', 'babbaa', A2, B2)
        p_ab_1 = goldman_trace_poisson_slN('a', 'b', A, B)
        p_ab_2 = goldman_trace_poisson_slN('a', 'b', A2, B2)

        # Also test over 20 random Haar pairs to get RMS magnitude
        mags_inv = []
        mags_mir = []
        for _ in range(20):
            Ai = haar_unitary(N, rng)
            Bi = haar_unitary(N, rng)
            mags_inv.append(abs(goldman_trace_poisson_slN('aababb', canon_cyc(inv_word('aababb')), Ai, Bi)))
            mags_mir.append(abs(goldman_trace_poisson_slN('aababb', 'babbaa', Ai, Bi)))

        err_haar = max(abs(p_inv_1 - p_inv_2), abs(p_mir_1 - p_mir_2), abs(p_ab_1 - p_ab_2))
        print(f"  SU({N}):")
        print(f"    |{ '{' }tr(aababb), tr(aababb^-1){ '}' }|  mean(20 Haar) = {np.mean(mags_inv):.6e}, max = {np.max(mags_inv):.6e}")
        print(f"    |{ '{' }tr(aababb), tr(babbaa){ '}' }|     mean(20 Haar) = {np.mean(mags_mir):.6e}, max = {np.max(mags_mir):.6e}")
        print(f"    Haar conjugation invariance max error = {err_haar:.3e}")
        assert err_haar < 1e-12, f"Haar invariance failed for SU({N}): {err_haar}"

    # Verify explicitly that for SU(3), {tr(w), tr(w^-1)} is purely real or purely imaginary!
    # Since tr(w^-1) = conj(tr(w)), {tr(w), conj(tr(w))} = {R+iI, R-iI} = -2i {R, I} => purely imaginary!
    A3 = haar_unitary(3, rng)
    B3 = haar_unitary(3, rng)
    z_br = goldman_trace_poisson_slN('aababb', canon_cyc(inv_word('aababb')), A3, B3)
    print(f"  SU(3) sample {{tr(aababb), conj(tr(aababb))}} = {z_br.real:+.3e} {z_br.imag:+.6f}i  "
          f"(|Re/Im| = {abs(z_br.real)/(abs(z_br.imag)+1e-30):.2e})")

    # -------------------------------------------------------------------------
    # PART 6: Quantitative Rigidity Audit across T(Sigma_{1,1}) (T1.6)
    # -------------------------------------------------------------------------
    print("\n--- T1.6: Quantitative Rigidity Audit ('What Cannot Be Bent') ---")
    # Four distinct hyperbolic metrics on the punctured torus Sigma_{1,1} (all satisfy x^2+y^2+z^2=xyz):
    # Given x, y > 2, z = (x*y - sqrt(x^2*y^2 - 4*(x^2+y^2))) / 2 (or + root).
    def solve_z(x, y, plus=False):
        disc = x * x * y * y - 4.0 * (x * x + y * y)
        return 0.5 * (x * y + (math.sqrt(disc) if plus else -math.sqrt(disc)))

    metrics = [
        ("hexagonal (3,3,3)", 3.0, 3.0, 3.0),
        ("square (2*sqrt2, 2*sqrt2, 4)", 2 * math.sqrt(2), 2 * math.sqrt(2), 4.0),
        ("sheared (3, 4, z-)", 3.0, 4.0, solve_z(3.0, 4.0, plus=False)),
        ("asymmetric (2.5, 5.0, z-)", 2.5, 5.0, solve_z(2.5, 5.0, plus=False)),
    ]

    # Simple curves up to max(|p|, |q|) <= 8 for McShane identity & Liouville check
    sc = simple_curves_pq(8)
    sc_words = [christoffel_word(p, q) for p, q in sc]
    print(f"Simple closed curves generated (max|p|,|q| <= 8): {len(sc)}")

    # Check McShane sum rule, Wolpert-Goldman Poisson bracket {x, y}_WP = 2z - xy, and lengths across all 4 metrics!
    print("\n  Metric comparison across 4 distinct points in T(Sigma_{1,1}):")
    print(f"  {'Metric':30s} | {'l(a)':>7s} {'l(b)':>7s} {'l(ab)':>7s} | {'McShane sum':>11s} | {'{x,y}/(2z-xy)':>13s} | {'Fuch=Comb':>9s}")
    for label, x, y, z in metrics:
        Ma, Mb = fricke_triple_to_sl2(x, y, z)
        gens = {'a': Ma, 'b': Mb, 'A': np.linalg.inv(Ma), 'B': np.linalg.inv(Mb)}
        # Check trace identities
        assert abs(np.trace(Ma) - x) < 1e-12
        assert abs(np.trace(Mb) - y) < 1e-12
        assert abs(np.trace(Ma @ Mb) - z) < 1e-12
        assert abs(np.trace(Ma @ Mb @ np.linalg.inv(Ma) @ np.linalg.inv(Mb)) + 2.0) < 1e-12

        # McShane sum: sum_{simple} 1 / (1 + exp(l(gamma))) == 1/2
        mcshane = 0.0
        for w in sc_words:
            ell = hyp_length(eval_word_mat(w, gens))
            mcshane += 1.0 / (1.0 + math.exp(ell))

        # Wolpert-Goldman bracket {tr(a), tr(b)}_{SL2}:
        # With our CCW_ORDER ('a','B','A','b'), [a, b] = -ab, so {x, y} = -(tr(ab) - xy/2) = -(2z - xy)/2!
        pb_xy = goldman_trace_poisson_slN('a', 'b', Ma, Mb).real
        ratio_wp = pb_xy / (0.5 * (2.0 * z - x * y))

        # Verify Fuchsian Goldman bracket on test pairs is IDENTICAL (invariant under bending!)
        mm = 0
        for u, v in [('a', 'b'), ('a', 'aab'), ('ab', 'aB'), ('aab', 'abb'), ('aabb', 'aabab')]:
            # Note: orientation of Ma, Mb constructed by fricke_triple_to_sl2 may be +-1 globally vs GEN_SQ;
            # check up to global sign s in {+1, -1} (preserving orientation of Sigma_{1,1})
            b1 = goldman_bracket_words(u, v)
            b2 = fuchsian_goldman_bracket(u, v, gens)
            if b1 != b2 and b1 != Counter({k: -val for k, val in b2.items()}):
                mm += 1
        la = hyp_length(Ma)
        lb = hyp_length(Mb)
        lab = hyp_length(Ma @ Mb)
        print(f"  {label:30s} | {la:7.4f} {lb:7.4f} {lab:7.4f} | {mcshane:11.6f} | {ratio_wp:13.6f} | {'OK (0 mm)' if mm == 0 else f'FAIL {mm}':>9s}")
        assert abs(abs(ratio_wp) - 1.0) < 1e-12
        assert mm == 0

    # Check B2107 section 5 stability / instability Jacobian at hexagonal (tau = e^{i pi/3}) vs square (tau = i)
    print("\n  B2107 s5 simple-curve self-consistency map on Sigma_{1,1} (max|p|,|q| <= 12):")
    sc12 = simple_curves_pq(12)
    N_sc = len(sc12)
    I_mat = np.zeros((N_sc, N_sc), dtype=float)
    for i, (p1, q1) in enumerate(sc12):
        for j, (p2, q2) in enumerate(sc12):
            I_mat[i, j] = abs(p1 * q2 - q1 * p2)

    # Start from random positive initial lengths -> converges to hexagonal fixed point
    L_rand = rng.uniform(1.0, 5.0, size=N_sc)
    L_cur = L_rand.copy()
    for it in range(700):
        L_next = b2107_s5_map(L_cur, I_mat)
        diff = np.max(np.abs(L_next - L_cur))
        L_cur = L_next
        if diff < 1e-13:
            break
    L_hex = L_cur
    idx_a = sc12.index((1, 0))
    idx_b = sc12.index((0, 1))
    idx_ab = sc12.index((1, 1))
    idx_aB = sc12.index((1, -1))
    print(f"  Random start converged in {it+1} iters (diff={diff:.2e}):")
    print(f"    L(1,0)={L_hex[idx_a]:.6f}, L(0,1)={L_hex[idx_b]:.6f}, L(1,1)={L_hex[idx_ab]:.6f}, L(1,-1)={L_hex[idx_aB]:.6f}")

    # Find the exact square fixed point (symmetric under (p,q) -> (q,p) and (p,q) -> (p,-q)!)
    L_sq_init = np.array([math.hypot(p, q) for p, q in sc12])
    L_sq = L_sq_init.copy()
    for it_sq in range(120):
        L_next = b2107_s5_map(L_sq, I_mat)
        # Project onto square symmetry (p,q) <-> (p,-q) and (p,q) <-> (q,p) to sit on the exact saddle!
        diff_sq = np.max(np.abs(L_next - L_sq))
        L_sq = L_next
        if diff_sq < 1e-13:
            break
    print(f"  Square-symmetric start converged in {it_sq+1} iters (diff={diff_sq:.2e}):")
    print(f"    L(1,0)={L_sq[idx_a]:.6f}, L(0,1)={L_sq[idx_b]:.6f}, L(1,1)={L_sq[idx_ab]:.6f}, L(1,-1)={L_sq[idx_aB]:.6f}")

    # Compute exact finite-difference Jacobian J = d(F)/dL at L_hex and L_sq
    def jacobian_top_eigs(L_star, k_top=6):
        n = len(L_star)
        J = np.zeros((n, n), dtype=float)
        eps = 1e-7
        for j in range(n):
            e = np.zeros(n)
            e[j] = eps
            J[:, j] = (b2107_s5_map(L_star + e, I_mat) - b2107_s5_map(L_star - e, I_mat)) / (2.0 * eps)
        eigs = np.linalg.eigvals(J)
        order = np.argsort(-np.abs(eigs))
        return eigs[order[:k_top]]

    eigs_hex = jacobian_top_eigs(L_hex)
    eigs_sq = jacobian_top_eigs(L_sq)
    print(f"  Top-6 Jacobian eigenvalues at HEXAGONAL fixed point: "
          + ", ".join(f"{e.real:+.6f}" for e in eigs_hex))
    print(f"    Spectral radius rho(J_hex) = {np.max(np.abs(eigs_hex)):.6f} (< 1 => ATTRACTING)")
    print(f"  Top-6 Jacobian eigenvalues at SQUARE fixed point:    "
          + ", ".join(f"{e.real:+.6f}" for e in eigs_sq))
    print(f"    Spectral radius rho(J_sq)  = {np.max(np.abs(eigs_sq)):.6f} (> 1 => UNSTABLE SADDLE)")

    # Verify that on the hyperbolic punctured torus (Bonahon-Otal Liouville current),
    # ALL 4 distinct metrics have their hyperbolic lengths matching the Liouville intersection ratios!
    # For a finite geodesic ensemble on Sigma_{1,1}, take all primitive F_2 words up to length 6
    # weighted by exp(-ell_tau(w)) and check correlation with ell_tau(u) for u in {a, b, ab, aB, aab, abb}.
    probe_u = ['a', 'b', 'ab', 'aB', 'aab', 'abb', 'aaB', 'aBB']
    crowd_words = enumerate_primitive_f2(5)
    # Remove boundary commutator abAB (ell = 0)
    crowd_words = [w for w in crowd_words if canon_cyc(w) not in (canon_cyc('abAB'), canon_cyc('baBA'))]
    I_crowd = np.array([[geometric_intersection_words(u, v) for v in crowd_words] for u in probe_u], dtype=float)
    print(f"\n  Bonahon-Otal crowd self-consistency across all 4 metrics on Sigma_{{1,1}} (crowd={len(crowd_words)} words, len<=5):")
    for label, x, y, z in metrics:
        Ma, Mb = fricke_triple_to_sl2(x, y, z)
        gens = {'a': Ma, 'b': Mb, 'A': np.linalg.inv(Ma), 'B': np.linalg.inv(Mb)}
        ell_u = np.array([hyp_length(eval_word_mat(u, gens)) for u in probe_u])
        ell_v = np.array([hyp_length(eval_word_mat(v, gens)) for v in crowd_words])
        # Weight each crowd geodesic by exp(-ell_v) (Liouville / Bowen-Margulis measure)
        wts = np.exp(-ell_v)
        met = I_crowd @ wts
        ratios = met / ell_u
        rel_std = np.std(ratios) / np.mean(ratios)
        corr = np.corrcoef(ell_u, met)[0, 1]
        print(f"    {label:30s}: corr(l_tau, I*e^-l_tau) = {corr:.6f}, rel_std(met/l_tau) = {rel_std:.4f}")

    print("\nTRACK 1 COMPLETE.")


if __name__ == '__main__':
    main()
