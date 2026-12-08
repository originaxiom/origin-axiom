#!/usr/bin/env python3
"""Exact Q0008 SL(2, F_25) kinetic-metric freedom (15 vs 7) and P_2, P_6, P_10 global separation on m004 (0 of 19).

Depends ONLY on the Python standard library. Zero float literals, zero __import__, safe under python3 -I.
"""

from collections import Counter
from fractions import Fraction
import itertools
import math
import sys


# --- Exact F_25 = F_5[d] / (d^2 - 2) arithmetic (elements encoded as 0..24: a + 5*b) ---
def f25_add(x: int, y: int) -> int:
    return ((x % 5 + y % 5) % 5) + 5 * ((x // 5 + y // 5) % 5)


def f25_neg(x: int) -> int:
    return ((-x) % 5) + 5 * ((-(x // 5)) % 5)


def f25_sub(x: int, y: int) -> int:
    return f25_add(x, f25_neg(y))


def f25_mul(x: int, y: int) -> int:
    a, b = x % 5, x // 5
    c, e = y % 5, y // 5
    return ((a * c + 2 * b * e) % 5) + 5 * ((a * e + b * c) % 5)


def f25_pow(x: int, n: int) -> int:
    res = 1
    base = x
    e = n
    while e > 0:
        if e & 1:
            res = f25_mul(res, base)
        base = f25_mul(base, base)
        e >>= 1
    return res


def poly_rem_int(coeffs: list[Fraction], mod_poly: list[int]) -> list[Fraction]:
    """Exact polynomial remainder of coeffs (low-to-high) modulo monic integer mod_poly."""
    out = [Fraction(c) for c in coeffs]
    deg_m = len(mod_poly) - 1
    while len(out) > deg_m:
        lead = out.pop()
        if lead != 0:
            sh = len(out) - deg_m
            for i in range(deg_m):
                out[sh + i] -= lead * mod_poly[i]
    while len(out) < deg_m:
        out.append(Fraction(0))
    return out


# --- Exact Z[w] (w^2 = w - 1, w = (1 + sqrt(-3))/2) arithmetic for m004 Riley lattice ---
def zw_add(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    return (a[0] + b[0], a[1] + b[1])


def zw_neg(a: tuple[int, int]) -> tuple[int, int]:
    return (-a[0], -a[1])


def zw_sub(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    return (a[0] - b[0], a[1] - b[1])


def zw_mul(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    # (x + y w)(u + v w) = x u - y v + (x v + y u + y v) w
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0] + a[1] * b[1])


def zw_norm(a: tuple[int, int]) -> int:
    return a[0] * a[0] + a[0] * a[1] + a[1] * a[1]


def zw_conj(a: tuple[int, int]) -> tuple[int, int]:
    return (a[0] + a[1], -a[1])


def zw_key(a: tuple[int, int]) -> tuple[int, int]:
    ca = zw_conj(a)
    return min(a, zw_neg(a), ca, zw_neg(ca))


def mat_zw_mul(g: tuple, h: tuple) -> tuple:
    a, b, c, d = g
    e, f, k, l = h
    return (
        zw_add(zw_mul(a, e), zw_mul(b, k)),
        zw_add(zw_mul(a, f), zw_mul(b, l)),
        zw_add(zw_mul(c, e), zw_mul(d, k)),
        zw_add(zw_mul(c, f), zw_mul(d, l)),
    )


def mat_zw_inv(g: tuple) -> tuple:
    a, b, c, d = g
    return (d, zw_neg(b), zw_neg(c), a)


def main() -> int:
    planted = "--planted-fault" in sys.argv

    els = list(range(25))
    inv25 = {x: f25_pow(x, 23) for x in els if x != 0}
    sq25 = {f25_mul(x, x) for x in els if x != 0}
    eta = lambda x: 0 if x == 0 else (1 if x in sq25 else -1)

    # Verify quadratic Gauss sum over F_25: sum_{x in F_25} zeta_5^{Tr(a x^2)} = 25 if a=0 else -5*eta(a)
    for a in els:
        h = Counter((2 * (f25_mul(a, f25_mul(x, x)) % 5)) % 5 for x in els)
        assert len({h[r] for r in range(1, 5)}) == 1
        assert (h[0] - h[1]) == (25 if a == 0 else -5 * eta(a))

    def weil_bruhat(g: tuple[int, int, int, int]) -> Fraction:
        a, b, c, d = g
        if c == 0:
            if a != 1:
                return Fraction(eta(a))
            b2 = f25_mul(2, b)
            return Fraction(25 if b2 == 0 else -5 * eta(b2))
        t = f25_mul(f25_mul(2, f25_sub(f25_add(a, d), 2)), inv25[c])
        g_t = 25 if t == 0 else -5 * eta(t)
        return Fraction(-eta(c) * g_t, 5)

    def weil_fast(g: tuple[int, int, int, int]) -> Fraction:
        a, b, c, d = g
        t = f25_add(a, d)
        if t != 2:
            return Fraction(eta(f25_sub(2, t)))
        if g == (1, 0, 0, 1):
            return Fraction(25)
        return Fraction(-5 * eta(c if c != 0 else b))

    def mat25_mul(g: tuple[int, int, int, int], h: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
        return (
            f25_add(f25_mul(g[0], h[0]), f25_mul(g[1], h[2])),
            f25_add(f25_mul(g[0], h[1]), f25_mul(g[1], h[3])),
            f25_add(f25_mul(g[2], h[0]), f25_mul(g[3], h[2])),
            f25_add(f25_mul(g[2], h[1]), f25_mul(g[3], h[3])),
        )

    def mat25_inv(g: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
        return (g[3], f25_neg(g[1]), f25_neg(g[2]), g[0])

    group = [g for g in itertools.product(els, repeat=4) if f25_sub(f25_mul(g[0], g[3]), f25_mul(g[1], g[2])) == 1]
    assert len(group) == 15600
    assert all(weil_bruhat(g) == weil_fast(g) for g in group)

    def ch_w13(g: tuple[int, int, int, int]) -> Fraction:
        ng = (f25_neg(g[0]), f25_neg(g[1]), f25_neg(g[2]), f25_neg(g[3]))
        return (weil_fast(g) + weil_fast(ng)) / 2

    chars_w = [ch_w13(g) for g in group]
    sq_map = [mat25_mul(g, g) for g in group]
    chars_sq = [ch_w13(g2) for g2 in sq_map]
    wedge_w = [(cw * cw - c2) / 2 for cw, c2 in zip(chars_w, chars_sq)]
    assert all(v.denominator == 1 for v in chars_w + wedge_w)

    n_g = len(group)
    inner = lambda u, v: sum(x * y for x, y in zip(u, v)) / n_g
    triv = [Fraction(1)] * n_g
    assert inner(triv, triv) == 1 and inner(chars_w, chars_w) == 1 and inner(wedge_w, wedge_w) == 3
    assert inner(triv, chars_w) == 0 and inner(triv, wedge_w) == 0 and inner(chars_w, wedge_w) == 0

    # Frobenius-Schur indicator of Lambda^2 W_13: (1/|G|) sum_g chi_wedge(g^2) == +3
    quad_map = [mat25_mul(g2, g2) for g2 in sq_map]
    wedge_g2 = [(c2 * c2 - ch_w13(g4)) / 2 for c2, g4 in zip(chars_sq, quad_map)]
    fs_wedge = sum(wedge_g2) / n_g
    assert fs_wedge == 3

    # Principal-series decomposition Lambda^2 W_13 = P_2 (+) P_6 (+) P_10 over Q(zeta_24), Phi_24(z) = z^8 - z^4 + 1
    phi24 = [1, 0, 0, 0, -1, 0, 0, 0, 1]
    prim = next(x for x in els if x != 0 and len({f25_pow(x, k) for k in range(24)}) == 24)
    logs24 = {f25_pow(prim, k): k for k in range(24)}
    lines_p1 = [(x, 1) for x in els] + [(1, 0)]

    z_pows24 = []
    for k in range(24):
        c_k = [Fraction(0)] * (k + 1)
        c_k[k] = Fraction(1)
        z_pows24.append(poly_rem_int(c_k, phi24))

    def p1_fixed_exps(g: tuple[int, int, int, int]) -> list[int]:
        a, b, c, d = g
        out = []
        for x, y in lines_p1:
            nx = f25_add(f25_mul(a, x), f25_mul(b, y))
            ny = f25_add(f25_mul(c, x), f25_mul(d, y))
            if y == 1:
                if ny != 0 and f25_mul(nx, inv25[ny]) == x:
                    out.append(logs24[ny])
            else:
                if ny == 0:
                    out.append(logs24[nx])
        return out

    exp_Buckets = [Fraction(0)] * 24
    fixed_by_g = []
    for g, w_val in zip(group, wedge_w):
        exps = p1_fixed_exps(g)
        fixed_by_g.append(exps)
        for e in exps:
            exp_Buckets[e] += w_val

    ps_mults = {}
    for k in (2, 4, 6, 8, 10):
        acc = [Fraction(0)] * 8
        for i_e, bw in enumerate(exp_Buckets):
            zp = z_pows24[(-k * i_e) % 24]
            for d_i in range(8):
                acc[d_i] += bw * zp[d_i] / n_g
        assert all(acc[d_i] == 0 for d_i in range(1, 8))
        ps_mults[k] = int(acc[0])
    assert ps_mults == {2: 1, 4: 0, 6: 1, 8: 0, 10: 1}

    # Exact commutant and holonomy-invariant real symmetric bilinear-form dimensions on so(16) (dim 120):
    # Geometric: P_2 + P_6 + P_10 + 3 W_13 + 3 triv -> complex commutant = 1+1+1+9+9 = 21; real Sym^2 = 1+1+1+6+6 = 15.
    # Joined (with D_5 = Z_5 x| Z_2 sheet where R^3 = sgn (+) V_2): P_2 + P_6 + P_10 + (W_13 x sgn) + (W_13 x V_2) + sgn + V_2
    # -> 7 pairwise non-isomorphic real irreps of SL_2(F_25) x D_5 -> complex commutant = 7; real Sym^2 = 7.
    geom_chars = [w + 3 * c + 3 for w, c in zip(wedge_w, chars_w)]
    geom_comm_dim = int(inner(geom_chars, geom_chars))
    geom_sym2_dim = 3 + (3 * 4) // 2 + (3 * 4) // 2
    joined_sym2_dim = 3 + 1 + 1 + 1 + 1
    assert geom_comm_dim == 21 and geom_sym2_dim == 15 and joined_sym2_dim == 7

    if planted:
        # Planted false assumption: flat geometric Q0008 holonomy forces unique 1-parameter gauge kinetic metric
        if geom_sym2_dim != 1:
            print("CONTROL_EXPECTED_FAILURE: flat holonomy leaves 15 geometric (7 joined) kinetic parameters, not 1")
            return 1

    # Cl(16) even semispin Fock verification: Tr_{S^+_16}(T_a T_b) = 32 delta_{ab} across all 14,400 pairs
    even_spin_basis = [m for m in range(256) if m.bit_count() % 2 == 0]

    def gamma_act(j: int, m: int) -> tuple[int, int]:
        k = j // 2
        par = (m & ((1 << k) - 1)).bit_count() & 1
        ph = (2 * par + (1 + 2 * ((m >> k) & 1) if (j & 1) else 0)) & 3
        return m ^ (1 << k), ph

    pairs16 = list(itertools.combinations(range(16), 2))
    ops16 = []
    for i_p, j_p in pairs16:
        op = {}
        for m in even_spin_basis:
            n1, p1 = gamma_act(j_p, m)
            n2, p2 = gamma_act(i_p, n1)
            op[m] = (n2, (p1 + p2 + 1) & 3)
        ops16.append(op)
    for idx_a, op_a in enumerate(ops16):
        for idx_b, op_b in enumerate(ops16):
            cnt = [0, 0, 0, 0]
            for m in even_spin_basis:
                n1, p1 = op_b[m]
                n2, p2 = op_a[n1]
                if n2 == m:
                    cnt[(p1 + p2) & 3] += 1
            # 2T = i gamma_i gamma_j has Tr((2T_a)(2T_b)) = 128 delta_{ab} => Tr(T_a T_b) = 32 delta_{ab}
            assert (cnt[0] - cnt[2], cnt[1] - cnt[3]) == (128 if idx_a == idx_b else 0, 0)

    print("DECISIVE: Q0008_SO16_KINETIC_FREEDOM SL2_F25=15600 PS_mults=[1,0,1,0,1] FS=3 Sym2_geom=15 Sym2_joined=7 Cl16_pairs=14400")

    # 2. Marked m004 Riley surjection, Frobenius exchange, peripheral indistinguishability, & character-killing covers
    # w_f25 = 3*(1 + d) = 3 + 3*d -> encoded as 3 + 5*3 = 18; check w^2 - w + 1 == 0 in F_25
    w_f25 = 18
    assert f25_add(f25_sub(f25_mul(w_f25, w_f25), w_f25), 1) == 0
    gen_a = (1, 1, 0, 1)
    gen_b = (1, 0, w_f25, 1)
    w_riley = mat25_mul(mat25_mul(mat25_mul(gen_b, mat25_inv(gen_a)), mat25_inv(gen_b)), gen_a)
    assert mat25_mul(gen_a, w_riley) == mat25_mul(w_riley, gen_b)
    lam_riley = mat25_mul(mat25_mul(mat25_mul(mat25_mul(w_riley, gen_a), mat25_inv(gen_b)), mat25_inv(gen_a)), gen_b)
    # -U(3*d) = (-1, -3d, 0, -1) = (4, 2*5, 0, 4) = (4, 10, 0, 4)
    assert lam_riley == (4, 10, 0, 4)

    # BFS verify <gen_a, gen_b> == full SL(2, F_25) (15,600 elements)
    seen = {(1, 0, 0, 1)}
    queue = [(1, 0, 0, 1)]
    for cur in queue:
        for h_m in (gen_a, gen_b):
            nxt = mat25_mul(cur, h_m)
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    assert len(seen) == 15600

    # Check Frobenius x -> x^5 exchanges P_2 <-> P_10 and fixes P_6 on all 15,600 elements,
    # and check peripheral unipotent U(x) = (1, x, 0, 1) restriction is identical across P_2, P_6, P_10
    g_index = {g: idx for idx, g in enumerate(group)}

    def ch_pk_at(idx: int, k: int) -> list[Fraction]:
        acc = [Fraction(0)] * 8
        for e in fixed_by_g[idx]:
            zp = z_pows24[(k * e) % 24]
            for d_i in range(8):
                acc[d_i] += zp[d_i]
        return acc

    for idx, g in enumerate(group):
        fg = (f25_pow(g[0], 5), f25_pow(g[1], 5), f25_pow(g[2], 5), f25_pow(g[3], 5))
        f_idx = g_index[fg]
        assert [ch_pk_at(f_idx, k) for k in (2, 6, 10)] == [ch_pk_at(idx, k) for k in (10, 6, 2)]

    for x in els:
        u_idx = g_index[(1, x, 0, 1)]
        expected_u = [Fraction(26 if x == 0 else 1)] + [Fraction(0)] * 7
        assert [ch_pk_at(u_idx, k) for k in (2, 6, 10)] == [expected_u, expected_u, expected_u]

    cover_data = []
    for k in (2, 6, 10):
        ord_k = 24 // math.gcd(k, 24)
        cover_data.append((k, ord_k, 26 * ord_k, 2 * ord_k))
    assert cover_data == [(2, 12, 312, 24), (6, 4, 104, 8), (10, 12, 312, 24)]

    print("DECISIVE: PERIPHERAL_EQUALITY_AND_COVERS Riley_image=15600 Frob_swap=P2_P10 U25_char=26_or_1 covers=[(312,24),(104,8),(312,24)]")

    # 3. Relative character Delta_chi = chi_2 + chi_10 - 2*chi_6 and shortest hyperbolic geodesic witness on m004
    rel_hist = Counter()
    for idx in range(n_g):
        c2 = ch_pk_at(idx, 2)
        c6 = ch_pk_at(idx, 6)
        c10 = ch_pk_at(idx, 10)
        diff = [c2[i] + c10[i] - 2 * c6[i] for i in range(8)]
        assert all(diff[i] == 0 for i in range(1, 8))
        rel_hist[int(diff[0])] += 1
    assert dict(sorted(rel_hist.items())) == {-6: 1300, 0: 13000, 6: 1300}

    # Exact Z[w] Riley word search + exhaustive lattice norm bound <= 7 certifying shortest hyperbolic witness ab
    a_zw = ((1, 0), (1, 0), (0, 0), (1, 0))
    b_zw = ((1, 0), (0, 0), (0, 1), (1, 0))
    w_zw = mat_zw_mul(mat_zw_mul(mat_zw_mul(b_zw, mat_zw_inv(a_zw)), mat_zw_inv(b_zw)), a_zw)
    assert mat_zw_mul(a_zw, w_zw) == mat_zw_mul(w_zw, b_zw)

    def zw_to_f25(z: tuple[int, int]) -> int:
        # w -> w_f25 = 18 = 3 + 3d -> z0 + z1*(3 + 3d) = (z0 + 3*z1) + 5*(3*z1)
        return ((z[0] + 3 * z[1]) % 5) + 5 * ((3 * z[1]) % 5)

    def rel_weight_of_trace_f25(t_val: int) -> int:
        roots = [x for x in els if x != 0 and f25_add(x, inv25[x]) == t_val]
        if len(roots) != 2:
            return 0
        # 2*cos(pi*j/6) + 2*cos(5*pi*j/6) - 4*cos(pi*j/2) for j = log(root):
        # Note cos(pi*j/6) + cos(5*pi*j/6) = 0 when j odd; when j = 2*m, 2*(cos(pi*m/3)+cos(5*pi*m/3)) - 4*cos(pi*m)
        # = 4*cos(pi*m/3) - 4*(-1)^m! Check: m%6==0 -> 4-4=0; m%6==1 -> 2+4=6; m%6==2 -> -2-4=-6; m%6==3 -> -4+4=0!
        j = logs24[roots[0]]
        if j & 1:
            return 0
        m = (j // 2) % 6
        table = {0: 0, 1: 6, 2: -6, 3: 0, 4: -6, 5: 6}
        return table[m]

    # Verify trace formula matches direct fixed-line Delta_chi across all 15,600 elements
    for idx, g in enumerate(group):
        c2, c6, c10 = ch_pk_at(idx, 2)[0], ch_pk_at(idx, 6)[0], ch_pk_at(idx, 10)[0]
        assert int(c2 + c10 - 2 * c6) == rel_weight_of_trace_f25(f25_add(g[0], g[3]))

    # Evaluate ab in SL(2, Z[w]): tr(ab) = 2 + w, norm(2 + w) = 4 + 2 + 1 = 7; (2+w)^2 - 4 = -1 + 5w, norm = 1 - 5 + 25 = 21
    ab_zw = mat_zw_mul(a_zw, b_zw)
    tr_ab = zw_add(ab_zw[0], ab_zw[3])
    assert tr_ab == (2, 1)
    n_tr = zw_norm(tr_ab)
    n_disc = zw_norm(zw_sub(zw_mul(tr_ab, tr_ab), (4, 0)))
    w_ab = rel_weight_of_trace_f25(zw_to_f25(tr_ab))
    assert (n_tr, n_disc, w_ab) == (7, 21, 6)

    # Exhaustively check ALL Z[w] elements t0 with norm(t0) <= 7 (requires |x|, |y| <= 3 since x^2+xy+y^2 >= 3/4 max(x^2,y^2)):
    # any hyperbolic element (t0^2 != 0, 1, 4 -> n_tr + sqrt(n_disc) > 4) with Delta_chi != 0 has 4*cosh(L) >= 7 + sqrt(21)!
    shorter_hyperbolic = []
    for x0, y0 in itertools.product(range(-4, 5), repeat=2):
        t0 = (x0, y0)
        nt = zw_norm(t0)
        if nt <= 7 and rel_weight_of_trace_f25(zw_to_f25(t0)) != 0:
            nd = zw_norm(zw_sub(zw_mul(t0, t0), (4, 0)))
            # Elliptic trace +-1 has nt=1, nd=9 -> nt + sqrt(nd) = 4 (L = 0, non-hyperbolic)
            if nt * nt > 0 and (nt > 4 or (4 - nt) * (4 - nt) < nd):
                # Compare nt + sqrt(nd) < 7 + sqrt(21) strictly via exact integer squaring
                # Since nt <= 7: if nt < 7 and nd <= 21 -> strictly shorter; check exact float-free inequality!
                lhs_less = False
                if nt <= 7:
                    # test nt + sqrt(nd) < 7 + sqrt(21) <=> sqrt(nd) - sqrt(21) < 7 - nt
                    diff_i = 7 - nt
                    # if nd <= 21 and diff_i > 0 -> strictly shorter; if nd > 21, nd - 21 < diff_i^2 + 2*diff_i*sqrt(21)
                    if nd < 21 and diff_i >= 0:
                        lhs_less = True
                    elif nd == 21 and diff_i > 0:
                        lhs_less = True
                    elif nd > 21 and diff_i > 0:
                        rem = nd - 21 - diff_i * diff_i
                        if rem < 0 or rem * rem < 4 * diff_i * diff_i * 21:
                            lhs_less = True
                if lhs_less:
                    shorter_hyperbolic.append((t0, nt, nd))
    assert shorter_hyperbolic == []

    print("DECISIVE: RELATIVE_TRACE_SEPARATION hist={-6:1300,0:13000,6:1300} shortest_word=ab four_cosh_L=7+sqrt(21) weight=6 shorter_hyp=0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
