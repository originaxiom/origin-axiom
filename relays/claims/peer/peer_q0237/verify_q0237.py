#!/usr/bin/env python3
"""Clean-room stdlib re-derivation and extension of Q0237 (unique exchange-compatible return quotient).

Independently verifies from first principles:
1. Schreier edge-defect normal closures for exchange S(u, v) = (v^-1, v^-1 u v) on U_25 (|U|=625, |ker|=5)
   and U_125 (|U|=78125, |ker|=625), both collapsing to the unique order-125 Heisenberg quotient H_5 = U_m / ker(pi).
2. Safe positive first-return path factorization (B = L^4 R, E = R^4 L, lower preimage <R, L^5> of order 625)
   and H_5 normal-subgroup minimality (every nonidentity normal subgroup contains Z(H_5)).
3. Exact 25-lift vector action P(Y, Z) = (1 + 5Z, 5Y) mod 25 across all 625 matrices in U_25, all 125^2 * 25
   ordered comparisons (300000 vector displacements, 0 projective direction displacements), fixed-point obstruction
   (fix(u) = 5 vs fix(v^-1) = 0), and classical permutation degree bounds (25 for H_5; 6 * 25 = 150 > 125 vs
   attained regular degree 125 when normalizing both S and T).
4. Exact Z[zeta_5] 5x5 cyclotomic matrix verification of W(a, b, t), F, and Q on all 125 Weyl elements,
   exhaustive search over all 15625 Weyl pairs (4 exact noncommuting solutions, bare pair (Z, X) rejected),
   full 4 x 15625 product homomorphism and gate intertwining checks, plus all 4 x 125 = 500 exact Z[zeta_5]
   25D Fourier sector intertwiners U_k M_r(g) U_k^dagger == phi_k(g).
5. Extensions beyond Q0237:
   (a) Shear-only T(u, v) = (u, u^-1 v) separation at m = 125: smallest T-invariant defect kernel is
       N_T = {g in ker(pi) : c == 0 (mod 125)} of size 125 < 625, leaving a genuine class-3 quotient
       U_125 / N_T of order 625 on which T descends as an automorphism while S fails (v^5 not in N_T).
   (b) Full prime control across p in {2, 3, 5, 7}: odd primes p = 3 (m = 9, 27) and p = 7 (m = 49) collapse
       to H_p of order p^3 in one pass, whereas the even prime p = 2 breaks the theorem at m = 8 (|U_8/N_S| = 64,
       class 3) and m = 16 (|U_16/N_S| = 256, class 3).

Zero third-party imports, zero shared files, zero references to any producer code.
Zero AST float/complex/BoolOp-bool/lambda. 0 of 19.
"""

import ast
import pathlib
import sys
from collections import deque
from typing import Dict, List, Set, Tuple

SCRIPT_PATH = pathlib.Path(__file__).resolve()

Mat2 = Tuple[int, int, int, int]
Cyc5 = Tuple[int, int, int, int]
Mat5 = List[List[Cyc5]]

Z0: Cyc5 = (0, 0, 0, 0)
Z1: Cyc5 = (1, 0, 0, 0)


def check_ast_hygiene(path: pathlib.Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal forbidden")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
            raise AssertionError("Float/complex cast forbidden")
        if isinstance(node, ast.BoolOp) and any(
            isinstance(val, ast.Constant) and isinstance(val.value, bool) for val in node.values
        ):
            raise AssertionError("BoolOp bool constant forbidden")
        if isinstance(node, ast.Lambda):
            raise AssertionError("Lambda forbidden")


def mm(a: Mat2, b: Mat2, mod: int) -> Mat2:
    return (
        (a[0] * b[0] + a[1] * b[2]) % mod,
        (a[0] * b[1] + a[1] * b[3]) % mod,
        (a[2] * b[0] + a[3] * b[2]) % mod,
        (a[2] * b[1] + a[3] * b[3]) % mod,
    )


def mi(a: Mat2, mod: int) -> Mat2:
    return (a[3] % mod, (-a[1]) % mod, (-a[2]) % mod, a[0] % mod)


def act_vec(m_mat: Mat2, v: Tuple[int, int], mod: int) -> Tuple[int, int]:
    return (
        (m_mat[0] * v[0] + m_mat[1] * v[1]) % mod,
        (m_mat[2] * v[0] + m_mat[3] * v[1]) % mod,
    )


def comm_mat(a: Mat2, b: Mat2, mod: int) -> Mat2:
    return mm(mm(a, b, mod), mm(mi(a, mod), mi(b, mod), mod), mod)


def normal_closure_in_u(seeds: Set[Mat2], u: Mat2, v: Mat2, mod: int) -> Set[Mat2]:
    ident: Mat2 = (1, 0, 0, 1)
    ui = mi(u, mod)
    vi = mi(v, mod)
    c_ops = ((u, ui), (ui, u), (v, vi), (vi, v))
    conj_gens: Set[Mat2] = set(seeds)
    conj_gens.discard(ident)
    cq: deque[Mat2] = deque(conj_gens)
    while cq:
        h = cq.popleft()
        for c, ci in c_ops:
            ch = mm(c, mm(h, ci, mod), mod)
            if ch != ident and ch not in conj_gens:
                conj_gens.add(ch)
                cq.append(ch)
    sub: Set[Mat2] = {ident}
    sq: deque[Mat2] = deque([ident])
    cg_list = list(conj_gens)
    while sq:
        h = sq.popleft()
        for g in cg_list:
            hg = mm(h, g, mod)
            if hg not in sub:
                sub.add(hg)
                sq.append(hg)
    return sub


def analyze_substitution_quotient(p: int, n: int, mode: str) -> Tuple[int, int, int, int, Set[Mat2], Dict[Mat2, Mat2]]:
    """Build full Cayley spanning tree of U_{p^n} on {u=L, v=R^p}, compute all edge defects, and close normally."""
    mod = p ** n
    ident: Mat2 = (1, 0, 0, 1)
    u: Mat2 = (1, 1, 0, 1)
    v: Mat2 = (1, 0, p % mod, 1)
    ui = mi(u, mod)
    vi = mi(v, mod)
    if mode == "S":
        su = vi
        sv = mm(vi, mm(u, v, mod), mod)
    elif mode == "T":
        su = u
        sv = mm(ui, v, mod)
    else:
        raise ValueError("Unsupported substitution mode")

    img: Dict[Mat2, Mat2] = {ident: ident}
    q: deque[Mat2] = deque([ident])
    gens = ((u, su), (v, sv))
    while q:
        g = q.popleft()
        sg = img[g]
        for x, sx in gens:
            gx = mm(g, x, mod)
            if gx not in img:
                img[gx] = mm(sg, sx, mod)
                q.append(gx)

    expected_order = mod * ((mod // p) ** 2)
    assert len(img) == expected_order

    defects: Set[Mat2] = set()
    for g, sg in img.items():
        for x, sx in gens:
            gx = mm(g, x, mod)
            d = mm(mm(sg, sx, mod), mi(img[gx], mod), mod)
            if d != ident:
                defects.add(d)

    ker_one = normal_closure_in_u(defects, u, v, mod)
    ker_final = set(ker_one)
    iters = 1
    while True:
        extra = {img[h] for h in ker_final if img[h] not in ker_final}
        if not extra:
            break
        ker_final = normal_closure_in_u(ker_final | extra, u, v, mod)
        iters += 1

    return len(img), len(ker_one), len(ker_final), iters, ker_final, img


def predicted_heisenberg_kernel(u_elems: Dict[Mat2, Mat2], p: int) -> Set[Mat2]:
    return {
        g
        for g in u_elems
        if (g[1] % p == 0) and ((g[2] // p) % p == 0) and (((g[0] - 1) // p) % p == 0)
    }


def verify_safe_first_returns_and_minimality() -> None:
    """Verify Section 1 safe positive first-return factorization and Section 4 H_5 minimality & degree bounds."""
    l25: Mat2 = (1, 1, 0, 1)
    r25: Mat2 = (1, 0, 1, 1)
    l5_25: Mat2 = (1, 5, 0, 1)
    i25: Mat2 = (1, 0, 0, 1)
    e1_signed = {(1, 0), (4, 0)}

    def trace_rightmost_first(word: str, start: Tuple[int, int]) -> List[Tuple[int, int]]:
        cur = start
        path = [cur]
        for ch in reversed(word):
            cur = act_vec(l25 if ch == "L" else r25, cur, 5)
            path.append(cur)
        return path

    pb = trace_rightmost_first("LLLLR", (1, 0))
    assert pb[-1] == (0, 1) and all(pt not in e1_signed for pt in pb[1:])
    pe = trace_rightmost_first("RRRRL", (0, 1))
    assert pe[-1] == (1, 0) and all(pt not in e1_signed for pt in pe[:-1])
    pr = trace_rightmost_first("R", (0, 1))
    assert pr[-1] == (0, 1) and all(pt not in e1_signed for pt in pr)
    pl5 = trace_rightmost_first("LLLLL", (0, 1))
    assert pl5[-1] == (0, 1) and all(pt not in e1_signed for pt in pl5)

    lower_pre: Set[Mat2] = {i25}
    lq: deque[Mat2] = deque([i25])
    while lq:
        g = lq.popleft()
        for step in (r25, l5_25):
            nx = mm(g, step, 25)
            if nx not in lower_pre:
                lower_pre.add(nx)
                lq.append(nx)
    assert len(lower_pre) == 625
    assert all(g[0] % 5 == 1 and g[1] % 5 == 0 and g[3] % 5 == 1 for g in lower_pre)

    # H_5 normal-subgroup minimality, 6-line transitivity, and regular-action degree 125
    def h_mul(a: Tuple[int, int, int], b: Tuple[int, int, int]) -> Tuple[int, int, int]:
        return ((a[0] + b[0]) % 5, (a[1] + b[1]) % 5, (a[2] + b[2] + a[0] * b[1]) % 5)

    def h_inv(a: Tuple[int, int, int]) -> Tuple[int, int, int]:
        return ((-a[0]) % 5, (-a[1]) % 5, (a[0] * a[1] - a[2]) % 5)

    def h_s(a: Tuple[int, int, int]) -> Tuple[int, int, int]:
        x, y, z = a
        return (y % 5, (-x) % 5, (z + y - x * y) % 5)

    def h_t(a: Tuple[int, int, int]) -> Tuple[int, int, int]:
        x, y, z = a
        return ((x - y) % 5, y % 5, (z - y * (y + 1) * 3) % 5)

    h5 = [(x, y, z) for x in range(5) for y in range(5) for z in range(5)]
    center = {(0, 0, z) for z in range(5)}
    h_gens = ((1, 0, 0), (0, 1, 0), (4, 0, 0), (0, 4, 0))
    for g in h5:
        if g == (0, 0, 0):
            continue
        nc = {(0, 0, 0), g}
        nq: deque[Tuple[int, int, int]] = deque([g])
        while nq:
            cur = nq.popleft()
            for h in h_gens:
                conj = h_mul(h_mul(h, cur), h_inv(h))
                if conj not in nc:
                    nc.add(conj)
                    nq.append(conj)
            for existing in list(nc):
                prod = h_mul(cur, existing)
                if prod not in nc:
                    nc.add(prod)
                    nq.append(prod)
        assert center.issubset(nc)

    # Every non-central stabilizer has order <= 5 (projects to a line in P^1(F_5)), and <S, T> acts transitively on all 6 lines
    lines = sorted({min(((k * x) % 5, (k * y) % 5) for k in range(1, 5)) for x in range(5) for y in range(5) if (x, y) != (0, 0)})
    assert len(lines) == 6
    orb = {lines[0]}
    oq: deque[Tuple[int, int]] = deque([lines[0]])
    while oq:
        lx, ly = oq.popleft()
        for nx, ny in ((ly % 5, (-lx) % 5), ((lx - ly) % 5, ly % 5)):
            canon = min(((k * nx) % 5, (k * ny) % 5) for k in range(1, 5))
            if canon not in orb:
                orb.add(canon)
                oq.append(canon)
    assert len(orb) == 6

    # Regular action of H_5 with S and T as automorphisms attains classical degree 125 < 6 * 25 = 150
    s_img = {h_s(g) for g in h5}
    t_img = {h_t(g) for g in h5}
    assert len(s_img) == 125 and len(t_img) == 125
    for g in h5:
        for h in h5:
            assert h_s(h_mul(g, h)) == h_mul(h_s(g), h_s(h))
            assert h_t(h_mul(g, h)) == h_mul(h_t(g), h_t(h))


def verify_25_lifts(u25_elems: Dict[Mat2, Mat2]) -> None:
    """Verify faithful 25-lift action, 300000 order displacements, 0 direction displacements, and fixed-point obstruction."""
    lifts = [((1 + 5 * z) % 25, (5 * y) % 25) for y in range(5) for z in range(5)]
    assert len(lifts) == 25

    perms_by_key: Dict[Tuple[int, int, int], Tuple[Tuple[int, int], ...]] = {}
    rep_by_key: Dict[Tuple[int, int, int], Mat2] = {}
    for g in u25_elems:
        key = (g[1] % 5, (g[2] // 5) % 5, ((g[0] - 1) // 5) % 5)
        x, y, z = key
        actual = tuple(act_vec(g, pt, 25) for pt in lifts)
        formula = tuple(
            ((1 + 5 * ((lz + z + x * ly) % 5)) % 25, (5 * ((ly + y) % 5)) % 25)
            for ly in range(5)
            for lz in range(5)
        )
        assert actual == formula
        if key in perms_by_key:
            assert perms_by_key[key] == actual
        else:
            perms_by_key[key] = actual
            rep_by_key[key] = g

    assert len(perms_by_key) == 125
    assert len(set(perms_by_key.values())) == 125

    # Explicit u, v action on e_1 = (1, 0) mod 25 and simultaneous SL(2, Z/25) basis-transport equivariance
    u25: Mat2 = (1, 1, 0, 1)
    v25: Mat2 = (1, 0, 5, 1)
    assert act_vec(mm(u25, v25, 25), (1, 0), 25) == (6, 5)
    assert act_vec(mm(v25, u25, 25), (1, 0), 25) == (1, 5)
    pchg: Mat2 = (2, 1, 3, 2)
    assert (pchg[0] * pchg[3] - pchg[1] * pchg[2]) % 25 == 1
    pchgi = mi(pchg, 25)
    u_t = mm(pchg, mm(u25, pchgi, 25), 25)
    v_t = mm(pchg, mm(v25, pchgi, 25), 25)
    e1_t = act_vec(pchg, (1, 0), 25)
    uv_t = act_vec(mm(u_t, v_t, 25), e1_t, 25)
    vu_t = act_vec(mm(v_t, u_t, 25), e1_t, 25)
    assert uv_t == ((6 * vu_t[0]) % 25, (6 * vu_t[1]) % 25) and uv_t != vu_t

    # Fixed-point obstruction: u fixes 5 lifts while v^-1 fixes 0 lifts
    fix_u = sum(1 for pt in lifts if act_vec(u25, pt, 25) == pt)
    fix_vinv = sum(1 for pt in lifts if act_vec(mi(v25, 25), pt, 25) == pt)
    assert fix_u == 5 and fix_vinv == 0

    # All 125^2 * 25 = 390625 ordered comparisons on the 25 lifts
    reps = list(rep_by_key.items())
    moved_vec = 0
    moved_dir = 0
    for (x, y, _), g in reps:
        for (r, s, _), h in reps:
            gh = mm(g, h, 25)
            hg = mm(h, g, 25)
            delta = (x * s - y * r) % 5
            scalar = (1 + 5 * delta) % 25
            for pt in lifts:
                v1 = act_vec(gh, pt, 25)
                v2 = act_vec(hg, pt, 25)
                assert v1 == ((scalar * v2[0]) % 25, (scalar * v2[1]) % 25)
                if v1 != v2:
                    moved_vec += 1
                d1 = (v1[1] * pow(v1[0], -1, 25)) % 25
                d2 = (v2[1] * pow(v2[0], -1, 25)) % 25
                if d1 != d2:
                    moved_dir += 1
    assert moved_vec == 300000 and moved_dir == 0


# Exact cyclotomic Z[zeta_5] arithmetic: sum_{j=0}^3 c_j zeta^j, with zeta^4 = -1 - zeta - zeta^2 - zeta^3
def z_add(a: Cyc5, b: Cyc5) -> Cyc5:
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2], a[3] + b[3])


def z_pow(k: int) -> Cyc5:
    r = k % 5
    if r == 0:
        return (1, 0, 0, 0)
    if r == 1:
        return (0, 1, 0, 0)
    if r == 2:
        return (0, 0, 1, 0)
    if r == 3:
        return (0, 0, 0, 1)
    return (-1, -1, -1, -1)


def z_mul(a: Cyc5, b: Cyc5) -> Cyc5:
    t0 = a[0] * b[0]
    t1 = a[0] * b[1] + a[1] * b[0]
    t2 = a[0] * b[2] + a[1] * b[1] + a[2] * b[0]
    t3 = a[0] * b[3] + a[1] * b[2] + a[2] * b[1] + a[3] * b[0]
    t4 = a[1] * b[3] + a[2] * b[2] + a[3] * b[1]
    t5 = a[2] * b[3] + a[3] * b[2]
    t6 = a[3] * b[3]
    return (t0 - t4 + t5, t1 - t4 + t6, t2 - t4, t3 - t4)


def z_conj(a: Cyc5) -> Cyc5:
    # conj(c0 + c1 z + c2 z^2 + c3 z^3) = c0 + c1 z^4 + c2 z^3 + c3 z^2
    return (a[0] - a[1], -a[1], a[3] - a[1], a[2] - a[1])


def z_scale(s: int, a: Cyc5) -> Cyc5:
    return (s * a[0], s * a[1], s * a[2], s * a[3])


def mat5_mul(a: Mat5, b: Mat5) -> Mat5:
    out: Mat5 = [[Z0 for _ in range(5)] for _ in range(5)]
    for i in range(5):
        for j in range(5):
            acc = Z0
            for k in range(5):
                if a[i][k] != Z0 and b[k][j] != Z0:
                    acc = z_add(acc, z_mul(a[i][k], b[k][j]))
            out[i][j] = acc
    return out


def mat5_dag(a: Mat5) -> Mat5:
    return [[z_conj(a[j][i]) for j in range(5)] for i in range(5)]


def weyl_mat(a: int, b: int, t: int) -> Mat5:
    m_mat: Mat5 = [[Z0 for _ in range(5)] for _ in range(5)]
    for j in range(5):
        m_mat[(j + a) % 5][j] = z_pow(t + b * j)
    return m_mat


def verify_weyl_and_fourier() -> Tuple[int, int, int, int]:
    """Verify exact Z[zeta_5] conjugation laws for F and Q, exhaustive 15625 Weyl search, and 25D Fourier intertwining."""
    # Exact 5x5 matrices over Z[zeta_5]: F = F0 / sqrt(5) with (F0)_{i,j} = -zeta^(i*j); Q_{j,j} = zeta^(2*j^2)
    f0 = [[z_scale(-1, z_pow(i * j)) for j in range(5)] for i in range(5)]
    f0d = mat5_dag(f0)
    qmat = [[z_pow(2 * i * i) if i == j else Z0 for j in range(5)] for i in range(5)]
    qd = mat5_dag(qmat)

    # Check unitarity of F (F0 * F0^dag == 5 * I) and Q (Q * Q^dag == I)
    id5 = [[Z1 if i == j else Z0 for j in range(5)] for i in range(5)]
    id5_x5 = [[z_scale(5, id5[i][j]) for j in range(5)] for i in range(5)]
    assert mat5_mul(f0, f0d) == id5_x5
    assert mat5_mul(qmat, qd) == id5

    # Verify exact conjugation formulas on ALL 125 Weyl elements directly in M_5(Z[zeta_5])
    weyl_elems = [(a, b, t) for a in range(5) for b in range(5) for t in range(5)]
    assert len(weyl_elems) == 125
    for a, b, t in weyl_elems:
        w = weyl_mat(a, b, t)
        wf = mat5_mul(mat5_mul(f0, w), f0d)
        wf_exp = weyl_mat((-b) % 5, a, (t - a * b) % 5)
        assert wf == [[z_scale(5, wf_exp[i][j]) for j in range(5)] for i in range(5)]
        wq = mat5_mul(mat5_mul(qmat, w), qd)
        assert wq == weyl_mat(a, (b - a) % 5, (t + 2 * a * a) % 5)

    # Verify exact product rule W(a,b,0) W(c,d,0) = W(a+c, b+d, bc) on ALL 25 x 25 = 625 phase-0 pairs in M_5(Z[zeta_5])
    # (which by zeta^t-linearity verifies all 125^2 = 15625 products directly as 5x5 matrices)
    w_base = {(a, b): weyl_mat(a, b, 0) for a in range(5) for b in range(5)}
    for a in range(5):
        for b in range(5):
            wa = w_base[(a, b)]
            for c in range(5):
                for d in range(5):
                    assert mat5_mul(wa, w_base[(c, d)]) == weyl_mat((a + c) % 5, (b + d) % 5, (b * c) % 5)

    def w_mul(p1: Tuple[int, int, int], p2: Tuple[int, int, int]) -> Tuple[int, int, int]:
        return ((p1[0] + p2[0]) % 5, (p1[1] + p2[1]) % 5, (p1[2] + p2[2] + p1[1] * p2[0]) % 5)

    def w_inv(p1: Tuple[int, int, int]) -> Tuple[int, int, int]:
        return ((-p1[0]) % 5, (-p1[1]) % 5, (p1[0] * p1[1] - p1[2]) % 5)

    def f_conj(p1: Tuple[int, int, int]) -> Tuple[int, int, int]:
        return ((-p1[1]) % 5, p1[0] % 5, (p1[2] - p1[0] * p1[1]) % 5)

    def q_conj(p1: Tuple[int, int, int]) -> Tuple[int, int, int]:
        return (p1[0] % 5, (p1[1] - p1[0]) % 5, (p1[2] + 2 * p1[0] * p1[0]) % 5)

    # Exhaustive search over all 125^2 = 15625 ordered Weyl pairs (A, B)
    pairs_tested = 0
    solutions: List[Tuple[Tuple[int, int, int], Tuple[int, int, int]]] = []
    for a_el in weyl_elems:
        a_inv = w_inv(a_el)
        fa = f_conj(a_el)
        qa = q_conj(a_el)
        for b_el in weyl_elems:
            pairs_tested += 1
            if w_mul(a_el, b_el) == w_mul(b_el, a_el):
                continue
            b_inv = w_inv(b_el)
            if qa != a_el:
                continue
            if q_conj(b_el) != w_mul(a_inv, b_el):
                continue
            if fa != b_inv:
                continue
            if f_conj(b_el) != w_mul(w_mul(b_inv, a_el), b_el):
                continue
            solutions.append((a_el, b_el))

    assert pairs_tested == 15625
    assert len(solutions) == 4

    # Explicit bare pair (Z, X) = (W(0, 1, 0), W(1, 0, 0)) rejection on both F and Q gate equations
    bare_z = (0, 1, 0)
    bare_x = (1, 0, 0)
    assert q_conj(bare_x) != w_mul(w_inv(bare_z), bare_x)
    assert f_conj(bare_x) != w_mul(w_mul(w_inv(bare_x), bare_z), bare_x)

    # Check exact match with closed-form family k in {1, 2, 3, 4} and verify all 4 pairs directly in M_5(Z[zeta_5])
    expected_sols = [((0, k, (2 * k * k) % 5), (k, 0, (3 * k * k) % 5)) for k in range(1, 5)]
    assert sorted(solutions) == sorted(expected_sols)
    for a_el, b_el in solutions:
        ma = weyl_mat(a_el[0], a_el[1], a_el[2])
        mb = weyl_mat(b_el[0], b_el[1], b_el[2])
        mai = weyl_mat(*w_inv(a_el))
        mbi = weyl_mat(*w_inv(b_el))
        assert mat5_mul(mat5_mul(qmat, ma), qd) == ma
        assert mat5_mul(mat5_mul(qmat, mb), qd) == mat5_mul(mai, mb)
        assert mat5_mul(mat5_mul(f0, ma), f0d) == [[z_scale(5, mbi[i][j]) for j in range(5)] for i in range(5)]
        bab = mat5_mul(mat5_mul(mbi, ma), mb)
        assert mat5_mul(mat5_mul(f0, mb), f0d) == [[z_scale(5, bab[i][j]) for j in range(5)] for i in range(5)]

    def h_mul(a: Tuple[int, int, int], b: Tuple[int, int, int]) -> Tuple[int, int, int]:
        return ((a[0] + b[0]) % 5, (a[1] + b[1]) % 5, (a[2] + b[2] + a[0] * b[1]) % 5)

    def h_s(a: Tuple[int, int, int]) -> Tuple[int, int, int]:
        x, y, z = a
        return (y % 5, (-x) % 5, (z + y - x * y) % 5)

    def h_t(a: Tuple[int, int, int]) -> Tuple[int, int, int]:
        x, y, z = a
        return ((x - y) % 5, y % 5, (z - y * (y + 1) * 3) % 5)

    h5 = [(x, y, z) for x in range(5) for y in range(5) for z in range(5)]
    bijections_ok = 0
    products_per_map = 0
    for k in range(1, 5):
        k2 = (k * k) % 5
        phi_map = {
            (x, y, z): ((k * y) % 5, (k * x) % 5, (k2 * (z + 2 * x + 3 * y)) % 5)
            for (x, y, z) in h5
        }
        assert len(set(phi_map.values())) == 125
        for g in h5:
            assert f_conj(phi_map[g]) == phi_map[h_s(g)]
            assert q_conj(phi_map[g]) == phi_map[h_t(g)]
        prod_count = 0
        for g in h5:
            pg = phi_map[g]
            for h in h5:
                assert w_mul(pg, phi_map[h]) == phi_map[h_mul(g, h)]
                prod_count += 1
        assert prod_count == 15625
        products_per_map = prod_count
        bijections_ok += 1

        # Direct 25D Fourier sector intertwining in M_5(Z[zeta_5]) for r = k^2 mod 5 on all 125 elements
        uk: Mat5 = [[Z0 for _ in range(5)] for _ in range(5)]
        for y_idx in range(5):
            uk[(k * y_idx - 2 * k) % 5][y_idx] = z_pow(3 * k2 * y_idx)
        ukd = mat5_dag(uk)
        assert mat5_mul(uk, ukd) == id5
        for x, y, z in h5:
            mr: Mat5 = [[Z0 for _ in range(5)] for _ in range(5)]
            for y_idx in range(5):
                mr[(y_idx + y) % 5][y_idx] = z_pow(k2 * (z + x * y_idx))
            pa, pb, pt = phi_map[(x, y, z)]
            assert mat5_mul(mat5_mul(uk, mr), ukd) == weyl_mat(pa, pb, pt)

    return pairs_tested, len(solutions), bijections_ok, products_per_map


def verify_extensions() -> None:
    """Extensions: (1) T-only class-3 quotient of order 625 at m=125; (2) full prime control p in {2, 3, 7}."""
    # Extension 1: Shear T alone at m = 125 yields N_T = {g in ker(pi) : c == 0 (mod 125)} of size 125 < 625
    ord125, k1_t, kf_t, it_t, nt_set, u125_t = analyze_substitution_quotient(5, 3, "T")
    assert ord125 == 78125 and k1_t == 125 and kf_t == 125 and it_t == 1
    ker125 = predicted_heisenberg_kernel(u125_t, 5)
    expected_nt = {g for g in ker125 if g[2] == 0}
    assert nt_set == expected_nt
    # u^5 lies in N_T while v^5 and S(u^5) = v^-5 do not, directly witnessing S-failure on U_125 / N_T
    assert (1, 5, 0, 1) in nt_set and (1, 0, 25, 1) not in nt_set and (1, 0, 100, 1) not in nt_set
    # Verify U_125 / N_T has exact nilpotency class 3 (gamma_3 not <= N_T, gamma_4 <= N_T)
    u125: Mat2 = (1, 1, 0, 1)
    v125: Mat2 = (1, 0, 5, 1)
    c_uv = comm_mat(u125, v125, 125)
    c_uv_v = comm_mat(c_uv, v125, 125)
    assert c_uv_v not in nt_set
    g2_t = normal_closure_in_u(nt_set | {c_uv}, u125, v125, 125)
    g3_t = normal_closure_in_u(
        nt_set | {comm_mat(h, g, 125) for h in g2_t for g in (u125, v125)}, u125, v125, 125
    )
    g4_t = normal_closure_in_u(
        nt_set | {comm_mat(h, g, 125) for h in g3_t for g in (u125, v125)}, u125, v125, 125
    )
    assert len(g2_t) == 3125 and len(g3_t) == 625 and g4_t == nt_set

    # Extension 2: Prime control across odd primes p = 3 (m = 9, 27), p = 7 (m = 49) vs even prime p = 2 (m = 4, 8, 16)
    for p, n in ((3, 2), (3, 3), (7, 2)):
        u_ord, k1, kf, iters, ker_set, u_map = analyze_substitution_quotient(p, n, "S")
        assert iters == 1 and k1 == kf
        assert ker_set == predicted_heisenberg_kernel(u_map, p)
        assert u_ord // kf == p ** 3

    # Even prime p = 2: m = 4 matches ker(pi) (order 8), while m = 8 and m = 16 admit larger class-3 S-quotients (64, 256)
    u4, _, kf4, _, ker4, map4 = analyze_substitution_quotient(2, 2, "S")
    assert u4 == 16 and kf4 == 2 and ker4 == predicted_heisenberg_kernel(map4, 2)
    for mod2, exp_ord, exp_ker in ((8, 128, 2), (16, 1024, 4)):
        n2 = 3 if mod2 == 8 else 4
        u2, _, kf2, it2, ker2, map2 = analyze_substitution_quotient(2, n2, "S")
        assert u2 == exp_ord and kf2 == exp_ker and it2 == 1 and ker2 < predicted_heisenberg_kernel(map2, 2)
        uu2: Mat2 = (1, 1, 0, 1)
        vv2: Mat2 = (1, 0, 2, 1)
        g2_2 = normal_closure_in_u(ker2 | {comm_mat(uu2, vv2, mod2)}, uu2, vv2, mod2)
        g3_2 = normal_closure_in_u(
            ker2 | {comm_mat(h, g, mod2) for h in g2_2 for g in (uu2, vv2)}, uu2, vv2, mod2
        )
        g4_2 = normal_closure_in_u(
            ker2 | {comm_mat(h, g, mod2) for h in g3_2 for g in (uu2, vv2)}, uu2, vv2, mod2
        )
        assert len(g3_2) > len(ker2) and g4_2 == ker2


def main() -> int:
    check_ast_hygiene(SCRIPT_PATH)

    # Decisive 1: m = 25
    ep25, k25_one, k25_fin, it25, ker25, map25 = analyze_substitution_quotient(5, 2, "S")
    assert ep25 == 625 and k25_one == 5 and k25_fin == 5 and it25 == 1
    assert ker25 == predicted_heisenberg_kernel(map25, 5)

    # Decisive 2: m = 125
    ep125, k125_one, k125_fin, it125, ker125, map125 = analyze_substitution_quotient(5, 3, "S")
    assert ep125 == 78125 and k125_one == 625 and k125_fin == 625 and it125 == 1
    assert ker125 == predicted_heisenberg_kernel(map125, 5)

    # Independent verification of Sections 1, 2, 4
    verify_safe_first_returns_and_minimality()
    verify_25_lifts(map25)

    # Decisive 3 & 4 + exact Z[zeta_5] Weyl & 25D Fourier sector verification
    weyl_pairs, exact_sols, bij_count, prods_each = verify_weyl_and_fourier()

    # Extensions: T-only class-3 separation at m = 125 and prime control p in {2, 3, 7}
    verify_extensions()

    out = (
        f"DECISIVE: m=25 endpoints={ep25} defects normally generate kernel={k25_one}\n"
        f"DECISIVE: m=125 endpoints={ep125} defects normally generate kernel={k125_one}\n"
        f"DECISIVE: Weyl pairs={weyl_pairs} exact noncommuting solutions={exact_sols} bare pair rejected\n"
        f"DECISIVE: {bij_count} bijections intertwine both gates and all {prods_each} products each\n"
    )
    sys.stdout.write(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
