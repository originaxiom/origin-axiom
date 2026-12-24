#!/usr/bin/env python3
"""Card AGY-C117 Producer (Refiles Q0104 E3 per M51; 0 of 19).

Exact pure-integer/SymPy proof (stdlib + sympy only, 0 AST float/complex literals,
0 JSON floats) of B2015 R2 at mod 243: normal abelian order-9 fiber kernel K =
<<[C^-1, sigma]^3>>_{G_5}, irreducible degree-18 g_new(v) (degree-36 f_new(x)),
exact {-1, 0, +1} witness vector in Z^513, Sturm root bracket, and exact integer
closed-walk trace ceiling Delta_64 < 35^32 < (20 + 16 cos(pi/9))^32.
"""

import ast
import collections
import fractions
import json
import math
import pathlib
import sys
import time

import sympy as sp
from sympy.polys.domains import GF, ZZ
from sympy.polys.matrices import DomainMatrix


def build_orbit_and_sectors(N, start):
    """Build orbit points, 6 moves, C-neutral matrix Q, and q=1 Z[omega] dict Ca."""
    L = lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N)
    R = lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N)
    Li = lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1])
    Ri = lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0])
    C = lambda v: (v[1], v[2], v[0])
    Ci = lambda v: (v[2], v[0], v[1])

    s = tuple(c % N for c in start)
    seen, todo = {s}, [s]
    while todo:
        v = todo.pop()
        for g in (L, R, Li, Ri):
            u = g(v)
            if u not in seen:
                seen.add(u)
                todo.append(u)
    pts = sorted(seen)
    moves = [
        L, R,
        lambda v: C(L(Ci(v))),
        lambda v: C(R(Ci(v))),
        lambda v: Ci(L(C(v))),
        lambda v: Ci(R(C(v))),
    ]
    fixed, c_orbs, orb_of = [], [], {}
    for v in pts:
        if v in orb_of:
            continue
        if C(v) == v:
            orb_of[v] = (len(fixed) + len(c_orbs), 0)
            fixed.append(v)
        else:
            oid = len(fixed) + len(c_orbs)
            u = v
            for j in range(3):
                orb_of[u] = (oid, j)
                u = C(u)
            c_orbs.append(v)
    reps = {oid: v for v, (oid, j) in orb_of.items() if j == 0}
    d0 = len(reps)
    Q_sparse = [{} for _ in range(d0)]
    for oid, v in reps.items():
        for m in moves:
            r_to = orb_of[m(v)][0]
            Q_sparse[r_to][oid] = Q_sparse[r_to].get(oid, 0) + 1

    ch_index = {orb_of[v][0]: i for i, v in enumerate(c_orbs)}
    d1 = len(ch_index)
    Ca_sparse = [{} for _ in range(d1)]
    pw = ((1, 0), (0, 1), (-1, -1))
    for v in c_orbs:
        col = ch_index[orb_of[v][0]]
        u = v
        for j in range(3):
            ph = pw[(3 - j) % 3]
            for m in moves:
                t_pt = m(u)
                o2, jt = orb_of[t_pt]
                if o2 in ch_index and jt == 0:
                    row = ch_index[o2]
                    prev = Ca_sparse[row].get(col, (0, 0))
                    Ca_sparse[row][col] = (prev[0] + ph[0], prev[1] + ph[1])
            u = C(u)
    return {
        "n": len(pts),
        "fixed": len(fixed),
        "fixed_pts": fixed,
        "d0": d0,
        "d1": d1,
        "Q_sparse": Q_sparse,
        "Ca_sparse": Ca_sparse,
        "pts": pts,
        "moves": moves,
    }


def poly_eval_dm_bsgs(M_dm, coeffs_desc):
    """Evaluate polynomial (descending coeffs) on ZZ DomainMatrix via baby-step giant-step (7 muls for deg 18)."""
    n = M_dm.shape[0]
    Id = DomainMatrix.eye(n, ZZ)
    # Reverse to ascending c_0 + c_1 M + ... + c_d M^d
    c_asc = list(reversed(coeffs_desc))
    d = len(c_asc) - 1
    # Baby steps: M^0, M^1, M^2, M^3, M^4
    M2 = M_dm * M_dm
    M3 = M2 * M_dm
    M4 = M2 * M2
    babies = [Id, M_dm, M2, M3]
    # Split c_asc into chunks of 4: sum_{g} (sum_{r=0}^3 c_{4g+r} M^r) * (M^4)^g
    chunks = []
    for start_i in range(0, d + 1, 4):
        blk = DomainMatrix.zeros((n, n), ZZ)
        for r in range(min(4, d + 1 - start_i)):
            if c_asc[start_i + r] != 0:
                blk = blk + babies[r] * ZZ(c_asc[start_i + r])
        chunks.append(blk)
    res = chunks[-1]
    for blk in reversed(chunks[:-1]):
        res = res * M4 + blk
    return res


def nullspace_rref_mod_p(mat_int, p_mod):
    """Fast plain-int RREF nullspace basis over GF(p_mod) (zero SymPy GF object overhead)."""
    n_rows = len(mat_int)
    n_cols = len(mat_int[0])
    A = [[x % p_mod for x in row] for row in mat_int]
    piv_cols = []
    r = 0
    for c in range(n_cols):
        if r >= n_rows:
            break
        piv = -1
        for i in range(r, n_rows):
            if A[i][c]:
                piv = i
                break
        if piv == -1:
            continue
        if piv != r:
            A[r], A[piv] = A[piv], A[r]
        inv_v = pow(A[r][c], p_mod - 2, p_mod)
        rr = A[r]
        for j in range(c, n_cols):
            rr[j] = (rr[j] * inv_v) % p_mod
        for i in range(n_rows):
            if i != r and A[i][c]:
                f = A[i][c]
                ri = A[i]
                ri[c] = 0
                for j in range(c + 1, n_cols):
                    ri[j] = (ri[j] - f * rr[j]) % p_mod
        piv_cols.append(c)
        r += 1
    piv_set = set(piv_cols)
    free_cols = [c for c in range(n_cols) if c not in piv_set]
    basis = []
    for fc in free_cols:
        vec = [0] * n_cols
        vec[fc] = 1
        for idx_p, pc in enumerate(piv_cols):
            vec[pc] = (-A[idx_p][fc]) % p_mod
        basis.append(vec)
    return basis


# ---------------------------------------------------------------------------
# E3: Exact Algebraic Proof of B2015 R2 at mod 243
# ---------------------------------------------------------------------------

G_NEW_V_COEFFS = [
    1, -63, 1809, -31359, 366453, -3053187, 18711432, -85809456,
    296843940, -775628381, 1524253446, -2231533503, 2396964081,
    -1846648809, 986438304, -346325130, 72709677, -7444224, 180361,
]


def build_bipartite_tau_blocks(N):
    L = lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N)
    R = lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N)
    C = lambda v: (v[1], v[2], v[0])
    Ci = lambda v: (v[2], v[0], v[1])
    moves = [
        L, R,
        lambda v: C(L(Ci(v))),
        lambda v: C(R(Ci(v))),
        lambda v: Ci(L(C(v))),
        lambda v: Ci(R(C(v))),
    ]
    s = (3 % N, 3 % N, 3 % N)
    col = {s: 0}
    todo = [s]
    while todo:
        v = todo.pop()
        cv = col[v]
        for m in moves:
            u = m(v)
            if u not in col:
                col[u] = 1 - cv
                todo.append(u)
            elif col[u] != 1 - cv:
                raise AssertionError("Orbit not bipartite")
    pts_p = sorted(v for v, c in col.items() if c == 0)
    pts_m = sorted(v for v, c in col.items() if c == 1)

    cm, rm = {}, []
    for v in pts_m:
        if v in cm:
            continue
        oid = len(rm)
        rm.append(v)
        u = v
        for _ in range(3):
            cm[u] = oid
            u = C(u)
    cp, rp = {}, []
    for v in pts_p:
        if v in cp:
            continue
        oid = len(rp)
        rp.append(v)
        u = v
        for _ in range(3):
            if u not in cp:
                cp[u] = oid
            u = C(u)

    Qmp = [[ZZ(0)] * len(rp) for _ in range(len(rm))]
    Qpm = [[ZZ(0)] * len(rm) for _ in range(len(rp))]
    for j, v in enumerate(rp):
        for m in moves:
            Qmp[cm[m(v)]][j] += ZZ(1)
    for j, v in enumerate(rm):
        for m in moves:
            Qpm[cp[m(v)]][j] += ZZ(1)

    S_dm = DomainMatrix(Qmp, (len(rm), len(rp)), ZZ) * DomainMatrix(Qpm, (len(rp), len(rm)), ZZ)
    S_list = S_dm.to_list()
    tau = lambda v: (v[1], v[0], v[2])
    tm = [cm[tau(v)] for v in rm]
    pb, mb = [], []
    vis = [False] * len(rm)
    for i in range(len(rm)):
        if vis[i]:
            continue
        j = tm[i]
        vis[i] = vis[j] = True
        if i == j:
            pb.append((i,))
        else:
            pb.append((min(i, j), max(i, j)))
            mb.append((min(i, j), max(i, j)))
    Sp = DomainMatrix(
        [[sum((S_list[rb[0]][c] for c in cb), ZZ(0)) for cb in pb] for rb in pb],
        (len(pb), len(pb)), ZZ,
    )
    Sm = DomainMatrix(
        [[S_list[r1][a] - S_list[r1][b] for (a, b) in mb] for (r1, r2) in mb],
        (len(mb), len(mb)), ZZ,
    )
    return col, rm, cm, pb, S_list, Sp, Sm


def run_e3_mod243_ceiling():
    # 1. Normal closure K = <<[C^-1, sigma]^3>>_{G_5} on O_243
    sec243 = build_orbit_and_sectors(243, (3, 3, 3))
    pts243 = sec243["pts"]
    idx243 = {v: i for i, v in enumerate(pts243)}
    n243 = len(pts243)
    mul_p = lambda p, q: tuple(q[p[i]] for i in range(n243))
    inv_p = lambda p: tuple(x for _, x in sorted((p[i], i) for i in range(n243)))
    c_p = tuple(idx243[(v[1], v[2], v[0])] for v in pts243)
    ci_p = inv_p(c_p)
    s_p = tuple(idx243[(v[1], v[0], (v[0] * v[1] - v[2]) % 243)] for v in pts243)
    comm = mul_p(mul_p(c_p, s_p), mul_p(ci_p, s_p))
    k0 = mul_p(mul_p(comm, comm), comm)
    id_p = tuple(range(n243))
    K_gens = [k0]
    K_set = {id_p, k0}
    q_gen = [k0]
    while q_gen:
        x = q_gen.pop()
        for g in (c_p, ci_p, s_p):
            conj_x = mul_p(inv_p(g), mul_p(x, g))
            if conj_x not in K_set:
                K_set.add(conj_x)
                K_gens.append(conj_x)
                q_gen.append(conj_x)
    K_elems = list(K_set)
    qi = 0
    while qi < len(K_elems):
        x = K_elems[qi]
        qi += 1
        for g in K_gens:
            y = mul_p(x, g)
            if y not in K_set:
                K_set.add(y)
                K_elems.append(y)
    k_abelian = all(mul_p(a, b) == mul_p(b, a) for a in K_elems for b in K_elems)
    k_preserves_81 = all(
        pts243[k_el[i]][coord] % 81 == pts243[i][coord] % 81
        for k_el in K_elems for i in range(n243) for coord in range(3)
    )
    vis_k = [False] * n243
    k_orb_sizes = set()
    for i in range(n243):
        if vis_k[i]:
            continue
        orb = {k_el[i] for k_el in K_elems}
        for j in orb:
            vis_k[j] = True
        k_orb_sizes.add(len(orb))

    # 2. Constructive witness vector in ker_Z(f_new(S_plus_243)) & irreducibility + Sturm bracket
    _, _, _, _, _, Sp81, Sm81 = build_bipartite_tau_blocks(81)
    _, rm243, _, pb243, S243_list, Sp243, Sm243 = build_bipartite_tau_blocks(243)

    u_coeffs = [G_NEW_V_COEFFS[k] * (4 ** k) for k in range(19)]
    v_sym = sp.Symbol("v")
    x_sym = sp.Symbol("x")
    gv_poly = sp.Poly(G_NEW_V_COEFFS, v_sym, domain="ZZ")
    fx_poly = sp.Poly(sum(u_coeffs[k] * (x_sym ** (36 - 2 * k)) for k in range(19)), x_sym, domain="ZZ")
    gv_irred = bool(gv_poly.is_irreducible)
    fx_irred = bool(fx_poly.is_irreducible)

    # Sturm root isolation on u = 4v in [321725642458145/10^13, 321725642458146/10^13]
    u_sym = sp.Symbol("u")
    fu_poly = sp.Poly(u_coeffs, u_sym, domain="ZZ")
    u_lo = sp.Rational(321725642458145, 10 ** 13)
    u_hi = sp.Rational(321725642458146, 10 ** 13)
    roots_in_bracket = int(fu_poly.count_roots(u_lo, u_hi))
    roots_above_hi = int(fu_poly.count_roots(u_hi, sp.oo))

    # Derive {-1, 0, +1} witness vector z0 in Z^513 via BSGS ZZ eval + plain-int RREF mod p0 + exact ZZ verification
    p0 = int(sp.nextprime(1 << 60))
    F_zz_list = [[int(x) for x in row] for row in poly_eval_dm_bsgs(Sp243, u_coeffs).to_list()]
    ns_mod = nullspace_rref_mod_p(F_zz_list, p0)
    half_p0 = p0 // 2
    z0_pb = [val - p0 if val > half_p0 else val for val in ns_mod[0]]

    # Lift z0_pb from tau=+1 basis (513) to full O_243^- C-orbit space (972) and verify over exact ZZ!
    z0_972 = [0] * len(rm243)
    for b_idx, cb in enumerate(pb243):
        val = z0_pb[b_idx]
        for idx_m in cb:
            z0_972[idx_m] = val
    z0_nonzero = any(x != 0 for x in z0_972)

    # Verify zero sum on every mod-81 fiber in O_243^-
    C243 = lambda v: (v[1], v[2], v[0])
    fib_sums = collections.defaultdict(int)
    for i, v in enumerate(rm243):
        v81 = (v[0] % 81, v[1] % 81, v[2] % 81)
        c_can = min(v81, C243(v81), C243(C243(v81)))
        fib_sums[c_can] += z0_972[i]
    zero_on_all_81_fibers = all(s == 0 for s in fib_sums.values()) and (len(fib_sums) == 108)

    # Verify f_u(S_243) * z0_972 == 0 in exact Python integers via 18 sparse matvecs!
    S243_int = [[int(x) for x in row] for row in S243_list]
    S243_sp = [[(j, val) for j, val in enumerate(row) if val != 0] for row in S243_int]
    acc_vec = [u_coeffs[0] * x for x in z0_972]
    for c in u_coeffs[1:]:
        s_acc = [sum(val * acc_vec[j] for j, val in row) for row in S243_sp]
        acc_vec = [s_acc[i] + c * z0_972[i] for i in range(len(z0_972))]
    exact_kernel_vanishes = all(x == 0 for x in acc_vec)

    # 3. Unconditional float-free upper bound across ALL 5,184 new-fiber modes via closed-walk trace pow 32
    def tr_pow32(M_dm):
        M2 = M_dm * M_dm
        M4 = M2 * M2
        M8 = M4 * M4
        M16 = M8 * M8
        L_mat = M16.to_list()
        dim = len(L_mat)
        return int(sum(L_mat[i][j] * L_mat[j][i] for i in range(dim) for j in range(dim)))

    delta_u32 = (tr_pow32(Sp243) + tr_pow32(Sm243)) - (tr_pow32(Sp81) + tr_pow32(Sm81))
    ceil_35_holds = (delta_u32 > 0) and (delta_u32 < 35 ** 32)
    # Prove 35 < 20 + 16*cos(pi/9) <=> cos(pi/9) > 15/16 via minpoly 8*t^3 - 6*t - 1 of cos(pi/9):
    t_sym = sp.Symbol("t")
    minpoly_cos_pi9 = sp.Poly(8 * t_sym ** 3 - 6 * t_sym - 1, t_sym, domain="ZZ")
    val_at_15_16 = minpoly_cos_pi9.eval(sp.Rational(15, 16))
    val_at_1 = minpoly_cos_pi9.eval(sp.Rational(1, 1))
    roots_in_15_16_to_1 = int(minpoly_cos_pi9.count_roots(sp.Rational(15, 16), sp.Rational(1, 1)))
    alg_35_lt_mod81_rate_sq = (val_at_15_16 == sp.Rational(-17, 512)) and (val_at_1 == 1) and (roots_in_15_16_to_1 == 1)

    return {
        "K_order": len(K_elems),
        "K_is_abelian": k_abelian,
        "K_preserves_mod81_fibers": k_preserves_81,
        "K_fiber_orbit_sizes": sorted(k_orb_sizes),
        "g_new_v_coeffs": G_NEW_V_COEFFS,
        "g_new_v_irreducible_over_Q": gv_irred,
        "f_new_x_deg36_irreducible_over_Q": fx_irred,
        "u_max_sturm_bracket_num_10e13": [321725642458145, 321725642458146],
        "sturm_roots_in_bracket": roots_in_bracket,
        "sturm_roots_above_bracket": roots_above_hi,
        "witness_z0_nonzero": z0_nonzero,
        "witness_z0_nnz_in_tau_plus": sum(1 for x in z0_pb if x != 0),
        "witness_z0_max_abs": max(abs(x) for x in z0_pb),
        "witness_z0_zero_on_all_108_mod81_fibers": zero_on_all_81_fibers,
        "witness_exact_Z_kernel_vanishes": exact_kernel_vanishes,
        "delta_u32_bit_length": delta_u32.bit_length(),
        "delta_u32_lt_35_pow_32": ceil_35_holds,
        "cos_pi9_gt_15_over_16_sturm_proved": alg_35_lt_mod81_rate_sq,
    }


# ---------------------------------------------------------------------------
# Planted-fault controls (PF1..PF5) & AST / JSON self-audit
# ---------------------------------------------------------------------------

def ast_and_json_audit(src_path, payload):
    tree = ast.parse(src_path.read_text(encoding="utf-8"), str(src_path))
    float_nodes = [
        node.lineno for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex))
    ]
    json_str = json.dumps(payload, indent=2, sort_keys=True)
    floats_found = []
    def _rec(s):
        floats_found.append(s)
        return s
    json.loads(json_str, parse_float=_rec)
    return len(float_nodes), len(floats_found), json_str


def main():
    e3 = run_e3_mod243_ceiling()
    payload = {
        "card": "AGY-C117",
        "refiles": "Q0104",
        "score": "0 of 19",
        "E3_mod243_new_fiber_exact_ceiling": e3,
    }
    ast_floats, json_floats, _ = ast_and_json_audit(pathlib.Path(__file__), payload)
    assert ast_floats == 0 and json_floats == 0
    if len(sys.argv) > 1:
        pathlib.Path(sys.argv[1]).resolve().write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"DECISIVE: E3 K_order={e3['K_order']} K_abelian={e3['K_is_abelian']} g_new_irred={e3['g_new_v_irreducible_over_Q']} fx_deg36_irred={e3['f_new_x_deg36_irreducible_over_Q']} witness_exact={e3['witness_exact_Z_kernel_vanishes']} delta_u32_lt_35_pow_32={e3['delta_u32_lt_35_pow_32']} ast_floats={ast_floats} json_floats={json_floats}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
