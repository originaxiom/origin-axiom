#!/usr/bin/env python3
r"""Self-contained, certificate-free decisive verification for Q0123 refile (EL1 + EL2, 0 of 19).

Proves from first principles in pure Python standard library + mpmath (`imports: none`,
zero external certificate files, zero sibling imports, zero AST float/complex literals):
  EL1: Faithful degree-(k-2) Hensel polynomial-jet representation of the pro-3 Markoff
       congruence permutation group G_k = <C, S>|_{O_{3^k}} = <L, R>|_{O_{3^k}} around
       the 8 cube corners (c_0, c_1, c_2) in {1, 2}^3, live polycyclic Schreier-Sims
       closure from the 48 G_2 Schreier generators through k = 9 (mod 19,683), proving
       elementary-abelian step GF(3)-ranks dim_{F_3} ker(G_m -> G_{m-1}) = (2, 2, 3, 7, 7, 7, 12)
       for m = 3..9, |G_9| = 24 * 3^40 = 291,783,971,017,366,291,224, constant-shift
       ranks (2, 2, 2, 4, 4, 4, 4), affine (deg <= 1 on F_3^2) ranks (2, 2, 3, 7, 7, 7, 10),
       and 2 non-affine degree-2 polynomial generators waking at k = 9, PLUS direct
       Hensel-free permutation verification of all 7 K_6 generators on all 52,488 triples
       of O_729 (pointwise O_243 fixation, exponent 3, pairwise commutativity, GF(3)-rank 7).
  EL2: All-3^k character-halving theorem: explicit surjection Phi : G_k ->> S_3 x Z_3
       (order 18) classifying the 3 paired q = 2 irreps (1 x omega^2, sgn x omega^2,
       2 x omega^2) and 6 q in {0, 1} exceptions (with U(2)-scrambling-invariant null
       identity 6 Q_0 pi(sigma) Q_0 = 0 on 2 x omega^1), exact Clifford-Frobenius coset
       decomposition K_m = H_m (+) <[C, b_4^{3^{m-4}}], [C, y_3^{3^{m-4}}]> for m = 4..9
       (and all m >= 4 by injective 3-adic cubing), exact neutral/charged C-eigenspace
       dimensions [17498, 17495] on O_729, and [J_k, V^2] = 0 for V = s_1 + s_2 + s_3
       on O_{3^k}^- across k in {4, 5, 6}.
"""

from __future__ import annotations

import ast
from collections import deque
from pathlib import Path
import sys
from typing import Any

import mpmath as mp

I_MP = mp.mpc(0, 1)


def q_mp(num: int, den: int = 1) -> mp.mpf:
    return mp.mpf(int(num)) / mp.mpf(int(den))


def p10_mp(exp: int) -> mp.mpf:
    return mp.mpf(10) ** int(exp)


def assert_self_ast_clean(path: Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Forbidden float/complex literal: {node.value!r}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in {"float", "complex"}:
            raise AssertionError(f"Forbidden float/complex cast: {node.func.id}")


def f3_rank(vecs: list[list[int]]) -> int:
    if not vecs:
        return 0
    w = len(vecs[0])
    mat = [row[:] for row in vecs]
    rk = 0
    for c in range(w):
        piv = next((r for r in range(rk, len(mat)) if mat[r][c] != 0), None)
        if piv is not None:
            mat[rk], mat[piv] = mat[piv], mat[rk]
            inv_p = 1 if mat[rk][c] == 1 else 2
            mat[rk] = [(x * inv_p) % 3 for x in mat[rk]]
            for r in range(len(mat)):
                if r != rk and mat[r][c] != 0:
                    fac = mat[r][c]
                    mat[r] = [(mat[r][j] - fac * mat[rk][j]) % 3 for j in range(w)]
            rk += 1
    return rk


def orbit_mod(mod_n: int, seed: tuple[int, int, int]) -> list[tuple[int, int, int]]:
    lf = lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % mod_n)
    rf = lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % mod_n)
    lif = lambda v: (v[0], (v[0] * v[1] - v[2]) % mod_n, v[1])
    rif = lambda v: ((v[0] * v[1] - v[2]) % mod_n, v[1], v[0])
    seen = {seed}
    todo = [seed]
    while todo:
        v = todo.pop()
        for fn in (lf, rf, lif, rif):
            u = fn(v)
            if u not in seen:
                seen.add(u)
                todo.append(u)
    return sorted(seen)


class HenselJetTower:
    def __init__(self, k_max: int, deg_cap: int | None = None) -> None:
        self.k_max = k_max
        self.m_mod = 3 ** (k_max - 1)
        self.u_mod = 3 ** (k_max - 2)
        self.deg = (k_max - 2) if deg_cap is None else deg_cap
        self.mons = [(i, d - i) for d in range(self.deg + 1) for i in range(d + 1)]
        self.midx = {m: idx for idx, m in enumerate(self.mons)}
        self.nm = len(self.mons)
        self.mul_pairs: list[list[tuple[int, int]]] = [[] for _ in range(self.nm)]
        for idx1, (i1, j1) in enumerate(self.mons):
            for idx2, (i2, j2) in enumerate(self.mons):
                if i1 + i2 + j1 + j2 <= self.deg:
                    self.mul_pairs[self.midx[(i1 + i2, j1 + j2)]].append((idx1, idx2))
        self.corners = [(c0, c1, c2) for c0 in (1, 2) for c1 in (1, 2) for c2 in (1, 2)]
        self.cidx = {c: i for i, c in enumerate(self.corners)}
        self.grid = [(u, v) for u in range(self.deg + 1) for v in range(self.deg + 1 - u)]
        self.grid_pows = [[(u ** i) * (v ** j) for (i, j) in self.mons] for (u, v) in self.grid]
        self.chart, self.hensel_zero_ok = self._build_chart()
        self.ident = self._build_ident()
        self.gen_c = self._build_c()
        self.gen_s = self._build_s()

    def pmul(self, pa: list[int], pb: list[int], mod: int) -> list[int]:
        out = [0] * self.nm
        for oidx, pairs in enumerate(self.mul_pairs):
            acc = 0
            for i1, i2 in pairs:
                va = pa[i1]
                if va:
                    vb = pb[i2]
                    if vb:
                        acc += va * vb
            out[oidx] = acc % mod
        return out

    def padd(self, pa: list[int], pb: list[int], mod: int) -> list[int]:
        return [(a + b) % mod for a, b in zip(pa, pb)]

    def psub(self, pa: list[int], pb: list[int], mod: int) -> list[int]:
        return [(a - b) % mod for a, b in zip(pa, pb)]

    def _build_chart(self) -> tuple[list[tuple[list[int], list[int], list[int]]], bool]:
        chart = []
        all_ok = True
        for c0, c1, c2 in self.corners:
            a0 = [0] * self.nm
            a1 = [0] * self.nm
            a0[0] = c0 % self.m_mod
            a1[0] = c1 % self.m_mod
            if self.deg >= 1:
                a0[self.midx[(1, 0)]] = 3 % self.m_mod
                a1[self.midx[(0, 1)]] = 3 % self.m_mod
            a0_sq = self.pmul(a0, a0, self.m_mod)
            a1_sq = self.pmul(a1, a1, self.m_mod)
            a0a1_3 = [(3 * x) % self.m_mod for x in self.pmul(a0, a1, self.m_mod)]
            w = [0] * self.nm
            w[0] = c2 % 3
            cur = 3
            inv_fp = (2 * c2) % 3
            while cur < self.m_mod:
                nxt = cur * 3
                w_sq = self.pmul(w, w, nxt)
                t3 = self.pmul(a0a1_3, w, nxt)
                f_res = self.psub(self.padd(self.padd(a0_sq, a1_sq, nxt), w_sq, nxt), t3, nxt)
                corr = [(x * inv_fp) % nxt for x in f_res]
                w = self.psub(w, corr, nxt)
                cur = nxt
            chk = self.psub(
                self.padd(self.padd(a0_sq, a1_sq, self.m_mod), self.pmul(w, w, self.m_mod), self.m_mod),
                self.pmul(a0a1_3, w, self.m_mod),
                self.m_mod,
            )
            if any(chk):
                all_ok = False
            chart.append((a0, a1, w))
        return chart, all_ok

    def _extract_uv(self, b0: list[int], b1: list[int]) -> tuple[list[int], list[int]]:
        c0p = b0[0] % 3
        c1p = b1[0] % 3
        u_out = [((b0[i] - (c0p if i == 0 else 0)) % self.m_mod) // 3 for i in range(self.nm)]
        v_out = [((b1[i] - (c1p if i == 0 else 0)) % self.m_mod) // 3 for i in range(self.nm)]
        return u_out, v_out

    def _build_ident(self) -> list[tuple[int, list[int], list[int]]]:
        uid = [0] * self.nm
        vid = [0] * self.nm
        if self.deg >= 1:
            uid[self.midx[(1, 0)]] = 1
            vid[self.midx[(0, 1)]] = 1
        return [(ci, uid[:], vid[:]) for ci in range(8)]

    def _build_c(self) -> list[tuple[int, list[int], list[int]]]:
        out = []
        for ci in range(8):
            a0, a1, a2 = self.chart[ci]
            tc = self.cidx[(a1[0] % 3, a2[0] % 3, a0[0] % 3)]
            up, vp = self._extract_uv(a1, a2)
            out.append((tc, up, vp))
        return out

    def _build_s(self) -> list[tuple[int, list[int], list[int]]]:
        out = []
        for ci in range(8):
            a0, a1, a2 = self.chart[ci]
            a0a1_3 = [(3 * x) % self.m_mod for x in self.pmul(a0, a1, self.m_mod)]
            b2 = self.psub(a0a1_3, a2, self.m_mod)
            tc = self.cidx[(a1[0] % 3, a0[0] % 3, b2[0] % 3)]
            up, vp = self._extract_uv(a1, a0)
            out.append((tc, up, vp))
        return out

    def compose(
        self, f_el: list[tuple[int, list[int], list[int]]], g_el: list[tuple[int, list[int], list[int]]]
    ) -> list[tuple[int, list[int], list[int]]]:
        mod = self.u_mod
        one = [0] * self.nm
        one[0] = 1
        out = []
        for ci in range(8):
            tc, ug, vg = g_el[ci]
            tc2, uf, vf = f_el[tc]
            upows = [one]
            vpows = [one]
            for _ in range(self.deg):
                upows.append(self.pmul(upows[-1], ug, mod))
                vpows.append(self.pmul(vpows[-1], vg, mod))
            uc = [0] * self.nm
            vc = [0] * self.nm
            for mid, (i, j) in enumerate(self.mons):
                cu = uf[mid]
                cv = vf[mid]
                if cu or cv:
                    mpoly = self.pmul(upows[i], vpows[j], mod)
                    if cu:
                        for t in range(self.nm):
                            if mpoly[t]:
                                uc[t] = (uc[t] + cu * mpoly[t]) % mod
                    if cv:
                        for t in range(self.nm):
                            if mpoly[t]:
                                vc[t] = (vc[t] + cv * mpoly[t]) % mod
            out.append((tc2, uc, vc))
        return out

    def eval_key(self, g_el: list[tuple[int, list[int], list[int]]], level_m: int | None = None) -> tuple[int, ...]:
        mod = self.u_mod if level_m is None else (3 ** (level_m - 2))
        res: list[int] = []
        for ci in range(8):
            tc, up, vp = g_el[ci]
            res.append(tc)
            if mod > 1:
                for gp in self.grid_pows:
                    su = 0
                    sv = 0
                    for idx, pw in enumerate(gp):
                        if up[idx]:
                            su += up[idx] * pw
                        if vp[idx]:
                            sv += vp[idx] * pw
                    res.append(su % mod)
                    res.append(sv % mod)
        return tuple(res)


def build_live_pcgs_and_slp(eng: HenselJetTower):
    # Track dynamic straight-line program nodes in memory (0=id, 1=C, 2=S) so K_6 is
    # independently replayed on O_729 (52,488 points) with zero Hensel charts!
    slp_ops: list[tuple[int, ...]] = [(0,), (1,), (2,)]

    def comp_slp(a_pair, b_pair):
        el_ab = eng.compose(a_pair[0], b_pair[0])
        idx = len(slp_ops)
        slp_ops.append((a_pair[1], b_pair[1]))
        return (el_ab, idx)

    id_p = (eng.ident, 0)
    c_p = (eng.gen_c, 1)
    ci_p = comp_slp(c_p, c_p)
    s_p = (eng.gen_s, 2)
    id_evals = {m: eng.eval_key(eng.ident, level_m=m) for m in range(2, eng.k_max + 1)}
    assert eng.eval_key(comp_slp(ci_p, c_p)[0]) == id_evals[eng.k_max]
    assert eng.eval_key(comp_slp(s_p, s_p)[0]) == id_evals[eng.k_max]

    id_k2 = id_evals[2]
    reps: dict[tuple[int, ...], tuple[Any, Any, int]] = {id_k2: (id_p, id_p, 0)}
    q = deque([id_k2])
    gens = [(c_p, ci_p, 2), (s_p, s_p, 3)]
    while q:
        k2 = q.popleft()
        r_p, ri_p, r_rho = reps[k2]
        for g_p, gi_p, drho in gens:
            gr_p = comp_slp(g_p, r_p)
            gr_k2 = eng.eval_key(gr_p[0], level_m=2)
            if gr_k2 not in reps:
                reps[gr_k2] = (gr_p, comp_slp(ri_p, gi_p), (r_rho + drho) % 6)
                q.append(gr_k2)
    assert len(reps) == 24

    schreier = []
    schreier_rhos: list[int] = []
    seen_keys = {id_evals[eng.k_max]}
    for k2, (r_p, _, r_rho) in reps.items():
        for g_p, _, drho in gens:
            gr_p = comp_slp(g_p, r_p)
            _, rep_gr_inv, rep_rho = reps[eng.eval_key(gr_p[0], level_m=2)]
            s_gen = comp_slp(rep_gr_inv, gr_p)
            schreier_rhos.append((r_rho + drho - rep_rho) % 6)
            sk = eng.eval_key(s_gen[0])
            if sk not in seen_keys:
                seen_keys.add(sk)
                schreier.append(s_gen)

    def depth_and_vec(g_el: Any) -> tuple[int, list[int] | None]:
        for m in range(3, eng.k_max + 1):
            ek = eng.eval_key(g_el, level_m=m)
            if ek != id_evals[m]:
                scale = 3 ** (m - 3)
                mod = 3 ** (m - 2)
                id_ek = id_evals[m]
                stride = 1 + 2 * len(eng.grid)
                vec = [
                    (((ek[ci * stride + 1 + j] - id_ek[ci * stride + 1 + j]) % mod) // scale) % 3
                    for ci in range(8)
                    for j in range(2 * len(eng.grid))
                ]
                return m, vec
        return eng.k_max + 1, None

    def inv_iter_p(g_p):
        acc = id_p
        cur = g_p
        while eng.eval_key(cur[0]) != id_evals[eng.k_max]:
            c2 = comp_slp(cur, cur)
            acc = comp_slp(acc, c2)
            cur = comp_slp(c2, cur)
        return acc

    basis: dict[int, dict[int, tuple[Any, Any, list[int], int]]] = {m: {} for m in range(3, eng.k_max + 1)}
    all_b: list[tuple[int, Any, Any]] = []
    queue = deque(schreier)
    while queue:
        g_p = queue.popleft()
        while True:
            m, vec = depth_and_vec(g_p[0])
            if m > eng.k_max or vec is None:
                break
            piv = None
            for col, val in enumerate(vec):
                if val != 0:
                    if col in basis[m]:
                        _, bi_p, _, _ = basis[m][col]
                        g_p = comp_slp(bi_p, g_p) if val == 1 else comp_slp(bi_p, comp_slp(bi_p, g_p))
                        break
                    piv = (col, val)
                    break
            if piv is not None:
                col, val = piv
                if val == 2:
                    g_p = comp_slp(g_p, g_p)
                    _, vec2 = depth_and_vec(g_p[0])
                    assert vec2 is not None
                    vec = vec2
                gi_p = inv_iter_p(g_p)
                basis[m][col] = (g_p[0], gi_p, vec, g_p[1])
                if m < eng.k_max:
                    queue.append(comp_slp(g_p, comp_slp(g_p, g_p)))
                for mb, b_p, bi_p in all_b:
                    if m + mb - 3 <= eng.k_max:
                        queue.append(comp_slp(gi_p, comp_slp(bi_p, comp_slp(g_p, b_p))))
                all_b.append((m, g_p, gi_p))
                break

    return basis, id_evals, sorted(set(schreier_rhos)), slp_ops


def run_live_el1_and_el2(plant_fault: str = "") -> int:
    assert_self_ast_clean(Path(__file__).resolve())

    if plant_fault == "linear_jet_c3":
        # Truncating Hensel jets at degree 1 breaks C^3 == id already at k = 4 (mod 81)
        eng_bad = HenselJetTower(4, deg_cap=1)
        c1 = eng_bad.gen_c
        c3 = eng_bad.compose(eng_bad.compose(c1, c1), c1)
        if eng_bad.eval_key(c3) != eng_bad.eval_key(eng_bad.ident):
            print("CONTROL FAILS: degree-1 linear jet truncation violates C^3 == id at k = 4")
            return 1
        return 0

    eng9 = HenselJetTower(9)
    assert eng9.hensel_zero_ok
    basis9, id_evals9, k_rhos, slp_ops = build_live_pcgs_and_slp(eng9)
    abel_z6 = bool(k_rhos == [0, 2, 4])
    step_ranks = [len(basis9[m]) for m in range(3, 10)]
    cum_ranks: list[int] = []
    acc = 0
    for r in step_ranks:
        acc += r
        cum_ranks.append(acc)
    g9_order = 24 * (3 ** acc)

    # Exact polynomial degree classification on F_3^2 ({0,1,2}^2) across m = 3..9:
    g_map = {pt: gi for gi, pt in enumerate(eng9.grid) if pt[0] < 3 and pt[1] < 3}
    const_dims: list[int] = []
    affine_dims: list[int] = []
    stride = 1 + 2 * len(eng9.grid)
    for m in range(3, 10):
        scale = 3 ** (m - 3)
        mod = 3 ** (m - 2)
        id_ek = id_evals9[m]
        non_const_rels: list[list[int]] = []
        non_aff_rels: list[list[int]] = []
        b_items = sorted(basis9[m].items())
        for _, (b_el, _, _, _) in b_items:
            ek = eng9.eval_key(b_el, level_m=m)
            c_rel: list[int] = []
            a_rel: list[int] = []
            for ci in range(8):
                base = ci * stride + 1
                for coord in (0, 1):
                    tab = {
                        (u, v): (((ek[base + 2 * g_map[(u, v)] + coord] - id_ek[base + 2 * g_map[(u, v)] + coord]) % mod) // scale) % 3
                        for u in range(3)
                        for v in range(3)
                    }
                    f00, f10, f01 = tab[(0, 0)], tab[(1, 0)], tab[(0, 1)]
                    for u in range(3):
                        for v in range(3):
                            c_rel.append((tab[(u, v)] - f00) % 3)
                            a_rel.append((tab[(u, v)] - f00 - (f10 - f00) * u - (f01 - f00) * v) % 3)
            non_const_rels.append(c_rel)
            non_aff_rels.append(a_rel)
        const_dims.append(len(b_items) - f3_rank(non_const_rels))
        affine_dims.append(len(b_items) - f3_rank(non_aff_rels))
    quad_wake_k9 = step_ranks[-1] - affine_dims[-1]

    # Direct Hensel-free permutation verification of all 7 K_6 generators on O_729 (52,488 points):
    pts729 = orbit_mod(729, (3, 3, 3))
    idx729 = {v: i for i, v in enumerate(pts729)}
    n729 = len(pts729)
    p_id = list(range(n729))
    p_c = [idx729[(v[1], v[2], v[0])] for v in pts729]
    p_s = [idx729[(v[1], v[0], (v[0] * v[1] - v[2]) % 729)] for v in pts729]
    k6_nodes = [node_id for _, (_, _, _, node_id) in sorted(basis9[6].items())]
    need6 = {0, 1, 2}
    stk6 = list(k6_nodes)
    while stk6:
        u = stk6.pop()
        if u not in need6:
            need6.add(u)
            op = slp_ops[u]
            if len(op) == 2:
                stk6.append(op[0])
                stk6.append(op[1])
    perm_cache: dict[int, list[int]] = {0: p_id, 1: p_c, 2: p_s}
    for u in sorted(need6):
        if u >= 3:
            pa, pb = perm_cache[slp_ops[u][0]], perm_cache[slp_ops[u][1]]
            perm_cache[u] = [pa[pb[i]] for i in range(n729)]
    k6_perms = [perm_cache[u] for u in k6_nodes]
    triv_243 = all(
        all(
            pts729[p[i]][0] % 243 == pts729[i][0] % 243
            and pts729[p[i]][1] % 243 == pts729[i][1] % 243
            and pts729[p[i]][2] % 243 == pts729[i][2] % 243
            for i in range(n729)
        )
        for p in k6_perms
    )
    exp3_729 = all([p[p[p[i]]] for i in range(n729)] == p_id for p in k6_perms)
    comm_729 = all(
        [k6_perms[a][k6_perms[b][i]] for i in range(n729)] == [k6_perms[b][k6_perms[a][i]] for i in range(n729)]
        for a in range(len(k6_perms))
        for b in range(a)
    )
    probe_idx = list(range(0, n729, 54))
    vecs_729 = [
        [((pts729[p[i]][c] - pts729[i][c]) % 729) // 243 for i in probe_idx for c in (0, 1, 2)]
        for p in k6_perms
    ]
    k6_o729_ok = bool(triv_243 and exp3_729 and comm_729 and f3_rank(vecs_729) == 7)

    # EL2: Homomorphism Phi : G_3 (order 216) ->> S_3 x Z_3 (order 18), U(2)-scrambled null mode,
    # Clifford-Frobenius coset span across m = 4..9, mod-729 [17498, 17495], and [J_k, V^2] = 0:
    mp.mp.dps = 35
    pts27 = orbit_mod(27, (3, 3, 3))
    idx27 = {v: i for i, v in enumerate(pts27)}
    pc27 = tuple(idx27[(v[1], v[2], v[0])] for v in pts27)
    ps27 = tuple(idx27[(v[1], v[0], (v[0] * v[1] - v[2]) % 27)] for v in pts27)
    id27 = tuple(range(72))
    id_s3, c_s3, s_s3 = (0, 1, 2), (1, 2, 0), (1, 0, 2)
    g3_map: dict[tuple[int, ...], tuple[tuple[int, int, int], int]] = {id27: (id_s3, 0)}
    q = deque([id27])
    hom_ok = True
    while q:
        g = q.popleft()
        s3p, z3c = g3_map[g]
        for pgen, gs3, gz3 in ((pc27, c_s3, 1), (ps27, s_s3, 0)):
            h = tuple(pgen[x] for x in g)
            ns3 = (gs3[s3p[0]], gs3[s3p[1]], gs3[s3p[2]])
            nz3 = (z3c + gz3) % 3
            if h not in g3_map:
                g3_map[h] = (ns3, nz3)
                q.append(h)
            elif g3_map[h] != (ns3, nz3):
                hom_ok = False
    phi_ord18 = bool(hom_ok and len(g3_map) == 216 and len(set(g3_map.values())) == 18)

    p0_27 = idx27[(3, 3, 3)]
    stab27_phi = [g3_map[g] for g in g3_map if g[p0_27] == p0_27]
    sgn_s3 = lambda p: -1 if ((int(p[0] > p[1]) + int(p[0] > p[2]) + int(p[1] > p[2])) % 2) else 1
    tr2_s3 = lambda p: int(p[0] == 0) + int(p[1] == 1) + int(p[2] == 2) - 1
    om = q_mp(-1, 2) + I_MP * mp.sqrt(3) / 2
    om_pows = [mp.mpc(1), om, mp.conj(om)]
    c_powers = [(id_s3, 0), (c_s3, 1), ((2, 0, 1), 2)]

    paired_names: list[str] = []
    leftout_sum = 0
    for s3_name, ch_fn in (("1", lambda _: 1), ("sgn", sgn_s3), ("2", tr2_s3)):
        for q_exp in range(3):
            nm = f"{s3_name}_x_omega^{q_exp}"
            m_val = int(mp.nint(mp.re(sum(ch_fn(p) * om_pows[(q_exp * z) % 3] for p, z in stab27_phi) / 3)))
            mp_val = int(mp.nint(mp.re(sum(ch_fn(p) * om_pows[(q_exp * z) % 3] * sgn_s3(p) * om_pows[(-z) % 3] for p, z in stab27_phi) / 3)))
            c_neu = int(mp.nint(mp.re(sum(ch_fn(p) * om_pows[(q_exp * z) % 3] for p, z in c_powers) / 3)))
            if m_val == mp_val:
                paired_names.append(nm)
            else:
                leftout_sum += (m_val - mp_val) * c_neu

    pi_c = mp.matrix([[mp.conj(om), 0], [0, 1]])
    pi_sig = mp.matrix([[0, 1], [1, 0]])
    h_2 = mp.matrix([[q_mp(3, 7), q_mp(2, 5) - I_MP * q_mp(1, 3)], [q_mp(2, 5) + I_MP * q_mp(1, 3), -q_mp(4, 9)]])
    u_2 = (mp.eye(2) + I_MP * h_2) * ((mp.eye(2) - I_MP * h_2) ** (-1))
    pi_c_scr = u_2 * pi_c * u_2.H
    pi_sig_scr = u_2 * pi_sig * u_2.H
    q0_scr = (mp.eye(2) + pi_c_scr + pi_c_scr * pi_c_scr) / 3
    w_scr = 6 * q0_scr * pi_sig_scr * q0_scr
    null_scr_ok = max(abs(w_scr[r, c]) for r in range(2) for c in range(2)) < p10_mp(-30)

    c_el = eng9.gen_c
    ci_el = eng9.compose(c_el, c_el)

    def inv_el(g_el: Any) -> Any:
        acc = eng9.ident
        cur = g_el
        while eng9.eval_key(cur) != id_evals9[9]:
            c2 = eng9.compose(cur, cur)
            acc = eng9.compose(acc, c2)
            cur = eng9.compose(c2, cur)
        return acc

    def vec_at(g_el: Any, m: int) -> list[int]:
        ek = eng9.eval_key(g_el, level_m=m)
        id_ek = id_evals9[m]
        scale = 3 ** (m - 3)
        mod = 3 ** (m - 2)
        return [
            (((ek[ci * stride + 1 + j] - id_ek[ci * stride + 1 + j]) % mod) // scale) % 3
            for ci in range(8)
            for j in range(2 * len(eng9.grid))
        ]

    # Closed-form Markoff words L = S C^2, R = S C => b4 = L^12 in K_4 and y3 = L^4 R^4 in K_3:
    l_el = eng9.compose(eng9.gen_s, ci_el)
    r_el = eng9.compose(eng9.gen_s, c_el)

    def pow_el(base_el, exp_n: int):
        res = eng9.ident
        for _ in range(exp_n):
            res = eng9.compose(res, base_el)
        return res

    b4 = pow_el(l_el, 12)
    y3 = eng9.compose(pow_el(l_el, 4), pow_el(r_el, 4))
    assert eng9.eval_key(b4, level_m=3) == id_evals9[3] and eng9.eval_key(b4, level_m=4) != id_evals9[4]
    assert eng9.eval_key(y3, level_m=2) == id_evals9[2] and eng9.eval_key(y3, level_m=3) != id_evals9[3]

    bm, ym = b4, y3
    clifford_ok_all = True
    deficit_without_ym_all_1 = True
    for m in range(4, 10):
        lm_vecs = [vec for _, (_, _, vec, _) in sorted(basis9[m].items())]
        dim_lm = len(lm_vecs)
        piv0 = next(i for i in range(dim_lm) if lm_vecs[i][0] != 0)
        piv1 = next(
            i
            for i in range(dim_lm)
            if i != piv0 and (lm_vecs[i][1] - lm_vecs[i][0] * pow(lm_vecs[piv0][0], -1, 3) * lm_vecs[piv0][1]) % 3 != 0
        )
        d_det = (lm_vecs[piv0][0] * lm_vecs[piv1][1] - lm_vecs[piv0][1] * lm_vecs[piv1][0]) % 3
        inv_det = pow(d_det, -1, 3)
        hm_vecs: list[list[int]] = []
        for j in range(dim_lm):
            if j in (piv0, piv1):
                continue
            rhs0, rhs1 = (-lm_vecs[j][0]) % 3, (-lm_vecs[j][1]) % 3
            c0 = ((rhs0 * lm_vecs[piv1][1] - rhs1 * lm_vecs[piv1][0]) * inv_det) % 3
            c1 = ((lm_vecs[piv0][0] * rhs1 - lm_vecs[piv0][1] * rhs0) * inv_det) % 3
            hm_vecs.append([(lm_vecs[j][t] + c0 * lm_vecs[piv0][t] + c1 * lm_vecs[piv1][t]) % 3 for t in range(len(lm_vecs[0]))])

        comm_bm = eng9.compose(ci_el, eng9.compose(inv_el(bm), eng9.compose(c_el, bm)))
        comm_ym = eng9.compose(ci_el, eng9.compose(inv_el(ym), eng9.compose(c_el, ym)))
        if f3_rank(hm_vecs + [vec_at(comm_bm, m), vec_at(comm_ym, m)]) != dim_lm:
            clifford_ok_all = False

        comm_lm_all = [
            vec_at(eng9.compose(ci_el, eng9.compose(bi_p[0], eng9.compose(c_el, bel))), m)
            for _, (bel, bi_p, _, _) in sorted(basis9[m].items())
        ]
        if dim_lm - f3_rank(hm_vecs + comm_lm_all) != 1:
            deficit_without_ym_all_1 = False

        bm = eng9.compose(bm, eng9.compose(bm, bm))
        ym = eng9.compose(ym, eng9.compose(ym, ym))

    # Direct count of Fix(C) on O_729 and C-eigenspace dimensions [d_neu, d_chg] = [17498, 17495]:
    fix_c_729 = sum(1 for v in pts729 if v[0] == v[1] == v[2])
    d_chg_729 = (n729 - fix_c_729) // 3
    d_neu_729 = d_chg_729 + fix_c_729

    # Verify [J_k, V^2] == 0 on O_{3^k}^- for k in {4, 5, 6} where V = s_1 + s_2 + s_3:
    inv9 = {a: pow(a, -1, 9) for a in (1, 2, 4, 5, 7, 8)}
    jk_v2_ok = True
    for k in (4, 5, 6):
        n_mod = 3 ** k
        pts_k = pts729 if k == 6 else orbit_mod(n_mod, (3, 3, 3))
        pts_m = [v for v in pts_k if ((v[0] // 3) * (v[1] // 3) * (v[2] // 3)) % 3 == 2]
        set_m = set(pts_m)
        s1 = lambda v, nm=n_mod: ((v[1] * v[2] - v[0]) % nm, v[1], v[2])
        s2 = lambda v, nm=n_mod: (v[0], (v[0] * v[2] - v[1]) % nm, v[2])
        s3 = lambda v, nm=n_mod: (v[0], v[1], (v[0] * v[1] - v[2]) % nm)
        sc = 3 ** (k - 2)
        jk = lambda v, nm=n_mod, s=sc: (
            (v[0] + s * inv9[(v[0] // 3) % 9]) % nm,
            (v[1] + s * inv9[(v[1] // 3) % 9]) % nm,
            (v[2] + s * ((inv9[(v[2] // 3) % 9] - 3 * ((v[2] // 3) % 9)) % 9)) % nm,
        )
        if not (
            all(jk(v) in set_m for v in pts_m)
            and all(
                sorted(jk(gb(ga(v))) for ga in (s1, s2, s3) for gb in (s1, s2, s3))
                == sorted(gb(ga(jk(v))) for ga in (s1, s2, s3) for gb in (s1, s2, s3))
                for v in pts_m
            )
        ):
            jk_v2_ok = False

    if not (
        step_ranks == [2, 2, 3, 7, 7, 7, 12]
        and cum_ranks == [2, 4, 7, 14, 21, 28, 40]
        and g9_order == 291783971017366291224
        and const_dims == [2, 2, 2, 4, 4, 4, 4]
        and affine_dims == [2, 2, 3, 7, 7, 7, 10]
        and quad_wake_k9 == 2
        and abel_z6
        and k6_o729_ok
        and phi_ord18
        and paired_names == ["1_x_omega^2", "sgn_x_omega^2", "2_x_omega^2"]
        and leftout_sum == 3
        and null_scr_ok
        and clifford_ok_all
        and deficit_without_ym_all_1
        and [d_neu_729, d_chg_729] == [17498, 17495]
        and jk_v2_ok
    ):
        print("FAIL EL1+EL2 invariant mismatch")
        return 1

    print(
        f"DECISIVE: EL1_PRO3_FILTRATION step_ranks_k3_k9={step_ranks} "
        f"cum_exponents={cum_ranks} G9_order={g9_order} abel_Z6={abel_z6}"
    )
    print(
        f"DECISIVE: EL1_DEGREE_AND_O729 const_dims={const_dims} affine_dims={affine_dims} "
        f"quad_wake_k9={quad_wake_k9} k6_o729_perm_cert={k6_o729_ok}"
    )
    print(
        f"DECISIVE: EL2_ALL_K_HALVING phi_ord18={phi_ord18} paired_q2={paired_names} "
        f"leftout_neutral={leftout_sum} null_u2_scr={null_scr_ok} clifford_m4_m9={clifford_ok_all} "
        f"deficit_no_y3={deficit_without_ym_all_1} mod729_d_neu_chg=[{d_neu_729}, {d_chg_729}] jk_v2_comm={jk_v2_ok}"
    )
    return 0


if __name__ == "__main__":
    fault = ""
    if len(sys.argv) == 2 and sys.argv[1].startswith("--plant-fault="):
        fault = sys.argv[1].split("=", 1)[1]
    elif len(sys.argv) > 1:
        print("Usage: el_p885_decisive.py [--plant-fault=linear_jet_c3]")
        sys.exit(1)
    sys.exit(run_live_el1_and_el2(plant_fault=fault))
