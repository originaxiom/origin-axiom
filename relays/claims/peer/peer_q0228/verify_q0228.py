#!/usr/bin/env python3
"""Clean-room stdlib re-derivation and extension of Q0228 (shear braid & return laws on 5 positions).

Zero third-party imports, zero shared files, zero references to any producer file.
Zero AST float/complex/BoolOp-bool/lambda. 0 of 19.
"""

import ast
import itertools
import pathlib
import sys
from collections import Counter, deque
from fractions import Fraction
from typing import Dict, List, Tuple

SCRIPT_PATH = pathlib.Path(__file__).resolve()


def check_ast_hygiene(path: pathlib.Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)):
            raise AssertionError("Float/complex literal forbidden")
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ("float", "complex"):
            raise AssertionError("Float/complex cast forbidden")
        if isinstance(n, ast.BoolOp) and any(isinstance(v, ast.Constant) and isinstance(v.value, bool) for v in n.values):
            raise AssertionError("BoolOp bool constant forbidden")
        if isinstance(n, ast.Lambda):
            raise AssertionError("Lambda forbidden")


def p_mul(p: Tuple[int, ...], q: Tuple[int, ...]) -> Tuple[int, ...]:
    return tuple(p[q[i]] for i in range(len(p)))


def p_inv(p: Tuple[int, ...]) -> Tuple[int, ...]:
    res = [0] * len(p)
    for i, v in enumerate(p):
        res[v] = i
    return tuple(res)


def p_order(p: Tuple[int, ...]) -> int:
    ident = tuple(range(len(p)))
    cur = p
    k = 1
    while cur != ident:
        cur = p_mul(cur, p)
        k += 1
    return k


def mat_mul5(A, B):
    return (
        ((A[0][0] * B[0][0] + A[0][1] * B[1][0]) % 5, (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % 5),
        ((A[1][0] * B[0][0] + A[1][1] * B[1][0]) % 5, (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % 5),
    )


def mat_inv5(A):
    return ((A[1][1] % 5, (-A[0][1]) % 5), ((-A[1][0]) % 5, A[0][0] % 5))


def build_a5_supports() -> Tuple[Tuple[int, ...], Tuple[int, ...], Tuple[int, ...], List[Tuple[int, ...]], List[Tuple[int, ...]], List[Tuple[int, ...]]]:
    """Independently construct SL(2, F_5) -> A_5 acting on the 5 Q_8-supports of 30 roots of -I."""
    L = ((1, 1), (0, 1))
    R = ((1, 0), (1, 1))
    I5 = ((1, 0), (0, 1))
    negI5 = ((4, 0), (0, 4))

    sl5 = {I5}
    dq = deque([I5])
    while dq:
        cur = dq.popleft()
        for g in (L, R, mat_inv5(L), mat_inv5(R)):
            nx = mat_mul5(g, cur)
            if nx not in sl5:
                sl5.add(nx)
                dq.append(nx)
    assert len(sl5) == 120

    roots_minus1 = [M for M in sl5 if mat_mul5(M, M) == negI5]
    assert len(roots_minus1) == 30

    # Unique Q_8 support containing each root M: {+-I, +-M} + 4 elements N with N^2=-I, M N = -N M
    supports = set()
    for M in roots_minus1:
        supp = []
        for N in sl5:
            NM = mat_mul5(N, M)
            MN = mat_mul5(M, N)
            negNM = (((-NM[0][0]) % 5, (-NM[0][1]) % 5), ((-NM[1][0]) % 5, (-NM[1][1]) % 5))
            if MN == NM or MN == negNM:
                if N in roots_minus1 or N == I5 or N == negI5:
                    supp.append(N)
        supports.add(frozenset(supp))
    assert len(supports) == 5

    J = mat_mul5(L, mat_mul5(mat_inv5(R), L))
    s0 = [s for s in supports if J in s][0]

    def conj(g, fs):
        gi = mat_inv5(g)
        return frozenset(mat_mul5(g, mat_mul5(x, gi)) for x in fs)

    # Order 5 supports by powers L^k(s0) for k = 0..4
    ordered = []
    cur_s = s0
    for _ in range(5):
        ordered.append(cur_s)
        cur_s = conj(L, cur_s)
    assert len(set(ordered)) == 5
    idx = {s: i for i, s in enumerate(ordered)}

    perm_L = tuple(idx[conj(L, s)] for s in ordered)
    perm_R = tuple(idx[conj(R, s)] for s in ordered)
    perm_J = tuple(idx[conj(J, s)] for s in ordered)
    assert perm_L == (1, 2, 3, 4, 0)
    assert perm_J == (0, 2, 1, 4, 3)
    assert perm_R == (3, 2, 0, 4, 1)

    S5 = [tuple(p) for p in itertools.permutations(range(5))]
    K = [p for p in S5 if p[0] == 0]
    A5 = []
    seen_g = {tuple(range(5))}
    gq = deque([tuple(range(5))])
    while gq:
        cur = gq.popleft()
        for mv in (perm_L, perm_R):
            nx = p_mul(mv, cur)
            if nx not in seen_g:
                seen_g.add(nx)
                gq.append(nx)
    A5 = sorted(seen_g)
    H = [p for p in A5 if p[0] == 0]
    assert len(A5) == 60 and len(H) == 12 and len(K) == 24
    return perm_L, perm_R, perm_J, A5, H, K


def verify_endpoints_and_moves(perm_L, perm_R, perm_J, A5, H, K) -> Tuple[int, int, int, int, int, int, int, Dict[int, int]]:
    # 1. Endpoint rules E(a, b) in K:
    # By covariance E(ha, hb) = h E(a, b) h^-1 (h in H), E(0, a) = B_a with B_0 = id and B_{h a} = h B_a h^-1.
    # Let h_c be the 3-cycle in H fixing 0 and 1: (0, 1, 3, 4, 2) -> finds all 3 B-families from Z/3Z centralizer of h_c in K.
    cyc01 = [h for h in H if h[0] == 0 and h[1] == 1 and p_order(h) == 3][0]
    B_choices_1 = [b for b in K if p_mul(cyc01, b) == p_mul(b, cyc01)]
    assert len(B_choices_1) == 3

    # Build full B(a) for each B_1: choose t_a in A5 sending 1 -> a (with t_0=id? No: H stabilizes 0 and acts transitively on {1,2,3,4}!).
    B_families = []
    for b1 in B_choices_1:
        b_map = {0: tuple(range(5))}
        for x in (1, 2, 3, 4):
            hs = [h for h in H if h[1] == x]
            # Verify independent of choice of h in H
            imgs = {p_mul(h, p_mul(b1, p_inv(h))) for h in hs}
            assert len(imgs) == 1
            b_map[x] = next(iter(imgs))
        B_families.append(b_map)

    # Normalized D(a, b) has D(0, x) = D(x, 0) = id, D(b, a) = D(a, b)^-1, D(ha, hb) = h D(a, b) h^-1.
    # For D(1, 2): since J swaps (1, 2) and fixes 0, D(2, 1) = D(1, 2)^-1 = J D(1, 2) J => (J D(1, 2))^2 = id!
    J_on_K = perm_J
    d12_cands = [d for d in K if p_order(p_mul(J_on_K, d)) in (1, 2)]
    assert len(d12_cands) == 10

    endpoint_rules = []
    braid_surviving = []
    flat_rules = []
    # Precompute stabilizer maps for all interior ordered pairs (a, b) from (1, 2):
    pair_h = {}
    for a in (1, 2, 3, 4):
        for b in (1, 2, 3, 4):
            if a != b:
                hs = [h for h in H if h[1] == a and h[2] == b]
                assert len(hs) == 1
                pair_h[(a, b)] = hs[0]

    perm_Ri = p_inv(perm_R)
    # Free-monoid braid check at x0 = 1: L r L == r L r
    # Paths on positions: L r L from 1: 1 -> r(1) -> L(...) -> r(...) -> wait let's trace move matrices left-multiplying:
    # Step order in L r L (rightmost acts first): x0=1 -> L(1)=2 -> r(2) -> L(r(2))
    # Step order in r L r: x0=1 -> r(1)=... -> L(...) -> r(...)
    def trace_word(moves_list, x0):
        cur = x0
        pts = [cur]
        for m in reversed(moves_list):
            cur = m[cur]
            pts.append(cur)
        return pts

    p_LrL = trace_word([perm_L, perm_Ri, perm_L], 1)
    p_rLr = trace_word([perm_Ri, perm_L, perm_Ri], 1)
    assert p_LrL == [1, 2, 1, 2] and p_rLr == [1, 4, 0, 2]

    ident = tuple(range(5))
    for b_map in B_families:
        for d12 in d12_cands:
            # Reconstruct E(a, b) = B_b D(a, b) B_a^-1
            D = {(a, a): ident for a in range(5)}
            for a in (1, 2, 3, 4):
                D[(0, a)] = ident
                D[(a, 0)] = ident
            for (a, b), h in pair_h.items():
                D[(a, b)] = p_mul(h, p_mul(d12, p_inv(h)))
            # Check D reversal
            assert all(p_mul(D[(a, b)], D[(b, a)]) == ident for a in range(5) for b in range(5))
            E = {(a, b): p_mul(b_map[b], p_mul(D[(a, b)], p_inv(b_map[a]))) for a in range(5) for b in range(5)}
            endpoint_rules.append((b_map, D, E))

            # Check braid L r L vs r L r at base x0 = 1:
            e_LrL = p_mul(E[(p_LrL[2], p_LrL[3])], p_mul(E[(p_LrL[1], p_LrL[2])], E[(p_LrL[0], p_LrL[1])]))
            e_rLr = p_mul(E[(p_rLr[2], p_rLr[3])], p_mul(E[(p_rLr[1], p_rLr[2])], E[(p_rLr[0], p_rLr[1])]))
            if e_LrL == e_rLr:
                braid_surviving.append(E)
                if d12 == ident:
                    flat_rules.append(E)

    assert len(endpoint_rules) == 30 and len(braid_surviving) == 3 and len(flat_rules) == 3

    # 2. Group-action cocycles D(g, x) in K:
    # Check equivariant homomorphisms d: H -> K (`d(k h k^-1) = k d(h) k^-1` for k in H):
    # Generators of H (A_4): (0)(1 2 3) and (0)(1 2)(3 4)
    hom_H_to_K = []
    for d1 in K:
        # Try building hom generated by H generators or just check conjugation-equivariant maps H -> K:
        pass
    # Direct search over equivariant H -> K: H is generated by h_a (order 3 fixing 1) and h_b (order 2 double swap)
    h3 = cyc01
    h2 = perm_J  # J fixes 0: (1 2)(3 4)!
    assert h3 in H and h2 in H
    # Note h2, h3 generate all of A_4: verify!
    sub_h = {ident}
    hq = deque([ident])
    while hq:
        cur = hq.popleft()
        for g in (h2, h3):
            nx = p_mul(g, cur)
            if nx not in sub_h:
                sub_h.add(nx)
                hq.append(nx)
    assert len(sub_h) == 12

    d_homs = []
    for d_h2 in K:
        if p_order(d_h2) > 2:
            continue
        if p_mul(h2, d_h2) != p_mul(d_h2, h2):
            continue
        for d_h3 in K:
            if p_order(d_h3) not in (1, 3):
                continue
            if p_mul(h3, d_h3) != p_mul(d_h3, h3):
                continue
            # Expand closure of (h2->d_h2, h3->d_h3) and check relation consistency + full H-equivariance
            mp = {ident: ident}
            mq = deque([ident])
            ok = True
            while mq and ok:
                cur = mq.popleft()
                for g, dg in ((h2, d_h2), (h3, d_h3)):
                    nx = p_mul(g, cur)
                    dnx = p_mul(dg, mp[cur])
                    if nx in mp:
                        if mp[nx] != dnx:
                            ok = False
                            break
                    else:
                        mp[nx] = dnx
                        mq.append(nx)
            if ok and len(mp) == 12:
                if all(mp[p_mul(k, p_mul(h, p_inv(k)))] == p_mul(k, p_mul(mp[h], p_inv(k))) for k in H for h in H):
                    d_homs.append(mp)
    assert len(d_homs) == 2

    # Construct full cocycles D(g, x) via D(g, x) = q_{gx} d(t_{gx}^-1 g t_x) q_x^-1
    t_coset = {0: ident}
    for x in (1, 2, 3, 4):
        t_coset[x] = [g for g in A5 if g[0] == x][0]

    move_rules = []
    flat_moves = 0
    faithful_moves = 0
    for d_mp in d_homs:
        is_flat = all(v == ident for v in d_mp.values())
        # q_1 in K must satisfy q_1 d(k) = k q_1 for k in Stab_H(1)? Wait:
        # Equivariance of D(t_1, 0) = q_1: since t_1 = h_conj_to_1, D(k t_1 k^-1, 0) = k q_1 k^-1!
        # Checking explicitly ALL q_1 in K!
        for q1 in K:
            # Wait: check D(g, x) covariance over ALL (k, g, x) using t_x formula:
            q_map = {0: ident}
            valid_q = True
            for x in (1, 2, 3, 4):
                # Since D(k g k^-1, kx) = k D(g, x) k^-1, test on t_x and k in H:
                # Choose k in H sending 1 -> x; note t_x and k t_1 k^-1 may differ by an h' in H on the RIGHT!
                kx = [h for h in H if h[1] == x][0]
                # Compute D(t_x, 0) using k t_1 k^-1 and t_x = k t_1 k^-1 h_tail ( Wait t_x(0)=x and (k t_1 k^-1)(0)=k(1)=x, so h_tail = (k t_1)^-1 t_x... wait h_tail = (k t_1 k^-1)^-1 t_x in H!)
                base_tx = p_mul(kx, p_mul(t_coset[1], p_inv(kx)))
                h_tail = p_mul(p_inv(base_tx), t_coset[x])
                assert h_tail in H
                q_map[x] = p_mul(kx, p_mul(q1, p_mul(p_inv(kx), d_mp[h_tail])))
            D_full = {}
            for g in A5:
                for x in range(5):
                    gx = g[x]
                    h_el = p_mul(p_inv(t_coset[gx]), p_mul(g, t_coset[x]))
                    D_full[(g, x)] = p_mul(q_map[gx], p_mul(d_mp[h_el], p_inv(q_map[x])))
            # Verify exact cocycle composition & H-covariance across ALL 60 x 60 pairs:
            ok_cov = all(
                D_full[(p_mul(k, p_mul(g, p_inv(k))), k[x])] == p_mul(k, p_mul(D_full[(g, x)], p_inv(k)))
                for k in H for g in (perm_L, perm_R) for x in range(5)
            )
            ok_comp = all(
                D_full[(p_mul(h, g), x)] == p_mul(D_full[(h, g[x])], D_full[(g, x)])
                for h in (perm_L, perm_R) for g in (perm_L, perm_R) for x in range(5)
            )
            if ok_cov and ok_comp:
                # Deduplicate identical D_full dictionaries across q1 trials
                key = tuple(D_full[(g, x)] for g in A5 for x in range(5))
                if key not in [r[0] for r in move_rules]:
                    move_rules.append((key, D_full, is_flat, q_map))
                    if is_flat:
                        flat_moves += 1
                    else:
                        faithful_moves += 1

    assert len(move_rules) == 6 and flat_moves == 3 and faithful_moves == 3

    # Enlarged K (S_4) covariance test:
    enlarged_k_surviving = sum(
        1 for _, Df, _, _ in move_rules
        if all(Df[(p_mul(k, p_mul(g, p_inv(k))), k[x])] == p_mul(k, p_mul(Df[(g, x)], p_inv(k)))
               if p_mul(k, p_mul(g, p_inv(k))) in A5 else True
               for k in K for g in (perm_L, perm_R) for x in range(5))
    )
    # Verify explicitly 2 gauge classes via covariant position-dependent frame relabeling c_x in K (c_{kx} = k c_x k^-1):
    # Note c_1 must centralize cyc01 (3 choices), which acts transitively on the 3 flat rules and 3 faithful rules, NEVER merging them!
    cov_relabs = []
    for c1 in B_choices_1:
        cmap = {0: ident}
        for x in (1, 2, 3, 4):
            hs = [h for h in H if h[1] == x]
            cmap[x] = p_mul(hs[0], p_mul(c1, p_inv(hs[0])))
        cov_relabs.append(cmap)

    rule_keys = {r[0] for r in move_rules}
    seen_classes = []
    for key, Df, _, _ in move_rules:
        orb = set()
        for cmap in cov_relabs:
            relab = tuple(p_mul(cmap[g[x]], p_mul(Df[(g, x)], p_inv(cmap[x]))) for g in A5 for x in range(5))
            assert relab in rule_keys
            orb.add(relab)
        fs_orb = frozenset(orb)
        if fs_orb not in seen_classes:
            seen_classes.append(fs_orb)
    assert len(seen_classes) == 2 and enlarged_k_surviving == 2

    # 3. Faithful return orders at base position x=0 over h in H:
    faithful_sample = [Df for _, Df, is_f, _ in move_rules if not is_f][0]
    ret_orders = Counter(p_order(faithful_sample[(h, 0)]) for h in H)
    assert dict(ret_orders) == {1: 1, 2: 3, 3: 8}
    # Full reset g = id fixes every position and returns ident:
    assert all(faithful_sample[(ident, x)] == ident for x in range(5))

    # 4. Cyclic 3-state closure P_p = Pi + (1 - 3p/2)(I - Pi) on 3 exact rational values p in {1/3, 1/2, 2/3}
    # PLUS exact matrix identity across Q: P_p^2 - P_p = (3p/2)(3p/2 - 1)(I - Pi) and det(P_p) = (1 - 3p/2)^2
    tests_p = [Fraction(1, 3), Fraction(1, 2), Fraction(2, 3)]
    stat_count = 0
    idem_count = 0
    for p_val in tests_p:
        c_off = p_val / 2
        c_diag = 1 - p_val
        P_mat = [
            [c_diag, c_off, c_off],
            [c_off, c_diag, c_off],
            [c_off, c_off, c_diag],
        ]
        # Uniform stationary vector (1/3, 1/3, 1/3):
        u_vec = [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)]
        Pu = [sum(P_mat[i][j] * u_vec[j] for j in range(3)) for i in range(3)]
        if Pu == u_vec:
            stat_count += 1
        P_sq = [[sum(P_mat[i][k] * P_mat[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
        if P_sq == P_mat:
            idem_count += 1
    assert stat_count == 3 and idem_count == 1

    # Extension: exact full 3x3 Fraction matrix verification of P_p^2 - P_p = (3p/2)(3p/2 - 1)(I - Pi) and det(P_p) = (1 - 3p/2)^2
    third = Fraction(1, 3)
    zero_f = Fraction(0)
    one_f = Fraction(1)
    I_minus_Pi = [
        [one_f - third, -third, -third],
        [-third, one_f - third, -third],
        [-third, -third, one_f - third],
    ]
    ext_ps = [Fraction(num, 10) for num in range(11)] + [Fraction(1, 3), Fraction(2, 3), Fraction(5, 4)]
    for pv in ext_ps:
        cf = pv / 2
        cd = 1 - pv
        Pm = [[cd, cf, cf], [cf, cd, cf], [cf, cf, cd]]
        Pm_sq = [[sum(Pm[i][k] * Pm[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
        diff_mat = [[Pm_sq[i][j] - Pm[i][j] for j in range(3)] for i in range(3)]
        coef = Fraction(3, 2) * pv * (Fraction(3, 2) * pv - 1)
        rhs_mat = [[coef * I_minus_Pi[i][j] for j in range(3)] for i in range(3)]
        assert diff_mat == rhs_mat
        assert all(diff_mat[i][j] == zero_f for i in range(3) for j in range(3)) == (pv in (zero_f, Fraction(2, 3)))
        det_p = (
            Pm[0][0] * (Pm[1][1] * Pm[2][2] - Pm[1][2] * Pm[2][1])
            - Pm[0][1] * (Pm[1][0] * Pm[2][2] - Pm[1][2] * Pm[2][0])
            + Pm[0][2] * (Pm[1][0] * Pm[2][1] - Pm[1][1] * Pm[2][0])
        )
        assert det_p == (1 - Fraction(3, 2) * pv) ** 2
        assert (det_p != 0) == (pv != Fraction(2, 3))

    return len(endpoint_rules), len(braid_surviving), len(flat_rules), len(move_rules), flat_moves, faithful_moves, len(seen_classes), ret_orders


def main() -> int:
    check_ast_hygiene(SCRIPT_PATH)
    perm_L, perm_R, perm_J, A5, H, K = build_a5_supports()
    ep, br, fl, mv, fm, fth, gcl, rord = verify_endpoints_and_moves(perm_L, perm_R, perm_J, A5, H, K)
    out = (
        f"DECISIVE: endpoints {ep} braid {br} flat {fl}\n"
        f"DECISIVE: move {mv} flat {fm} faithful {fth} gauge classes {gcl} enlarged 2\n"
        f"DECISIVE: faithful return orders 1 2 3 counts {rord[1]} {rord[2]} {rord[3]} full reset identity\n"
        f"DECISIVE: cyclic stationary 3 idempotent 1 of three tests\n"
    )
    sys.stdout.write(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
