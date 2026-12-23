#!/usr/bin/env python3
r"""Disjoint cold-room referee for ep_morse_decisive.py (0 of 19, pure stdlib + mpmath, zero numpy!).

Independently verifies:
  1. s725 and s726 frame-free, cusp-area-1 undivided 4x4 Minkowski determinants
     round(10^6 * Delta(F)) == [-11742058, -11742058] on all four concave faces via
     explicit 4x4 Leibniz cofactor determinants (without matrix inverse) under an
     independent SL(2, C) Lorentz boost.
"""

import ast
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import mpmath as mp

EXPECTED_CENSUS_SHA = "217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d"
EMBEDDED_PAIR = [{'name': 's725', 'tetrahedra': 6, 'triangulation': '% Triangulation\ns725\ngeometric_solution  5.23868410\noriented_manifold\nCS_unknown\n\n1 0\n    torus   0.000000000000   0.000000000000\n\n6\n   1    2    1    3 \n 0132 0132 0213 0132\n   0    0    0    0 \n  0  2 -1 -1  0  0  0  0  0  1  0 -1 -1  1  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  1 -1  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n -0.585710118803   1.409979433258\n\n   0    0    4    2 \n 0132 0213 0132 1230\n   0    0    0    0 \n  0  1  0 -1  0  0  0  0  1  0  0 -1  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  1  0 -1  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n -0.051460575410   0.908807774819\n\n   1    0    5    3 \n 3012 0132 0132 3201\n   0    0    0    0 \n  0 -2  1  1  1  0  0 -1  0 -1  0  1  1 -1  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0 -1  1  0  1  0  0 -1  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0.396557793597   0.918009758302\n\n   4    2    0    5 \n 0321 2310 0132 1230\n   0    0    0    0 \n  0 -1  1  0  0  0  0  0 -1  1  0  0  0 -1  1  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0 -1  1  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0.500000000000   0.760644307409\n\n   3    5    5    1 \n 0321 2103 3120 0132\n   0    0    0    0 \n  0  0  0  0  0  0  0  0  1 -1  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  1 -1  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n -0.251259291543   0.604856262711\n\n   3    4    4    2 \n 3012 2103 3120 0132\n   0    0    0    0 \n  0  1  0 -1  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  1  0 -1  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0.455625121264   0.470518946484\n\n'}, {'name': 's726', 'tetrahedra': 6, 'triangulation': '% Triangulation\ns726\ngeometric_solution  5.23868410\noriented_manifold\nCS_unknown\n\n1 0\n    torus   0.000000000000   0.000000000000\n\n6\n   1    1    2    3 \n 0132 0213 0132 0132\n   0    0    0    0 \n  0  0  0  0  0  0  0  0  0  0  0  0 -1  1  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  1 -1  0  0 -1  1  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0.352182914860   0.313153495591\n\n   0    3    0    4 \n 0132 2031 0213 0132\n   0    0    0    0 \n  0  0  0  0  0  0  0  0  1  0  0 -1  0  1 -1  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  1.062106966337   1.096825937667\n\n   4    5    4    0 \n 1230 0132 0132 0132\n   0    0    0    0 \n  0  0  0  0  0  0  0  0  1 -1  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  1  0 -1 -1  0  0  1  1 -1  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  1.051460575410   0.908807774819\n\n   1    5    0    5 \n 1302 1023 0132 1302\n   0    0    0    0 \n  0  0  0  0 -1  0  0  1  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  1 -1  0  0 -1  1  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0.603442206403   0.918009758302\n\n   5    2    1    2 \n 3201 3012 0132 0132\n   0    0    0    0 \n  0  0  0  0  0  0  0  0  0  0  0  0  0 -1  1  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0  0  0  0  0  0  0  0 -1  1  0  0  1 -1  0  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0.647817085140   0.313153495591\n\n   3    2    3    4 \n 1023 0132 2031 2310\n   0    0    0    0 \n  0  0  0  0  0  0  0  0  0  0  0  0  0  1 -1  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0 -1  0  1  0  0  1 -1  0  0  0  0  0  1 -1  0\n  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0\n  0.603442206403   0.918009758302\n\n'}]


def minkowski_dot(x, y):
    return -x[0] * y[0] + x[1] * y[1] + x[2] * y[2] + x[3] * y[3]


def cramer4_normal(vt):
    # Disjoint 3x3 cofactor Cramer formula for M * n_cov = (1, 1, 1, 1)^T without matrix inverse!
    def det3(r0, r1, r2):
        return (
            r0[0] * (r1[1] * r2[2] - r1[2] * r2[1])
            - r0[1] * (r1[0] * r2[2] - r1[2] * r2[0])
            + r0[2] * (r1[0] * r2[1] - r1[1] * r2[0])
        )

    def det4(m):
        return sum(((-1) ** c) * m[0][c] * det3([r[:c] + r[c + 1:] for r in m[1:]][0], [r[:c] + r[c + 1:] for r in m[1:]][1], [r[:c] + r[c + 1:] for r in m[1:]][2]) for c in range(4))

    rows = [[-vt[i][0], vt[i][1], vt[i][2], vt[i][3]] for i in range(4)]
    d_full = det4(rows)
    out = []
    for col in range(4):
        m_col = [r[:col] + [mp.mpf(1)] + r[col + 1:] for r in rows]
        out.append(det4(m_col) / d_full)
    return out


def verify_pair_ep(repo_root: Path):
    p = repo_root / "data" / "census" / "census_le6_one_cusped.json"
    if p.is_file():
        raw = p.read_bytes()
        assert hashlib.sha256(raw).hexdigest() == EXPECTED_CENSUS_SHA
        by_n = {m["name"]: m for m in json.loads(raw.decode("utf-8"))["manifolds"]}
        recs = [by_n["s725"], by_n["s726"]]
    else:
        recs = EMBEDDED_PAIR

    mp.mp.dps = 45
    ten6 = mp.mpf(10) ** 6
    results = {}
    for rec in recs:
        lines = [ln.strip() for ln in rec["triangulation"].splitlines() if ln.strip()]
        idx = next(i for i, ln in enumerate(lines) if len(ln.split()) == 2 and ln.split()[0].isdigit() and ln.split()[1].isdigit()) + 2
        ntet = int(lines[idx])
        idx += 1
        tets = []
        for t in range(ntet):
            nb = list(map(int, lines[idx + 8 * t].split()))
            gl = [[int(c) for c in tok] for tok in lines[idx + 8 * t + 1].split()]
            per = [list(map(int, lines[idx + 8 * t + 3 + rr].split())) for rr in range(4)]
            zr, zi = lines[idx + 8 * t + 7].split()
            tets.append((nb, gl, per, zr, zi))

        sh = lambda z, u, v: z if tuple(sorted((u, v))) in ((0, 1), (2, 3)) else (1 / (1 - z) if tuple(sorted((u, v))) in ((0, 2), (1, 3)) else (z - 1) / z)
        dl = lambda z, u, v: 1 / z if tuple(sorted((u, v))) in ((0, 1), (2, 3)) else (1 / (1 - z) if tuple(sorted((u, v))) in ((0, 2), (1, 3)) else 1 / (z * (z - 1)))
        par4 = lambda p_l: -1 if (sum(1 for i in range(4) for j in range(i + 1, 4) if p_l[i] > p_l[j]) % 2) else 1

        par_uf = {(t, u, v): (t, u, v) for t in range(ntet) for u in range(4) for v in range(u + 1, 4)}
        def fnd(x):
            while par_uf[x] != x:
                par_uf[x] = par_uf[par_uf[x]]
                x = par_uf[x]
            return x
        for t, (nb, gl, _, _, _) in enumerate(tets):
            for f in range(4):
                vs = [v for v in range(4) if v != f]
                for i in range(3):
                    for j in range(i + 1, 3):
                        par_uf[fnd((t, vs[i], vs[j]))] = fnd((nb[f], *sorted((gl[f][vs[i]], gl[f][vs[j]]))))
        ec = defaultdict(list)
        for k in par_uf:
            ec[fnd(k)].append(k)
        ecls = list(ec.values())

        pterms = []
        for r in (0, 2):
            tr = []
            for t, (_, _, per, _, _) in enumerate(tets):
                for v in range(4):
                    oth = [f for f in range(4) if f != v]
                    if par4([v] + oth) < 0:
                        oth[1], oth[2] = oth[2], oth[1]
                    for k in range(3):
                        cv = per[r][4 * v + oth[(k + 1) % 3]] - per[r][4 * v + oth[(k + 2) % 3]]
                        if cv:
                            tr.append((t, v, oth[k], cv))
            pterms.append(tr)

        zs = [mp.mpc(zr, zi) for _, _, _, zr, zi in tets]
        iu = mp.mpc(0, 1)
        half = mp.mpf(1) / mp.mpf(2)
        pm = [int(mp.floor(mp.im(sum(cv * mp.log(sh(zs[t], v, fc)) for t, v, fc, cv in tr)) / mp.pi + half)) for tr in pterms]
        for _ in range(5):
            eqs, jac = [], []
            for cls in ecls[:-1]:
                eqs.append(-2 * mp.pi * iu + sum(mp.log(sh(zs[t], u, v)) for t, u, v in cls))
                row = [mp.mpc(0)] * ntet
                for t, u, v in cls:
                    row[t] += dl(zs[t], u, v)
                jac.append(row)
            for ri, tr in enumerate(pterms):
                eqs.append(-iu * pm[ri] * mp.pi + sum(cv * mp.log(sh(zs[t], v, fc)) for t, v, fc, cv in tr))
                row = [mp.mpc(0)] * ntet
                for t, v, fc, cv in tr:
                    row[t] += cv * dl(zs[t], v, fc)
                jac.append(row)
            jm = mp.matrix(jac)
            dz = ((jm.H * jm) ** (-1)) * (jm.H * mp.matrix([[-x] for x in eqs]))
            for t in range(ntet):
                zs[t] += dz[t, 0]

        ratios = {(0, 0, 1): mp.mpc(1)}
        stk = [(0, 0, 1)]
        while stk:
            t, v, fo = stk.pop()
            cc = ratios[(t, v, fo)]
            oth = [x for x in range(4) if x != v]
            if par4([v] + oth) < 0:
                oth[1], oth[2] = oth[2], oth[1]
            ix = oth.index(fo)
            op, on = oth[(ix - 1) % 3], oth[(ix + 1) % 3]
            for tg, mu in ((op, abs(sh(zs[t], v, on))), (on, 1 / abs(sh(zs[t], v, op)))):
                if (t, v, tg) not in ratios:
                    ratios[(t, v, tg)] = cc * mu
                    stk.append((t, v, tg))
            nb, gl, _, _, _ = tets[t]
            nx = (nb[fo], gl[fo][v], gl[fo][fo])
            if nx not in ratios:
                ratios[nx] = cc
                stk.append(nx)

        tot_area = mp.mpf(0)
        for t in range(ntet):
            for v in range(4):
                oth = [f for f in range(4) if f != v]
                sa, sb, sc = ratios[(t, v, oth[0])], ratios[(t, v, oth[1])], ratios[(t, v, oth[2])]
                p_s = (sa + sb + sc) * half
                tot_area += mp.sqrt(p_s * (p_s - sa) * (p_s - sb) * (p_s - sc))
        sr = 1 / mp.sqrt(tot_area)
        for k in ratios:
            ratios[k] *= sr

        cverts = lambda z: [(mp.mpc(1), mp.mpc(0)), (mp.mpc(0), mp.mpc(1)), (mp.mpc(1), mp.mpc(1)), (z, mp.mpc(1))]
        def sscales(tt):
            cv = cverts(zs[tt])
            duw = lambda u, w: 1 / mp.sqrt(ratios[(tt, u, next(k for k in range(4) if k not in (u, w)))] * ratios[(tt, w, next(k for k in range(4) if k not in (u, w)))])
            dl_s = lambda u, w: abs(cv[u][0] * cv[w][1] - cv[u][1] * cv[w][0])
            r01, r02, r12 = duw(0, 1) / dl_s(0, 1), duw(0, 2) / dl_s(0, 2), duw(1, 2) / dl_s(1, 2)
            l0 = mp.sqrt(r01 * r02 / r12)
            return [l0, r01 / l0, r02 / l0, (duw(0, 3) / dl_s(0, 3)) / l0]

        def fmat(u0, u1, u2):
            d = u0[0] * u1[1] - u0[1] * u1[0]
            l0, l1 = (u2[0] * u1[1] - u2[1] * u1[0]) / d, (u0[0] * u2[1] - u0[1] * u2[0]) / d
            return mp.matrix([[l0 * u0[0], l1 * u1[0]], [l0 * u0[1], l1 * u1[1]]])

        def sl2_tr(src, dst):
            ms, md = fmat(*src), fmat(*dst)
            ds = ms[0, 0] * ms[1, 1] - ms[0, 1] * ms[1, 0]
            g = md * (mp.matrix([[ms[1, 1], -ms[0, 1]], [-ms[1, 0], ms[0, 0]]]) / ds)
            return g / mp.sqrt(g[0, 0] * g[1, 1] - g[0, 1] * g[1, 0])

        def det4_explicit(m):
            def det3(r0, r1, r2):
                return (
                    r0[0] * (r1[1] * r2[2] - r1[2] * r2[1])
                    - r0[1] * (r1[0] * r2[2] - r1[2] * r2[0])
                    + r0[2] * (r1[0] * r2[1] - r1[1] * r2[0])
                )
            return sum(
                ((-1) ** c) * m[0][c]
                * det3(
                    [r[:c] + r[c + 1:] for r in m[1:]][0],
                    [r[:c] + r[c + 1:] for r in m[1:]][1],
                    [r[:c] + r[c + 1:] for r in m[1:]][2],
                )
                for c in range(4)
            )

        bst = mp.matrix([[mp.mpc(1, 2), mp.mpc(-1, 1)], [mp.mpc(0, 1), mp.mpc(2, -1)]])
        bst = bst / mp.sqrt(bst[0, 0] * bst[1, 1] - bst[0, 1] * bst[1, 0])

        negs = []
        seen = set()
        for t in range(ntet):
            cvt, lst = cverts(zs[t]), sscales(t)
            vt = []
            for v in range(4):
                sp = bst * mp.matrix([[cvt[v][0] * lst[v]], [cvt[v][1] * lst[v]]])
                a, b = sp[0, 0], sp[1, 0]
                vt.append([(abs(a) ** 2 + abs(b) ** 2) * half, mp.re(a * mp.conj(b)), mp.im(a * mp.conj(b)), (abs(a) ** 2 - abs(b) ** 2) * half])
            nc = cramer4_normal(vt)
            nb, gl, _, _, _ = tets[t]
            for f in range(4):
                nti, p_f = nb[f], gl[f]
                nfi = p_f[f]
                if (t, f) in seen:
                    continue
                seen.add((t, f))
                seen.add((nti, nfi))
                us = [u for u in range(4) if u != f]
                cvn, lsn = cverts(zs[nti]), sscales(nti)
                gam = sl2_tr([cvn[p_f[u]] for u in us], [cvt[u] for u in us])
                sp4 = bst * (gam * mp.matrix([[cvn[nfi][0] * lsn[nfi]], [cvn[nfi][1] * lsn[nfi]]]))
                a4, b4 = sp4[0, 0], sp4[1, 0]
                v4 = [(abs(a4) ** 2 + abs(b4) ** 2) * half, mp.re(a4 * mp.conj(b4)), mp.im(a4 * mp.conj(b4)), (abs(a4) ** 2 - abs(b4) ** 2) * half]
                mg = (-nc[0] * v4[0] + nc[1] * v4[1] + nc[2] * v4[2] + nc[3] * v4[3]) - 1
                rows4 = [[vec[c] - vt[0][c] for c in range(4)] for vec in (vt[1], vt[2], vt[3], v4)]
                ud = abs(det4_explicit(rows4))
                if mg < -mp.mpf(10) ** (-25):
                    negs.append(-int(mp.nint(ud * ten6)))
        results[rec["name"]] = sorted(negs)
    assert results["s725"] == [-11742058, -11742058], results
    assert results["s726"] == [-11742058, -11742058], results
    return results


def main() -> None:
    self_path = Path(__file__).resolve()
    tree = ast.parse(self_path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Float literal: {node.value!r}")
    res = verify_pair_ep(self_path.parents[2])
    print("REFEREE_EP_MORSE_OK:", res)
    print("VERDICT PASS")


if __name__ == "__main__":
    main()
