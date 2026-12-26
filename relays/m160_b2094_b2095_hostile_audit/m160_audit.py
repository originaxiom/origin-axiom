r"""Standalone zero-trust verification script for M160 (hostile audit of B2094 and B2095 14/15 count).

Imports ZERO code from main or peer branches. All group matrices, cohomology projectors,
polynomial identities, anomaly tables, and SM weight decompositions are built from scratch.
Strictly 0 of 19 (zero empirical data).
"""

import itertools
from collections import Counter
from fractions import Fraction
import numpy as np
import sympy as sp


def test_1_lemma_and_N_dependence():
    print("=" * 78)
    print("TEST 1 (Q1): Degree-2 Form Lemma & Exact Rank over Q for N = 4, 5, 6, 7")
    print("=" * 78)

    # 1A: Exact triangle-vs-edge incidence matrix of K_N: q_ij + q_ik + q_jk = 0
    for N in (4, 5, 6, 7):
        edges = list(itertools.combinations(range(N), 2))
        edge_idx = {e: idx for idx, e in enumerate(edges)}
        triples = list(itertools.combinations(range(N), 3))
        rows = []
        for i, j, k in triples:
            row = [0] * len(edges)
            row[edge_idx[(i, j)]] = 1
            row[edge_idx[(i, k)]] = 1
            row[edge_idx[(j, k)]] = 1
            rows.append(row)
        M = sp.Matrix(rows)
        rk = M.rank()
        nullity = len(edges) - rk
        det_str = f", det={M.det()}" if M.rows == M.cols else ""
        print(f"  K_{N}: {len(triples)} triples x {len(edges)} edges -> rank={rk}, nullity={nullity}{det_str}")
        if N == 4:
            assert nullity == 2
        else:
            assert nullity == 0

    # 1B: Exact symbolic verification of the cubic anomaly identity for N = 5
    # sum_{i<j} m_ij (x_i + x_j)^3 - sum_i n_i x_i^3 == 0 mod (sum x_i)
    xs = sp.symbols("x0:5")
    x4_sub = -(xs[0] + xs[1] + xs[2] + xs[3])
    pairs = list(itertools.combinations(range(5), 2))
    ms = sp.symbols("m0:10")
    ns = sp.symbols("n0:5")
    expr = sum(ms[idx] * (xs[i] + xs[j]) ** 3 for idx, (i, j) in enumerate(pairs)) - sum(
        ns[i] * xs[i] ** 3 for i in range(5)
    )
    poly = sp.Poly(sp.expand(expr.subs(xs[4], x4_sub)), xs[0], xs[1], xs[2], xs[3])
    unknowns = list(ms) + list(ns)
    eq_rows = []
    for coeff in poly.coeffs():
        eq_rows.append([sp.diff(coeff, u) for u in unknowns])
    A = sp.Matrix(eq_rows)
    rk = A.rank()
    ns_basis = A.nullspace()
    print(f"  N=5 exact cubic-anomaly linear system: {A.rows} monomials x {A.cols} unknowns -> rank={rk}, nullity={len(ns_basis)}")
    assert rk == 14 and len(ns_basis) == 1
    assert list(ns_basis[0]) == [1] * 15
    print(f"  N=5 unique null vector: {list(ns_basis[0])}")

    # 1C: General N >= 5 check: m_ij = c, n_i = (N-4) c
    for N in (4, 5, 6, 7):
        xsN = sp.symbols(f"y0:{N}")
        sub_last = -sum(xsN[:-1])
        pairsN = list(itertools.combinations(range(N), 2))
        lhs = sum((xsN[i] + xsN[j]) ** 3 for i, j in pairsN) - (N - 4) * sum(xsN[i] ** 3 for i in range(N))
        rem = sp.expand(lhs.subs(xsN[-1], sub_last))
        assert rem == 0
        print(f"  N={N}: sum_{{i<j}}(x_i+x_j)^3 - {N-4}*sum(x_i^3) == 0 on sum(x)=0: VERIFIED")

    # Also show N=4 counterexample with unequal m_ij and n_i = 0:
    y = sp.symbols("z0:4")
    c4 = sp.expand(((y[0] + y[1]) ** 3 + (y[2] + y[3]) ** 3).subs(y[3], -(y[0] + y[1] + y[2])))
    assert c4 == 0
    print("  N=4 counterexample: (x0+x1)^3 + (x2+x3)^3 == 0 on sum(x)=0 (unequal m_ij, n_i=0): VERIFIED")


def test_2_theorem4_every_order_and_brown_comparison():
    print("\n" + "=" * 78)
    print("TEST 2 (Q1): B2094 Theorem 4 (n=1..12, rule n=3..60) & Point vs Brown Check")
    print("=" * 78)

    subsets = [s for k in range(6) for s in itertools.combinations(range(5), k)]

    # Exact basis of 4D cubic and linear anomaly on sum x_i = 0 (20 independent cubics + 4 linears)
    rng = np.random.default_rng(42)
    test_xs = []
    for _ in range(25):
        v = rng.integers(-5, 6, size=4).tolist()
        v.append(-sum(v))
        test_xs.append(v)

    def point_counts(angles, n):
        """Return (matter_signed, boson_signed) for each of the 32 subsets at the point."""
        # T acts on direction j in {0, 1, -1} by exp(2pi i (n + 2j)/(2n)) = -z^j
        # On letter subset s, T acts by exp(2pi i sum_{r in s} angles[r] / (2n))
        matter = []
        boson = []
        for s in subsets:
            ang = sum(angles[r] for r in s) % (2 * n)
            # T * dir = +1 (even rung) iff (n + 2j + ang) % (2n) == 0
            # T * dir = -1 (odd rung)  iff (n + 2j + ang) % (2n) == n
            n_even_rung = sum((n + 2 * j + ang) % (2 * n) == 0 for j in (0, 1, -1))
            n_odd_rung = sum((n + 2 * j + ang) % (2 * n) == n for j in (0, 1, -1))
            if len(s) % 2 == 0:
                matter.append(-n_odd_rung)
                boson.append(+n_even_rung)
            else:
                matter.append(+n_even_rung)
                boson.append(-n_odd_rung)
        return matter, boson

    def brown_euler_whole(angles, n):
        """Whole-history Brown index: (1/n) sum_{r odd, 1<=r<2n} tr_TM(T^r) * mu(s)^r."""
        # Note: tr_TM(T^r) = -(1 + z^r + z^{-r}) for odd r, and sum of both special points gives factor 2/(2n)=1/n.
        # In the Euler characteristic chi = b_even - b_odd:
        # For even |s|: even rungs are bosons (+), odd rungs are matter (-), so chi = boson + matter.
        # For odd |s|: even rungs are matter (+), odd rungs are bosons (-), so chi = matter + boson.
        # Let's compute directly from complex roots of unity!
        z = np.exp(2j * np.pi / n)
        out = []
        for s in subsets:
            ang = sum(angles[r] for r in s) % (2 * n)
            mu = np.exp(2j * np.pi * ang / (2 * n))
            val = 0j
            for r in range(1, 2 * n, 2):
                tr_tm = -(1.0 + z ** r + z ** (-r))
                val += tr_tm * (mu ** r)
            val /= n
            assert abs(val.imag) < 1e-11
            out.append(int(round(val.real)))
        return out

    def is_4d_anomaly_free(matter):
        for x in test_xs:
            s1 = sum(m * sum(x[i] for i in s) for m, s in zip(matter, subsets))
            s3 = sum(m * (sum(x[i] for i in s) ** 3) for m, s in zip(matter, subsets))
            if s1 != 0 or s3 != 0:
                return False
        return True

    def blocks(angles):
        return tuple(sorted(Counter(angles).values(), reverse=True))

    print("  [A] Exhaustive scan n = 1..12 with measure standing (sum(angles) == n mod 2n):")
    for n in range(1, 13):
        sols = []
        for angles in itertools.combinations_with_replacement(range(2 * n), 5):
            if sum(angles) % (2 * n) != n:
                continue
            mat, bos = point_counts(angles, n)
            if not any(mat[idx] != 0 for idx, s in enumerate(subsets) if 0 < len(s) < 5):
                continue
            if is_4d_anomaly_free(mat):
                chi = brown_euler_whole(angles, n)
                # Verify exact identity: chi == -(matter + boson) for every subset!
                # Wait: check sign convention!
                # For even |s|: matter = -n_odd, boson = +n_even -> boson + matter = n_even - n_odd.
                # And (1/n) sum_{r odd} (-(1+z^r+z^-r)) mu^r = n_even - n_odd (Wait: check!).
                for idx, s in enumerate(subsets):
                    if len(s) % 2 == 0:
                        assert chi[idx] == bos[idx] + mat[idx], (n, angles, s, chi[idx], bos[idx], mat[idx])
                    else:
                        assert chi[idx] == mat[idx] + bos[idx], (n, angles, s, chi[idx], bos[idx], mat[idx])
                n_bos = sum(abs(b) for b in bos)
                mat_mults = sorted(set(abs(x) for x in mat))
                chi_matches_mat = all(chi[i] == mat[i] for i in range(len(subsets)))
                sols.append((angles, blocks(angles), mat_mults, n_bos, chi_matches_mat))
        expected_cnt = {1: 1, 2: 1, 3: 7}.get(n, 2)
        assert len(sols) == expected_cnt, (n, len(sols))
        print(f"    n={n:2d} (T^{2*n:2d}=1): {len(sols)} ways")
        for ang, blk, mm, nbos, cm in sols:
            flag = "" if cm else f"  <-- DIVERGES FROM BROWN INDEX (even_places={nbos}!)"
            print(f"      angles={ang} blocks={blk} |matter|={mm} even_places={nbos}{flag}")

    # Verify exact algebraic rule for n = 3..60
    for n in range(3, 61):
        S = {0, 1, n - 1}
        rule_sols = [
            a
            for a in itertools.combinations_with_replacement(sorted(S), 5)
            if sum(a) % n == 0 and all((x + y) % n in S for x, y in itertools.combinations(a, 2))
        ]
        assert len(rule_sols) == (7 if n == 3 else 2)
    print("  [B] Rule check n = 3..60: n=3 -> 7 ways; n=4..60 -> 2 ways each: VERIFIED")

    # Check relaxing measure to det(T) = +1 (up to a sign!) for n = 1..6
    print("  [C] Relaxing measure to det(T_letters) = +1 (sum(angles) == 0 mod 2n) for n = 1..6:")
    for n in range(1, 7):
        sols_plus = []
        for angles in itertools.combinations_with_replacement(range(2 * n), 5):
            if sum(angles) % (2 * n) != 0:
                continue
            mat, bos = point_counts(angles, n)
            if not any(mat[idx] != 0 for idx, s in enumerate(subsets) if 0 < len(s) < 5):
                continue
            if is_4d_anomaly_free(mat):
                sols_plus.append((angles, blocks(angles), sorted(set(abs(x) for x in mat)), sum(abs(b) for b in bos)))
        print(f"    n={n}: {len(sols_plus)} ways with det=+1: {[(b, m) for _, b, m, _ in sols_plus]}")

    # Check Line 4 ("exactly one dimension") on B2094 (whole-gen polynomial prod(1 - e^{x_i}))
    print("  [D] Line 4 (anomaly-free dimensions D=2..16) for B2094 whole-generation spectrum (N=3..9):")
    for N in range(3, 10):
        xs_N = []
        for _ in range(8):
            v = rng.integers(-4, 5, size=N - 1).tolist()
            v.append(-sum(v))
            xs_N.append(v)
        subs_N = [s for k in range(N + 1) for s in itertools.combinations(range(N), k)]
        good_all = []
        good_4div = []
        for D in range(2, 18, 2):
            ok = True
            for x in xs_N:
                for d in range(D // 2 + 1, -1, -2):
                    val = sum(((-1) ** len(s)) * (sum(x[i] for i in s) ** d) for s in subs_N)
                    if val != 0:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                good_all.append(D)
                if D % 4 == 0:
                    good_4div.append(D)
        print(f"    N={N}: all D in 2..16 -> {good_all}; with D % 4 == 0 (own-opposite) -> {good_4div}")
        if N == 5:
            assert good_all == [2, 4, 6, 10, 14]
            assert good_4div == [4]


def test_3_and_4_pa3_crystal_and_global_cohomology():
    print("\n" + "=" * 78)
    print("TEST 3 & 4 (Q3, Q4): Single Tick LP(n=3) = Pa-3 Crystal & Global Cohomology")
    print("=" * 78)

    # Space group #205 Pa-3 generators on R^3 / Z^3:
    # A(x,y,z) = (1/2 - x, -y, 1/2 + z)
    # B(x,y,z) = (1/2 + x, 1/2 - y, -z)
    # T(x,y,z) = (-z, -x, -y)   (Wait: check T A T^-1 = B A and T B T^-1 = A!)
    def make_aff(M, t):
        G = np.eye(4, dtype=object)
        for i in range(3):
            for j in range(3):
                G[i, j] = Fraction(M[i][j])
            G[i, 3] = Fraction(t[i])
        return G

    def aff_mul(X, Y):
        return X @ Y

    def aff_inv(X):
        M = X[:3, :3].T  # orthogonal
        t = -(M @ X[:3, 3])
        return make_aff([[M[i, j] for j in range(3)] for i in range(3)], t)

    def aff_mod_Z3(X):
        Y = X.copy()
        for i in range(3):
            Y[i, 3] = Y[i, 3] - int(np.floor(float(Y[i, 3])))
        return Y

    # Standard Pa-3: cyclic perm C(x,y,z) = (y,z,x) or (z,x,y), T = -C
    # Let's check which orientation gives T A T^-1 = B A and T B T^-1 = A (mod Z^3 or exact in group)!
    # A_lin = diag(-1, -1, 1), B_lin = diag(1, -1, -1), (BA)_lin = diag(-1, 1, -1)
    # Need T_lin * A_lin * T_lin^-1 = (BA)_lin = diag(-1, 1, -1) -> index 3 goes to 2!
    # Need T_lin * B_lin * T_lin^-1 = A_lin = diag(-1, -1, 1) -> index 1 goes to 3!
    # So T_lin sends e_1 -> -e_3, e_2 -> -e_1, e_3 -> -e_2! i.e. T(x,y,z) = (-y, -z, -x)!
    T_lin = [[0, -1, 0], [0, 0, -1], [-1, 0, 0]]
    A_lin = [[-1, 0, 0], [0, -1, 0], [0, 0, 1]]
    B_lin = [[1, 0, 0], [0, -1, 0], [0, 0, -1]]

    # Find half-integer translations for A, B so that T A T^-1 = B A and T B T^-1 = A EXACTLY (not just mod Z^3)!
    # Try A_t = (1/2, 0, 1/2), B_t = (1/2, 1/2, 0)? Wait:
    # Let's solve exactly for A_t, B_t in {0, 1/2, -1/2}^3 with A, B glide-free (screws, A^2 = (0,0,1), B^2 = (1,0,0)):
    # A(x,y,z) = (1/2 - x, -y, 1/2 + z) -> A^2(x,y,z) = (x, y, z+1)
    # B(x,y,z) = (1/2 + x, 1/2 - y, -z) -> B^2(x,y,z) = (x+1, y, z)
    # Check T B T^-1 vs A:
    # T^-1(x,y,z) = (-z, -x, -y)
    # B(T^-1(x,y,z)) = (1/2 - z, 1/2 + x, y)
    # T(B(T^-1(x,y,z))) = (-1/2 - x, -y, -1/2 + z) -> differs from A by (-1, 0, -1)!
    # Let's shift origin or pick signs: A = (-x - 1/2, -y, z - 1/2), B = (x + 1/2, -y + 1/2, -z)!
    found_pa3 = None
    vals = [Fraction(k, 2) for k in (-1, 0, 1)]
    for ta in itertools.product(vals, repeat=3):
        if ta[2] == 0:
            continue  # screw along z
        A = make_aff(A_lin, ta)
        for tb in itertools.product(vals, repeat=3):
            if tb[0] == 0:
                continue  # screw along x
            B = make_aff(B_lin, tb)
            T = make_aff(T_lin, (0, 0, 0))
            Ti = aff_inv(T)
            if np.array_equal(aff_mul(aff_mul(T, B), Ti), A) and np.array_equal(
                aff_mul(aff_mul(T, A), Ti), aff_mul(B, A)
            ):
                found_pa3 = (A, B, T)
                break
        if found_pa3:
            break
    assert found_pa3 is not None, "Could not find exact Pa-3 realization!"
    A, B, T = found_pa3
    Ti = aff_inv(T)
    Ai = aff_inv(A)
    Bi = aff_inv(B)
    # Verify exact relations in R^3 (no mod Z^3 needed!)
    assert np.array_equal(aff_mul(aff_mul(T, A), Ti), aff_mul(B, A))
    assert np.array_equal(aff_mul(aff_mul(T, B), Ti), A)
    T6 = np.eye(4, dtype=object)
    for _ in range(6):
        T6 = aff_mul(T6, T)
    assert np.array_equal(T6, np.eye(4, dtype=object))
    # Verify commutator ell = A B A^-1 B^-1 and T ell T^-1 = ell^-1
    ell = aff_mul(aff_mul(aff_mul(A, B), Ai), Bi)
    ell_inv = aff_inv(ell)
    assert np.array_equal(aff_mul(aff_mul(T, ell), Ti), ell_inv)
    print(f"  Exact Pa-3 (#205) realization verified: A_t={list(A[:3,3])}, B_t={list(B[:3,3])}, T_t={list(T[:3,3])}")
    print(f"  Exact commutator ell = [A, B]: linear=I_3? {np.array_equal(ell[:3,:3], np.eye(3, dtype=object))}, translation={list(ell[:3,3])}")
    assert np.array_equal(ell[:3, :3], np.eye(3, dtype=object)) and any(v != 0 for v in ell[:3, 3])
    # Verify T*ell has order 6 and fixes a distinct special point from T (which fixes (0,0,0)):
    Tell = aff_mul(T, ell)
    Tell6 = np.eye(4, dtype=object)
    for _ in range(6):
        Tell6 = aff_mul(Tell6, Tell)
    assert np.array_equal(Tell6, np.eye(4, dtype=object))
    # Fixed point of Tell: (I - M) p = t
    M_I = np.array([[float(1 if i == j else 0) - float(Tell[i, j]) for j in range(3)] for i in range(3)])
    p2 = np.linalg.solve(M_I, np.array([float(Tell[i, 3]) for i in range(3)]))
    print(f"  Two special points: p1=(0, 0, 0), p2=({p2[0]:.3f}, {p2[1]:.3f}, {p2[2]:.3f}); (T*ell)^6 = I verified")
    print("  1D singular Z_3 axis fixed by T^2, T^4: diagonal line x = y = z (connecting p1 and p2!)")

    # Verify finite closures for n=1 and n=2 vs infinite flat n=3 (Q3):
    # Gamma_n = <A, B, T | T A T^-1 = B A, T B T^-1 = A, T^(2n) = 1>
    # For n=1: T^2 = 1 -> T^2(B) = B => T(A) = B => B A = B => A = 1 => B = 1 => Gamma_1 = Z_2 (order 2)!
    # For n=2: T^4 = 1 -> T^2(B) = BA, T^3(B) = A BA, T^4(B) = BA A BA = B!
    # Wait: check finite quotient / order for n=2 using matrix reps / BFS on word rewriting?
    # Better: check H = [[1,1],[1,0]] (the LP action on abelianized torus Z^2):
    H = sp.Matrix([[1, 1], [1, 0]])
    print("  LP monodromy H = [[1,1],[1,0]] abelianized torsion |det(H^(2n) - I)|:")
    for n in range(1, 7):
        d = int(abs((H ** (2 * n) - sp.eye(2)).det()))
        geom = {1: "spherical (collapses to Z_2)", 2: "spherical (finite)", 3: "FLAT (Pa-3, |H_1(cover)|=16)", 4: "hyperbolic", 5: "hyperbolic", 6: "hyperbolic"}[n]
        print(f"    n={n} (T^{2*n}=1): |det(H^{2*n} - I)| = {d:4d}  [{geom}]")

    # Now generate the EXACT 24-element point group T_h = <A_lin, B_lin, T_lin> in O(3)
    # AND keep track of the character chi(g) = mu^{deg_T(g)} (since H_1(Pa-3; Z) = Z_6 generated by T!)
    A_m = np.array(A_lin, dtype=int)
    B_m = np.array(B_lin, dtype=int)
    T_m = np.array(T_lin, dtype=int)
    gens = [("A", A_m, 0), ("B", B_m, 0), ("T", T_m, 1)]
    group = {tuple(np.eye(3, dtype=int).ravel()): (np.eye(3, dtype=int), 0)}
    queue = [(np.eye(3, dtype=int), 0)]
    while queue:
        M, degT = queue.pop(0)
        for _, G, dG in gens:
            MG = M @ G
            key = tuple(MG.ravel())
            ndeg = (degT + dG) % 6
            if key not in group:
                group[key] = (MG, ndeg)
                queue.append((MG, ndeg))
            else:
                # Verify T-exponent mod 6 is well-defined on the entire point group T_h!
                assert group[key][1] == ndeg, "Inconsistent T-exponent on T_h!"
    assert len(group) == 24
    print(f"  Point group T_h of Pa-3: |G| = {len(group)} elements; T-exponent mod 6 is a well-defined homomorphism T_h -> Z_6!")

    # Compute EXACT global equivariant cohomology H^p(T^3; TM (x) C_chi)^{T_h} for p = 0,1,2,3
    # and all 6 characters chi_r(g) = exp(2pi i r * degT(g) / 6), r = 0..5!
    # Matrix of g on Lambda^p(R^3):
    def rep_lambda_p(g, p):
        if p == 0:
            return np.array([[1.0]])
        if p == 1:
            return g.astype(float)
        if p == 2:
            # Cofactor matrix = det(g) * (g^-1)^T = det(g) * g (since g orthogonal!)
            return np.linalg.det(g) * g.astype(float)
        if p == 3:
            return np.array([[np.linalg.det(g)]])

    print("\n  [Global Cohomology on Whole Flat Orbifold LP(n=3) = R^3 / Pa-3]")
    print("  (a) Place-changes H^p(X; TM (x) C_{chi_r}) for chi_r(T) = exp(2pi i r / 6):")
    betti_places = {}
    for r in range(6):
        b = []
        for p in range(4):
            # Exact projector trace = (1/|G|) sum_{g in G} tr(Lambda^p(g)) * tr(g) * chi_r(g)
            tr = 0j
            for g, degT in group.values():
                Lp = rep_lambda_p(g, p)
                tr += np.trace(Lp) * np.trace(g) * np.exp(2j * np.pi * r * degT / 6)
            tr /= len(group)
            assert abs(tr.imag) < 1e-12
            b.append(int(round(tr.real)))
        betti_places[r] = tuple(b)
        # Also compare with local Z_6 = <T> action at a single special point p0!
        b_pt = []
        for p in range(4):
            tr_pt = 0j
            Tk = np.eye(3, dtype=int)
            for k in range(6):
                Lp = rep_lambda_p(Tk, p)
                tr_pt += np.trace(Lp) * np.trace(Tk) * np.exp(2j * np.pi * r * k / 6)
                Tk = Tk @ T_m
            tr_pt /= 6
            assert abs(tr_pt.imag) < 1e-12
            b_pt.append(int(round(tr_pt.real)))
        print(f"    r={r} (T_phase=e^{{2pi i*{r}/6}}): global Betti (b0,b1,b2,b3)={tuple(b)} | local Z_6 on Lambda^p(T_p0 M)(x)T_p0 M = {tuple(b_pt)}")

    # Now apply to all 32 subsets of 5 letters with B2094 (3,2) angles (1,1,1,3,3) of 6!
    angles_sm = (1, 1, 1, 3, 3)  # T = (-w, -w, -w, -1, -1) where -w = e^{i pi/3} -> angle 1 of 6!
    # Check: e^{2pi i * 1 / 6} = e^{i pi/3} = -omega^2 (Wait: (-w)^3 = -1, angle 1 has 3*1 = 3 mod 6 -> -1!)
    subsets = [s for k in range(6) for s in itertools.combinations(range(5), k)]
    mat_even_k, mat_odd_k, bos_places = 0, 0, 0
    for s in subsets:
        r = sum(angles_sm[i] for i in s) % 6
        b0, b1, b2, b3 = betti_places[r]
        if len(s) % 2 == 0:
            # Odd parity (matter) = b1 + b3; Even parity (boson) = b0 + b2
            assert (b0, b1, b2, b3) == (0, 1, 0, 0)
            mat_even_k += b1 + b3
            bos_places += b0 + b2
        else:
            # Odd parity (matter) = b0 + b2; Even parity (boson) = b1 + b3
            assert (b0, b1, b2, b3) == (0, 0, 1, 0)
            mat_odd_k += b0 + b2
            bos_places += b1 + b3
    print(f"  => Whole Pa-3 orbifold for B2094 (3,2): even-k matter={mat_even_k} (all on H^1), odd-k matter={mat_odd_k} (all on H^2), bosonic place-changes={bos_places}!")
    assert mat_even_k == 16 and mat_odd_k == 16 and bos_places == 0

    # (b) Letter-changes H^p(X; C_{chi_r}) on whole Pa-3 orbifold (scalar/gauge bundle):
    print("\n  (b) Scalar/Gauge cohomology H^p(X; C_{chi_r}) on whole Pa-3:")
    betti_scalar = {}
    for r in range(6):
        b = []
        for p in range(4):
            tr = 0j
            for g, degT in group.values():
                tr += np.trace(rep_lambda_p(g, p)) * np.exp(2j * np.pi * r * degT / 6)
            tr /= len(group)
            assert abs(tr.imag) < 1e-12
            b.append(int(round(tr.real)))
        betti_scalar[r] = tuple(b)
        print(f"    r={r}: H^p(X; C_{{chi_r}}) = {tuple(b)}")
    # Verify Theorem 3 globally on Pa-3: ONLY r=0 (on H^0) and r=3 (on H^3) survive!
    assert betti_scalar[0] == (1, 0, 0, 0) and betti_scalar[3] == (0, 0, 0, 1)
    for r in (1, 2, 4, 5):
        assert betti_scalar[r] == (0, 0, 0, 0)

    # Decompose ALL divergence-free letter derivations S(5) on Pa-3 by SM irreps!
    def sm_weight(s, a=None):
        e = [0] * 5
        for i in s:
            e[i] += 1
        if a is not None:
            e[a] -= 1
        # SU(3) Dynkin (e0-e1, e1-e2), SU(2) Dynkin (e3-e4), 6Y = -2(e0+e1+e2) + 3(e3+e4)
        return (e[0] - e[1], e[1] - e[2], e[3] - e[4], -2 * sum(e[:3]) + 3 * sum(e[3:]))

    def su3_weights(p, q):
        # Gelfand-Tsetlin patterns for SU(3) irrep (p, q)
        l1, l2, l3 = p + q, q, 0
        W = Counter()
        for a in range(l2, l1 + 1):
            for b in range(l3, l2 + 1):
                for c in range(b, a + 1):
                    w1, w2, w3 = c, a + b - c, l1 + l2 + l3 - a - b
                    W[(w1 - w2, w2 - w3)] += 1
        return W

    def decompose_sm(W_in):
        W = +Counter(W_in)
        out = Counter()
        while W:
            p, q, t, y = max(W, key=lambda w: (w[0] + w[1], w[2], w[0]))
            n = W[(p, q, t, y)]
            for (a, b), mult in su3_weights(p, q).items():
                for j in range(-t, t + 1, 2):
                    W[(a, b, j, y)] -= n * mult
            assert min(W.values()) >= 0
            W = +W
            dim3 = (p + 1) * (q + 1) * (p + q + 2) // 2
            name3 = f"{dim3}bar" if q > p else f"{dim3}"
            out[(dim3, name3, t + 1, y)] += n
        return out

    even_letter_total = 0
    odd_letter_total = 0
    triality_nonzero = 0
    print("\n  (c) Exact SM decomposition of divergence-free letter-changes S(5) on Pa-3:")
    for k in range(5):
        subs_k = list(itertools.combinations(range(5), k))
        subs_km1 = list(itertools.combinations(range(5), k - 1)) if k >= 1 else []
        for deg, req_r in ((0, 0), (3, 3)):
            W = Counter()
            for s in subs_k:
                for a in range(5):
                    r = (sum(angles_sm[i] for i in s) - angles_sm[a]) % 6
                    if r == req_r:
                        W[sm_weight(s, a)] += 1
            for s in subs_km1:
                r = sum(angles_sm[i] for i in s) % 6
                if r == req_r:
                    W[sm_weight(s)] -= 1
            W = +W
            cnt = sum(W.values())
            parity = (deg + k + 1) % 2  # 0 = even (boson), 1 = odd (matter)
            if parity == 1:
                odd_letter_total += cnt
            else:
                even_letter_total += cnt
                if cnt > 0:
                    irreps = decompose_sm(W)
                    for (d3, name3, d2, y6), mult in irreps.items():
                        # Triality of (p,q) is (p - q) mod 3, which for (3/3bar) is nonzero; check from weights!
                        if d3 in (3, 6):
                            triality_nonzero += mult * d3 * d2
                    irrep_str = ", ".join(
                        f"{'' if m == 1 else str(m) + ' '}({nm},{d2})_{{{y6}}}"
                        for (_, nm, d2, y6), m in sorted(irreps.items())
                    )
                    print(f"    deg={deg}, 1->{k} (EVEN boson, dim={cnt:2d}): {irrep_str}")
    print(f"  => TOTAL letter-changes on Pa-3: EVEN (bosons) = {even_letter_total} (12 gauge + {even_letter_total-12} scalars), ODD (matter) = {odd_letter_total}, colored-triality!=0 = {triality_nonzero}")
    assert even_letter_total == 45 and odd_letter_total == 0 and triality_nonzero == 0


def test_5_b2095_two_points_and_non_sun():
    print("\n" + "=" * 78)
    print("TEST 5 (Q6): Independent Audit of B2095 Sec 1a (two_points) & Non-SU(N) Turns")
    print("=" * 78)

    rng = np.random.default_rng(123)

    # 5A: Verify exact 4-term generating polynomial identity for two special points (A, B)
    for N in (5, 7):
        x = rng.normal(size=N)
        x -= x.mean()
        A = {0, 1}
        B = {1, 2}
        # Direct sum over subsets s with |s cap A| == |s cap B| == |s| mod 2
        direct = 0.0
        for k in range(N + 1):
            for s in itertools.combinations(range(N), k):
                pa = sum(i in A for i in s) % 2
                pb = sum(i in B for i in s) % 2
                if pa == pb == k % 2:
                    direct += ((-1) ** k) * np.exp(sum(x[i] for i in s))
        # 4-term product formula:
        t1 = np.prod([1 - np.exp(x[i]) for i in range(N)])
        t2 = np.prod([(1 - np.exp(x[i])) if i in A else (1 + np.exp(x[i])) for i in range(N)])
        t3 = np.prod([(1 - np.exp(x[i])) if i in B else (1 + np.exp(x[i])) for i in range(N)])
        sym_diff = A ^ B
        t4 = np.prod([(1 + np.exp(x[i])) if i in sym_diff else (1 - np.exp(x[i])) for i in range(N)])
        formula = 0.25 * (t1 + t2 + t3 + t4)
        err = abs(direct - formula)
        assert err < 1e-12
        print(f"  N={N} 4-term generating identity error: {err:.2e} (< 1e-12 VERIFIED)")

    # 5B: Exhaustive scan N = 3..9, ALL pairs of even subsets (A, B) (P1, P2 in SU(N))
    print("\n  [A] All (N, both, a, b) with P1, P2 in SU(N) (|A|, |B| even) leaving EXACTLY 1 dimension:")
    unique_two_pt = []
    for N in range(3, 9):
        xs = []
        for _ in range(6):
            v = rng.integers(-4, 5, size=N - 1).tolist()
            v.append(-sum(v))
            xs.append(v)
        max_D = 2 * N + 4
        for both in range(N + 1):
            for a in range(N - both + 1):
                for b in range(a, N - both - a + 1):
                    if (both + a) % 2 != 0 or (both + b) % 2 != 0:
                        continue
                    A = set(range(both + a))
                    B = set(range(both)) | set(range(both + a, both + a + b))
                    m_list = []
                    for k in range(N + 1):
                        for s in itertools.combinations(range(N), k):
                            pa = sum(i in A for i in s) % 2
                            pb = sum(i in B for i in s) % 2
                            if pa == pb == k % 2:
                                m_list.append((s, -1 if k % 2 else 1))
                    if not any(0 < len(s) < N for s, _ in m_list):
                        continue
                    good_D = []
                    for D in range(2, max_D + 1, 2):
                        ok = True
                        for x in xs:
                            for d in range(D // 2 + 1, -1, -2):
                                val = sum(h * (sum(x[i] for i in s) ** d) for s, h in m_list)
                                if val != 0:
                                    ok = False
                                    break
                            if not ok:
                                break
                        if ok:
                            good_D.append(D)
                    if len(good_D) == 1:
                        tag = "same at both pts (a=b=0)" if (a == 0 and b == 0) else "DIFFERENT at the two pts!"
                        unique_two_pt.append((N, both, a, b, good_D[0], len(m_list), tag))
                        print(f"    N={N}, (both={both}, a={a}, b={b}) [|A|={both+a}, |B|={both+b}, |A^B|={a+b}]: unique D={good_D[0]} (states={len(m_list)})  [{tag}]")

    # Assert exact match with B2095 Sec 1a table!
    diff_cases = [(N, both, a, b, D) for N, both, a, b, D, _, tag in unique_two_pt if "DIFFERENT" in tag]
    expected_diff = [
        (5, 3, 1, 1, 2),
        (7, 0, 0, 2, 4),
        (7, 1, 1, 1, 4),
        (7, 1, 3, 3, 2),
        (7, 2, 0, 2, 4),
        (7, 2, 2, 2, 2),
        (7, 3, 1, 3, 2),
    ]
    assert sorted(diff_cases) == sorted(expected_diff), (diff_cases, expected_diff)
    print("  => Exact match with B2095 Sec 1a table: N=7 leaves unique D=4 in 3 cases (including both pts nontrivial)! VERIFIED")

    # 5C: Non-SU(N) turns (same at both points, m odd -> det = -1 -> measure stands!)
    print("\n  [B] Single-point (A = B) scan for ALL N = 3..9 and ALL m = 0..N (including non-SU(N) odd m):")
    non_sun_unique = []
    for N in range(3, 10):
        xs = []
        for _ in range(6):
            v = rng.integers(-4, 5, size=N - 1).tolist()
            v.append(-sum(v))
            xs.append(v)
        max_D = 2 * N + 4
        for m in range(N + 1):
            A = set(range(m))
            m_list = []
            for k in range(N + 1):
                for s in itertools.combinations(range(N), k):
                    if sum(i in A for i in s) % 2 == k % 2:
                        m_list.append((s, -1 if k % 2 else 1))
            if not any(0 < len(s) < N for s, _ in m_list):
                continue
            good_D = []
            for D in range(2, max_D + 1, 2):
                ok = True
                for x in xs:
                    for d in range(D // 2 + 1, -1, -2):
                        if sum(h * (sum(x[i] for i in s) ** d) for s, h in m_list) != 0:
                            ok = False
                            break
                    if not ok:
                        break
                if ok:
                    good_D.append(D)
            if len(good_D) == 1:
                kind = "SU(N) [m even]" if m % 2 == 0 else "NON-SU(N) [m odd, measure stands!]"
                print(f"    N={N}, m={m}: unique D={good_D[0]}  [{kind}]")
                if m % 2 == 1:
                    non_sun_unique.append((N, m, good_D[0]))
    assert non_sun_unique == [(4, 1, 2), (4, 3, 2)]
    print("  => Non-SU(N) unique cases: (N=4, m=1, D=2) and (N=4, m=3, D=2): VERIFIED")


if __name__ == "__main__":
    test_1_lemma_and_N_dependence()
    test_2_theorem4_every_order_and_brown_comparison()
    test_3_and_4_pa3_crystal_and_global_cohomology()
    test_5_b2095_two_points_and_non_sun()
    print("\nALL M160 AUDIT TESTS PASSED (0 of 19).")
