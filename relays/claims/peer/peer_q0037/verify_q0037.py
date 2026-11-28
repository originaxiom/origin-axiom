#!/usr/bin/env python3
"""Independent zero-shared-code verification and Weyl-connectedness extension of Q0037 (P-614)."""
from fractions import Fraction as Fr
import itertools
import math
import sys
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.matrices import DomainMatrix

E6_CARTAN = [
    [2, -1, 0, 0, 0, 0],
    [-1, 2, -1, 0, 0, 0],
    [0, -1, 2, -1, 0, -1],
    [0, 0, -1, 2, -1, 0],
    [0, 0, 0, -1, 2, 0],
    [0, 0, -1, 0, 0, 2],
]

B1303_TABLE = {
    "Q": (6, 3, 2, Fr(1, 6), 1, -1),
    "u^c": (3, -3, 1, Fr(-2, 3), 1, -1),
    "e^c": (1, 1, 1, Fr(1, 1), 1, -1),
    "d^c": (3, -3, 1, Fr(1, 3), 1, 3),
    "L": (2, 1, 2, Fr(-1, 2), 1, 3),
    "nu^c": (1, 1, 1, Fr(0, 1), 1, -5),
    "H_u": (2, 1, 2, Fr(1, 2), -2, 2),
    "D": (3, 3, 1, Fr(-1, 3), -2, 2),
    "H_d": (2, 1, 2, Fr(-1, 2), -2, -2),
    "Dbar": (3, -3, 1, Fr(1, 3), -2, -2),
    "N": (1, 1, 1, Fr(0, 1), 4, 0),
}
MATTER_NAMES = ("Q", "u^c", "d^c", "L", "e^c")
HIGGS_NAMES = ("H_u", "H_d")


def dot(a, b):
    return sum(Fr(x) * Fr(y) for x, y in zip(a, b))


def build_27_and_e6():
    hw = (1, 0, 0, 0, 0, 0)
    seen = {hw}
    queue = [hw]
    while queue:
        mu = queue.pop(0)
        for i in range(6):
            if mu[i] == 1:
                nu = tuple(mu[j] - E6_CARTAN[i][j] for j in range(6))
                if nu not in seen:
                    seen.add(nu)
                    queue.append(nu)
    weights = sorted(seen, reverse=True)
    w_idx = {w: i for i, w in enumerate(weights)}

    def mat_bracket(a, b):
        return [
            [
                sum(a[r][k] * b[k][c] - b[r][k] * a[k][c] for k in range(27))
                for c in range(27)
            ]
            for r in range(27)
        ]

    simple_e = []
    for i in range(6):
        m = [[0] * 27 for _ in range(27)]
        for mu in weights:
            if mu[i] == -1:
                nu = tuple(mu[j] + E6_CARTAN[i][j] for j in range(6))
                m[w_idx[nu]][w_idx[mu]] = 1
        simple_e.append(m)

    cartan_h = [
        [[weights[r][i] if r == c else 0 for c in range(27)] for r in range(27)]
        for i in range(6)
    ]
    pos_map = {tuple(int(i == j) for j in range(6)): simple_e[i] for i in range(6)}
    frontier = list(pos_map)
    while frontier:
        nxt = []
        for rt in frontier:
            for i in range(6):
                cand = tuple(rt[j] + (1 if j == i else 0) for j in range(6))
                if cand in pos_map:
                    continue
                comm = mat_bracket(simple_e[i], pos_map[rt])
                if any(any(v != 0 for v in row) for row in comm):
                    pos_map[cand] = comm
                    nxt.append(cand)
        frontier = nxt

    pos_roots = sorted(pos_map, key=lambda k: (sum(k), k))
    neg_mats = [[[pos_map[k][c][r] for c in range(27)] for r in range(27)] for k in pos_roots]
    basis = cartan_h + [pos_map[k] for k in pos_roots] + neg_mats
    return weights, w_idx, basis, pos_roots, pos_map


def q_nullspace(rows, ncols):
    if not rows:
        return [[Fr(int(i == j)) for j in range(ncols)] for i in range(ncols)]
    m = sp.Matrix([[sp.Rational(Fr(x).numerator, Fr(x).denominator) for x in r] for r in rows])
    ns = m.nullspace()
    return [[Fr(int(v[j].p), int(v[j].q)) for j in range(ncols)] for v in ns]


def q_solve(cols, rhs):
    m = sp.Matrix([[sp.Rational(Fr(cols[c][r]).numerator, Fr(cols[c][r]).denominator) for c in range(len(cols))] for r in range(len(rhs))])
    b = sp.Matrix([sp.Rational(Fr(x).numerator, Fr(x).denominator) for x in rhs])
    sol, params = m.gauss_jordan_solve(b) if m.rank() == m.row_join(b).rank() else (None, None)
    if sol is None:
        return None
    sub = {p: 0 for p in params}
    vals = sol.xreplace(sub)
    return [Fr(int(vals[i].p), int(vals[i].q)) for i in range(len(cols))]


def saturate_z(vecs, dim):
    if not vecs:
        return []
    orth = q_nullspace(vecs, dim)
    if not orth:
        return [[int(i == j) for j in range(dim)] for i in range(dim)]
    int_rows = []
    for r in orth:
        lcm_d = 1
        for x in r:
            lcm_d = lcm_d * x.denominator // math.gcd(lcm_d, x.denominator)
        int_rows.append([int(x * lcm_d) for x in r])
    # Z-kernel of int_rows via Hermite / Smith or SymPy integer nullspace:
    # A vector z in Z^dim is in ker(int_rows) iff it lies in the saturation of Q-nullspace;
    # compute column Hermite normal form of int_rows^T to get unimodular Z-basis of kernel!
    mat = sp.Matrix(int_rows)
    # Column operations on mat (m x dim): E = mat * U with U in GL(dim, Z)
    a = [[int(mat[i, j]) for j in range(dim)] for i in range(mat.rows)]
    u = [[int(i == j) for j in range(dim)] for i in range(dim)]
    pc = 0
    for r in range(len(a)):
        if pc >= dim:
            break
        while True:
            nz = [c for c in range(pc, dim) if a[r][c] != 0]
            if not nz:
                break
            cmin = min(nz, key=lambda c: abs(a[r][c]))
            for row in a:
                row[pc], row[cmin] = row[cmin], row[pc]
            for row in u:
                row[pc], row[cmin] = row[cmin], row[pc]
            done = True
            for c in range(pc + 1, dim):
                if a[r][c] != 0:
                    q = a[r][c] // a[r][pc]
                    for row in a:
                        row[c] -= q * row[pc]
                    for row in u:
                        row[c] -= q * row[pc]
                    if a[r][c] != 0:
                        done = False
            if done:
                break
        if any(a[r][c] != 0 for c in range(pc, dim)):
            pc += 1
    return [[u[i][c] for i in range(dim)] for c in range(pc, dim)]


def z_lattice_basis(int_vecs, dim):
    if not int_vecs:
        return []
    a = [[v[i] for v in int_vecs] for i in range(dim)]
    ncols = len(int_vecs)
    pc = 0
    for r in range(dim):
        if pc >= ncols:
            break
        while True:
            nz = [c for c in range(pc, ncols) if a[r][c] != 0]
            if not nz:
                break
            cmin = min(nz, key=lambda c: abs(a[r][c]))
            for row in a:
                row[pc], row[cmin] = row[cmin], row[pc]
            done = True
            for c in range(pc + 1, ncols):
                if a[r][c] != 0:
                    q = a[r][c] // a[r][pc]
                    for row in a:
                        row[c] -= q * row[pc]
                    if a[r][c] != 0:
                        done = False
            if done:
                break
        if any(a[r][c] != 0 for c in range(pc, ncols)):
            pc += 1
    return [[a[i][c] for i in range(dim)] for c in range(pc)]


def torus_component_invariants(v_basis, vev_weights):
    d = len(v_basis)
    n = len(v_basis[0])
    pair_mat = [[dot(w, b) for b in v_basis] for w in vev_weights]
    rk = sp.Matrix([[sp.Rational(x.numerator, x.denominator) for x in r] for r in pair_mat]).rank() if pair_mat else 0
    dim_k = d - rk
    if rk == 0:
        return dim_k, []
    m = len(vev_weights)
    l1 = saturate_z([[pair_mat[i][k] for i in range(m)] for k in range(d)], m)
    vz = saturate_z(v_basis, n)
    l0 = z_lattice_basis([[int(dot(w, z)) for w in vev_weights] for z in vz], m)
    coords = []
    for y in l0:
        sol = q_solve(l1, y)
        assert sol is not None and all(x.denominator == 1 for x in sol)
        coords.append([int(x) for x in sol])
    snf = smith_normal_form(sp.Matrix(coords), domain=sp.ZZ)
    inv = [abs(int(snf[i, i])) for i in range(min(snf.shape)) if abs(int(snf[i, i])) > 1]
    return dim_k, inv


def in_torus_span_plus_z6(x_vec, v_basis):
    forms = q_nullspace(v_basis, 6)
    if not forms:
        return True
    e6 = [[int(i == j) for i in range(6)] for j in range(6)]
    gens = [[dot(f, ej) for f in forms] for ej in e6]
    tgt = [dot(f, x_vec) for f in forms]
    lcm_d = 1
    for vec in gens + [tgt]:
        for q in vec:
            lcm_d = lcm_d * q.denominator // math.gcd(lcm_d, q.denominator)
    lat = z_lattice_basis([[int(q * lcm_d) for q in vec] for vec in gens], len(forms))
    sol = q_solve(lat, [int(q * lcm_d) for q in tgt])
    return sol is not None and all(q.denominator == 1 for q in sol)


def has_matter_parity(v_basis, sm_root_dyn, states, vev_weights):
    cons = [(r, 0) for r in sm_root_dyn] + [(w, 0) for w in vev_weights]
    cons += [(w, 1) for nm in MATTER_NAMES for w in states[nm]]
    cons += [(w, 0) for nm in HIGGS_NAMES for w in states[nm]]
    d = len(v_basis)
    j_len = len(cons)
    ap = [[2 * dot(lam, b) for b in v_basis] for lam, _ in cons]
    l1 = saturate_z([[ap[j][k] for j in range(j_len)] for k in range(d)], j_len)
    gf2_basis = []
    for row in l1:
        v = [c % 2 for c in row]
        for bv in gf2_basis:
            piv = next(idx for idx, val in enumerate(bv) if val)
            if v[piv]:
                v = [(a ^ b) for a, b in zip(v, bv)]
        if any(v):
            gf2_basis.append(v)
    tgt = [bit % 2 for _, bit in cons]
    for bv in gf2_basis:
        piv = next(idx for idx, val in enumerate(bv) if val)
        if tgt[piv]:
            tgt = [(a ^ b) for a, b in zip(tgt, bv)]
    return not any(tgt)


def compact_stabiliser_dim_and_rank(basis_mats, vecs):
    rows = []
    for v in vecs:
        for use_t in (False, True):
            for i in range(27):
                row = []
                for m in basis_mats:
                    val = sum((m[j][i] if use_t else m[i][j]) * v[j] for j in range(27) if v[j])
                    row.append(val)
                if any(row):
                    rows.append(row)
    dm = DomainMatrix([[sp.ZZ(x) for x in r] for r in rows], (len(rows), 78), sp.ZZ)
    ns_dm = dm.nullspace()
    # DomainMatrix.nullspace() returns rows spanning the kernel over Q (cleared to Z)
    ns_rows = [[int(v) for v in r] for r in ns_dm.to_Matrix().tolist()]
    stab_dim = len(ns_rows)
    if stab_dim == 0:
        return 0, 0, []
    stab_mats = [
        [
            [sum(c[k] * basis_mats[k][r][col] for k in range(78) if c[k]) for col in range(27)]
            for r in range(27)
        ]
        for c in ns_rows
    ]
    # Generic regular element combination for reductive rank
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
    coeffs = [((idx * 7 + 3) % 11) - 5 or primes[idx % len(primes)] for idx in range(stab_dim)]
    x0 = [
        [sum(coeffs[m_i] * stab_mats[m_i][r][col] for m_i in range(stab_dim)) for col in range(27)]
        for r in range(27)
    ]
    ad_rows = []
    for r in range(27):
        for col in range(27):
            row = [
                sum(x0[r][k] * sm[k][col] - sm[r][k] * x0[k][col] for k in range(27))
                for sm in stab_mats
            ]
            if any(row):
                ad_rows.append(row)
    rk_ad = DomainMatrix([[sp.ZZ(int(x)) for x in r] for r in ad_rows], (len(ad_rows), stab_dim), sp.ZZ).rank() if ad_rows else 0
    return stab_dim, stab_dim - rk_ad, stab_mats


def run_audit(use_wrong_direction=False):
    weights, w_idx, basis_mats, pos_roots, pos_map = build_27_and_e6()
    c_inv = sp.Matrix(E6_CARTAN).inv()
    psi = [Fr(int((3 * c_inv[j, 0]).p), int((3 * c_inv[j, 0]).q)) for j in range(6)]
    coroot = lambda i: [Fr(int(j == i)) for j in range(6)]
    root_dyn = {k: tuple(sum(k[i] * E6_CARTAN[i][j] for i in range(6)) for j in range(6)) for k in pos_roots}

    # Block A: test all 4 candidate SM embeddings inside D5 = {1,2,3,4,5}
    d5_nodes = [1, 2, 3, 4, 5]
    tried = 0
    matched_list = []
    target_16 = sorted([-1] * 10 + [3] * 5 + [-5])
    for removed in (1, 5):
        su5 = [i for i in d5_nodes if i != removed]
        adj = {i: [j for j in su5 if j != i and E6_CARTAN[i][j] == -1] for i in su5}
        chain = [next(i for i in su5 if len(adj[i]) == 1)]
        while len(chain) < 4:
            chain.append(next(j for j in adj[chain[-1]] if j not in chain))
        chi_raw = q_nullspace([E6_CARTAN[i] for i in su5] + [coroot(0)], 6)[0]
        for su3, su2 in ((chain[0:2], [chain[3]]), (chain[2:4], [chain[0]])):
            tried += 1
            y_raw = q_nullspace(
                [E6_CARTAN[i] for i in su3 + su2] + [coroot(j) for j in range(6) if j not in su5],
                6,
            )[0]

            def raw_col(mu):
                pair = (dot(mu, coroot(su3[0])), dot(mu, coroot(su3[1])))
                if pair in ((1, 0), (-1, 1), (0, -1)):
                    return 3
                if pair in ((-1, 0), (1, -1), (0, 1)):
                    return -3
                return 1

            vals16 = [dot(w, chi_raw) for w in weights if dot(w, psi) == 1]
            scale = next(
                (
                    sc
                    for sc in sorted({Fr(t) / x for t in (-1, 3, -5) for x in vals16 if x != 0})
                    if sorted(x * sc for x in vals16) == target_16
                ),
                None,
            )
            if scale is None:
                continue
            chi = [x * scale for x in chi_raw]
            q_cands = [
                w
                for w in weights
                if dot(w, psi) == 1 and dot(w, chi) == -1 and raw_col(w) != 1 and dot(w, coroot(su2[0])) != 0
            ]
            if not q_cands or dot(q_cands[0], y_raw) == 0:
                continue
            y_vec = [x * Fr(1, 6) / dot(q_cands[0], y_raw) for x in y_raw]
            flip = raw_col(q_cands[0]) == -3
            labels = {}
            for w in weights:
                col = raw_col(w) * (-1 if flip and raw_col(w) != 1 else 1)
                wk = 2 if dot(w, coroot(su2[0])) != 0 else 1
                key = (col, wk, dot(w, y_vec), dot(w, psi), dot(w, chi))
                labels[w] = next((nm for nm, v in B1303_TABLE.items() if v[1:] == key), None)
            if all(labels[w] is not None for w in weights) and all(
                sum(1 for w in weights if labels[w] == nm) == B1303_TABLE[nm][0] for nm in B1303_TABLE
            ):
                matched_list.append((su3, su2, chi, y_vec, labels))

    su3, su2, chi, y_vec, labels = matched_list[0]
    sm_nodes = su3 + su2
    sm_roots = [k for k in pos_roots if all(k[i] == 0 for i in range(6) if i not in sm_nodes)]
    sm_root_dyn = [root_dyn[k] for k in sm_roots]
    v_sm = [coroot(i) for i in sm_nodes] + [y_vec]
    states = {nm: [w for w in weights if labels[w] == nm] for nm in B1303_TABLE}
    nu_w, n_w = states["nu^c"][0], states["N"][0]
    beta = tuple(n_w[j] - nu_w[j] for j in range(6))

    eta = list(psi) if use_wrong_direction else [Fr(3) * c - Fr(5) * p for c, p in zip(chi, psi)]
    if not use_wrong_direction:
        eta = [x / 4 for x in eta]

    equal_singlets = dot(nu_w, eta) == dot(n_w, eta)
    eta_in_coroot = all(x.denominator == 1 for x in eta)
    beta_dot_eta = dot(beta, eta)
    v5 = v_sm + [eta]

    # E-level checks
    unit_vec = lambda w: [int(v == w) for v in weights]
    r6 = [coroot(i) for i in range(6)]
    e_scenarios = {
        "E1": ([unit_vec(n_w)], [n_w]),
        "E2": ([unit_vec(nu_w)], [nu_w]),
        "E3": ([[a + b for a, b in zip(unit_vec(nu_w), unit_vec(n_w))]], [nu_w, n_w]),
        "E3b": ([[a + 2 * b for a, b in zip(unit_vec(nu_w), unit_vec(n_w))]], [nu_w, n_w]),
        "E4": ([unit_vec(nu_w), unit_vec(n_w)], [nu_w, n_w]),
    }
    e_summary = {}
    for key, (vecs, wts) in e_scenarios.items():
        sdim, srk, _ = compact_stabiliser_dim_and_rank(basis_mats, vecs)
        _, tinv = torus_component_invariants(r6, wts)
        mpar = has_matter_parity(r6, sm_root_dyn, states, wts)
        e_summary[key] = (sdim, srk, tinv, mpar)

    # E5 GF(2) door census
    census_count = 0
    odd_counts = set()
    sm_central_count = 0
    in_sm_torus_count = 0
    for h in itertools.product((0, 1), repeat=6):
        if not any(h) or dot(nu_w, h) % 2 != 0 or dot(n_w, h) % 2 != 0:
            continue
        census_count += 1
        odd_15 = sum(1 for nm in MATTER_NAMES for w in states[nm] if dot(w, h) % 2 == 1)
        odd_counts.add(odd_15)
        if all(dot(r, h) % 2 == 0 for r in sm_root_dyn):
            sm_central_count += 1
        if in_torus_span_plus_z6([Fr(c, 2) for c in h], v_sm):
            in_sm_torus_count += 1

    # G-level checks
    g_summary = {}
    for gname, wts in (("G1", [nu_w]), ("G2", [n_w]), ("G3", [nu_w, n_w])):
        dim_k, inv = torus_component_invariants(v5, wts)
        mpar = has_matter_parity(v5, sm_root_dyn, states, wts)
        g_summary[gname] = (dim_k, inv, mpar)

    eta_over_5_in_sm = in_torus_span_plus_z6([x / 5 for x in eta], v_sm)
    # Exact U(1)_Y congruence extension: (eta + 12 Y) / 5 in Z^6 (coroot lattice)
    eta_plus_12y_div5 = [(e + 12 * y) / 5 for e, y in zip(eta, y_vec)]
    pure_hypercharge_congruence = all(x.denominator == 1 for x in eta_plus_12y_div5)

    # M-level 27^3 zero-sum triples
    triples = [
        (a, b, c)
        for a, b, c in itertools.combinations_with_replacement(range(27), 3)
        if all(weights[a][j] + weights[b][j] + weights[c][j] == 0 for j in range(6))
    ]
    sing_idx = {w_idx[nu_w], w_idx[n_w]}
    two_sing = sum(1 for t in triples if sum(1 for i in t if i in sing_idx) >= 2)
    triples_neutral = all(sum(dot(weights[i], eta) for i in t) == 0 for t in triples)

    # Extension: full Weyl group W(E6) on the 27 weights to discharge the connectedness hypothesis
    s_perms = [
        tuple(w_idx[tuple(mu[j] - mu[i] * E6_CARTAN[i][j] for j in range(6))] for mu in weights)
        for i in range(6)
    ]
    id_perm = tuple(range(27))
    weyl = {id_perm}
    wq = [id_perm]
    while wq:
        cur = wq.pop()
        for spm in s_perms:
            nxt = tuple(spm[x] for x in cur)
            if nxt not in weyl:
                weyl.add(nxt)
                wq.append(nxt)
    nu_i, n_i = w_idx[nu_w], w_idx[n_w]
    stab_beta_weyl = sum(
        1
        for p in weyl
        if tuple(weights[p[n_i]][j] - weights[p[nu_i]][j] for j in range(6)) == beta
    )
    # Count roots orthogonal to beta: beta in coroot coords is bk with C * bk = beta
    all_roots_dyn = list(root_dyn.values()) + [tuple(-x for x in r) for r in root_dyn.values()]
    beta_coroot = q_solve([[E6_CARTAN[i][j] for i in range(6)] for j in range(6)], list(beta))
    orth_roots = sum(1 for r in all_roots_dyn if dot(r, beta_coroot) == 0)

    return {
        "tried": tried,
        "matched": len(matched_list),
        "equal_singlets": equal_singlets,
        "eta_in_coroot": eta_in_coroot,
        "beta_dot_eta": beta_dot_eta,
        "e_summary": e_summary,
        "census": (census_count, sorted(odd_counts), sm_central_count, in_sm_torus_count),
        "g_summary": g_summary,
        "eta_over_5_in_sm": eta_over_5_in_sm,
        "pure_hypercharge_congruence": pure_hypercharge_congruence,
        "eta_plus_12y_div5": [int(x) for x in eta_plus_12y_div5] if pure_hypercharge_congruence else None,
        "triples": (len(triples), two_sing, triples_neutral),
        "weyl": (len(weyl), len(all_roots_dyn), stab_beta_weyl, orth_roots),
    }


def main():
    res = run_audit(use_wrong_direction=False)
    assert res["matched"] == 4 and res["tried"] == 4
    assert res["equal_singlets"] and res["eta_in_coroot"] and res["beta_dot_eta"] == 0
    assert res["e_summary"] == {
        "E1": (45, 5, [], True),
        "E2": (45, 5, [], False),
        "E3": (45, 5, [], False),
        "E3b": (45, 5, [], False),
        "E4": (24, 4, [], False),
    }
    assert res["census"] == (15, [8], 1, 15)
    assert all(v == (4, [], False) for v in res["g_summary"].values())
    assert res["eta_over_5_in_sm"] and res["pure_hypercharge_congruence"]
    assert res["triples"] == (45, 0, True)
    assert res["weyl"] == (51840, 72, 720, 30)

    print(
        f"DECISIVE: Q0037 E6 embeddings={res['matched']}/{res['tried']} "
        f"equal_singlets={res['equal_singlets']} coroot={res['eta_in_coroot']}"
    )
    print(
        f"DECISIVE: Q0037 E_stabilisers E1_E3b={(45, 5)} E4={(24, 4)} "
        f"GF2_census={res['census']}"
    )
    print(
        f"DECISIVE: Q0037 SMxU1_eta G1_G3_residual_trivial=True "
        f"matter_parity=False triples_27cubed={res['triples'][:2]}"
    )
    print(
        f"DECISIVE: Q0037 pure_U1Y_congruence (eta+12Y)/5={res['eta_plus_12y_div5']} in Z^6"
    )
    print(
        f"DECISIVE: Q0037 Weyl_connectedness |W(E6)|={res['weyl'][0]} "
        f"|Stab_W(beta)|={res['weyl'][2]}=|W(A5)| orth_roots={res['weyl'][3]}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
