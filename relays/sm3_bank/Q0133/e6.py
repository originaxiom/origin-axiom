"""card Q0133: Bourbaki E_6, its 27, the Cartan vectors, discrete residuals, matter parity, stabilisers (sm3)"""
from fractions import Fraction as Fr
from itertools import combinations, product
import sympy as sp

EDGES = [(1, 3), (3, 4), (4, 2), (4, 5), (5, 6)]
A = sp.zeros(6, 6)
for i in range(6):
    A[i, i] = 2
for i, j in EDGES:
    A[i - 1, j - 1] = A[j - 1, i - 1] = -1


def weights():
    top = (1, 0, 0, 0, 0, 0)
    seen, todo = {top}, [top]
    while todo:
        w = todo.pop()
        for i in range(6):
            if w[i] > 0:
                n = tuple(int(w[k] - A[i, k]) for k in range(6))
                if n not in seen:
                    seen.add(n)
                    todo.append(n)
    return sorted(seen, reverse=True)


def roots():
    """roots in simple-root coordinates c, by s_i(c) = c - (sum_j c_j A_ji) e_i from the simple roots"""
    simple = [tuple(1 if k == i else 0 for k in range(6)) for i in range(6)]
    seen, todo = set(simple), list(simple)
    while todo:
        c = todo.pop()
        for i in range(6):
            d = sum(c[j] * A[j, i] for j in range(6))
            n = tuple(int(c[k] - (d if k == i else 0)) for k in range(6))
            if n not in seen:
                seen.add(n)
                todo.append(n)
    return seen


def pair(w, x):
    return sum(sp.Rational(w[k]) * x[k] for k in range(6))


def solve_dir(zero_coords, kill, norm_w, norm_val):
    """x with x_i = 0 for i in zero_coords, (A x)_j = 0 for j in kill, pair(norm_w, x) = norm_val (unique)"""
    x = sp.Matrix(sp.symbols("x1:7"))
    eqs = [x[i - 1] for i in zero_coords] + [(A[j - 1, :] * x)[0] for j in kill] + [pair(norm_w, x) - norm_val]
    sol = sp.solve(eqs, list(x), dict=True)
    assert len(sol) == 1 and len(sol[0]) == 6
    return sp.Matrix([sol[0][s] for s in x])


def snf_transform(M):
    """integer Smith form with transforms: returns (U, D, V) with U M V = D, U and V unimodular"""
    M = sp.Matrix(M)
    m, n = M.shape
    U, V, D = sp.eye(m), sp.eye(n), M.copy()
    t = 0
    while t < min(m, n):
        nz = [(abs(D[i, j]), i, j) for i in range(t, m) for j in range(t, n) if D[i, j] != 0]
        if not nz:
            break
        _, i, j = min(nz)
        D.row_swap(t, i); U.row_swap(t, i)
        D.col_swap(t, j); V.col_swap(t, j)
        done = False
        while not done:
            done = True
            for i in range(t + 1, m):
                q = D[i, t] // D[t, t]
                if q:
                    D[i, :] = D[i, :] - q * D[t, :]; U[i, :] = U[i, :] - q * U[t, :]
                if D[i, t] != 0:
                    D.row_swap(t, i); U.row_swap(t, i); done = False
            for j in range(t + 1, n):
                q = D[t, j] // D[t, t]
                if q:
                    D[:, j] = D[:, j] - q * D[:, t]; V[:, j] = V[:, j] - q * V[:, t]
                if D[t, j] != 0:
                    D.col_swap(t, j); V.col_swap(t, j); done = False
            if done:
                bad = [(i, j) for i in range(t + 1, m) for j in range(t + 1, n) if D[i, j] % D[t, t] != 0]
                if bad:
                    i, _ = bad[0]
                    D[t, :] = D[t, :] + D[i, :]; U[t, :] = U[t, :] + U[i, :]
                    done = False
        if D[t, t] < 0:
            D[t, :] = -D[t, :]; U[t, :] = -U[t, :]
        t += 1
    assert U * M * V == D
    return U, D, V


def count_solutions(M, c):
    """|{x in R^n / Z^n : M x = c mod Z^m}| for an integer matrix M of rank n; 0 when inconsistent"""
    U, D, V = snf_transform(M)
    m, n = M.shape
    cc = U * sp.Matrix(c)
    r = sum(1 for k in range(min(m, n)) if D[k, k] != 0)
    if r < n:
        return None
    if any(sp.Rational(cc[i]).q != 1 for i in range(n, m)):
        return 0
    out = 1
    for k in range(n):
        out *= int(D[k, k])
    return out


def saturated_basis(vs):
    """an integer basis of span(vs) cap Z^6"""
    M = sp.Matrix.hstack(*vs).T
    den = sp.ilcm(*[sp.Rational(t).q for t in M])
    M = (M * den).applyfunc(int)
    U, D, V = snf_transform(M.T)                 # M^T (6 x k) = U^-1 D V^-1; column space saturated = U^-1 first r cols
    r = sum(1 for k in range(min(D.shape)) if D[k, k] != 0)
    Ui = U.inv()
    return [Ui[:, k] for k in range(r)]


def setup(control=False):
    W = weights()
    psi = 3 * A.inv()[:, 0]
    P = {w: pair(w, psi) for w in W}
    nu = [w for w in W if P[w] == 1 and all(w[j - 1] == 0 for j in (3, 4, 5, 6))][0]
    chi = solve_dir([1], [3, 4, 5, 6], nu, -5)
    C = {w: pair(w, chi) for w in W}
    ec = [w for w in W if P[w] == 1 and C[w] == -1 and all(w[j - 1] == 0 for j in (3, 5, 6))][0]
    Y = solve_dir([1, 2], [3, 5, 6], ec, 1)
    eta = (3 * chi + 5 * psi) / 4 if control else (3 * chi - 5 * psi) / 4
    return W, psi, chi, Y, eta, nu, ec


TABLE = {"Q": ((1, 1, -1, -2), 6), "u^c": ((-4, 1, -1, -2), 3), "e^c": ((6, 1, -1, -2), 1), "d^c": ((2, 1, 3, 1), 3),
         "L": ((-3, 1, 3, 1), 2), "nu^c": ((0, 1, -5, -5), 1), "H_u": ((3, -2, 2, 4), 2), "D": ((-2, -2, 2, 4), 3),
         "H_d": ((-3, -2, -2, 1), 2), "Dbar": ((2, -2, -2, 1), 3), "N": ((0, 4, 0, -5), 1)}


def fields(W, psi, chi, Y, eta):
    q = {w: (6 * pair(w, Y), pair(w, psi), pair(w, chi), pair(w, eta)) for w in W}
    inv = {v[0]: k for k, v in TABLE.items()}
    return {w: inv.get(tuple(int(t) for t in q[w]), "?") for w in W}, q


def residual(Vbasis, vevs):
    B = sp.Matrix.hstack(*Vbasis)
    M = sp.Matrix([list(w) for w in vevs]) * B
    _, D, _ = snf_transform(M)
    out = 1
    for k in range(min(D.shape)):
        if D[k, k] != 0:
            out *= int(D[k, k])
    return out


def parity_count(Vbasis, F, W, vevs):
    B = sp.Matrix.hstack(*Vbasis)
    rows, rhs = [], []
    for j in (3, 5, 6):
        rows.append(list(A[j - 1, :] * B)); rhs.append(0)
    for w in W:
        if F[w] in ("H_u", "H_d") or w in vevs:
            rows.append(list(sp.Matrix([list(w)]) * B)); rhs.append(0)
        elif F[w] in ("Q", "u^c", "d^c", "L", "e^c"):
            rows.append(list(sp.Matrix([list(w)]) * B)); rhs.append(sp.Rational(1, 2))
    return count_solutions(sp.Matrix(rows), rhs)
