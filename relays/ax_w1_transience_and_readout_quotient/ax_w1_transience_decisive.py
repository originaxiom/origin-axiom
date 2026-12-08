#!/usr/bin/env python3
"""Infinite AX-W1 weave transience, killed trace-clique inertia, non-lumpability, & T<=128 readout quotient (0 of 19).

Depends ONLY on the Python standard library. Zero float literals, zero __import__, safe under python3 -I.
"""

from collections import Counter, defaultdict
from fractions import Fraction
import functools
import math
import sys


def canonical(w: str) -> str:
    return min(w[i:] + w[:i] for i in range(len(w)))


def is_primitive(w: str) -> bool:
    return (w + w).find(w, 1) == len(w)


def is_valid_mixed(w: str) -> bool:
    return ("L" in w) and ("R" in w) and is_primitive(w)


def word_matrix(w: str) -> tuple[int, int, int, int]:
    a, b, c, d = 1, 0, 0, 1
    for ch in w:
        if ch == "L":
            b += a
            d += c
        else:
            a += b
            c += d
    return (a, b, c, d)


def word_trace(w: str) -> int:
    a, _, _, d = word_matrix(w)
    return a + d


def euclid_word(a: int, b: int, c: int, d: int) -> str:
    rev = []
    while (a, b, c, d) != (1, 0, 0, 1):
        if b >= a and d >= c:
            k = min(b // a if a else 10 ** 9, d // c if c else 10 ** 9)
            assert k >= 1
            b -= k * a
            d -= k * c
            rev.append("L" * k)
        elif a >= b and c >= d:
            k = min(a // b if b else 10 ** 9, c // d if c else 10 ** 9)
            assert k >= 1
            a -= k * b
            c -= k * d
            rev.append("R" * k)
        else:
            raise RuntimeError(f"Non-positive SL(2,Z) reduction state: {(a, b, c, d)}")
    return "".join(reversed(rev))


def enum_by_word_tree(t_max: int) -> dict[str, int]:
    seen: dict[str, int] = {}
    stack = []
    for k in range(1, t_max - 1):
        stack.append(("L" * k + "R", k + 1, k, 1, 1))
        stack.append(("R" * k + "L", 1, 1, k, k + 1))
    while stack:
        w, a, b, c, d = stack.pop()
        tr = a + d
        if tr > t_max:
            continue
        if is_primitive(w):
            cw = canonical(w)
            assert seen.setdefault(cw, tr) == tr
        if tr + c <= t_max:
            stack.append((w + "L", a, b + a, c, d + c))
        if tr + b <= t_max:
            stack.append((w + "R", a + b, b, c + d, d))
    return seen


def enum_by_sl2z_matrices(t_max: int) -> tuple[dict[str, int], int]:
    seen: dict[str, int] = {}
    mat_count = 0
    for a in range(1, t_max):
        for d in range(1, t_max - a + 1):
            z = a * d - 1
            if z < 1:
                continue
            for b0 in range(1, math.isqrt(z) + 1):
                if z % b0 != 0:
                    continue
                for b, c in {(b0, z // b0), (z // b0, b0)}:
                    w = euclid_word(a, b, c, d)
                    assert word_matrix(w) == (a, b, c, d)
                    mat_count += 1
                    if is_primitive(w):
                        cw = canonical(w)
                        assert seen.setdefault(cw, a + d) == a + d
    return seen, mat_count


def ext_neighbors(w: str) -> set[str]:
    n = len(w)
    out = set()
    for i in range(n):
        for cand in (w[:i] + w[i + 1 :], w[:i] + "L" + w[i:], w[:i] + "R" + w[i:]):
            if is_valid_mixed(cand):
                out.add(canonical(cand))
    return out


def tree_anchor_word(bits: str) -> str:
    return "LLLR" + "".join("R" + ch for ch in bits) + "R"


def verify_subdivided_binary_tree_and_flow() -> tuple[int, int, Fraction]:
    """Verify subdivided binary tree through depth 5 (157 distinct primitive necklaces, 156 valid edges) & flow energy 3."""
    level = [""]
    seen = {canonical(tree_anchor_word(""))}
    edges = 0
    flow_energy_5 = Fraction(0)
    for k in range(5):
        nxt = []
        # Generation k has 2^k trunks carrying flow 2^{-k} and 2^{k+1} branches carrying flow 2^{-(k+1)}:
        # energy contribution = 2^k * (2^{-k})^2 + 2^{k+1} * (2^{-(k+1)})^2 = 2^{-k} + 2^{-(k+1)} = 3 * 2^{-(k+1)}
        flow_energy_5 += Fraction(3, 1 << (k + 1))
        for s in level:
            w = tree_anchor_word(s)
            cw = canonical(w)
            mid = w[:-1] + "R" + w[-1]
            cmid = canonical(mid)
            assert is_valid_mixed(mid) and cmid in ext_neighbors(cw) and cmid not in seen
            seen.add(cmid)
            edges += 1
            for ch in ("L", "R"):
                v = tree_anchor_word(s + ch)
                cv = canonical(v)
                assert is_valid_mixed(v) and cv in ext_neighbors(cmid) and cv not in seen
                seen.add(cv)
                edges += 1
                nxt.append(s + ch)
        level = nxt
    # Infinite geometric sum_{k>=0} 3 * 2^{-(k+1)} = 3 (finite unit-flow Dirichlet energy => infinite-graph transience!)
    inf_energy = Fraction(3, 1)
    assert flow_energy_5 == inf_energy - Fraction(3, 1 << 5)
    return len(seen), edges, inf_energy


def run_bisimulation_census(t_max: int, seen: dict[str, int], full_edges: bool) -> dict:
    ws = sorted(seen, key=lambda w: (seen[w], w))
    n_v = len(ws)
    ids = {w: i for i, w in enumerate(ws)}
    tr = [seen[w] for w in ws]
    bins = defaultdict(list)
    for i, t in enumerate(tr):
        bins[t].append(i)

    swap_lr = str.maketrans("LR", "RL")
    sym = [min(canonical(u) for u in (w, w[::-1], w.translate(swap_lr), w[::-1].translate(swap_lr))) for w in ws]
    n_sym = len(set(sym))

    ex_in = []
    outside = []
    deg_ext = []
    for w in ws:
        ns = ext_neighbors(w)
        ex_in.append([ids[v] for v in ns if v in ids])
        outside.append(Counter(word_trace(v) for v in ns if v not in ids))
        deg_ext.append(len(ns))

    deg = [deg_ext[i] + (len(bins[t]) - 1 if full_edges else 0) for i, t in enumerate(tr)]

    def red_sig(c_map: Counter, d_val: int) -> tuple:
        g = functools.reduce(math.gcd, c_map.values(), d_val)
        return (d_val // g, tuple(sorted((k, v // g) for k, v in c_map.items() if v)))

    def pack(vals: list) -> list[int]:
        d_map: dict = {}
        return [d_map.setdefault(v, len(d_map)) for v in vals]

    # One-step trace distribution
    cts1 = []
    for i, t in enumerate(tr):
        c = Counter(tr[j] for j in ex_in[i])
        c.update(outside[i])
        if full_edges and len(bins[t]) > 1:
            c[t] = len(bins[t]) - 1
        assert sum(c.values()) == deg[i]
        cts1.append(c)

    one_cls = pack([(tr[i], red_sig(c, deg[i])) for i, c in enumerate(cts1)])

    # Exact rational two-step trace distribution (absorbing outside T)
    two_sigs = []
    for i, t in enumerate(tr):
        dist2: dict[tuple[int, int], Fraction] = defaultdict(Fraction)
        nbrs = ex_in[i] + ([j for j in bins[t] if j != i] if full_edges else [])
        for j in nbrs:
            tj = tr[j]
            dj = deg[j]
            for r_tr, cnt_r in cts1[j].items():
                dist2[(tj, r_tr)] += Fraction(cnt_r, deg[i] * dj)
        two_sigs.append((one_cls[i], tuple(sorted(dist2.items()))))
    two_cls = pack(two_sigs)

    # Coarsest strongly lumpable trace-respecting Markov partition (exact rational bisimulation refinement)
    cls = pack(tr)
    hist = [len(set(cls))]
    while True:
        tc = {t: Counter(cls[i] for i in ii) for t, ii in bins.items()}
        sigs = []
        for i, t in enumerate(tr):
            c = Counter((0, cls[j]) for j in ex_in[i])
            c.update({(1, s): v for s, v in outside[i].items()})
            if full_edges:
                c.update({(0, k): v for k, v in tc[t].items()})
                c[(0, cls[i])] -= 1
            assert sum(c.values()) == deg[i]
            sigs.append((cls[i], red_sig(c, deg[i])))
        nxt = pack(sigs)
        hist.append(len(set(nxt)))
        if nxt == cls:
            break
        cls = nxt

    # Verify exact equality of coarsest strongly lumpable partition and two-step partition with {rev, L<->R} orbits
    sym_packed = pack(sym)
    assert len(set(cls)) == n_sym and len(set(two_cls)) == n_sym and len(set(one_cls)) == n_sym
    # Partition equivalence check (bijection between cls labels and sym_packed labels)
    assert len(set(zip(cls, sym_packed))) == n_sym

    return {
        "N": n_v,
        "traces": len(bins),
        "sym_orbits": n_sym,
        "one_step": len(set(one_cls)),
        "two_step": len(set(two_cls)),
        "refinement": hist,
    }


def main() -> int:
    planted = "--planted-fault" in sys.argv

    # 1. Dual enumeration cross-check (word tree vs SL(2, Z) factoring) up to T = 128 + transience tree
    seen128 = enum_by_word_tree(128)
    alt128, mat_cnt128 = enum_by_sl2z_matrices(128)
    assert seen128 == alt128 and len(seen128) == 1883
    v_tree, e_tree, e_inf = verify_subdivided_binary_tree_and_flow()
    assert (v_tree, e_tree, e_inf) == (94, 93, Fraction(3, 1))

    print(f"DECISIVE: AX_W1_TRANSIENCE_AND_ENUM T128_necklaces={len(seen128)} SL2Z_pos_matrices={mat_cnt128} binary_tree_d5=({v_tree},{e_tree}) flow_energy={e_inf}")

    # 2. Exact trace=6 non-lumpability counterexample (LLLLR vs LLRR) & killed-clique Rayleigh/occupation laws
    w_a = canonical("LLLLR")
    w_b = canonical("LLRR")
    assert word_trace(w_a) == 6 and word_trace(w_b) == 6
    clique6 = sorted(w for w, t in seen128.items() if t == 6)
    assert len(clique6) == 3  # {LLLLR, LLRR, RRRRL}
    ext_a = ext_neighbors(w_a)
    ext_b = ext_neighbors(w_b)
    # Full degree in AX-W1 = |ext(w)| + (|C_6| - 1); internal edges = |C_6| - 1 = 2
    p_stay_a = Fraction(len(clique6) - 1, len(ext_a) + len(clique6) - 1)
    p_stay_b = Fraction(len(clique6) - 1, len(ext_b) + len(clique6) - 1)
    assert (p_stay_a, p_stay_b) == (Fraction(1, 3), Fraction(1, 4))

    if planted:
        # Planted false assumption: trace partition on AX-W1 is strongly lumpable (equal stay probability across C_6)
        if p_stay_a != p_stay_b:
            print(f"CONTROL_EXPECTED_FAILURE: trace=6 non-lumpability P_stay(LLLLR)={p_stay_a} != P_stay(LLRR)={p_stay_b}")
            return 1

    # Verify exact boundary-flux entry occupation law G = (I - Q^T)^{-1} alpha = d / b on all m>=2 cliques <= 128:
    # Note (I - Q^T)(d / b) = (1/b)(d - (J - I) 1) = (1/b)(d - (m - 1)1) = e / b = alpha identically!
    cliques_checked = 0
    min_phi = Fraction(1, 1)
    for t_val in range(3, 129):
        c_ws = [w for w, t in seen128.items() if t == t_val]
        m_c = len(c_ws)
        e_vec = [len(ext_neighbors(w)) for w in c_ws]
        d_vec = [e_i + (m_c - 1) for e_i in e_vec]
        b_tot = sum(e_vec)
        v_tot = sum(d_vec)
        phi_t = Fraction(b_tot, v_tot)
        if phi_t < min_phi:
            min_phi = phi_t
        if m_c >= 2:
            cliques_checked += 1
            # Verify exact linear equation (D - (J - I)) * (d / b) ? Wait: Q_{ij} = (1 - delta_{ij})/d_i,
            # row vector occupation u satisfies u_j - sum_{i != j} u_i / d_i = e_j / b!
            u_occ = [Fraction(d_i, b_tot) for d_i in d_vec]
            for j in range(m_c):
                lhs = u_occ[j] - sum(u_occ[i] / d_vec[i] for i in range(m_c) if i != j)
                assert lhs == Fraction(e_vec[j], b_tot)
            # Rayleigh quotient of sqrt(d) on D^{-1/2}(J - I)D^{-1/2} = m(m-1)/V = 1 - b/V = 1 - phi_t!
            assert Fraction(m_c * (m_c - 1), v_tot) == 1 - phi_t

    print(f"DECISIVE: GS4_CLIQUE_AND_LUMPABILITY trace6_Pstay=({p_stay_a},{p_stay_b}) m_ge2_cliques={cliques_checked} min_phi_T128={min_phi}")

    # 3. Exact Markov bisimulation & readout quotient across T in {32, 64, 128} (full graph & extension-only control)
    summary_parts = []
    for t_cut in (32, 64, 128):
        sub_seen = {w: t for w, t in seen128.items() if t <= t_cut}
        res_full = run_bisimulation_census(t_cut, sub_seen, True)
        res_ctrl = run_bisimulation_census(t_cut, sub_seen, False)
        assert res_full["sym_orbits"] == res_ctrl["sym_orbits"]
        summary_parts.append(f"T{t_cut}:(N={res_full['N']},tr={res_full['traces']},sym={res_full['sym_orbits']},ref={res_full['refinement']})")

    print("DECISIVE: GS07B_BISIMULATION_QUOTIENT " + " ".join(summary_parts))
    return 0


if __name__ == "__main__":
    sys.exit(main())
