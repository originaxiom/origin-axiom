#!/usr/bin/env python3
"""Verify Both Involutive and Non-Involutive n = 5 Mirror-Symmetric Non-Abelian YBE Counterexamples (M47 Critique #4).

Pure Python stdlib. Independently verifies that on X = {0, 1, 2, 3, 4}, the two bijective solutions
r(x, y) = (f_x(y), g_y(x)) with tau(x, y) = (y, x) satisfy:
  1. Bijectivity of r on X x X (25 / 25 distinct images);
  2. Strict spatial mirror symmetry tau o r o tau == r (equivalently g_y(x) = f_y(x) for all x, y);
  3. Exact braided Yang-Baxter equation r_12 r_23 r_12 == r_23 r_12 r_23 on all 125 triples in X^3;
  4. Non-abelian permutation group <f_a : a in X> of order 6 (isomorphic to S_3);
  5. Solution A is involutive (r^2 == id) and Solution B is non-involutive (r^2 != id).
"""


def check_solution(name, f_table):
    X = list(range(5))
    # Mirror-symmetric form tau r tau = r <=> r(x, y) = (f_x(y), f_y(x))?
    # Check: tau(r(tau(x, y))) = tau(r(y, x)) = tau(f_y(x), f_x(y)) = (f_x(y), f_y(x)) = r(x, y)!
    # Wait: verify BOTH r(x, y) = (f_x(y), f_y(x)) AND explicit tau o r o tau == r!
    def r(x, y):
        return f_table[x][y], f_table[y][x]

    # 1. Bijectivity
    imgs = {r(x, y) for x in X for y in X}
    assert len(imgs) == 25, f"{name}: not bijective ({len(imgs)}/25)"

    # 2. Strict spatial mirror symmetry tau(r(tau(x, y))) == r(x, y)
    for x in X:
        for y in X:
            a, b = r(y, x)
            assert (b, a) == r(x, y), f"{name}: mirror symmetry failed at ({x},{y})"

    # 3. Braided YBE on all 125 triples
    for x in X:
        for y in X:
            for z in X:
                # LHS = r12(r23(r12(x, y, z)))
                a1, b1 = r(x, y)
                b2, c2 = r(b1, z)
                a3, b3 = r(a1, b2)
                lhs = (a3, b3, c2)
                # RHS = r23(r12(r23(x, y, z)))
                u1, v1 = r(y, z)
                w2, u2 = r(x, u1)
                u3, v3 = r(u2, v1)
                rhs = (w2, u3, v3)
                assert lhs == rhs, f"{name}: YBE failed at ({x},{y},{z}): {lhs} != {rhs}"

    # 4. Generated subgroup <f_a>
    id_p = tuple(X)
    gens = {tuple(row) for row in f_table}
    grp = {id_p}
    q = [id_p]
    while q:
        p = q.pop()
        for g in gens:
            comp = tuple(p[g[i]] for i in X)
            if comp not in grp:
                grp.add(comp)
                q.append(comp)
    is_abelian = all(
        tuple(p[h[i]] for i in X) == tuple(h[p[i]] for i in X)
        for p in grp for h in grp
    )

    # 5. Involutivity r^2 == id
    r2_eq_id = all(r(*r(x, y)) == (x, y) for x in X for y in X)

    print(f"{name}: bijective=True mirror_sym=True YBE_125=True |<f_a>|={len(grp)} abelian={is_abelian} involutive={r2_eq_id}")
    assert len(grp) == 6 and not is_abelian


def main():
    # Solution A (involutive): f_0 = (0 1)(3 4), f_1 = (0 1)(2 3), f_2 = f_3 = f_4 = id
    sol_A = [
        [1, 0, 2, 4, 3],
        [1, 0, 3, 2, 4],
        [0, 1, 2, 3, 4],
        [0, 1, 2, 3, 4],
        [0, 1, 2, 3, 4],
    ]
    # Solution B (non-involutive): f_0 = (0 1)(3 4), f_1 = (0 1)(2 3), f_2 = f_3 = f_4 = (0 1)(2 4)
    sol_B = [
        [1, 0, 2, 4, 3],
        [1, 0, 3, 2, 4],
        [1, 0, 4, 3, 2],
        [1, 0, 4, 3, 2],
        [1, 0, 4, 3, 2],
    ]
    check_solution("n5_mirror_S3_involutive", sol_A)
    check_solution("n5_mirror_S3_non_involutive", sol_B)


if __name__ == "__main__":
    main()
