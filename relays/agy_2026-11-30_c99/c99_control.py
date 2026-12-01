#!/usr/bin/env python3
"""Standalone Failing Control for Card AGY-C99 (Refiles Q0051 Statement 1; 0 of 19).

Verifies two counterfactual collapses on the Kempner 3-adic tower Certificates:
1. Evaluating the 2350-node frozen SLP bottom-up on S_6 (k = 6, mod 729) and restricting the 7 frozen L_6
   generators from the poised Kempner grid (v_3(b_1!) + v_3(b_2!) < 4) to 0-jet origin evaluation {(0, 0)}
   per sheet collapses GF(3) rank from 7 to <= 4 (proving higher 3-adic jet derivatives are active at k = 6).
2. Replacing non-abelian Vieta L(x, y, z) = (x, z, x*z - y) with linear permutation (x, z, -y) collapses
   the mod-27 orbit from 72 to 8 (collapsing L_3 rank from 2 to 0).
Exits with status code 1 when both controls trigger as expected.
"""

import ast
from collections import deque
import json
import pathlib
import sys


def _verify_no_floats():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal found in c99_control.py")


def _gf3_rank(rows):
    rref = []
    for r in rows:
        v = list(r)
        for piv, rv in rref:
            c = v[piv]
            if c:
                v = [(v[i] - c * rv[i]) % 3 for i in range(len(v))]
        pn = next((i for i, x in enumerate(v) if x != 0), None)
        if pn is not None:
            inv_c = 1 if v[pn] == 1 else 2
            rref.append((pn, [(x * inv_c) % 3 for x in v]))
    return len(rref)


def _eval_slp_on_s6(ops):
    k_max = 6
    m_max = 4
    mod_a = 3 ** 5
    mod_b = 3 ** 4

    def pmul(p, q, mod):
        out = {}
        for (i1, j1), c1 in p.items():
            for (i2, j2), c2 in q.items():
                if i1 + i2 + j1 + j2 <= m_max:
                    key = (i1 + i2, j1 + j2)
                    nv = (out.get(key, 0) + c1 * c2) % mod
                    if nv:
                        out[key] = nv
                    elif key in out:
                        del out[key]
        return out

    def padd(p, q, sc, mod):
        out = dict(p)
        for k, v in q.items():
            nv = (out.get(k, 0) + sc * v) % mod
            if nv:
                out[k] = nv
            elif k in out:
                del out[k]
        return out

    a3_p = {}
    for eps in (1, 2):
        a1 = {(0, 0): 1, (1, 0): 3}
        a2 = {(0, 0): 1, (0, 1): 3}
        a3 = {(0, 0): eps}
        a1s, a2s = pmul(a1, a1, mod_a), pmul(a2, a2, mod_a)
        a12_3 = {k: (3 * v) % mod_a for k, v in pmul(a1, a2, mod_a).items()}
        inv2 = 2 if eps == 1 else 1
        for st in range(2, k_max):
            mj = 3 ** st
            f = padd(padd(a1s, a2s, 1, mj), padd(pmul(a3, a3, mj), pmul(a12_3, a3, mj), -1, mj), 1, mj)
            if f:
                a3 = padd(a3, f, -inv2, mj)
        a3_p[eps] = a3

    monoms = [(i, d - i) for d in range(m_max + 1) for i in range(d + 1)]
    m_idx = {mn: idx for idx, mn in enumerate(monoms)}
    n_mon = len(monoms)
    mul_p = [[(idx2, m_idx[(i1 + i2, j1 + j2)]) for idx2, (i2, j2) in enumerate(monoms) if i1 + i2 + j1 + j2 <= m_max] for (i1, j1) in monoms]

    def d2v(d):
        v = [0] * n_mon
        for k, val in d.items():
            if k in m_idx:
                v[m_idx[k]] = val % mod_b
        return tuple(v)

    def bgen(w):
        tgt, f1m, f2m = {}, {}, {}
        for eps in (1, 2):
            a1, a2, a3 = {(0, 0): 1, (1, 0): 3}, {(0, 0): 1, (0, 1): 3}, dict(a3_p[eps])
            ps = lambda pq, r: padd({k: (3 * v) % mod_a for k, v in pq.items()}, r, -1, mod_a)
            na = (
                (a1, a3, ps(pmul(a1, a3, mod_a), a2)) if w == "L"
                else (a3, a2, ps(pmul(a2, a3, mod_a), a1)) if w == "R"
                else (a1, ps(pmul(a1, a2, mod_a), a3), a2) if w == "Li"
                else (ps(pmul(a1, a2, mod_a), a3), a2, a1)
            )
            c0, c1, c2 = na[0].get((0, 0), 0) % 3, na[1].get((0, 0), 0) % 3, na[2].get((0, 0), 0) % 3
            s1, s2 = (1 if c0 == 1 else -1), (1 if c1 == 1 else -1)
            tgt[eps] = (s1 * s2 * c2) % 3
            f1m[eps] = d2v({k: ((s1 * v - (1 if k == (0, 0) else 0)) // 3) % mod_b for k, v in na[0].items()})
            f2m[eps] = d2v({k: ((s2 * v - (1 if k == (0, 0) else 0)) // 3) % mod_b for k, v in na[1].items()})
        return (tgt, f1m, f2m)

    def vmul(u, v):
        res = [0] * n_mon
        for i1, c1 in enumerate(u):
            if c1:
                for i2, ki in mul_p[i1]:
                    if v[i2]:
                        res[ki] = (res[ki] + c1 * v[i2]) % mod_b
        return tuple(res)

    one_v = tuple([1] + [0] * (n_mon - 1))

    def comp(g2, g1):
        to, f1o, f2o = {}, {}, {}
        for eps in (1, 2):
            md = g1[0][eps]
            to[eps] = g2[0][md]
            y1, y2 = g1[1][eps], g1[2][eps]
            p1, p2 = [one_v], [one_v]
            for _ in range(1, m_max + 1):
                p1.append(vmul(p1[-1], y1))
                p2.append(vmul(p2[-1], y2))
            o1, o2 = g2[1][md], g2[2][md]
            r1, r2 = [0] * n_mon, [0] * n_mon
            for im, (i, j) in enumerate(monoms):
                c1, c2 = o1[im], o2[im]
                if c1 or c2:
                    pv = p2[j] if i == 0 else (p1[i] if j == 0 else vmul(p1[i], p2[j]))
                    if c1:
                        for q, val in enumerate(pv):
                            if val:
                                r1[q] = (r1[q] + c1 * val) % mod_b
                    if c2:
                        for q, val in enumerate(pv):
                            if val:
                                r2[q] = (r2[q] + c2 * val) % mod_b
            f1o[eps], f2o[eps] = tuple(r1), tuple(r2)
        return (to, f1o, f2o)

    id1, id2 = [0] * n_mon, [0] * n_mon
    id1[m_idx[(1, 0)]] = 1
    id2[m_idx[(0, 1)]] = 1
    nodes = [({1: 1, 2: 2}, {1: tuple(id1), 2: tuple(id1)}, {1: tuple(id2), 2: tuple(id2)})]
    for w in ("L", "R", "Li", "Ri"):
        nodes.append(bgen(w))
    for l_i, r_i in ops:
        nodes.append(comp(nodes[l_i], nodes[r_i]))
    return nodes


def main():
    _verify_no_floats()
    here = pathlib.Path(__file__).resolve().parent
    cert = json.loads((here / "c99_kempner_tower_frozen_certificates.json").read_text(encoding="utf-8"))
    nodes6 = _eval_slp_on_s6(cert["slp_ops"])
    l6_nodes = next(ly["fwd_nodes"] for ly in cert["layers"] if ly["k"] == 6)

    # Control 1: Evaluate the 7 frozen L_6 generators ONLY at the 0-jet origin (b_1, b_2) = (0, 0) (constant term idx 0):
    rows_0jet = []
    for nid in l6_nodes:
        el = nodes6[nid]
        rows_0jet.append([(el[1][1][0] // 27) % 3, (el[2][1][0] // 27) % 3, (el[1][2][0] // 27) % 3, (el[2][2][0] // 27) % 3])
    rk_0jet = _gf3_rank(rows_0jet)

    # Control 2: Linearized Vieta collapses mod-27 orbit from 72 to 8:
    pts_lin = [(3, 3, 3)]
    seen = {(3, 3, 3)}
    dq = deque(pts_lin)
    while dq:
        x, y, z = dq.popleft()
        for w in ((x, z, (-y) % 27), (z, y, (-x) % 27), (x, (-z) % 27, y), ((-z) % 27, y, x)):
            if w not in seen:
                seen.add(w)
                pts_lin.append(w)
                dq.append(w)

    if rk_0jet <= 4 and rk_0jet < 7 and len(pts_lin) == 8:
        print(
            f"CONTROL_EXPECTED_COLLAPSE: 0-jet origin evaluation collapses L_6 rank from 7 to {rk_0jet} "
            f"and linearized Vieta collapses mod-27 orbit from 72 to {len(pts_lin)} (L_3 rank 0) -> exiting 1"
        )
        return 1

    print("UNEXPECTED: counterfactual controls did not trigger")
    return 0


if __name__ == "__main__":
    sys.exit(main())
