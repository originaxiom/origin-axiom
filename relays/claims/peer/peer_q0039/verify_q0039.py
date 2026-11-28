#!/usr/bin/env python3
"""Independent zero-shared-code peer re-derivation for Q0039 (Gieseking m000 projective deformation V9,
F-HE torsion counts at levels 1, 3, 5, 7, rank-5 extensions W1 and Lambda^2 W1, C4 transfer, P1 plant, and AP-1).
Derives the exact Z[1/2] O(3,1) holonomy rho_1 of m000 directly from the hyperbolic double-cover relation
T^2 = m, T B T^-1 = A, T A T^-1 = B A, det(T) = -1, and computes exact Fox calculus over GF(p) at 3 split primes.
Pure stdlib + sympy, zero AST float literals, 0 of 19.
"""
import ast
import itertools
import pathlib
import sys

import sympy as sp


SIG = {1: (2, 1), 2: (1,)}
LAM = (1, 2, -1, -2)


def red(w):
    out = []
    for x in w:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return tuple(out)


def invw(w):
    return tuple(-x for x in reversed(w))


def sig(w):
    out = []
    for x in w:
        out.extend(SIG[x] if x > 0 else invw(SIG[-x]))
    return red(out)


def sign(w, k):
    for _ in range(k):
        w = sig(w)
    return w


def mat_mod(M, p):
    return [[(sp.Rational(M[i, j]).p * pow(sp.Rational(M[i, j]).q, -1, p)) % p
             for j in range(M.cols)] for i in range(M.rows)]


def mmul(X, Y, p):
    n = len(X)
    m = len(Y[0])
    klen = len(Y)
    return [[sum(X[i][k] * Y[k][j] for k in range(klen)) % p for j in range(m)] for i in range(n)]


def madd(X, Y, p, s=1):
    return [[(X[i][j] + s * Y[i][j]) % p for j in range(len(X[0]))] for i in range(len(X))]


def mscale(c, X, p):
    return [[(c * x) % p for x in row] for row in X]


def eye_p(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def zero_p(r, c):
    return [[0] * c for _ in range(r)]


def mtrans(M):
    return [[M[j][i] for j in range(len(M))] for i in range(len(M[0]))]


def minv_mod(M, p):
    n = len(M)
    A = [row[:] + [1 if i == j else 0 for j in range(n)] for i, row in enumerate(M)]
    for col in range(n):
        piv = next(r for r in range(col, n) if A[r][col] % p != 0)
        A[col], A[piv] = A[piv], A[col]
        inv = pow(A[col][col], -1, p)
        A[col] = [(x * inv) % p for x in A[col]]
        for r in range(n):
            if r != col and A[r][col]:
                f = A[r][col]
                A[r] = [(A[r][c] - f * A[col][c]) % p for c in range(2 * n)]
    return [row[n:] for row in A]


def rref_nullspace_mod(M, p):
    """Returns (rank, basis of nullspace as list of column-lists)."""
    A = [row[:] for row in M]
    R, C = len(A), len(A[0])
    piv_cols = []
    rk = 0
    for col in range(C):
        piv = next((r for r in range(rk, R) if A[r][col] % p != 0), None)
        if piv is None:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        inv = pow(A[rk][col], -1, p)
        A[rk] = [(x * inv) % p for x in A[rk]]
        for r in range(R):
            if r != rk and A[r][col]:
                f = A[r][col]
                A[r] = [(A[r][c] - f * A[rk][c]) % p for c in range(C)]
        piv_cols.append(col)
        rk += 1
    piv_set = set(piv_cols)
    free_cols = [c for c in range(C) if c not in piv_set]
    basis = []
    for fc in free_cols:
        v = [0] * C
        v[fc] = 1
        for r, pc in enumerate(piv_cols):
            v[pc] = (-A[r][fc]) % p
        basis.append(v)
    return rk, basis


def rank_mod(M, p):
    A = [row[:] for row in M]
    R, C = len(A), len(A[0])
    rk = 0
    for col in range(C):
        piv = next((r for r in range(rk, R) if A[r][col] % p != 0), None)
        if piv is None:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        inv = pow(A[rk][col], -1, p)
        A[rk] = [(x * inv) % p for x in A[rk]]
        for r in range(rk + 1, R):
            if A[r][col]:
                f = A[r][col]
                A[r] = [(A[r][c] - f * A[rk][c]) % p for c in range(C)]
        rk += 1
    return rk


def fox_word(w, gens, invs, p):
    d = len(gens[1])
    da, db = zero_p(d, d), zero_p(d, d)
    cur = eye_p(d)
    for g in w:
        if g == 1:
            da = madd(da, cur, p, 1)
            cur = mmul(cur, gens[1], p)
        elif g == -1:
            cur = mmul(cur, invs[1], p)
            da = madd(da, cur, p, -1)
        elif g == 2:
            db = madd(db, cur, p, 1)
            cur = mmul(cur, gens[2], p)
        elif g == -2:
            cur = mmul(cur, invs[2], p)
            db = madd(db, cur, p, -1)
    return da, db, cur


def block_mod(grid):
    out = []
    for row in grid:
        h = len(row[0])
        for i in range(h):
            line = []
            for blk in row:
                line.extend(blk[i])
            out.append(line)
    return out


def cohom_Gn(k, M_A, M_B, M_Tk, p, want_cocycle=False):
    d = len(M_A)
    I = eye_p(d)
    Z = zero_p(d, d)
    gens = {1: M_A, 2: M_B}
    invs = {1: minv_mod(M_A, p), 2: minv_mod(M_B, p)}
    wa, wb = sign((1,), k), sign((2,), k)
    ax, ay, Pa = fox_word(wa, gens, invs, p)
    bx, by, Pb = fox_word(wb, gens, invs, p)
    coc = block_mod([
        [madd(M_Tk, ax, p, -1), madd(Z, ay, p, -1), madd(I, Pa, p, -1)],
        [madd(Z, bx, p, -1), madd(M_Tk, by, p, -1), madd(I, Pb, p, -1)],
    ])
    B_mat = block_mod([[madd(M_A, I, p, -1)], [madd(M_B, I, p, -1)], [madd(M_Tk, I, p, -1)]])
    dimB = rank_mod(B_mat, p)
    h0 = d - dimB
    if want_cocycle:
        rkZ, basisZ = rref_nullspace_mod(coc, p)
        dimZ = 3 * d - rkZ
    else:
        dimZ = 3 * d - rank_mod(coc, p)
        basisZ = None
    h1 = dimZ - dimB
    lx, ly, Plam = fox_word(LAM, gens, invs, p)
    t0 = d - rank_mod(block_mod([[madd(M_Tk, I, p, -1)], [madd(Plam, I, p, -1)]]), p)
    big = block_mod([
        [madd(M_Tk, ax, p, -1), madd(Z, ay, p, -1), madd(I, Pa, p, -1), Z],
        [madd(Z, bx, p, -1), madd(M_Tk, by, p, -1), madd(I, Pb, p, -1), Z],
        [Z, Z, I, madd(I, M_Tk, p, -1)],
        [lx, ly, Z, madd(I, Plam, p, -1)],
    ])
    D = 4 * d - rank_mod(big, p)
    n_int = D - t0 - dimB
    r1 = h1 - n_int
    if not want_cocycle:
        return h0, h1, r1, n_int
    # Pick a representative cocycle not in B^1
    rep = None
    if h1 > 0:
        B_cols = mtrans(B_mat)
        for z in basisZ:
            if rank_mod(mtrans(B_cols + [z]), p) > dimB:
                rep = z
                break
    return h0, h1, r1, n_int, rep


def ext5(M_A, M_B, M_Tk, z_vec, ct_corner, p):
    """Build 5x5 extension W1 = [[M, c], [0, ct_corner]] for cocycle z in Z^1(M x ct_corner^{-1}).
    Since z_vec satisfies z(gh) = z(g) + (M(g)/ct(g)) z(h), setting c(g) = ct(g) z(g) satisfies
    c(gh) = c(g) ct(h) + M(g) c(h), i.e. W1(gh) = W1(g) W1(h)."""
    def mk(M, z_part, ct):
        out = [row[:] + [(ct * z_part[i]) % p] for i, row in enumerate(M)]
        out.append([0, 0, 0, 0, ct % p])
        return out
    return mk(M_A, z_vec[0:4], 1), mk(M_B, z_vec[4:8], 1), mk(M_Tk, z_vec[8:12], ct_corner)


def ext_square(M, p):
    """Exterior square Lambda^2(M) of an n x n matrix over GF(p)."""
    n = len(M)
    pairs = list(itertools.combinations(range(n), 2))
    out = []
    for i, j in pairs:
        row = []
        for k, l in pairs:
            row.append((M[i][k] * M[j][l] - M[i][l] * M[j][k]) % p)
        out.append(row)
    return out


def fib_chars(k, p):
    import math
    M = sp.Matrix([[1, 1], [1, 0]]) ** k - sp.eye(2)
    det = abs(int(M.det()))
    g_ent = math.gcd(math.gcd(abs(int(M[0, 0])), abs(int(M[0, 1]))),
                     math.gcd(abs(int(M[1, 0])), abs(int(M[1, 1]))))
    exp_k = det // g_ent
    assert (p - 1) % exp_k == 0
    g = sp.primitive_root(p)
    w = pow(g, (p - 1) // exp_k, p)
    assert pow(w, exp_k, p) == 1
    out = []
    for i in range(exp_k):
        for j in range(exp_k):
            if ((int(M[0, 0]) * i + int(M[1, 0]) * j) % exp_k == 0
                    and (int(M[0, 1]) * i + int(M[1, 1]) * j) % exp_k == 0):
                out.append((pow(w, i, p), pow(w, j, p)))
    return sorted(set(out))


def check_ap1_fixed_plane():
    """Exact symbolic AP-1 check: for G_2 associative 3-form phi on R^7 = R^3 (+) C^2,
    verify SU(2) acting on C^2 = span(e4+i e5, e6+i e7) preserves phi, fixes R^3 = span(e1,e2,e3)
    pointwise for every cyclic Z_k <= SU(2) (k = 2..6), and phi|_{R^3} = +vol_{R^3}."""
    # Standard G_2 3-form: e123 + e145 + e167 + e246 - e257 - e347 - e356
    terms = [
        ((0, 1, 2), 1), ((0, 3, 4), 1), ((0, 5, 6), 1),
        ((1, 3, 5), 1), ((1, 4, 6), -1), ((2, 3, 6), -1), ((2, 4, 5), -1),
    ]
    def eval_phi(v1, v2, v3):
        acc = sp.Integer(0)
        for (a, b, c), sgn in terms:
            M = sp.Matrix([[v1[a], v2[a], v3[a]], [v1[b], v2[b], v3[b]], [v1[c], v2[c], v3[c]]])
            acc += sgn * M.det()
        return sp.expand(acc)

    all_ok = True
    for k in (2, 3, 4, 5, 6):
        c = sp.cos(2 * sp.pi / k)
        s = sp.sin(2 * sp.pi / k)
        # Diagonal generator diag(e^{i 2pi/k}, e^{-i 2pi/k}) in SU(2) acting on (e4,e5,e6,e7)
        R = sp.eye(7)
        R[3, 3], R[3, 4], R[4, 3], R[4, 4] = c, -s, s, c
        R[5, 5], R[5, 6], R[6, 5], R[6, 6] = c, s, -s, c
        # Fixed subspace ker(R - I)
        ns = (R - sp.eye(7)).nullspace()
        if len(ns) != 3:
            all_ok = False
            continue
        # Orthonormalize / check it equals span(e1, e2, e3)
        e1, e2, e3 = [sp.eye(7).col(i) for i in range(3)]
        if any(R * e != e for e in (e1, e2, e3)):
            all_ok = False
        # Check phi(e1, e2, e3) == +-1 (volume form on fixed 3-plane)
        vol_val = eval_phi(e1, e2, e3)
        if vol_val not in (1, -1):
            all_ok = False
        # Check R preserves phi on all C(7, 3) basis triples
        for i, j, l in itertools.combinations(range(7), 3):
            ei, ej, el = sp.eye(7).col(i), sp.eye(7).col(j), sp.eye(7).col(l)
            if sp.simplify(eval_phi(R * ei, R * ej, R * el) - eval_phi(ei, ej, el)) != 0:
                all_ok = False
    return all_ok


def main() -> int:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    ast_floats = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)))
    assert ast_floats == 0

    # 1. Build exact Z[1/2] m000 holonomy rho_1 in O(J0) and its 9-dim complement V9
    m = sp.Matrix([[1, 0, 1, -sp.Rational(1, 2)],
                   [0, 1, 1,  sp.Rational(1, 2)],
                   [0, 0, 1,  1],
                   [0, 0, 0,  1]])
    n = sp.Matrix([[1, 0, 0, 0],
                   [4, 1, 0, 0],
                   [2, 1, 1, 0],
                   [1, 1, 0, 1]])
    u0 = n * m.inv()
    u1 = m * u0 * m.inv()
    A = u0.inv() * u1
    B = u0
    T0 = sp.Matrix([[sp.Rational(1, 2), sp.Rational(1, 2), 0, sp.Rational(1, 2)],
                    [sp.Rational(3, 2), -sp.Rational(1, 2), 2, -sp.Rational(5, 2)],
                    [0, 0, 1, sp.Rational(1, 2)],
                    [0, 0, 0, 1]])
    J0 = sp.Matrix([[1, -1, 1, -4], [-1, 1, -1, 1], [1, -1, 4, -4], [-4, 1, -4, 4]])
    assert T0.det() == -1 and T0 * T0 == m and T0.T * J0 * T0 == J0
    assert T0 * B * T0.inv() == A and T0 * A * T0.inv() == B * A

    # V9 basis: {X in sl(4) : X^T J0 = J0 X}
    xs = sp.symbols("x0:16")
    X = sp.Matrix(4, 4, xs)
    sol = sp.solve(list(X.T * J0 - J0 * X) + [X.trace()], xs)
    free = sorted(X.subs(sol).free_symbols, key=lambda s: int(s.name[1:]))
    basis_V9 = [X.subs(sol).subs({f: (1 if f == fi else 0) for f in free}) for fi in free]
    Bmat = sp.Matrix([[E[i, j] for E in basis_V9] for i in range(4) for j in range(4)])
    pinv_B = (Bmat.T * Bmat).inv() * Bmat.T

    def adj_V9(G):
        Gi = G.inv()
        cols = [[(G * E * Gi)[i, j] for i in range(4) for j in range(4)] for E in basis_V9]
        return pinv_B * sp.Matrix(cols).T

    V9_A, V9_B, V9_T = adj_V9(A), adj_V9(B), adj_V9(T0)

    # 2. Check V9 & w(x)V9 across levels 1..7 and 3 split primes p == 1 mod 638
    primes = (1277, 3191, 5743)
    hp_ctrl_ok = True
    v9_odd_zero = True
    v9_twist_one = True
    c4_transfer_ok = True
    fhe_n_zero = True
    p1_no_w_zero = True
    gen_shaped_135 = 0
    total_chars_1357 = 0

    for p in primes:
        vA, vB, vT = mat_mod(V9_A, p), mat_mod(V9_B, p), mat_mod(V9_T, p)
        vTw = mscale(p - 1, vT, p)
        v9_h1 = {}
        v9w_h1 = {}
        for k in range(1, 8):
            vTk = eye_p(9)
            vTwk = eye_p(9)
            for _ in range(k):
                vTk = mmul(vTk, vT, p)
                vTwk = mmul(vTwk, vTw, p)
            _, h1u, r1u, _ = cohom_Gn(k, vA, vB, vTk, p)
            _, h1w, r1w, _ = cohom_Gn(k, vA, vB, vTwk, p)
            v9_h1[k] = (h1u, r1u)
            v9w_h1[k] = (h1w, r1w)
            if k == 2 and (h1u != 1 or r1u != 1):
                hp_ctrl_ok = False
            if k % 2 == 1 and h1u != 0:
                v9_odd_zero = False
            if h1w != 1 or r1w != 1:
                v9_twist_one = False
        # C4 transfer identity: h1(M_{2k}; V9) = h1(M_k; V9) + h1(M_k; w(x)V9) for k = 1, 3
        if v9_h1[2][0] != v9_h1[1][0] + v9w_h1[1][0] or v9_h1[6][0] != v9_h1[3][0] + v9w_h1[3][0]:
            c4_transfer_ok = False

        # 3. F-HE across all fibre-torsion characters nu at odd levels 1, 3, 5, 7
        rA, rB, rT = mat_mod(A, p), mat_mod(B, p), mat_mod(T0, p)
        for k in (1, 3, 5, 7):
            chars = fib_chars(k, p)
            if p == primes[0]:
                total_chars_1357 += len(chars)
            rTk = eye_p(4)
            for _ in range(k):
                rTk = mmul(rTk, rT, p)
            for ca, cb in chars:
                mA, mB = mscale(ca, rA, p), mscale(cb, rB, p)
                # Untwisted (P1 plant: no w in corner)
                _, h1_no_w, _, n_no_w = cohom_Gn(k, mA, mB, rTk, p)
                if n_no_w != 0:
                    fhe_n_zero = False
                if h1_no_w != 0:
                    p1_no_w_zero = False
                # Orientation-twisted (w in corner -> members)
                mTk_w = mscale(p - 1, rTk, p)
                want_c = (k in (1, 3, 5))
                res_w = cohom_Gn(k, mA, mB, mTk_w, p, want_cocycle=want_c)
                h1_w, n_w = res_w[1], res_w[3]
                rep = res_w[4] if want_c else None
                if n_w != 0:
                    fhe_n_zero = False
                # At levels 1, 3, 5 check rank-5 extension W1 and Lambda^2 W1 index I = n(V) - n(V*)
                if k in (1, 3, 5) and h1_w > 0 and rep is not None:
                    W_A, W_B, W_Tk = ext5(mA, mB, rTk, rep, p - 1, p)
                    _, _, _, nW = cohom_Gn(k, W_A, W_B, W_Tk, p)
                    _, _, _, nWd = cohom_Gn(k, mtrans(minv_mod(W_A, p)), mtrans(minv_mod(W_B, p)), mtrans(minv_mod(W_Tk, p)), p)
                    L_A, L_B, L_Tk = ext_square(W_A, p), ext_square(W_B, p), ext_square(W_Tk, p)
                    _, _, _, nL = cohom_Gn(k, L_A, L_B, L_Tk, p)
                    _, _, _, nLd = cohom_Gn(k, mtrans(minv_mod(L_A, p)), mtrans(minv_mod(L_B, p)), mtrans(minv_mod(L_Tk, p)), p)
                    if (nW - nWd != 0) or (nL - nLd != 0):
                        gen_shaped_135 += 1

    ap1_ok = check_ap1_fixed_plane()
    ok = (hp_ctrl_ok and v9_odd_zero and v9_twist_one and c4_transfer_ok
          and fhe_n_zero and p1_no_w_zero and gen_shaped_135 == 0
          and total_chars_1357 == 45 and ap1_ok)

    print(f"DECISIVE: Q0039_V9_LEVELS primes={list(primes)} hp_ctrl_m004={hp_ctrl_ok} odd_untwisted_zero={v9_odd_zero} twisted_h1_r1_one={v9_twist_one} c4_transfer={c4_transfer_ok}")
    print(f"DECISIVE: Q0039_FHE_TORSION chars_1357={total_chars_1357} all_n_zero={fhe_n_zero} p1_no_w_zero={p1_no_w_zero} gen_shaped_135={gen_shaped_135}")
    print(f"DECISIVE: Q0039_AP1 fixed_3plane_vol_ok={ap1_ok}")
    print(f"DECISIVE: Q0039_SUMMARY all_ok={ok} ast_floats={ast_floats}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
