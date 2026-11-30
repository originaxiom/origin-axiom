#!/usr/bin/env python3
"""
Card A2-PEER-SM-R614 (Q0022 V2 split) — Blind Cross-Family Verification of
SM-R614 (P-614, P-414, P-157): Bourbaki E_6 -> D_5 -> SU(5) -> SU(3) x SU(2) 27 singlet
discrete remnant (exact SNF), matter parity, compact E_6 stabilizers, and E5 mod-2 census.

Seat code: fam3-v1-high-03 (verifying fam1-v1-unset-04 SM-R614 on origin/sm/cards @ 1c5b13d0a).
Factored without modification of mathematical logic from blind sealed V2 module
(pre-committed 819fe7129, sealed e4bc5685e; zero sm/cards scripts or outputs opened prior to seal).
Standard library + sympy only. Zero AST/JSON float literals. Read-only default run.
"""
import ast
import math
import pathlib
import sys
from collections import deque
from fractions import Fraction

import sympy as sp
from sympy.matrices.normalforms import smith_normal_decomp


def build_e6_27_and_roots():
    """
    Construct Bourbaki E_6 (0-indexed 0..5 = Bourbaki nodes 1..6; edges (1,3),(3,4),(4,2),(4,5),(5,6)):
      - D_5 = {2,3,4,5,6} (delete 1), SU(5) = A_4 = {3,4,5,6} (delete 1,2),
        SU(2) = A_1 = {3}, SU(3) = A_2 = {5,6} (delete 1,2,4).
      - Minuscule V(omega_1) (27 weights) and 72 roots.
      - Exact Cartan vectors psi, chi, Y, eta in simple-coroot coordinates.
    """
    A = [[0] * 6 for _ in range(6)]
    for i in range(6):
        A[i][i] = 2
    for u, v in ((0, 2), (2, 3), (3, 1), (3, 4), (4, 5)):
        A[u][v] = -1
        A[v][u] = -1
    A_sp = sp.Matrix(A)

    # 1. All 27 weights of minuscule V(omega_1)
    hw = (1, 0, 0, 0, 0, 0)
    weights = [hw]
    wset = {hw}
    dq = deque([hw])
    while dq:
        mu = dq.popleft()
        for i in range(6):
            if mu[i] > 0:
                nxt = tuple(mu[j] - A[i][j] for j in range(6))
                if nxt not in wset:
                    wset.add(nxt)
                    weights.append(nxt)
                    dq.append(nxt)
    assert len(weights) == 27

    # 2. All 72 roots via Weyl reflections of simple roots
    def reflect(c, i):
        pairing = sum(c[j] * A[j][i] for j in range(6))
        out = list(c)
        out[i] -= pairing
        return tuple(out)

    roots = set()
    dq = deque()
    for i in range(6):
        e = tuple(1 if j == i else 0 for j in range(6))
        roots.add(e)
        dq.append(e)
    while dq:
        r = dq.popleft()
        for i in range(6):
            nr = reflect(r, i)
            if nr not in roots:
                roots.add(nr)
                dq.append(nr)
    roots = sorted(roots)
    assert len(roots) == 72

    def dot_w(mu, v):
        return sum(mu[i] * v[i] for i in range(6))

    # 3. Exact Cartan vectors psi, chi, Y, eta
    A_inv = A_sp.inv()
    psi = [sp.Rational(3) * A_inv[i, 0] for i in range(6)]

    x_syms = sp.symbols("x0:6")
    eqs_chi = [x_syms[0]] + [sum(A[j][i] * x_syms[i] for i in range(6)) for j in (2, 3, 4, 5)]
    chi_raw = list(list(sp.linsolve(eqs_chi, x_syms))[0])
    free_s = [s for s in x_syms if s in sp.Matrix(chi_raw).free_symbols][0]
    chi_vec = [e.subs(free_s, 1) for e in chi_raw]

    assert sorted(set(dot_w(mu, psi) for mu in weights)) == [-2, 1, 4]
    nuc_cands = [mu for mu in weights if dot_w(mu, psi) == 1 and all(mu[j] == 0 for j in (2, 3, 4, 5))]
    assert len(nuc_cands) == 1
    w_nuc = nuc_cands[0]
    chi = [sp.Rational(-5) * e / dot_w(w_nuc, chi_vec) for e in chi_vec]

    eqs_Y = [x_syms[0], x_syms[1]] + [sum(A[j][i] * x_syms[i] for i in range(6)) for j in (2, 4, 5)]
    Y_raw = list(list(sp.linsolve(eqs_Y, x_syms))[0])
    free_y = [s for s in x_syms if s in sp.Matrix(Y_raw).free_symbols][0]
    Y_vec = [e.subs(free_y, 1) for e in Y_raw]

    ec_cands = [mu for mu in weights if dot_w(mu, psi) == 1 and dot_w(mu, chi) == -1 and mu[2] == 0 and mu[4] == 0 and mu[5] == 0]
    assert len(ec_cands) == 1
    w_ec = ec_cands[0]
    Y = [sp.Rational(1) * e / dot_w(w_ec, Y_vec) for e in Y_vec]

    eta = [(3 * chi[i] - 5 * psi[i]) / sp.Rational(4) for i in range(6)]

    w_N_cands = [mu for mu in weights if dot_w(mu, psi) == 4]
    assert len(w_N_cands) == 1
    w_N = w_N_cands[0]

    return A_sp, weights, roots, psi, chi, Y, eta, w_nuc, w_N, w_ec


def smith_invariants_quotient(basis_V, vev_weights):
    """Exact discrete residual {x in V : w.x in Z} / ((V cap ker W) + (V cap Z^6)) via integer SNF."""
    B_rat = sp.Matrix(basis_V)
    d = B_rat.rows
    ns = B_rat.nullspace()
    N_rows = []
    for v in ns:
        den = 1
        for e in v:
            den = math.lcm(den, int(sp.fraction(e)[1]))
        N_rows.append([int(e * den) for e in v])
    if len(N_rows) == 0:
        B_int = sp.eye(6)
    else:
        N_mat = sp.Matrix(N_rows)
        S_n, _, V_n = smith_normal_decomp(N_mat)
        r_n = sum(1 for i in range(min(S_n.rows, S_n.cols)) if S_n[i, i] != 0)
        assert 6 - r_n == d
        B_int = V_n[:, r_n:].T
        assert (N_mat * B_int.T).is_zero_matrix

    W_mat = sp.Matrix(vev_weights)
    M = B_int * W_mat.T
    S_m, _, _ = smith_normal_decomp(M)
    diag_nonzero = [abs(int(S_m[i, i])) for i in range(min(S_m.rows, S_m.cols)) if S_m[i, i] != 0]
    order = 1
    for s in diag_nonzero:
        order *= s
    return diag_nonzero, order


def run_v2():
    A_sp, weights, roots, psi, chi, Y, eta, w_nuc, w_N, w_ec = build_e6_27_and_roots()

    def dot_w(mu, v):
        return sum(mu[i] * v[i] for i in range(6))

    # 1. Exact embedding vector verification
    embed_ok = (
        psi == [sp.Rational(4), sp.Rational(3), sp.Rational(5), sp.Rational(6), sp.Rational(4), sp.Rational(2)]
        and chi == [sp.Rational(0), sp.Rational(5), sp.Rational(3), sp.Rational(6), sp.Rational(4), sp.Rational(2)]
        and Y == [sp.Rational(0), sp.Rational(0), sp.Rational(-1, 2), sp.Rational(-1), sp.Rational(-2, 3), sp.Rational(-1, 3)]
        and eta == [sp.Rational(-5), sp.Rational(0), sp.Rational(-4), sp.Rational(-3), sp.Rational(-2), sp.Rational(-1)]
        and w_N == (1, 0, 0, 0, 0, 0)
        and w_nuc == (1, -1, 0, 0, 0, 0)
        and w_ec == (1, 1, 0, -1, 0, 0)
    )

    # 2. Complete 27 multiplet table
    charge_buckets = {}
    for mu in weights:
        key = (int(6 * dot_w(mu, Y)), int(dot_w(mu, psi)), int(dot_w(mu, chi)), int(dot_w(mu, eta)))
        charge_buckets[key] = charge_buckets.get(key, 0) + 1
    expected_buckets = {
        (1, 1, -1, -2): 6, (-4, 1, -1, -2): 3, (6, 1, -1, -2): 1,
        (2, 1, 3, 1): 3, (-3, 1, 3, 1): 2, (0, 1, -5, -5): 1,
        (3, -2, 2, 4): 2, (-2, -2, 2, 4): 3,
        (-3, -2, -2, 1): 2, (2, -2, -2, 1): 3, (0, 4, 0, -5): 1,
    }
    table_27_ok = (charge_buckets == expected_buckets)
    nuc_eq_N_eta = (dot_w(w_nuc, eta) == dot_w(w_N, eta) == -5)

    # 3. Exact SNF discrete residuals in V_5 and V_6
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

    # 4. exp(2 pi i eta / 5) lies in G_SM: exact linear decomposition in V_SM + Z^6
    c_Y_sol = (eta[3] / 5) / Y[3]
    x_sm_cand = [
        c_Y_sol * Y[i]
        + (eta[2] / 5 - c_Y_sol * Y[2]) * e_su2[i]
        + (eta[4] / 5 - c_Y_sol * Y[4]) * e_su3a[i]
        + (eta[5] / 5 - c_Y_sol * Y[5]) * e_su3b[i]
        for i in range(6)
    ]
    diff_eta5_sm = [eta[i] / 5 - x_sm_cand[i] for i in range(6)]
    eta_over_5_in_SM = all(d.q == 1 for d in diff_eta5_sm) and all(dot_w(mu, diff_eta5_sm).q == 1 for mu in weights)

    # 5. Matter parity exhaustive search in V_5 and full R^6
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
                if all((Fraction(k3 * t3, 3) + Fraction(k2 * t2, 2) + c_Y * yv + c_eta * ev) % 1 == want
                       for t3, t2, yv, ev, want in reqs):
                    mp_v5_sols.append((k2, k3, c_Y, c_eta))

    def count_mp_r6(fix_nuc: bool, fix_N: bool):
        cnt = 0
        for k2 in (0, 1):
            for k3 in (0, 1, 2):
                for p4 in range(4):
                    c_psi = Fraction(p4, 4)
                    rhs = (Fraction(1, 2) - 3 * c_psi) % 1
                    for j5 in range(5):
                        c_chi = (rhs + j5) / 5
                        c_Y = (Fraction(1, 2) - c_psi + c_chi) % 1
                        reqs = [
                            (0, 1, Fraction(1, 2), -2, 2, Fraction(0, 1)),
                            (0, 1, Fraction(-1, 2), -2, -2, Fraction(0, 1)),
                            (1, 1, Fraction(1, 6), 1, -1, Fraction(1, 2)),
                            (2, 0, Fraction(-2, 3), 1, -1, Fraction(1, 2)),
                            (2, 0, Fraction(1, 3), 1, 3, Fraction(1, 2)),
                            (0, 1, Fraction(-1, 2), 1, 3, Fraction(1, 2)),
                            (0, 0, Fraction(1, 1), 1, -1, Fraction(1, 2)),
                        ]
                        if fix_nuc:
                            reqs.append((0, 0, Fraction(0, 1), 1, -5, Fraction(0, 1)))
                        if fix_N:
                            reqs.append((0, 0, Fraction(0, 1), 4, 0, Fraction(0, 1)))
                        if all((Fraction(k3 * t3, 3) + Fraction(k2 * t2, 2) + c_Y * yv + c_psi * pv + c_chi * cv) % 1 == w
                               for t3, t2, yv, pv, cv, w in reqs):
                            cnt += 1
        return cnt

    mp_r6_N = count_mp_r6(False, True)
    mp_r6_nuc = count_mp_r6(True, False)
    mp_r6_both = count_mp_r6(True, True)

    # 6. Compact E_6 stabilizers and root difference w_N - w_{nu^c}
    root_dynk_map = {
        tuple(sum(c[j] * int(A_sp[j, i]) for j in range(6)) for i in range(6)): c
        for c in roots
    }
    diff_N_nuc = tuple(w_N[i] - w_nuc[i] for i in range(6))
    diff_N_nuc_is_root = (diff_N_nuc in root_dynk_map)

    def compact_stab(vev_ws):
        rk = 6 - sp.Matrix(vev_ws).rank()
        sr = [c for c in roots if all(sum(w[i] * c[i] for i in range(6)) == 0 for w in vev_ws)]
        return rk + len(sr), rk, len(sr)

    dim_N, rk_N, rts_N = compact_stab([w_N])
    dim_nuc, rk_nuc, rts_nuc = compact_stab([w_nuc])
    dim_both, rk_both, rts_both = compact_stab([w_nuc, w_N])

    # 7. E5 mod-2 census
    e5_vecs = []
    e5_sm_comm = []
    for mask in range(64):
        h = [(mask >> i) & 1 for i in range(6)]
        if (sum(h[i] * w_nuc[i] for i in range(6)) % 2 == 0) and (sum(h[i] * w_N[i] for i in range(6)) % 2 == 0):
            e5_vecs.append(tuple(h))
            if all(sum(int(A_sp[j, i]) * h[i] for i in range(6)) % 2 == 0 for j in (2, 4, 5)):
                e5_sm_comm.append(tuple(h))

    def find_rep(y6, pv, cv):
        return next(mu for mu in weights if int(6 * dot_w(mu, Y)) == y6 and int(dot_w(mu, psi)) == pv and int(dot_w(mu, chi)) == cv)

    reps_mp = [
        (find_rep(3, -2, 2), 0), (find_rep(-3, -2, -2), 0),
        (find_rep(1, 1, -1), 1), (find_rep(-4, 1, -1), 1),
        (find_rep(2, 1, 3), 1), (find_rep(-3, 1, 3), 1),
        (find_rep(6, 1, -1), 1),
    ]
    e5_mp_hits = [h for h in e5_sm_comm if all(sum(h[i] * w[i] for i in range(6)) % 2 == want for w, want in reps_mp)]

    # Planted control: flipped sign eta_bad = (3*chi + 5*psi)/4 splits singlets
    eta_bad = [(3 * chi[i] + 5 * psi[i]) / sp.Rational(4) for i in range(6)]
    pf_bad_eta = (dot_w(w_nuc, eta_bad) != dot_w(w_N, eta_bad))

    ok = (
        embed_ok
        and table_27_ok
        and nuc_eq_N_eta
        and ord_v5_nuc == 1 and ord_v5_N == 1 and ord_v5_both == 1
        and ord_v6_nuc == 1 and ord_v6_N == 1 and ord_v6_both == 1
        and eta_over_5_in_SM
        and len(mp_v5_sols) == 0
        and mp_r6_N == 20 and mp_r6_nuc == 0 and mp_r6_both == 0
        and dim_N == 45 and rk_N == 5 and rts_N == 40
        and dim_nuc == 45 and rk_nuc == 5 and rts_nuc == 40
        and dim_both == 24 and rk_both == 4 and rts_both == 20
        and diff_N_nuc_is_root
        and len(e5_vecs) == 16 and len(e5_sm_comm) == 2 and len(e5_mp_hits) == 0
        and pf_bad_eta
    )
    return {
        "ok": ok,
        "embed_ok": embed_ok,
        "t27": table_27_ok,
        "eta_sing": int(dot_w(w_nuc, eta)),
        "resV5": (ord_v5_nuc, ord_v5_N, ord_v5_both),
        "resV6": (ord_v6_nuc, ord_v6_N, ord_v6_both),
        "eta5_SM": eta_over_5_in_SM,
        "mpV5": len(mp_v5_sols),
        "mpR6": (mp_r6_N, mp_r6_nuc, mp_r6_both),
        "stabN": (dim_N, rk_N, rts_N),
        "stabNuc": (dim_nuc, rk_nuc, rts_nuc),
        "stabBoth": (dim_both, rk_both, rts_both),
        "diff_root": diff_N_nuc_is_root,
        "E5": (len(e5_vecs), len(e5_sm_comm), len(e5_mp_hits)),
        "pf_caught": int(pf_bad_eta),
    }


def count_ast_floats(path: pathlib.Path) -> int:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return sum(
        1 for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex))
    )


def run_control():
    """Failing control: flipped sign eta_bad = (3 chi + 5 psi)/4 splits nu^c and N; exits 1 with 0 stderr."""
    _, _, _, psi, chi, _, _, w_nuc, w_N, _ = build_e6_27_and_roots()
    eta_bad = [(3 * chi[i] + 5 * psi[i]) / sp.Rational(4) for i in range(6)]
    v_nuc = sum(w_nuc[i] * eta_bad[i] for i in range(6))
    v_N = sum(w_N[i] * eta_bad[i] for i in range(6))
    ok_planted = (v_nuc == v_N == -5)
    print(
        "CONTROL_FAIL: flipped_eta_sign eta_bad_nuc=%s eta_bad_N=%s ok=%s"
        % (v_nuc, v_N, ok_planted)
    )
    return 0 if ok_planted else 1


def main():
    if "--control" in sys.argv[1:]:
        sys.exit(run_control())
    ast_floats = count_ast_floats(pathlib.Path(__file__).resolve())
    v2 = run_v2()
    all_ok = bool(v2["ok"] and ast_floats == 0)
    print(
        "DECISIVE: V2_SM_R614 ok=%s emb=%s t27=%s eta_sing=%d resV5=%s resV6=%s eta5_SM=%s "
        "mpV5=%d mpR6=%s stabN=%s stabNuc=%s stabBoth=%s diff_rt=%s E5=%s PF=%d/1 floats=%d"
        % (
            all_ok, v2["embed_ok"], v2["t27"], v2["eta_sing"],
            "(%d,%d,%d)" % v2["resV5"], "(%d,%d,%d)" % v2["resV6"],
            v2["eta5_SM"], v2["mpV5"], "(%d,%d,%d)" % v2["mpR6"],
            "(%d,%d,%d)" % v2["stabN"], "(%d,%d,%d)" % v2["stabNuc"],
            "(%d,%d,%d)" % v2["stabBoth"], v2["diff_root"],
            "(%d,%d,%d)" % v2["E5"], v2["pf_caught"], ast_floats,
        )
    )
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
