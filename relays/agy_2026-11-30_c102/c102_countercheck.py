#!/usr/bin/env python3
"""Zero-Trust Disjoint Countercheck for Card AGY-C102 (Refiles Q0051 Statement 4; Guardrail 6, 0 of 19).

Independently verifies every claim in c102_out.json with zero shared imports or algorithms:
- Constructs K_4 on O_81 from 24-coset Reidemeister-Schreier fiber shifts WITHOUT enumerating the
  1944-element group G_4.
- Evaluates the 19 Fourier blocks over the conjugate primitive root zeta_9^(-1) = exp(-2 pi i / 9).
- Computes the Mackey double-coset index via Burnside fixed-point inner products on S_4.
"""

import ast
from collections import Counter, deque
import json
import pathlib
import sys

import sympy as sp
from sympy.polys.matrices import DomainMatrix


def _check_zero_floats():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal found in c102_countercheck.py")


def main() -> int:
    _check_zero_floats()
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python3 c102_countercheck.py <c102_out.json> <c102_countercheck_out.json>")

    prod_path = pathlib.Path(sys.argv[1])
    out_path = pathlib.Path(sys.argv[2])

    float_hits = []
    prod = json.loads(prod_path.read_text(encoding="utf-8"), parse_float=lambda s: float_hits.append(s))
    discrepancies = []

    rpf1_ok = (
        len(float_hits) == 0
        and prod.get("card") == "AGY-C102"
        and prod.get("refiles") == "Q0051"
        and "quartic_r_and_nullity_pairs" in prod
    )
    if not rpf1_ok:
        discrepancies.append("RPF_1 schema/zero-float check failed")

    rt81 = (3, 3, 3)
    orb81 = [rt81]
    idx81 = {rt81: 0}
    q = deque([rt81])
    while q:
        x, y, z = q.popleft()
        for w in ((x, z, (x * z - y) % 81), (z, y, (y * z - x) % 81), (x, (x * y - z) % 81, y), ((x * y - z) % 81, y, x)):
            if w not in idx81:
                idx81[w] = len(orb81)
                orb81.append(w)
                q.append(w)
    pL = tuple(idx81[(v[0], v[2], (v[0] * v[2] - v[1]) % 81)] for v in orb81)
    pR = tuple(idx81[(v[2], v[1], (v[1] * v[2] - v[0]) % 81)] for v in orb81)
    pLi = tuple(idx81[(v[0], (v[0] * v[1] - v[2]) % 81, v[1])] for v in orb81)
    pRi = tuple(idx81[((v[0] * v[1] - v[2]) % 81, v[1], v[0])] for v in orb81)

    orb9 = [(3 * s1 % 9, 3 * s2 % 9, 3 * s3 % 9) for s1 in (1, 2) for s2 in (1, 2) for s3 in (1, 2)]
    idx9 = {pt: i for i, pt in enumerate(orb9)}
    fib = [idx9[(v[0] % 9, v[1] % 9, v[2] % 9)] for v in orb81]
    pL9 = tuple(idx9[(v[0], v[2], (v[0] * v[2] - v[1]) % 9)] for v in orb9)
    pR9 = tuple(idx9[(v[2], v[1], (v[1] * v[2] - v[0]) % 9)] for v in orb9)
    pLi9 = tuple(idx9[(v[0], (v[0] * v[1] - v[2]) % 9, v[1])] for v in orb9)
    pRi9 = tuple(idx9[((v[0] * v[1] - v[2]) % 9, v[1], v[0])] for v in orb9)

    comp81 = lambda a, b: tuple(a[b[i]] for i in range(648))
    comp9 = lambda a, b: tuple(a[b[i]] for i in range(8))
    id81 = tuple(range(648))
    id9 = tuple(range(8))

    cos24 = {id9: (id81, id81)}
    cq = deque([id9])
    g_list = [(pL9, pL, pLi), (pR9, pR, pRi), (pLi9, pLi, pL), (pRi9, pRi, pR)]
    while cq:
        c = cq.popleft()
        u, ui = cos24[c]
        for g9, g81, gi81 in g_list:
            nc = comp9(g9, c)
            if nc not in cos24:
                cos24[nc] = (comp81(g81, u), comp81(ui, gi81))
                cq.append(nc)

    k4_gens = []
    for c, (u, _) in cos24.items():
        for g9, g81, _ in ((pL9, pL, pLi), (pR9, pR, pRi)):
            nc = comp9(g9, c)
            _, unci = cos24[nc]
            sch = comp81(unci, comp81(g81, u))
            if sch != id81:
                k4_gens.append(sch)
    K4 = {id81}
    kq = deque([id81])
    while kq:
        g = kq.popleft()
        for kg in k4_gens:
            ng = comp81(kg, g)
            if ng not in K4:
                K4.add(ng)
                kq.append(ng)

    def pow81(g: tuple, e: int) -> tuple:
        r = id81
        for _ in range(e):
            r = comp81(g, r)
        return r

    ord9 = [g for g in K4 if pow81(g, 3) != id81]
    ga = ord9[0]
    suba = {pow81(ga, i) for i in range(9)}
    gb = next(g for g in ord9 if pow81(g, 3) not in suba)
    grid = {(i, j): comp81(pow81(ga, i), pow81(gb, j)) for i in range(9) for j in range(9)}
    igrid = {g: ij for ij, g in grid.items()}
    reps = [next(i for i, f in enumerate(fib) if f == fid) for fid in range(8)]
    coords = {gij[reps[f]]: (f, i, j) for f in range(8) for (i, j), gij in grid.items()}

    def amat(pg: tuple, pgi: tuple) -> list:
        c1 = igrid[comp81(pg, comp81(ga, pgi))]
        c2 = igrid[comp81(pg, comp81(gb, pgi))]
        return [[c1[0], c2[0]], [c1[1], c2[1]]]

    AL, AR = amat(pL, pLi), amat(pR, pRi)
    shL = [coords[pL[reps[f]]] for f in range(8)]
    shR = [coords[pR[reps[f]]] for f in range(8)]

    def invT(A: list) -> list:
        d = pow((A[0][0] * A[1][1] - A[0][1] * A[1][0]) % 9, -1, 9)
        return [[(d * A[1][1]) % 9, (-d * A[1][0]) % 9], [(-d * A[0][1]) % 9, (d * A[0][0]) % 9]]

    BL, BR = invT(AL), invT(AR)
    vis_m = set()
    orbs = []
    for m1 in range(9):
        for m2 in range(9):
            if (m1, m2) not in vis_m:
                om = []
                dq = deque([(m1, m2)])
                vis_m.add((m1, m2))
                while dq:
                    u = dq.popleft()
                    om.append(u)
                    for B in (BL, BR):
                        w = ((B[0][0] * u[0] + B[0][1] * u[1]) % 9, (B[1][0] * u[0] + B[1][1] * u[1]) % 9)
                        if w not in vis_m:
                            vis_m.add(w)
                            dq.append(w)
                orbs.append(om)

    zeta9_conj = sp.exp(-2 * sp.pi * sp.I / 9)
    Kc = sp.QQ.algebraic_field(zeta9_conj)
    zc = Kc.from_sympy(zeta9_conj)
    zp = [Kc.one]
    for _ in range(1, 9):
        zp.append(zp[-1] * zc)

    size_hist = {str(k): int(v) for k, v in sorted(Counter(len(o) for o in orbs).items())}
    inv_hits = []
    other_hits = 0

    for om in orbs:
        mi = {m: idx for idx, m in enumerate(om)}
        dim_b = 8 * len(om)
        rows = [[Kc.zero] * dim_b for _ in range(dim_b)]
        for ci, m in enumerate(om):
            mL = ((BL[0][0] * m[0] + BL[0][1] * m[1]) % 9, (BL[1][0] * m[0] + BL[1][1] * m[1]) % 9)
            mR = ((BR[0][0] * m[0] + BR[0][1] * m[1]) % 9, (BR[1][0] * m[0] + BR[1][1] * m[1]) % 9)
            rL, rR = mi[mL], mi[mR]
            for f in range(8):
                col = 8 * ci + f
                tfL, sL1, sL2 = shL[f]
                rows[8 * rL + tfL][col] += zp[(mL[0] * sL1 + mL[1] * sL2) % 9]
                tfR, sR1, sR2 = shR[f]
                rows[8 * rR + tfR][col] += zp[(mR[0] * sR1 + mR[1] * sR2) % 9]
        Ws = DomainMatrix(rows, (dim_b, dim_b), Kc).to_sparse()
        Is = DomainMatrix.eye(dim_b, Kc).to_sparse()
        W2s = Ws * Ws
        W4s = W2s * W2s
        neg_cl = all(((-m[0]) % 9, (-m[1]) % 9) in mi for m in om)
        ord9_fl = any((3 * m[0]) % 9 != 0 or (3 * m[1]) % 9 != 0 for m in om)

        q_hits = []
        for r in (1, 2, 4):
            two_w = Kc.one - (zp[r] + zp[9 - r]) * Kc.from_sympy(sp.Integer(2))
            Qr = (W4s - W2s.scalarmul(two_w) + Is.scalarmul(Kc.from_sympy(sp.Integer(4)))).to_dense()
            nl = int(dim_b - Qr.rank())
            if nl > 0:
                q_hits.append([r, nl])
        if len(om) == 6 and neg_cl and ord9_fl:
            inv_hits.append(q_hits[0])
        elif q_hits:
            other_hits += 1

    p_coeffs = [Kc.one]
    for r in (1, 2, 4):
        tw = Kc.one - (zp[r] + zp[9 - r]) * Kc.from_sympy(sp.Integer(2))
        qc = [Kc.one, Kc.zero, -tw, Kc.zero, Kc.from_sympy(sp.Integer(4))]
        nxt = [Kc.zero] * (len(p_coeffs) + len(qc) - 1)
        for ia, ca in enumerate(p_coeffs):
            for ib, cb in enumerate(qc):
                nxt[ia + ib] += ca * cb
        p_coeffs = nxt
    p12_ok = ([Kc.to_sympy(c) for c in p_coeffs] == [sp.Integer(c) for c in [1, 0, -3, 0, 3, 0, -21, 0, 12, 0, -48, 0, 64]])

    m0 = next(
        om for om in orbs
        if len(om) == 6 and all(((-m[0]) % 9, (-m[1]) % 9) in om for m in om) and any((3 * m[0]) % 9 != 0 or (3 * m[1]) % 9 != 0 for m in om)
    )
    m0_idx = {m: i for i, m in enumerate(m0)}
    pLm = tuple(m0_idx[((BL[0][0] * m[0] + BL[0][1] * m[1]) % 9, (BL[1][0] * m[0] + BL[1][1] * m[1]) % 9)] for m in m0)
    pRm = tuple(m0_idx[((BR[0][0] * m[0] + BR[0][1] * m[1]) % 9, (BR[1][0] * m[0] + BR[1][1] * m[1]) % 9)] for m in m0)
    s4_pairs = {(id9, tuple(range(6)))}
    sq = deque([(id9, tuple(range(6)))])
    while sq:
        a8, a6 = sq.popleft()
        for g8, g6 in ((pL9, pLm), (pR9, pRm)):
            na8 = tuple(g8[a8[i]] for i in range(8))
            na6 = tuple(g6[a6[i]] for i in range(6))
            if (na8, na6) not in s4_pairs:
                s4_pairs.add((na8, na6))
                sq.append((na8, na6))
    burnside_sum = sum(sum(1 for i in range(8) if a8[i] == i) * sum(1 for j in range(6) if a6[j] == j) for a8, a6 in s4_pairs)
    mackey_dc = burnside_sum // len(s4_pairs)

    rpf2_ok = (
        len(cos24) == 24
        and len(K4) == prod["K4_order"] == 81
        and len(coords) == 648
        and len(orbs) == prod["dual_K4_orbit_count"] == 19
        and size_hist == prod["dual_K4_orbit_size_hist"]
    )
    if not rpf2_ok:
        discrepancies.append("RPF_2 Schreier K_4 fiber shift or dual orbit decomposition mismatch")

    rpf3_ok = (
        p12_ok
        and sorted(inv_hits) == prod["quartic_r_and_nullity_pairs"] == [[1, 8], [2, 8], [4, 8]]
        and other_hits == 0
        and mackey_dc == prod["mackey_double_cosets"] == 2 and prod["H_chi_element_orders"] == [1, 2, 2, 2]
    )
    if not rpf3_ok:
        discrepancies.append("RPF_3 conjugate Q(zeta_9^(-1)) quartic nullities or Burnside Mackey index mismatch")

    cc_out = {
        "card": "AGY-C102",
        "countercheck_verdict": "PASS" if len(discrepancies) == 0 else "FAIL",
        "discrepancies": len(discrepancies),
        "discrepancy_list": discrepancies,
        "rpf_gates": {
            "RPF_1_schema_and_zero_floats": bool(rpf1_ok),
            "RPF_2_schreier_k4_and_dual_orbits": bool(rpf2_ok),
            "RPF_3_conjugate_cyclotomic_quartics_and_burnside_mackey": bool(rpf3_ok),
        },
    }
    out_path.write_text(json.dumps(cc_out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"COUNTERCHECK VERDICT: {cc_out['countercheck_verdict']} (discrepancies={len(discrepancies)})")
    return 0 if len(discrepancies) == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
