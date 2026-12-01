#!/usr/bin/env python3
"""Zero-Trust Disjoint Countercheck for Card AGY-C94 (Commit 4/6; Guardrail 6, 0 of 19).

Independently verifies every rational, integer, symbolic, and basis-scrambling claim in
c94_out.json with zero shared imports or algorithms:
- Constructs curved Q_216 directly via right cosets of the 3-element point-stabilizer subgroup
  Stab(p_0) * K_27 inside the 648-element Stiefel pair graph on O_243.
- Computes all 3x3 Fix(C) boundary operators WITHOUT block Schur elimination L_FF - L_FB L_BB^-1 L_BF,
  using instead full N x N gauge-regularized inverse boundary block inversion:
  for singular row-sum-zero mu = 6, adds rank-1 boundary gauge J_3 = 1_3 1_3^T on Fix(C), solves
  full N x N system L_reg G_F = E_F, and recovers Sigma_DN = (G_FF)^(-1) - J_3; for mu in {7, 10},
  solves L G_F = E_F and recovers Sigma_eff = (G_FF)^(-1)!
- Verifies single-source Green's decay on O_27, O_81, and Q_216 by explicit Neumann walk power-series
  iteration sum_{t=0}^320 (W_6 / 7)^t e_{p_0} (zero linear solve!).
- Verifies E3 in the un-normalized homogeneous monomial basis (u^2, u v, v^2) via characteristic
  polynomial traces and discriminants over Q(sqrt(5)), and verifies E4 via skew-Hermitian Cayley
  transforms + 8-reflection unitaries (12 pairs, ||U U^dag - I|| < 10^(-65), distances > 1/10).

Usage: python3 <path_to_c94_countercheck.py> <path_to_c94_out.json> <path_to_c94_countercheck_out.json>
"""

import ast
from collections import deque
import json
import math
import pathlib
import random
import sys

import flint
import mpmath as mp
import numpy as np
import sympy as sp


def _check_zero_floats_in_source():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal found in countercheck AST")


def _perm_comp(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def _perm_inv(p):
    out = [0] * len(p)
    for i, v in enumerate(p):
        out[v] = i
    return tuple(out)


def _orbit_bfs(mod):
    root = (3 % mod, 3 % mod, 3 % mod)
    pts = [root]
    seen = {root}
    idx = 0
    while idx < len(pts):
        x, y, z = pts[idx]
        idx += 1
        for w in (
            (x, z, (x * z - y) % mod),
            (z, y, (y * z - x) % mod),
            (x, (x * y - z) % mod, y),
            ((x * y - z) % mod, y, x),
        ):
            if w not in seen:
                seen.add(w)
                pts.append(w)
    pts.sort()
    pmap = {p: i for i, p in enumerate(pts)}
    fix = [i for i, (x, y, z) in enumerate(pts) if x == y == z]
    return pts, pmap, fix


def _ops_from_pts(pts, pmap, mod):
    ops = {
        "L": tuple(pmap[(x, z, (x * z - y) % mod)] for x, y, z in pts),
        "R": tuple(pmap[(z, y, (y * z - x) % mod)] for x, y, z in pts),
        "Linv": tuple(pmap[(x, (x * y - z) % mod, y)] for x, y, z in pts),
        "Rinv": tuple(pmap[((x * y - z) % mod, y, x)] for x, y, z in pts),
        "X": tuple(pmap[(y, (y * z - x) % mod, z)] for x, y, z in pts),
        "Xinv": tuple(pmap[((x * z - y) % mod, x, z)] for x, y, z in pts),
        "C": tuple(pmap[(y, z, x)] for x, y, z in pts),
    }
    ops["Kc"] = _perm_comp(ops["Rinv"], _perm_comp(ops["Linv"], _perm_comp(ops["R"], ops["L"])))
    return ops


def _shells_from_set(n, seeds, moves6):
    dist = {s: 0 for s in seeds}
    dq = deque(seeds)
    while dq:
        u = dq.popleft()
        for mv in moves6:
            v = mv[u]
            if v not in dist:
                dist[v] = dist[u] + 1
                dq.append(v)
    assert len(dist) == n
    md = max(dist.values())
    return [sum(1 for d in dist.values() if d == k) for k in range(md + 1)]


def _build_q216_via_stiefel_243(pts27, pmap27, ops27, pts243, pmap243, ops243):
    """Build Q_216 via 648-element Stiefel right cosets of H_243 = K_27 * Stab_G(p_0)."""
    p0, p1 = pmap243[(3, 3, 3)], pmap243[(3, 3, 6)]
    q0, q1 = pmap27[(3, 3, 3)], pmap27[(3, 3, 6)]
    st27 = {(q0, q1): ()}
    dq = deque([(q0, q1)])
    loops = []
    inv_g = {"L": "Linv", "Linv": "L", "R": "Rinv", "Rinv": "R"}
    while dq:
        u = dq.popleft()
        wu = st27[u]
        for gk in ("L", "R", "Linv", "Rinv"):
            gm = ops27[gk]
            v = (gm[u[0]], gm[u[1]])
            if v not in st27:
                st27[v] = wu + (gk,)
                dq.append(v)
            else:
                loops.append(wu + (gk,) + tuple(inv_g[x] for x in reversed(st27[v])))

    def ev_perm243(w):
        cur = tuple(range(len(pts243)))
        for gk in w:
            cur = _perm_comp(ops243[gk], cur)
        return cur

    deck_p = {(p0, p1): ()}
    deck_w = []
    for lw in loops:
        a, b = p0, p1
        for gk in lw:
            gm = ops243[gk]
            a, b = gm[a], gm[b]
        if (a, b) not in deck_p:
            deck_w.append(lw)
            dq = deque(list(deck_p.items()))
            while dq:
                (ua, ub), uw = dq.popleft()
                for dw in deck_w:
                    va, vb = ua, ub
                    for gk in dw:
                        gm = ops243[gk]
                        va, vb = gm[va], gm[vb]
                    if (va, vb) not in deck_p:
                        deck_p[(va, vb)] = uw + dw
                        dq.append(((va, vb), uw + dw))

    c243 = ops243["C"]
    c243i = _perm_inv(c243)
    comms = [_perm_comp(c243, _perm_comp(ev_perm243(dw), _perm_comp(c243i, _perm_inv(ev_perm243(dw))))) for dw in deck_w]
    id243 = tuple(range(len(pts243)))
    K27 = {id243}
    dq = deque([id243])
    while dq:
        u = dq.popleft()
        for cg in comms:
            v = _perm_comp(cg, u)
            if v not in K27:
                K27.add(v)
                dq.append(v)
    assert len(K27) == 27

    orb = [-1] * len(pts243)
    reps = []
    for i in range(len(pts243)):
        if orb[i] == -1:
            oid = len(reps)
            reps.append(i)
            for ke in K27:
                orb[ke[i]] = oid
    ops216 = {k: tuple(orb[ops243[k][r]] for r in reps) for k in ops243}
    fix216 = [i for i in range(216) if ops216["C"][i] == i]
    return ops216, fix216, orb[p0]


def _full_inverse_boundary_3x3(n, fix_idx, mu, move_list):
    """Disjoint recovery of 3x3 effective boundary operator via full N x N Green's block inversion."""
    L_full = flint.fmpq_mat(n, n)
    for i in range(n):
        L_full[i, i] = mu
    for u in range(n):
        for mv in move_list:
            L_full[mv[u], u] -= 1

    # When mu == 6, row/col sums vanish; add rank-1 gauge projector J_3 on Fix(C) so L_reg is nonsingular!
    gauge_added = (mu == 6)
    if gauge_added:
        for r_f in fix_idx:
            for c_f in fix_idx:
                L_full[r_f, c_f] += 1

    rhs = flint.fmpq_mat(n, 3)
    for j, f_i in enumerate(fix_idx):
        rhs[f_i, j] = 1
    G_cols = L_full.solve(rhs)
    G_ff = flint.fmpq_mat(3, 3)
    for r in range(3):
        for c in range(3):
            G_ff[r, c] = G_cols[fix_idx[r], c]
    Sig = G_ff.inv()
    if gauge_added:
        for r in range(3):
            for c in range(3):
                Sig[r, c] -= 1
    return Sig


def _neumann_walk_greens_check(n, ops, p0_idx):
    """Verify Green's column at mu = 7 by truncated walk power series (1/7) sum_{t=0}^320 (W_6/7)^t e_{p_0}."""
    mp.mp.dps = 65
    mvs = [ops[k] for k in ("L", "R", "Linv", "Rinv", "X", "Xinv")]
    dist = {p0_idx: 0}
    dq = deque([p0_idx])
    while dq:
        u = dq.popleft()
        for mv in mvs:
            v = mv[u]
            if v not in dist:
                dist[v] = dist[u] + 1
                dq.append(v)

    inv7 = mp.mpf(1) / mp.mpf(7)
    cur = [mp.mpf(0)] * n
    cur[p0_idx] = inv7
    acc = list(cur)
    # 320 steps: (6/7)^320 ~ 3.6 * 10^(-22), plenty to verify 0 < G <= (6/7)^d and shell maxima to 18 digits!
    for _ in range(320):
        nxt = [mp.mpf(0)] * n
        for u in range(n):
            cu = cur[u]
            if cu:
                step_v = cu * inv7
                for mv in mvs:
                    nxt[mv[u]] += step_v
        cur = nxt
        for i in range(n):
            acc[i] += cur[i]

    six_sev = mp.mpf(6) / mp.mpf(7)
    for x in range(n):
        if x != p0_idx:
            if acc[x] <= mp.mpf(0) or acc[x] - mp.mpf(10) ** (-19) > (six_sev ** dist[x]):
                return None
    smax = {}
    for x in range(n):
        d = dist[x]
        if d not in smax or acc[x] > smax[d]:
            smax[d] = acc[x]
    return smax


_Q_BITS = 290
_Q_ONE = 1 << _Q_BITS
_Q_HALF = 1 << (_Q_BITS - 1)


def _q_mul(A, B):
    Ar, Ai = A
    Br, Bi = B
    P1 = Ar * Br
    P2 = Ai * Bi
    P3 = (Ar + Ai) * (Br + Bi)
    Cr, Ci = P1 - P2, P3 - P1 - P2
    m, n = Cr.nrows(), Cr.ncols()
    return (
        flint.fmpz_mat(m, n, [(int(x) + _Q_HALF) >> _Q_BITS for row in Cr.tolist() for x in row]),
        flint.fmpz_mat(m, n, [(int(x) + _Q_HALF) >> _Q_BITS for row in Ci.tolist() for x in row]),
    )


def _q_dag(A):
    return (A[0].transpose(), (-A[1]).transpose())


def _q_sub(A, B):
    return (A[0] - B[0], A[1] - B[1])


def _q_add(A, B):
    return (A[0] + B[0], A[1] + B[1])


def _q_eye(d, mult=1):
    M = flint.fmpz_mat(d, d)
    v = mult * _Q_ONE
    for i in range(d):
        M[i, i] = v
    return (M, flint.fmpz_mat(d, d))


def _q_max(A):
    return max(
        max(abs(int(x)) for row in A[0].tolist() for x in row),
        max(abs(int(x)) for row in A[1].tolist() for x in row),
    )


def _q_frob_gt_tenth(A):
    sr = sum(int(x) ** 2 for row in A[0].tolist() for x in row)
    si = sum(int(x) ** 2 for row in A[1].tolist() for x in row)
    return (sr + si) * 100 > (_Q_ONE * _Q_ONE)


def _cayley_unitary_q(d, seed_i):
    Kr = flint.fmpz_mat(d, d)
    Ki = flint.fmpz_mat(d, d)
    for r in range(d):
        Ki[r, r] = (((r + 1) * seed_i) % 11 + 1) * _Q_ONE // (45 * d)
        for c in range(r + 1, d):
            re_p = (((r + c + seed_i) % 13) - 6) * _Q_ONE // (30 * d)
            im_p = (((r * 3 + c + seed_i) % 17) - 8) * _Q_ONE // (30 * d)
            Kr[r, c] = re_p
            Ki[r, c] = im_p
            Kr[c, r] = -re_p
            Ki[c, r] = im_p
    K = (Kr, Ki)
    Id = _q_eye(d, 1)
    ImK = _q_sub(Id, K)
    inv_ipk = ImK
    p_pow = _q_mul(K, K)
    for _ in range(7):
        inv_ipk = _q_mul(inv_ipk, _q_add(Id, p_pow))
        p_pow = _q_mul(p_pow, p_pow)
    return _q_mul(ImK, inv_ipk)


def _refl8_unitary_q(d, rng):
    mp.mp.dps = 90
    zero = mp.mpf(0)
    denom = mp.mpf(10 ** 12)
    U = [
        [mp.exp(mp.j * mp.mpf(rng.randint(-10 ** 12, 10 ** 12)) / denom) if r == c else zero for c in range(d)]
        for r in range(d)
    ]
    for _ in range(8):
        v = [
            mp.mpf(rng.randint(-10 ** 12, 10 ** 12)) / denom + mp.j * (mp.mpf(rng.randint(-10 ** 12, 10 ** 12)) / denom)
            for _ in range(d)
        ]
        in2 = mp.mpf(2) / sum(abs(x) ** 2 for x in v)
        Uv = [sum(row[c] * v[c] for c in range(d)) * in2 for row in U]
        vc = [mp.conj(x) for x in v]
        U = [[U[r][c] - Uv[r] * vc[c] for c in range(d)] for r in range(d)]
    ld, ni = mp.ldexp, mp.nint
    return (
        flint.fmpz_mat(d, d, [int(ni(ld(U[r][c].real, _Q_BITS))) for r in range(d) for c in range(d)]),
        flint.fmpz_mat(d, d, [int(ni(ld(U[r][c].imag, _Q_BITS))) for r in range(d) for c in range(d)]),
    )


def main():
    _check_zero_floats_in_source()
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python3 c94_countercheck.py <c94_out.json> <c94_countercheck_out.json>")

    prod_path = pathlib.Path(sys.argv[1])
    out_path = pathlib.Path(sys.argv[2])

    float_hits = []
    prod = json.loads(prod_path.read_text(encoding="utf-8"), parse_float=lambda s: float_hits.append(s))
    rpf1_ok = (
        len(float_hits) == 0
        and prod.get("card") == "AGY-C94"
        and prod.get("zero_of_nineteen") is True
        and prod.get("all_controls_passed") is True
    )
    discrepancies = []
    if not rpf1_ok:
        discrepancies.append("RPF_1 schema/zero-float check failed")

    # RPF_2: Recompute orbits k=3..6, Fix(C) coordinates, shells, and Neumann walk Green's bounds:
    pts27, pm27, fx27 = _orbit_bfs(27)
    pts81, pm81, fx81 = _orbit_bfs(81)
    pts243, pm243, fx243 = _orbit_bfs(243)
    pts729, pm729, fx729 = _orbit_bfs(729)
    ops27 = _ops_from_pts(pts27, pm27, 27)
    ops81 = _ops_from_pts(pts81, pm81, 81)
    ops243 = _ops_from_pts(pts243, pm243, 243)
    ops216, fx216, p0_216 = _build_q216_via_stiefel_243(pts27, pm27, ops27, pts243, pm243, ops243)

    sh27 = _shells_from_set(72, fx27, [ops27[k] for k in ("L", "R", "Linv", "Rinv", "X", "Xinv")])
    sh81 = _shells_from_set(648, fx81, [ops81[k] for k in ("L", "R", "Linv", "Rinv", "X", "Xinv")])
    sh243 = _shells_from_set(5832, fx243, [ops243[k] for k in ("L", "R", "Linv", "Rinv", "X", "Xinv")])
    # Shell BFS on 729 directly on tuples:
    d729 = {pts729[i]: 0 for i in fx729}
    dq = deque(pts729[i] for i in fx729)
    while dq:
        x, y, z = dq.popleft()
        du = d729[(x, y, z)] + 1
        for w in (
            (x, z, (x * z - y) % 729), (z, y, (y * z - x) % 729),
            (x, (x * y - z) % 729, y), ((x * y - z) % 729, y, x),
            (y, (y * z - x) % 729, z), ((x * z - y) % 729, x, z),
        ):
            if w not in d729:
                d729[w] = du
                dq.append(w)
    sh729 = [sum(1 for d in d729.values() if d == k) for k in range(max(d729.values()) + 1)]
    sh216 = _shells_from_set(216, fx216, [ops216[k] for k in ("L", "R", "Linv", "Rinv", "X", "Xinv")])

    sm27_w = _neumann_walk_greens_check(72, ops27, pm27[(3, 3, 3)])
    sm81_w = _neumann_walk_greens_check(648, ops81, pm81[(3, 3, 3)])
    sm216_w = _neumann_walk_greens_check(216, ops216, p0_216)

    e1_p = prod["e1_shells_and_greens"]
    r_p = e1_p["rungs"]

    def match_walk_maxima(walk_dict, rat_str_list):
        if walk_dict is None or len(walk_dict) != len(rat_str_list):
            return False
        for d, r_str in enumerate(rat_str_list):
            q = sp.Rational(r_str)
            qv = mp.mpf(q.p) / mp.mpf(q.q)
            if abs(walk_dict[d] - qv) > mp.mpf(10) ** (-18):
                return False
        return True

    rpf2_ok = (
        [pts27[i][0] for i in fx27] == r_p["k3_mod27"]["fix_coords"]
        and [pts81[i][0] for i in fx81] == r_p["k4_mod81"]["fix_coords"]
        and [pts243[i][0] for i in fx243] == r_p["k5_mod243"]["fix_coords"]
        and [pts729[i][0] for i in fx729] == r_p["k6_mod729"]["fix_coords"]
        and sh27 == r_p["k3_mod27"]["shells"]
        and sh81 == r_p["k4_mod81"]["shells"]
        and sh243 == r_p["k5_mod243"]["shells"]
        and sh729 == r_p["k6_mod729"]["shells"]
        and sh216 == r_p["curved_Q216"]["shells"]
        and match_walk_maxima(sm27_w, e1_p["greens_mu7_shell_maxima"]["O_27"])
        and match_walk_maxima(sm81_w, e1_p["greens_mu7_shell_maxima"]["O_81"])
        and match_walk_maxima(sm216_w, e1_p["greens_mu7_shell_maxima"]["Q_216"])
    )
    if not rpf2_ok:
        discrepancies.append("RPF_2 Fix(C) coordinates, geodesic shells, or Neumann walk Green's mismatch")

    # RPF_3: Disjoint full-matrix gauge-regularized inverse boundary recovery of all E2 rational entries:
    def m6(ops):
        return [ops[k] for k in ("L", "R", "Linv", "Rinv", "X", "Xinv")]

    def mch(ops):
        c1 = ops["C"]
        c2 = _perm_comp(c1, c1)
        kc = ops["Kc"]
        return [ops["L"], ops["X"], ops["Rinv"], kc, _perm_comp(c1, _perm_comp(kc, c2)), _perm_comp(c2, _perm_comp(kc, c1))]

    dn6_27 = _full_inverse_boundary_3x3(72, fx27, 6, m6(ops27))
    dn6_81 = _full_inverse_boundary_3x3(648, fx81, 6, m6(ops81))
    dn6_216 = _full_inverse_boundary_3x3(216, fx216, 6, m6(ops216))
    r7_27 = _full_inverse_boundary_3x3(72, fx27, 7, m6(ops27))
    r7_81 = _full_inverse_boundary_3x3(648, fx81, 7, m6(ops81))
    r7_216 = _full_inverse_boundary_3x3(216, fx216, 7, m6(ops216))
    ch6_27 = _full_inverse_boundary_3x3(72, fx27, 6, mch(ops27))
    ch6_81 = _full_inverse_boundary_3x3(648, fx81, 6, mch(ops81))
    ch6_216 = _full_inverse_boundary_3x3(216, fx216, 6, mch(ops216))
    ch10_216 = _full_inverse_boundary_3x3(216, fx216, 10, mch(ops216))

    e2_p = prod["e2_fixc_schur_complements"]
    asym_10 = max(abs(ch10_216[0, 1]), abs(ch10_216[0, 2])) / min(abs(ch10_216[0, 1]), abs(ch10_216[0, 2]))
    rpf3_ok = (
        str(-dn6_27[0, 1]) == e2_p["dn_w6_conductances"]["O_27_offdiag"]
        and str(-dn6_81[0, 1]) == e2_p["dn_w6_conductances"]["O_81_offdiag"]
        and str(-dn6_216[0, 1]) == e2_p["dn_w6_conductances"]["Q_216_offdiag"]
        and str(-r7_27[0, 1]) == e2_p["screened_mu7_w6_offdiag"]["O_27"]
        and str(-r7_81[0, 1]) == e2_p["screened_mu7_w6_offdiag"]["O_81"]
        and str(-r7_216[0, 1]) == e2_p["screened_mu7_w6_offdiag"]["Q_216"]
        and [str(ch6_27[0, c]) for c in range(3)] == e2_p["chiral_dn6_flat_O27_row0"]
        and str(ch6_81[0, 1] - ch6_81[0, 2]) == e2_p["chiral_dn6_flat_O81_vorticity"]
        and str(abs(ch6_216[0, 1] - ch6_216[0, 2])) == e2_p["chiral_dn6_curved_Q216_abs_vorticity"]
        and str(asym_10) == e2_p["chiral_mu10_curved_Q216_tunneling_asymmetry_ratio"]
    )
    if not rpf3_ok:
        discrepancies.append("RPF_3 full-inverse boundary block recovery disagreed with Schur table")

    # RPF_4: Disjoint monomial basis (u^2, u*v, v^2) verification of Sym^2((LR)^n) & Cesaro multiplicity:
    u_s, v_s = sp.symbols("u v")
    mons = (u_s ** 2, u_s * v_s, v_s ** 2)
    LR_m = sp.Matrix([[1, 1], [1, 2]])

    def mon_mat(M):
        u2 = M[0, 0] * u_s + M[0, 1] * v_s
        v2 = M[1, 0] * u_s + M[1, 1] * v_s
        polys = [sp.Poly(expr, u_s, v_s) for expr in (u2 ** 2, u2 * v2, v2 ** 2)]
        out = sp.zeros(3, 3)
        for c, pl in enumerate(polys):
            out[0, c] = pl.coeff_monomial(mons[0])
            out[1, c] = pl.coeff_monomial(mons[1])
            out[2, c] = pl.coeff_monomial(mons[2])
        return out

    x_p = sp.Symbol("x_p")
    cond_cc = []
    cesaro_ok = True
    for n_s in (1, 2, 3, 4):
        M_int = mon_mat(LR_m ** n_s)
        # Characteristic polynomial over Z is (x - 1)(x^2 - L_{4n} x + 1); extract L_{4n} = tr(M_int) - 1!
        tr_m = int(M_int.trace())
        L_4n = tr_m - 1
        cp_m = sp.expand((x_p * sp.eye(3) - M_int).det())
        assert cp_m == sp.expand((x_p - 1) * (x_p ** 2 - L_4n * x_p + 1))
        disc_sqrt = sp.simplify(sp.sqrt(sp.Integer(L_4n ** 2 - 4)))
        lam_max = (sp.Integer(L_4n) + disc_sqrt) / 2
        lam_min = (sp.Integer(L_4n) - disc_sqrt) / 2
        c_val = sp.simplify(lam_max / lam_min)
        uc, vc = sp.expand(c_val).as_independent(sp.sqrt(5))
        cond_cc.append({"n": n_s, "cond_qsqrt5": [str(sp.simplify(uc)), str(sp.simplify(vc / sp.sqrt(5)))]})
    for big_n in (1, 2, 3, 4, 5):
        csum = sp.zeros(3, 3)
        for k_i in range(-big_n, big_n + 1):
            csum += mon_mat(LR_m ** k_i)
        # Integer charpoly of csum must factor as (x - (2N + 1)) * (x - top_e)^2 with top_e > 2N + 1 and rank 1:
        top_e = (int(csum.trace()) - (2 * big_n + 1)) // 2
        if not (
            top_e > 2 * big_n + 1
            and (csum - top_e * sp.eye(3)).rank() == 1
            and (csum - (2 * big_n + 1) * sp.eye(3)).rank() == 2
        ):
            cesaro_ok = False

    # All-N symbolic monomial-eigenbasis diagonalization proof (zero echoed booleans):
    phi_cc = (sp.Integer(1) + sp.sqrt(5)) / 2
    M1_mon = mon_mat(LR_m)
    w_plus = sp.Matrix([1, 2 * phi_cc, phi_cc ** 2])
    w_zero = sp.Matrix([phi_cc, phi_cc ** 2 - 1, -phi_cc])
    w_minus = sp.Matrix([phi_cc ** 2, -2 * phi_cc, 1])
    P_mon = sp.Matrix.hstack(w_plus, w_zero, w_minus)
    u_sym = sp.Symbol("u_sym", positive=True)
    all_n_mon_ok = (
        sp.simplify(P_mon.det()) != 0
        and sp.simplify(M1_mon * w_plus - (phi_cc ** 4) * w_plus) == sp.zeros(3, 1)
        and sp.simplify(M1_mon * w_zero - w_zero) == sp.zeros(3, 1)
        and sp.simplify(M1_mon * w_minus - (phi_cc ** (-4)) * w_minus) == sp.zeros(3, 1)
        and sp.simplify((u_sym ** 2 + u_sym ** (-2) - 2) - (u_sym - u_sym ** (-1)) ** 2) == 0
    )
    e3_p = prod["e3_collar_products_vs_cesaro"]
    rpf4_ok = (
        cond_cc == e3_p["multiplicative_condition_numbers_phi8n"]
        and cesaro_ok
        and all_n_mon_ok
    )
    if not rpf4_ok:
        discrepancies.append("RPF_4 monomial Sym^2 condition numbers or Cesaro multiplicity failed")

    # RPF_5: Cayley + 8-reflection U(3) x U(|B|) scrambling check across 12 pairs (quadratic Schulz inverse):
    mp.mp.dps = 85
    rng = random.Random(92922026)
    max_dr = mp.mpf(0)
    one, zero = mp.mpf(1), mp.mpf(0)
    n_pairs = 0

    def cvt_f2q(fv, extra_sh=0):
        if fv == 0:
            return 0
        m_f, e_f = math.frexp(fv)
        m53 = int(math.ldexp(m_f, 53))
        sh = (_Q_BITS - 53) + e_f + extra_sh
        return (m53 << sh) if sh >= 0 else (m53 >> (-sh))

    def schulz_inv_q(A_mat):
        d = A_mat[0].nrows()
        sh_d = _Q_BITS - 52
        hd = 1 << (sh_d - 1)
        Ar_l, Ai_l = A_mat[0].tolist(), A_mat[1].tolist()
        R_blk = np.zeros((2 * d, 2 * d), dtype=np.int64)
        for r in range(d):
            for c in range(d):
                xr = (int(Ar_l[r][c]) + hd) >> sh_d
                xi = (int(Ai_l[r][c]) + hd) >> sh_d
                R_blk[r, c] = xr
                R_blk[r, c + d] = -xi
                R_blk[r + d, c] = xi
                R_blk[r + d, c + d] = xr
        Winv = np.linalg.inv(R_blk)
        W = (
            flint.fmpz_mat(d, d, [cvt_f2q(Winv[r, c].item(), 52) for r in range(d) for c in range(d)]),
            flint.fmpz_mat(d, d, [cvt_f2q(Winv[r + d, c].item(), 52) for r in range(d) for c in range(d)]),
        )
        twoI = _q_eye(d, 2)
        for _ in range(3):
            W = _q_mul(W, _q_sub(twoI, _q_mul(A_mat, W)))
        return W

    for n, fx, ops in ((72, fx27, ops27), (216, fx216, ops216)):
        mvs = mch(ops)
        f_set = set(fx)
        b_idx = [i for i in range(n) if i not in f_set]
        nb = len(b_idx)
        fp = {idx: j for j, idx in enumerate(fx)}
        bp = {idx: j for j, idx in enumerate(b_idx)}
        L_ff_r = flint.fmpz_mat(3, 3)
        L_fb_r = flint.fmpz_mat(3, nb)
        L_bf_r = flint.fmpz_mat(nb, 3)
        L_bb_r = flint.fmpz_mat(nb, nb)
        six = 6 * _Q_ONE
        for j in range(3):
            L_ff_r[j, j] = six
        for j in range(nb):
            L_bb_r[j, j] = six
        for u in range(n):
            for mv in mvs:
                v = mv[u]
                if v in fp and u in fp:
                    L_ff_r[fp[v], fp[u]] -= _Q_ONE
                elif v in fp and u in bp:
                    L_fb_r[fp[v], bp[u]] -= _Q_ONE
                elif v in bp and u in fp:
                    L_bf_r[bp[v], fp[u]] -= _Q_ONE
                else:
                    L_bb_r[bp[v], bp[u]] -= _Q_ONE
        L_ff = (L_ff_r, flint.fmpz_mat(3, 3))
        L_fb = (L_fb_r, flint.fmpz_mat(3, nb))
        L_bf = (L_bf_r, flint.fmpz_mat(nb, 3))
        L_bb = (L_bb_r, flint.fmpz_mat(nb, nb))

        def eval_s(ff, fb, bf, bb):
            W_inv = schulz_inv_q(bb)
            X_sol = _q_mul(W_inv, bf)
            assert _q_max(_q_sub(bf, _q_mul(bb, X_sol))) * (10 ** 70) < _Q_ONE
            S_q = _q_sub(ff, _q_mul(fb, X_sol))
            ld = mp.ldexp
            S_m = mp.matrix([
                [ld(int(S_q[0][ri, cj]), -_Q_BITS) + mp.j * ld(int(S_q[1][ri, cj]), -_Q_BITS) for cj in range(3)]
                for ri in range(3)
            ])
            evs_h, _ = mp.eighe(S_m * S_m.transpose_conj())
            return [evs_h[0], mp.sqrt(max(zero, evs_h[1])), mp.sqrt(max(zero, evs_h[2]))]

        base_s = eval_s(L_ff, L_fb, L_bf, L_bb)
        ufs = [_cayley_unitary_q(3, 7 + n)] + [_refl8_unitary_q(3, rng) for _ in range(5)]
        ubs = [_cayley_unitary_q(nb, 13 + n)] + [_refl8_unitary_q(nb, rng) for _ in range(5)]
        I3 = _q_eye(3, 1)
        Inb = _q_eye(nb, 1)
        for i_u in range(6):
            for j_u in range(i_u + 1, 6):
                assert _q_frob_gt_tenth(_q_sub(ufs[i_u], ufs[j_u]))
                assert _q_frob_gt_tenth(_q_sub(ubs[i_u], ubs[j_u]))
        for idx_p in range(6):
            UF, UB = ufs[idx_p], ubs[idx_p]
            assert _q_max(_q_sub(_q_mul(UF, _q_dag(UF)), I3)) * (10 ** 65) < _Q_ONE
            assert _q_max(_q_sub(_q_mul(UB, _q_dag(UB)), Inb)) * (10 ** 65) < _Q_ONE

            scr_s = eval_s(
                _q_mul(_q_mul(UF, L_ff), _q_dag(UF)),
                _q_mul(_q_mul(UF, L_fb), _q_dag(UB)),
                _q_mul(_q_mul(UB, L_bf), _q_dag(UF)),
                _q_mul(_q_mul(UB, L_bb), _q_dag(UB)),
            )
            for a, b in zip(base_s, scr_s):
                max_dr = max(max_dr, abs(a - b) / max(one, abs(a)))
            n_pairs += 1

    rpf5_ok = bool(
        max_dr < mp.mpf(10) ** (-60)
        and n_pairs == prod["e4_scrambling"]["total_unitary_pairs_tested"]
    )
    if not rpf5_ok:
        discrepancies.append("RPF_5 Cayley + 8-reflection U(3) x U(|B|) scrambling failed")

    cc_out = {
        "card": "AGY-C94",
        "countercheck_verdict": "PASS" if len(discrepancies) == 0 else "FAIL",
        "discrepancies": len(discrepancies),
        "discrepancy_list": discrepancies,
        "total_unitary_pairs_verified": n_pairs,
        "rpf_gates": {
            "RPF_1_schema_and_zero_floats": bool(rpf1_ok),
            "RPF_2_fixc_shells_and_neumann_walk_greens": bool(rpf2_ok),
            "RPF_3_full_inverse_boundary_block_recovery": bool(rpf3_ok),
            "RPF_4_monomial_sym2_and_cesaro_multiplicity": bool(rpf4_ok),
            "RPF_5_cayley_and_reflection_scrambling": bool(rpf5_ok),
        },
    }
    out_path.write_text(json.dumps(cc_out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"COUNTERCHECK VERDICT: {cc_out['countercheck_verdict']} (discrepancies={len(discrepancies)})")
    return 0 if len(discrepancies) == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
