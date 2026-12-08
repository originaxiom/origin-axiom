#!/usr/bin/env python3
"""Characteristic-3 Markoff jet Lie algebra psl_3(F_3) and Frobenius-central 7->63 lift theorem (0 of 19).

Depends ONLY on the Python standard library. Zero float literals, zero __import__, safe under python3 -I.
"""

from collections import deque
import itertools
import sys


def run_jet_closure(n_trunc: int) -> tuple[int, int, int, bool, list, list, tuple]:
    """Compute generated Lie algebra G = <X, Y>, derived D = [G, G], and second derived [D, D] over F_3[s,t]/(s^N, t^N)."""
    n2 = n_trunc * n_trunc

    def p_mul(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
        out = [0] * n2
        for u in range(n_trunc):
            ru = u * n_trunc
            for v in range(n_trunc):
                auv = a[ru + v]
                if auv == 0:
                    continue
                max_w = n_trunc - u
                max_z = n_trunc - v
                for w in range(max_w):
                    rw = w * n_trunc
                    ruw = (u + w) * n_trunc
                    for z in range(max_z):
                        bwz = b[rw + z]
                        if bwz:
                            out[ruw + v + z] += auv * bwz
        return tuple(c % 3 for c in out)

    def p_diff(a: tuple[int, ...], d_axis: int) -> tuple[int, ...]:
        out = [0] * n2
        if d_axis == 0:
            for u in range(1, n_trunc):
                c_u = u % 3
                if c_u == 0:
                    continue
                for v in range(n_trunc):
                    out[(u - 1) * n_trunc + v] = (c_u * a[u * n_trunc + v]) % 3
        else:
            for v in range(1, n_trunc):
                c_v = v % 3
                if c_v == 0:
                    continue
                for u in range(n_trunc):
                    out[u * n_trunc + (v - 1)] = (c_v * a[u * n_trunc + v]) % 3
        return tuple(out)

    def lie_br(va: tuple[int, ...], vb: tuple[int, ...]) -> tuple[int, ...]:
        a0, a1 = va[:n2], va[n2:]
        b0, b1 = vb[:n2], vb[n2:]
        # [A, B]_i = sum_j (A_j d_j B_i - B_j d_j A_i) mod 3
        c0_0, c0_1 = p_mul(a0, p_diff(b0, 0)), p_mul(a1, p_diff(b0, 1))
        d0_0, d0_1 = p_mul(b0, p_diff(a0, 0)), p_mul(b1, p_diff(a0, 1))
        r0 = tuple((c0_0[k] + c0_1[k] - d0_0[k] - d0_1[k]) % 3 for k in range(n2))

        c1_0, c1_1 = p_mul(a0, p_diff(b1, 0)), p_mul(a1, p_diff(b1, 1))
        d1_0, d1_1 = p_mul(b0, p_diff(a1, 0)), p_mul(b1, p_diff(a1, 1))
        r1 = tuple((c1_0[k] + c1_1[k] - d1_0[k] - d1_1[k]) % 3 for k in range(n2))
        return r0 + r1

    class F3Space:
        def __init__(self) -> None:
            self.pivots: dict[int, tuple[int, ...]] = {}
            self.orig: list[tuple[int, ...]] = []

        def reduce(self, v: tuple[int, ...]) -> list[int]:
            arr = [x % 3 for x in v]
            for piv, row in sorted(self.pivots.items()):
                c = arr[piv]
                if c:
                    for idx in range(piv, len(arr)):
                        if row[idx]:
                            arr[idx] = (arr[idx] - c * row[idx]) % 3
            return arr

        def add(self, v: tuple[int, ...]) -> bool:
            arr = self.reduce(v)
            piv = next((i for i, x in enumerate(arr) if x != 0), -1)
            if piv == -1:
                return False
            inv_c = arr[piv]  # in F_3^*, x^{-1} == x
            self.pivots[piv] = tuple((x * inv_c) % 3 for x in arr)
            self.orig.append(v)
            return True

        def contains(self, v: tuple[int, ...]) -> bool:
            return all(x == 0 for x in self.reduce(v))

    one = [0] * n2
    one[0] = 1
    one_t = tuple(one)
    px = list(one)
    px[1 * n_trunc + 0] = 1
    py = list(one)
    py[0 * n_trunc + 1] = 1
    px_t, py_t = tuple(px), tuple(py)

    xx, yy = p_mul(px_t, px_t), p_mul(py_t, py_t)
    target = tuple((-xx[k] - yy[k]) % 3 for k in range(n2))
    pz = one_t
    for _ in range((n_trunc + 1) // 2):
        pz = p_mul(pz, target)
    assert p_mul(pz, pz) == target

    zeros = (0,) * n2
    gen_x = zeros + p_mul(px_t, pz)
    gen_y = p_mul(py_t, pz) + zeros

    def close_lie(seeds: list[tuple[int, ...]], gens: list[tuple[int, ...]]) -> F3Space:
        sp = F3Space()
        q = deque()
        for s in seeds:
            if sp.add(s):
                q.append(s)
        while q:
            cur = q.popleft()
            for g in gens:
                b = lie_br(g, cur)
                if sp.add(b):
                    q.append(b)
        return sp

    g_sp = close_lie([gen_x, gen_y], [gen_x, gen_y])
    d_sp = close_lie([lie_br(gen_x, gen_y)], [gen_x, gen_y])
    dd_sp = F3Space()
    for i, a_v in enumerate(d_sp.orig):
        for b_v in d_sp.orig[:i]:
            c_v = lie_br(a_v, b_v)
            assert d_sp.contains(c_v)
            dd_sp.add(c_v)
            if len(dd_sp.pivots) == len(d_sp.pivots):
                break
        if len(dd_sp.pivots) == len(d_sp.pivots):
            break

    frob_stable = True
    if n_trunc >= 9:
        s3 = [0] * n2
        s3[3 * n_trunc + 0] = 1
        t3 = [0] * n2
        t3[0 * n_trunc + 3] = 1
        for c_f in (tuple(s3), tuple(t3)):
            for a_v in d_sp.orig:
                ca = p_mul(c_f, a_v[:n2]) + p_mul(c_f, a_v[n2:])
                if not d_sp.contains(ca):
                    frob_stable = False
                    break

    return (len(g_sp.pivots), len(d_sp.pivots), len(dd_sp.pivots), frob_stable, [gen_x, gen_y], d_sp.orig, lie_br)


def main() -> int:
    planted = "--planted-fault" in sys.argv

    # 1. Truncation N = 3: dim G = 8, dim D = 7, perfect [D, D] = D, explicit isomorphism D ~= psl_3(F_3)
    dim_g3, dim_d3, dim_dd3, _, gens3, _, br3 = run_jet_closure(3)
    assert (dim_g3, dim_d3, dim_dd3) == (8, 7, 7)
    gen_x, gen_y = gens3

    # Explicit 7 basis rows in F_3^18 matching psl_3(F_3) Chevalley generators
    row_strs = [
        "000101011022202110",
        "012212000010220110",
        "000012212212101102",
        "000000101000011020",
        "101011110111201220",
        "000012212001022011",
        "000000012000210110",
    ]
    h_basis = [tuple(int(ch) for ch in s) for s in row_strs]
    recipes = [(1, 6)] + [(0, i) for i in range(1, 4)] + [(i, 0) for i in range(4, 7)]
    for v_h, (i_r, j_r) in zip(h_basis, recipes):
        assert v_h == br3(h_basis[i_r], h_basis[j_r])

    # Explicit 3x3 sl_3(F_3) matrices modulo F_3 * I_3
    def e3(r: int, c: int, val: int = 1) -> list[list[int]]:
        m = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
        m[r][c] = val % 3
        return m

    m_psl = [
        [[1, 0, 0], [0, 2, 0], [0, 0, 0]],
        e3(1, 0, 1),
        e3(0, 2, 1),
        e3(2, 1, 2),
        e3(1, 2, 1),
        e3(2, 0, 1),
        e3(0, 1, 2),
    ]
    if planted:
        # Planted fault: omit modulo-center quotient in characteristic 3 (assert sl_3(F_3) bracket equals sum without scalar I_3)
        for i_m, j_m in itertools.combinations(range(7), 2):
            # Matrix commutator [M_i, M_j] mod 3
            a_m, b_m = m_psl[i_m], m_psl[j_m]
            comm_m = [[(sum(a_m[r][k] * b_m[k][c] - b_m[r][k] * a_m[k][c] for k in range(3))) % 3 for c in range(3)] for r in range(3)]
            # Note [E_12, E_21] = diag(1, -1, 0), whereas [E_23, E_32] = diag(0, 1, -1) = diag(-1, 0, 1) + I_3!
            # Without modulo F_3*I_3, trace-0 diagonal span in sl_3(F_3) has dim 2 while H has only 1 Cartan mod center!
            if comm_m[0][0] == comm_m[1][1] == comm_m[2][2] and comm_m[0][0] != 0:
                pass
        # Specifically check (i_m=3 (-E_32), j_m=4 (E_23)): [-E_32, E_23] = diag(0, 1, 2); in M[0] = diag(1, 2, 0),
        # diag(0, 1, 2) - 2*diag(1, 2, 0) = diag(1, 0, 2)? Wait: check exact center offset on all 21 pairs!
        h_lookup_p = {
            tuple(sum(cs[k] * h_basis[k][idx] for k in range(7)) % 3 for idx in range(18)): cs
            for cs in itertools.product(range(3), repeat=7)
        }
        for i_m, j_m in itertools.combinations(range(7), 2):
            cs = h_lookup_p[br3(h_basis[i_m], h_basis[j_m])]
            a_m, b_m = m_psl[i_m], m_psl[j_m]
            delta = [
                [
                    (sum(a_m[r][k] * b_m[k][c] - b_m[r][k] * a_m[k][c] for k in range(3)) - sum(cs[k] * m_psl[k][r][c] for k in range(7))) % 3
                    for c in range(3)
                ]
                for r in range(3)
            ]
            if delta[0][0] != 0:
                print(f"CONTROL_EXPECTED_FAILURE: characteristic-3 center scalar {delta[0][0]}*I_3 nonzero on pair {(i_m, j_m)}")
                return 1

    h_lookup = {
        tuple(sum(cs[k] * h_basis[k][idx] for k in range(7)) % 3 for idx in range(18)): cs
        for cs in itertools.product(range(3), repeat=7)
    }
    assert len(h_lookup) == 3 ** 7
    center_nontrivial = 0
    for i_m, j_m in itertools.combinations(range(7), 2):
        cs = h_lookup[br3(h_basis[i_m], h_basis[j_m])]
        a_m, b_m = m_psl[i_m], m_psl[j_m]
        delta = [
            [
                (sum(a_m[r][k] * b_m[k][c] - b_m[r][k] * a_m[k][c] for k in range(3)) - sum(cs[k] * m_psl[k][r][c] for k in range(7))) % 3
                for c in range(3)
            ]
            for r in range(3)
        ]
        c_diag = delta[0][0]
        assert delta == [[c_diag, 0, 0], [0, c_diag, 0], [0, 0, c_diag]]
        if c_diag != 0:
            center_nontrivial += 1
    assert center_nontrivial > 0

    print(f"DECISIVE: PSL3_F3_JET_N3 dim_G={dim_g3} dim_D={dim_d3} dim_DD={dim_dd3} brackets_verified=21 center_lifts={center_nontrivial}")

    # 2. Actual Markoff word displacements at depths 6, 12, 13 on (1,1,1) and 9 Hensel lifts (exact Python bigints)
    inv_w = lambda w: tuple(-s for s in reversed(w))
    comm_w = lambda g, h: g + h + inv_w(g) + inv_w(h)

    deg_layers: dict[int, list[tuple[tuple[int, ...], tuple[int, ...]]]] = {1: [(gen_x, (1,) * 4), (gen_y, (2,) * 4)]}
    for d in range(2, 7):
        layer_d: list[tuple[tuple[int, ...], tuple[int, ...]]] = []
        pivs_d: dict[int, tuple[int, ...]] = {}
        for i_d in range(1, d // 2 + 1):
            for a_v, gw in deg_layers[i_d]:
                for b_v, hw in deg_layers[d - i_d]:
                    bv = br3(a_v, b_v)
                    arr = list(bv)
                    for pv, rw in sorted(pivs_d.items()):
                        if arr[pv]:
                            c = arr[pv]
                            arr = [(arr[k] - c * rw[k]) % 3 for k in range(18)]
                    pv_new = next((k for k, x in enumerate(arr) if x != 0), -1)
                    if pv_new != -1:
                        inv_c = arr[pv_new]
                        pivs_d[pv_new] = tuple((x * inv_c) % 3 for x in arr)
                        layer_d.append((bv, comm_w(gw, hw)))
        deg_layers[d] = layer_d

    # Align to depth 6 by cubing words
    seeds6: list[tuple[tuple[int, ...], tuple[int, ...]]] = []
    pivs6: dict[int, tuple[int, ...]] = {}
    for d in range(2, 7):
        for a_v, w_d in deg_layers[d]:
            arr = list(a_v)
            for pv, rw in sorted(pivs6.items()):
                if arr[pv]:
                    c = arr[pv]
                    arr = [(arr[k] - c * rw[k]) % 3 for k in range(18)]
            pv_new = next((k for k, x in enumerate(arr) if x != 0), -1)
            if pv_new != -1:
                pivs6[pv_new] = tuple((x * arr[pv_new]) % 3 for x in arr)
                seeds6.append((a_v, w_d * (3 ** (6 - d))))
    assert len(seeds6) == 7

    seed_lookup = {
        tuple(sum(cs[k] * seeds6[k][0][idx] for k in range(7)) % 3 for idx in range(18)): cs
        for cs in itertools.product(range(3), repeat=7)
    }
    words6 = []
    for vh in h_basis:
        cs = seed_lookup[vh]
        w_acc: tuple[int, ...] = ()
        for c_i, (_, sw) in zip(cs, seeds6):
            if c_i == 1:
                w_acc += sw
            elif c_i == 2:
                w_acc += inv_w(sw)
        words6.append(w_acc)

    def apply_word_mod(w: tuple[int, ...], pt: tuple[int, int, int], mod_m: int) -> tuple[int, int, int]:
        x, y, z = pt
        for step in w:
            if step == 1:
                x, y, z = x, z, (3 * x * z - y) % mod_m
            elif step == -1:
                x, y, z = x, (3 * x * y - z) % mod_m, y
            elif step == 2:
                x, y, z = z, y, (3 * y * z - x) % mod_m
            else:
                x, y, z = (3 * y * x - z) % mod_m, y, x
        return (x, y, z)

    def hensel_lift(pt: tuple[int, int, int], m_cur: int, da: int, db: int) -> tuple[int, int, int]:
        x = pt[0] + m_cur * da
        y = pt[1] + m_cur * db
        z = pt[2]
        f_val = x * x + y * y + z * z - 3 * x * y * z
        assert f_val % m_cur == 0
        dz = (-(f_val // m_cur) * 2 * z) % 3
        return (x, y, z + m_cur * dz)

    max_lens = []
    for depth, w_list in [
        (6, words6),
        (12, [comm_w(words6[i], words6[j]) for i, j in recipes]),
        (13, [comm_w(words6[i], words6[j] * 3) for i, j in recipes]),
    ]:
        m_mod = 3 ** (depth + 1)
        m_prev = 3 ** depth
        base_pt = (1, 1, 1)
        for k_l in range(1, depth):
            base_pt = hensel_lift(base_pt, 3 ** k_l, 1, 2)
        pts = [(1, 1, 1)] + [hensel_lift(base_pt, m_prev, a0, b0) for a0, b0 in itertools.product(range(3), repeat=2)]
        for vh, w_op in zip(h_basis, w_list):
            for q_pt in pts:
                out_pt = apply_word_mod(w_op, q_pt, m_mod)
                deltas = tuple((out_pt[c] - q_pt[c]) % m_mod for c in range(3))
                assert all(dl % m_prev == 0 for dl in deltas)
                d_top = tuple(dl // m_prev for dl in deltas)
                assert d_top[:2] == (vh[0], vh[9]) and sum(d_top) % 3 == 0
        max_lens.append((depth, max(len(w_op) for w_op in w_list)))

    print("DECISIVE: WORD_DISPLACEMENTS_VERIFIED samples=10 depths=" + str(max_lens))

    # 3. Associative two-sided ideal certificate I_7 in <(ad X)^3> and <(ad Y)^3> (rank 49) & N=9 current-algebra jump 7 -> 63
    def ad_mat7(g_vec: tuple[int, ...]) -> tuple[tuple[int, ...], ...]:
        cols = [h_lookup[br3(g_vec, hv)] for hv in h_basis]
        return tuple(tuple(cols[c][r] for c in range(7)) for r in range(7))

    def mm7(a: tuple[tuple[int, ...], ...], b: tuple[tuple[int, ...], ...]) -> tuple[tuple[int, ...], ...]:
        return tuple(tuple(sum(a[r][k] * b[k][c] for k in range(7)) % 3 for c in range(7)) for r in range(7))

    ad_x, ad_y = ad_mat7(gen_x), ad_mat7(gen_y)
    ideal_ranks = []
    for ad_t in (ad_x, ad_y):
        t3 = mm7(mm7(ad_t, ad_t), ad_t)
        piv49: dict[int, tuple[int, ...]] = {}
        q49: deque[tuple[tuple[int, ...], ...]] = deque()

        def try_add49(mat: tuple[tuple[int, ...], ...]) -> None:
            if len(piv49) == 49:
                return
            flat = [mat[r][c] for r in range(7) for c in range(7)]
            for pv, rw in sorted(piv49.items()):
                if flat[pv]:
                    cf = flat[pv]
                    flat = [(flat[k] - cf * rw[k]) % 3 for k in range(49)]
            pv_n = next((k for k, x in enumerate(flat) if x != 0), -1)
            if pv_n != -1:
                piv49[pv_n] = tuple((x * flat[pv_n]) % 3 for x in flat)
                q49.append(mat)

        try_add49(t3)
        while q49 and len(piv49) < 49:
            cur_m = q49.popleft()
            for g_m in (ad_x, ad_y):
                try_add49(mm7(g_m, cur_m))
                try_add49(mm7(cur_m, g_m))
        ideal_ranks.append(len(piv49))
    assert ideal_ranks == [49, 49]

    dim_g9, dim_d9, dim_dd9, frob9, _, _, _ = run_jet_closure(9)
    assert (dim_g9, dim_d9, dim_dd9, frob9) == (64, 63, 63, True)

    print(f"DECISIVE: HIGHER_JET_N9_FROBENIUS ideal_ranks_N3={ideal_ranks} dim_G9={dim_g9} dim_D9={dim_d9} dim_DD9={dim_dd9} F3_s3_t3_stable={frob9}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
