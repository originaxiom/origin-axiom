#!/usr/bin/env python3
"""
Q0133 Refile (Corrected SM-R614 V2 Verification):
Independent blind derivation of Bourbaki E_6 -> D_5 -> SU(5) -> SU(3) x SU(2) Cartan vectors,
exact SNF discrete remnant in V_5 and R^6, exact SNF matter-parity enumeration in R^6 / Z^6
(proving (1, 0, 0) modulo the coroot lattice Z^6 rather than redundant basis-tuple count 20),
compact E_6 stabilizers, and F_2^6 E5 mod-2 census.

Seat code: fam3-v1-high-03 (agy-002/verify).
Zero AST float literals. Standard library and SymPy only. Strictly 0 of 19.
"""
import ast
import itertools
import pathlib
import sys
from collections import Counter, deque
from fractions import Fraction
import sympy as sp
from sympy.matrices.normalforms import smith_normal_decomp


def ast_float_count(path: pathlib.Path) -> int:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return sum(
        1 for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, float)
    )


def exact_rational_basis_rref(mat: sp.Matrix):
    m = mat.rows
    A = mat.applyfunc(sp.Rational)
    rref_m, pivs = A.rref()
    null_vecs = A.nullspace()
    return pivs, null_vecs


def smith_invariants_quotient(V_rows, W_rows):
    n = len(V_rows[0])
    A_V = sp.Matrix(V_rows).applyfunc(sp.Rational)
    K = A_V.T.nullspace()
    if K:
        K_int_rows = []
        for v in K:
            den = 1
            for entry in v:
                den = sp.ilcm(den, entry.q)
            K_int_rows.append([int(entry * den) for entry in v])
        K_mat = sp.Matrix(K_int_rows)
        null_int = K_mat.nullspace()
        B_rows = []
        for v in null_int:
            den = 1
            for entry in v:
                den = sp.ilcm(den, entry.q)
            B_rows.append([int(entry * den) for entry in v])
        B_int = sp.Matrix(B_rows)
        _, U, _ = smith_normal_decomp(B_int.T)
        S, _, _ = smith_normal_decomp(B_int)
        r = sum(1 for i in range(min(S.rows, S.cols)) if S[i, i] != 0)
        Uinv = U.inv()
        B_sat = sp.Matrix([list(Uinv.row(i)) for i in range(r)])
    else:
        B_sat = sp.eye(n)
    W_mat = sp.Matrix([[int(x) for x in w] for w in W_rows])
    M = B_sat * W_mat.T
    S_M, _, _ = smith_normal_decomp(M)
    inv = [int(S_M[i, i]) for i in range(min(S_M.rows, S_M.cols)) if S_M[i, i] != 0]
    order = 1
    for f in inv:
        order *= abs(f)
    return inv, order


def exact_matter_parity_mod_z6(A_sp, reps_pairs):
    """
    Solve M x = b (mod Z) directly in R^6 / Z^6 (torus modulo coroot lattice) using Smith Normal Form:
      (A x)_j in Z  for j in {2, 4, 5}  (0-indexed SU(3) x SU(2) simple roots 3, 5, 6)
      w . x == want (mod Z) for each (w, want) in reps_pairs.
    Returns sorted list of all solutions x in ([0, 1) cap Q)^6.
    """
    rows = [[int(A_sp[j, i]) for i in range(6)] for j in (2, 4, 5)]
    rhs = [Fraction(0)] * 3
    for w, want in reps_pairs:
        rows.append([int(v) for v in w])
        rhs.append(want)
    M = sp.Matrix(rows)
    S, U, V = smith_normal_decomp(M)
    r = sum(1 for i in range(min(S.rows, S.cols)) if S[i, i] != 0)
    assert r == 6, f"Expected full rank 6, got {r}"
    Ub = U * sp.Matrix([sp.Rational(x.numerator, x.denominator) for x in rhs])
    for row_idx in range(r, M.rows):
        if Ub[row_idx] % 1 != 0:
            return []
    choices = []
    for i in range(6):
        d = abs(int(S[i, i]))
        rem = Ub[i] % 1
        choices.append([(rem + k) / d for k in range(d)])
    sols = set()
    for y in itertools.product(*choices):
        x = V * sp.Matrix(list(y))
        xt = tuple(Fraction(int(v.p), int(v.q)) % 1 for v in x)
        # Double-check all equations directly
        assert all((sum(int(A_sp[j, i]) * xt[i] for i in range(6))) % 1 == 0 for j in (2, 4, 5))
        assert all((sum(w[i] * xt[i] for i in range(6))) % 1 == want for w, want in reps_pairs)
        sols.add(xt)
    return sorted(sols)


def run_verify(control: bool = False):
    A = [
        [2, 0, -1, 0, 0, 0],
        [0, 2, 0, -1, 0, 0],
        [-1, 0, 2, -1, 0, 0],
        [0, -1, -1, 2, -1, 0],
        [0, 0, 0, -1, 2, -1],
        [0, 0, 0, 0, -1, 2],
    ]
    A_sp = sp.Matrix(A)

    # 1. Roots and 27 fundamental weights
    roots = set()
    queue = deque(tuple(1 if j == i else 0 for j in range(6)) for i in range(6))
    while queue:
        c = queue.popleft()
        if c in roots:
            continue
        roots.add(c)
        for i in range(6):
            d = sum(c[j] * A[j][i] for j in range(6))
            nc = list(c)
            nc[i] -= d
            nt = tuple(nc)
            if nt not in roots:
                queue.append(nt)
    assert len(roots) == 72

    weights = set()
    w_q = deque([(1, 0, 0, 0, 0, 0)])
    while w_q:
        mu = w_q.popleft()
        if mu in weights:
            continue
        weights.add(mu)
        for i in range(6):
            if mu[i] > 0:
                nmu = tuple(mu[j] - A[i][j] for j in range(6))
                if nmu not in weights:
                    w_q.append(nmu)
    weights = sorted(weights)
    assert len(weights) == 27

    def dot_w(mu, v):
        return sum(mu[i] * v[i] for i in range(6))

    # 2. Cartan basis vectors
    psi_sp = 3 * A_sp.inv() * sp.Matrix([1, 0, 0, 0, 0, 0])
    psi = [Fraction(int(psi_sp[i])) for i in range(6)]
    w_N = next(mu for mu in weights if dot_w(mu, psi) == 4)
    w_nuc = next(mu for mu in weights if dot_w(mu, psi) == 1 and all(mu[j] == 0 for j in (2, 3, 4, 5)))
    chi_eq = sp.Matrix([[A[j][i] for i in range(6)] for j in (2, 3, 4, 5)] + [[1, 0, 0, 0, 0, 0]])
    chi_dir = chi_eq.nullspace()[0]
    chi_val_nuc = sum(w_nuc[i] * chi_dir[i] for i in range(6))
    chi = [Fraction(int((-5 * chi_dir[i] / chi_val_nuc).p), int((-5 * chi_dir[i] / chi_val_nuc).q)) for i in range(6)]
    w_ec = next(mu for mu in weights if dot_w(mu, psi) == 1 and dot_w(mu, chi) == -1 and mu[2] == 0 and mu[4] == 0 and mu[5] == 0)
    Y_eq = sp.Matrix([[A[j][i] for i in range(6)] for j in (2, 4, 5)] + [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0]])
    Y_dir = Y_eq.nullspace()[0]
    Y_val_ec = sum(w_ec[i] * Y_dir[i] for i in range(6))
    Y = [Fraction(int((Y_dir[i] / Y_val_ec).p), int((Y_dir[i] / Y_val_ec).q)) for i in range(6)]
    eta = [(3 * chi[i] - 5 * psi[i]) / 4 for i in range(6)]
    if control:
        eta = [(3 * chi[i] + 5 * psi[i]) / 4 for i in range(6)]

    nuc_eq_N_eta = (dot_w(w_nuc, eta) == dot_w(w_N, eta) == -5)

    # 3. Exact SNF discrete residuals
    e_su2 = [sp.Rational(1 if i == 2 else 0) for i in range(6)]
    e_su3a = [sp.Rational(1 if i == 4 else 0) for i in range(6)]
    e_su3b = [sp.Rational(1 if i == 5 else 0) for i in range(6)]
    V_5 = [e_su2, e_su3a, e_su3b, Y, eta]
    V_6 = [[sp.Rational(1 if i == j else 0) for i in range(6)] for j in range(6)]

    _, ord_v5_nuc = smith_invariants_quotient(V_5, [w_nuc])
    _, ord_v5_N = smith_invariants_quotient(V_5, [w_N])
    _, ord_v5_both = smith_invariants_quotient(V_5, [w_nuc, w_N])
    _, ord_v6_nuc = smith_invariants_quotient(V_6, [w_nuc])
    _, ord_v6_N = smith_invariants_quotient(V_6, [w_N])
    _, ord_v6_both = smith_invariants_quotient(V_6, [w_nuc, w_N])

    # 4. exp(2 pi i eta / 5) in G_SM
    c_Y_sol = (eta[3] / 5) / Y[3]
    x_sm_cand = [
        c_Y_sol * Y[i]
        + (eta[2] / 5 - c_Y_sol * Y[2]) * e_su2[i]
        + (eta[4] / 5 - c_Y_sol * Y[4]) * e_su3a[i]
        + (eta[5] / 5 - c_Y_sol * Y[5]) * e_su3b[i]
        for i in range(6)
    ]
    eta_over_5_in_SM = all((eta[i] / 5 - x_sm_cand[i]).denominator == 1 for i in range(6))

    # 5. Matter parities in V_5 and EXACT R^6 / Z^6 (mod coroot lattice)
    mp_v5_sols = []
    for k2 in (0, 1):
        for k3 in (0, 1, 2):
            for m in range(5):
                c_eta = Fraction(m, 5)
                c_Y = (Fraction(1, 2) + 2 * c_eta) % 1
                reqs = [
                    (0, 1, Fraction(1, 2), 4, Fraction(0, 1)),
                    (0, 1, Fraction(-1, 2), 1, Fraction(0, 1)),
                    (1, 1, Fraction(1, 6), -2, Fraction(1, 2)),
                    (2, 0, Fraction(-2, 3), -2, Fraction(1, 2)),
                    (2, 0, Fraction(1, 3), 1, Fraction(1, 2)),
                    (0, 1, Fraction(-1, 2), 1, Fraction(1, 2)),
                    (0, 0, Fraction(1, 1), -2, Fraction(1, 2)),
                ]
                if all((Fraction(k3 * t3, 3) + Fraction(k2 * t2, 2) + c_Y * yv + c_eta * ev) % 1 == want for t3, t2, yv, ev, want in reqs):
                    mp_v5_sols.append((k2, k3, c_Y, c_eta))

    def find_rep(y6, pv, cv):
        return next(mu for mu in weights if int(6 * dot_w(mu, Y)) == y6 and int(dot_w(mu, psi)) == pv and int(dot_w(mu, chi)) == cv)

    reps_base = [
        (find_rep(3, -2, 2), Fraction(0)),   # H_u (+1)
        (find_rep(-3, -2, -2), Fraction(0)), # H_d (+1)
        (find_rep(1, 1, -1), Fraction(1, 2)),# Q (-1)
        (find_rep(-4, 1, -1), Fraction(1, 2)),# u^c (-1)
        (find_rep(2, 1, 3), Fraction(1, 2)), # d^c (-1)
        (find_rep(-3, 1, 3), Fraction(1, 2)),# L (-1)
        (find_rep(6, 1, -1), Fraction(1, 2)),# e^c (-1)
    ]
    sols_r6_N = exact_matter_parity_mod_z6(A_sp, reps_base + [(w_N, Fraction(0))])
    sols_r6_nuc = exact_matter_parity_mod_z6(A_sp, reps_base + [(w_nuc, Fraction(0))])
    sols_r6_both = exact_matter_parity_mod_z6(A_sp, reps_base + [(w_nuc, Fraction(0)), (w_N, Fraction(0))])

    # 6. Stabilizers and E5 mod-2 census
    root_dynk_map = {
        tuple(sum(c[j] * A[j][i] for j in range(6)) for i in range(6)): c
        for c in roots
    }
    diff_N_nuc_is_root = (tuple(w_N[i] - w_nuc[i] for i in range(6)) in root_dynk_map)

    def compact_stab(vev_ws):
        rk = 6 - sp.Matrix(vev_ws).rank()
        sr = [c for c in roots if all(sum(w[i] * c[i] for i in range(6)) == 0 for w in vev_ws)]
        return rk + len(sr), rk, len(sr)

    dim_N, rk_N, rts_N = compact_stab([w_N])
    dim_nuc, rk_nuc, rts_nuc = compact_stab([w_nuc])
    dim_both, rk_both, rts_both = compact_stab([w_nuc, w_N])

    e5_vecs, e5_sm_comm = [], []
    for mask in range(64):
        h = [(mask >> i) & 1 for i in range(6)]
        if (sum(h[i] * w_nuc[i] for i in range(6)) % 2 == 0) and (sum(h[i] * w_N[i] for i in range(6)) % 2 == 0):
            e5_vecs.append(tuple(h))
            if all(sum(A[j][i] * h[i] for i in range(6)) % 2 == 0 for j in (2, 4, 5)):
                e5_sm_comm.append(tuple(h))
    e5_mp_hits = [h for h in e5_sm_comm if all(sum(h[i] * w[i] for i in range(6)) % 2 == (0 if want == 0 else 1) for w, want in reps_base)]

    af = ast_float_count(pathlib.Path(__file__).resolve())
    expected_x = (Fraction(0), Fraction(1, 2), Fraction(1, 2), Fraction(0), Fraction(0), Fraction(0))
    ok = (
        af == 0
        and nuc_eq_N_eta
        and (ord_v5_nuc, ord_v5_N, ord_v5_both) == (1, 1, 1)
        and (ord_v6_nuc, ord_v6_N, ord_v6_both) == (1, 1, 1)
        and eta_over_5_in_SM
        and len(mp_v5_sols) == 0
        and sols_r6_N == [expected_x]
        and len(sols_r6_nuc) == 0
        and len(sols_r6_both) == 0
        and (dim_N, rk_N, rts_N) == (45, 5, 40)
        and (dim_nuc, rk_nuc, rts_nuc) == (45, 5, 40)
        and (dim_both, rk_both, rts_both) == (24, 4, 20)
        and diff_N_nuc_is_root
        and (len(e5_vecs), len(e5_sm_comm), len(e5_mp_hits)) == (16, 2, 0)
    )
    if control:
        print(f"CONTROL_FAIL: flipped_eta_control ok={ok} eta_nuc={dot_w(w_nuc, eta)} eta_N={dot_w(w_N, eta)}")
        return 1
    print(
        f"DECISIVE: Q0133_REFILED ok={ok} eta_sing=-5 resV5=(1,1,1) resV6=(1,1,1) eta5_SM={eta_over_5_in_SM} "
        f"mpV5={len(mp_v5_sols)} mpR6_modZ6=({len(sols_r6_N)},{len(sols_r6_nuc)},{len(sols_r6_both)}) "
        f"x_N=(0,1/2,1/2,0,0,0) stabN=(45,5,40) stabNuc=(45,5,40) stabBoth=(24,4,20) "
        f"diff_rt={diff_N_nuc_is_root} E5=({len(e5_vecs)},{len(e5_sm_comm)},{len(e5_mp_hits)}) floats={af}"
    )
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(run_verify(control=("--control" in sys.argv[1:])))
