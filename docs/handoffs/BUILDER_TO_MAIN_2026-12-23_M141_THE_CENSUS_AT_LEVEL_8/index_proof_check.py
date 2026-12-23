#!/usr/bin/env python3
"""The steps of THE_MIRRORS_INDEX_V2.md that a machine can check: exact where they are algebra (sympy), numeric where said. No data.

    python3 index_proof_check.py"""
import mpmath as mp
import numpy as np
import sympy as sp

I, r3 = sp.I, sp.sqrt(3)
w, p = (-1 + I * r3) / 2, (1 + I * r3) / 2
A, B, P = sp.Matrix([[1, 1], [0, 1]]), sp.Matrix([[1, 0], [-w, 1]]), sp.Matrix([[1, p], [0, 1]])
sx, sy, sz = sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -I], [I, 0]]), sp.Matrix([[1, 0], [0, -1]])
zero = lambda m: sp.simplify(sp.expand(m)) == sp.zeros(*m.shape)


def tau(g):
    return P * g.conjugate() * P.inv()


def word(s):
    m = sp.eye(2)
    for c in s:
        m = m * {"a": A, "b": B, "A": A.inv(), "B": B.inv()}[c]
    return m.applyfunc(sp.expand)


def main():
    # step 1: the group
    long = word("BabAAbaB")
    assert zero(tau(A) - A) and zero(tau(B) - B * A * B.inv()) and zero(P * P.conjugate() - A)
    assert zero(word("aBAba") - word("baBAb"))
    assert zero(long + sp.Matrix([[1, -long[0, 1]], [0, 1]])) and sp.simplify(sp.Abs(long[0, 1]) - 2 * r3) == 0
    assert zero(tau(long) - long.inv())
    print("1. T T = a; T a T^-1 = a; T b T^-1 = b a b^-1; the longitude's matrix is", long.tolist(), "and T inverts it")
    # step 2: the spinor's rotation. V(q, s) = [[q, -s], [conj s, conj q]] / n, q = c z + d, s = c t; at (T g T^-1, T P) both are conjugate
    a, b, c, d, z = sp.symbols("a b c d z")
    t = sp.symbols("t", positive=True)
    g = P * sp.Matrix([[a, b], [c, d]]).conjugate() * P.inv()
    q2 = sp.expand(g[1, 0] * (sp.conjugate(z) + p) + g[1, 1])
    assert sp.simplify(q2 - sp.conjugate(c * z + d)) == 0 and sp.simplify(g[1, 0] - sp.conjugate(c)) == 0
    q, s = sp.symbols("q s")
    v = lambda q, s: sp.Matrix([[q, -s], [sp.conjugate(s), sp.conjugate(q)]])
    assert zero(v(sp.conjugate(q), sp.conjugate(s)) * sy - sy * v(q, s))
    print("2. U(T g T^-1, T P) sigma_y = sigma_y U(g, P), for every g in SL(2, C)")
    # step 3: the operator on the cylinder
    x, y = sp.symbols("k_x k_y", real=True)
    a_k = lambda x, y: sz * (I * x * sx + I * y * sy)
    assert zero(a_k(x, y) - (-x * sy + y * sx)) and zero(a_k(x, y) - a_k(x, y).H) and zero(a_k(x, y) ** 2 - (x ** 2 + y ** 2) * sp.eye(2))
    assert zero(sz * a_k(x, y) + a_k(x, y) * sz) and zero(sy * a_k(x, y) * sy - a_k(x, -y)) and zero(sy * sz + sz * sy)
    k = sp.Symbol("k", positive=True)
    assert zero(a_k(k, 0) * sp.Matrix([1, -I]) - k * sp.Matrix([1, -I]))
    print("3. A = -k_x sigma_y + k_y sigma_x: hermitian, A A = |k|^2, sigma_t reverses it, and sigma_y carries A(k) to A(conj k)")
    # step 7: the sum, by Hurwitz's zeta function, exactly at s = 0 and against the sum itself at s = 2
    al = sp.symbols("alpha", positive=True)
    h = lambda q: sp.Rational(1, 2) - q
    assert sp.simplify(h(al / 2) - h((al + 1) / 2) + h((1 - al) / 2) - h((2 - al) / 2)) == 1
    mp.mp.dps = 30
    f = lambda s, u: mp.mpf(2) ** -s * (mp.zeta(s, u / 2) - mp.zeta(s, (u + 1) / 2) + mp.zeta(s, (1 - u) / 2) - mp.zeta(s, (2 - u) / 2))
    for u in (mp.mpf(1) / 48, mp.mpf(1) / 3, mp.mpf("0.9")):
        direct = mp.nsum(lambda n: (-1) ** int(n) * (n + u) ** -2, [0, mp.inf]) + mp.nsum(lambda n: (-1) ** int(n) * (n + 1 - u) ** -2, [0, mp.inf])
        assert abs(direct - f(2, u)) < mp.mpf(10) ** -15 and abs(f(0, u) - 1) < mp.mpf(10) ** -25
    print("7. the alternating sum is 1 at s = 0 for every alpha in (0, 1)")
    # step 6, on made-up cusps: the lines and X in random bases; the signature of A on m = +1 from matrices, against the signs
    rng = np.random.default_rng(0)
    for _ in range(200):
        n = int(rng.integers(1, 6))
        al = rng.uniform(0.02, 0.98, n)
        eps = rng.choice([-1, 1], n)
        u, _ = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
        x = u @ np.diag(eps * np.exp(1j * np.pi * al)) @ u.conj().T
        for j in range(-3, 4):                                  # the terms with k = 2 pi (j + alpha), one line at a time
            for i in range(n):
                k = 2 * np.pi * (j + al[i])
                m = (np.exp(-0.5j * k) * (u[:, i].conj() @ x @ u[:, i])) * np.array([[0, -1j], [1j, 0]])
                e, vec = np.linalg.eigh(m)
                assert np.allclose(m @ m, np.eye(2)) and np.allclose(e, [-1, 1])
                got = (vec[:, 1].conj() @ (-k * np.array([[0, -1j], [1j, 0]])) @ vec[:, 1]).real
                assert np.isclose(got, -eps[i] * (-1) ** j * k)
    print("6. on m = +1 the line's eigenvalue of A is  - sign (-1)^n (k): checked on 200 made-up cusps")


if __name__ == "__main__":
    main()
