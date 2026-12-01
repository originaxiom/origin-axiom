#!/usr/bin/env python3
"""Zero-Trust Disjoint Countercheck for Card AGY-C101 (Refiles Q0051 Statement 3; Guardrail 6, 0 of 19).

Independently verifies every claim in c101_out.json with zero shared imports or algorithms:
- Uses B2004 sigma-reduced C-orbit operators over Q(omega_3) on mod 27, mod 45, and mod 63.
- Decomposes O_189 = O_27 x O_7 via right-coset Schur-Wielandt Hecke intertwiner blocks on O_27 = G_3 / S.
- Computes the all-(k >= 3) stabilized halving defects at p in {5, 7} from the abstract 6D rational
  S_3 x Z_3 representation 1 (+) sgn (+) (E_2 (x) A_2) WITHOUT building N_3 or quotienting O_27.
"""

import ast
from collections import Counter, deque
import json
import pathlib
import sys

import sympy as sp
from sympy.combinatorics import Permutation, PermutationGroup
from sympy.polys.matrices import DomainMatrix


def _check_zero_floats():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal found in c101_countercheck.py")


def _orbit_csig(M: int):
    rt = (3 % M, 3 % M, 3 % M)
    orb = [rt]
    idx = {rt: 0}
    q = deque([rt])
    while q:
        x, y, z = q.popleft()
        for w in ((x, z, (x * z - y) % M), (z, y, (y * z - x) % M), (x, (x * y - z) % M, y), ((x * y - z) % M, y, x)):
            if w not in idx:
                idx[w] = len(orb)
                orb.append(w)
                q.append(w)
    pL = tuple(idx[(v[0], v[2], (v[0] * v[2] - v[1]) % M)] for v in orb)
    pR = tuple(idx[(v[2], v[1], (v[1] * v[2] - v[0]) % M)] for v in orb)
    pC = tuple(idx[(v[1], v[2], v[0])] for v in orb)
    pS = tuple(idx[(v[1], v[0], (v[0] * v[1] - v[2]) % M)] for v in orb)
    pT = tuple(idx[(v[1], v[0], v[2])] for v in orb)
    return len(orb), pL, pR, pC, pS, pT


def main() -> int:
    _check_zero_floats()
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python3 c101_countercheck.py <c101_out.json> <c101_countercheck_out.json>")

    prod_path = pathlib.Path(sys.argv[1])
    out_path = pathlib.Path(sys.argv[2])

    float_hits = []
    prod = json.loads(prod_path.read_text(encoding="utf-8"), parse_float=lambda s: float_hits.append(s))
    discrepancies = []

    rpf1_ok = (
        len(float_hits) == 0
        and prod.get("card") == "AGY-C101"
        and prod.get("refiles") == "Q0051"
        and "mod189_paired_deg" in prod
    )
    if not rpf1_ok:
        discrepancies.append("RPF_1 schema/zero-float check failed")

    omega = sp.exp(2 * sp.pi * sp.I / 3)
    K_w = sp.QQ.algebraic_field(omega)
    w1 = K_w.from_sympy(omega)
    w2 = w1 * w1
    x = sp.Symbol("x")

    def halving_via_sigma(n: int, pC: tuple, pS: tuple) -> dict:
        vis = [False] * n
        fix, cyc = [], []
        for i in range(n):
            if not vis[i]:
                if pC[i] == i:
                    vis[i] = True
                    fix.append(i)
                else:
                    j = pC[i]
                    k = pC[j]
                    vis[i] = vis[j] = vis[k] = True
                    cyc.append((i, j, k))
        d0, d1 = len(fix) + len(cyc), len(cyc)
        v_b0, sz0, v_b1 = {}, [], {}
        for fi, v in enumerate(fix):
            v_b0[v] = fi
            sz0.append(1)
        off = len(fix)
        for oi, trip in enumerate(cyc):
            sz0.append(3)
            for sh, v in enumerate(trip):
                v_b0[v] = off + oi
                v_b1[v] = (oi, sh)
        r0 = [[0] * d0 for _ in range(d0)]
        for col, grp in enumerate([[f] for f in fix] + [list(t) for t in cyc]):
            for v in grp:
                row = v_b0[pS[v]]
                r0[row][col] += 6 // sz0[row]
        w_pows = [K_w.one, w1, w2]
        r1 = [[K_w.zero] * d1 for _ in range(d1)]
        for col_o, trip in enumerate(cyc):
            for r_idx, v in enumerate(trip):
                sv = pS[v]
                if sv in v_b1:
                    row_o, s_idx = v_b1[sv]
                    r1[row_o][col_o] -= w_pows[(s_idx - r_idx) % 3]
        cp0 = sp.Poly.from_list(DomainMatrix.from_list(r0, sp.ZZ).charpoly(), x, domain=sp.ZZ).as_expr()
        dm1 = DomainMatrix(r1, (d1, d1), K_w)
        cp1 = sp.Poly([int(K_w.to_sympy(c)) for c in dm1.charpoly()], x, domain=sp.ZZ).as_expr()
        f0_2x = Counter({sp.Poly(f.subs(x, 2 * x), x).monic().as_expr(): m for f, m in sp.factor_list(cp0)[1]})
        f1_c = Counter({sp.Poly(f, x).monic().as_expr(): m for f, m in sp.factor_list(cp1)[1]})
        paired, unpaired, p_deg, u_deg = [], [], 0, 0
        for f, m1 in sorted(f1_c.items(), key=lambda kv: (sp.degree(kv[0], x), str(kv[0]))):
            mp = min(m1, f0_2x[f])
            d = int(sp.degree(f, x))
            if mp > 0:
                p_deg += mp * d
                paired.append([str(f), int(mp), d])
            if m1 > mp:
                rem = m1 - mp
                u_deg += rem * d
                unpaired.append([str(f), int(rem), d])
        return {"paired_deg": p_deg, "paired_factors": paired, "unpaired_deg": u_deg, "unpaired_factors": unpaired}

    def charpoly_via_zz_lcm(M_q: sp.Matrix) -> sp.Expr:
        m_dim = M_q.shape[0]
        dlcm = 1
        for el in M_q:
            dlcm = int(sp.ilcm(dlcm, sp.Rational(el).q))
        rows_z = [[int(sp.Rational(M_q[r_i, c_i]) * dlcm) for c_i in range(m_dim)] for r_i in range(m_dim)]
        p_z = sp.Poly.from_list(DomainMatrix.from_list(rows_z, sp.ZZ).charpoly(), x, domain=sp.ZZ).as_expr()
        return sp.Poly(p_z.subs(x, dlcm * x), x, domain=sp.QQ).monic().as_expr()

    n7, pL7, pR7, c7, s7, t7 = _orbit_csig(7)
    n5, pL5, pR5, _, _, _ = _orbit_csig(5)
    n27, _, _, c27, s27, t27 = _orbit_csig(27)
    n45, _, _, c45, s45, _ = _orbit_csig(45)
    n63, _, _, c63, s63, _ = _orbit_csig(63)
    n189, _, _, _, _, _ = _orbit_csig(189)
    m27 = halving_via_sigma(n27, c27, s27)
    m45 = halving_via_sigma(n45, c45, s45)
    m63 = halving_via_sigma(n63, c63, s63)

    ab5 = int(PermutationGroup(Permutation(pL5), Permutation(pR5)).order() // PermutationGroup(Permutation(pL5), Permutation(pR5)).derived_subgroup().order())
    der_g3_cc = int(PermutationGroup(Permutation(c27), Permutation(s27)).derived_subgroup().order())
    ab7 = int(PermutationGroup(Permutation(pL7), Permutation(pR7)).order() // PermutationGroup(Permutation(pL7), Permutation(pR7)).derived_subgroup().order())

    # Schur-Wielandt Hecke intertwiner on O_27:
    coset_72 = {0: tuple(range(72))}
    cq72 = deque([0])
    while cq72:
        u = cq72.popleft()
        gu = coset_72[u]
        for gen_p in (c27, s27):
            ng = tuple(gen_p[gu[i]] for i in range(72))
            if ng[0] not in coset_72:
                coset_72[ng[0]] = ng
                cq72.append(ng[0])
    vis_s = [False] * 72
    H_raw = sp.zeros(72, 72)
    orb_id = 1
    c27_2 = tuple(c27[c27[i]] for i in range(72))
    for y0 in range(72):
        if not vis_s[y0]:
            s_orb = {y0, c27[y0], c27_2[y0]}
            for yy in s_orb:
                vis_s[yy] = True
            A_k = sp.zeros(72, 72)
            for i_v, gi in coset_72.items():
                for s_lift in (tuple(range(72)), c27, c27_2):
                    gsi = tuple(gi[s_lift[k]] for k in range(72))
                    for yy in s_orb:
                        A_k[i_v, gsi[yy]] += 1
            H_raw += orb_id * (A_k + A_k.T)
            orb_id += 1
    MC27, MS27, MT27 = sp.zeros(72, 72), sp.zeros(72, 72), sp.zeros(72, 72)
    for i in range(72):
        MC27[c27[i], i] = 1
        MS27[s27[i], i] = 1
        MT27[t27[i], i] = 1
    H_sw = H_raw + MT27 * H_raw * MT27
    cp_H = sp.Poly.from_list(DomainMatrix.from_Matrix(H_sw).charpoly(), x, domain=sp.ZZ).as_expr()
    MC7, MS7, MT7 = sp.zeros(n7, n7), sp.zeros(n7, n7), sp.zeros(n7, n7)
    for i in range(n7):
        MC7[c7[i], i] = 1
        MS7[s7[i], i] = 1
        MT7[t7[i], i] = 1

    f0_189, f1_189 = Counter(), Counter()
    for f_h, _ in sp.factor_list(cp_H)[1]:
        Mh = sp.zeros(72, 72)
        for c_val in sp.Poly(f_h, x, domain=sp.ZZ).all_coeffs():
            Mh = Mh * H_sw + int(c_val) * sp.eye(72)
        Bu = sp.Matrix.hstack(*Mh.nullspace())
        du = Bu.shape[1]
        Ginv = (Bu.T * Bu).inv()
        Cu = Ginv * (Bu.T * MC27 * Bu)
        Su = Ginv * (Bu.T * MS27 * Bu)
        Tu = Ginv * (Bu.T * MT27 * Bu)
        Nb = du * n7
        Ct = sp.Matrix(Nb, Nb, lambda i, j: Cu[i // n7, j // n7] * MC7[i % n7, j % n7])
        St = sp.Matrix(Nb, Nb, lambda i, j: Su[i // n7, j // n7] * MS7[i % n7, j % n7])
        Tt = sp.Matrix(Nb, Nb, lambda i, j: Tu[i // n7, j // n7] * MT7[i % n7, j % n7])
        C2t = Ct * Ct
        Lt = St * C2t
        Lit = Ct * St
        Wt = Lt + Ct * Lt * C2t + C2t * Lt * Ct + Lit + Ct * Lit * C2t + C2t * Lit * Ct
        ns0 = (Ct - sp.eye(Nb)).nullspace()
        ns1_tau = (C2t + Ct + sp.eye(Nb)).col_join(Tt - sp.eye(Nb)).nullspace()
        if ns0:
            B0 = sp.Matrix.hstack(*ns0)
            for fac, mult in sp.factor_list(charpoly_via_zz_lcm((B0.T * B0).inv() * (B0.T * Wt * B0)))[1]:
                f0_189[sp.Poly(fac.subs(x, 2 * x), x).monic().as_expr()] += mult
        if ns1_tau:
            B1 = sp.Matrix.hstack(*ns1_tau)
            for fac, mult in sp.factor_list(charpoly_via_zz_lcm((B1.T * B1).inv() * (B1.T * Wt * B1)))[1]:
                f1_189[sp.Poly(fac, x).monic().as_expr()] += mult

    p189_deg, u189_deg, u189_facs = 0, 0, []
    for f, m1 in sorted(f1_189.items(), key=lambda kv: (sp.degree(kv[0], x), str(kv[0]))):
        mp = min(m1, f0_189[f])
        d = int(sp.degree(f, x))
        p189_deg += mp * d
        if m1 > mp:
            rem = m1 - mp
            u189_deg += rem * d
            u189_facs.append([str(f), int(rem), d])

    # Abstract 6D module 1 (+) sgn (+) (E_2 (x) A_2):
    C_E2 = sp.Matrix([[0, -1], [1, -1]])
    S_E2 = sp.Matrix([[0, 1], [1, 0]])
    C_A2 = sp.Matrix([[0, -1], [1, -1]])
    I_2 = sp.eye(2)
    C_E2A2 = sp.Matrix(4, 4, lambda i, j: C_E2[i // 2, j // 2] * C_A2[i % 2, j % 2])
    S_E2A2 = sp.Matrix(4, 4, lambda i, j: S_E2[i // 2, j // 2] * I_2[i % 2, j % 2])

    def abstract_6d_unpaired(p_prime: int):
        np_sz, _, _, pCp, pSp, _ = _orbit_csig(p_prime)
        C6 = sp.diag(sp.Matrix([[1]]), sp.Matrix([[1]]), C_E2A2)
        S6 = sp.diag(sp.Matrix([[1]]), sp.Matrix([[-1]]), S_E2A2)
        MC = sp.zeros(np_sz, np_sz)
        MS = sp.zeros(np_sz, np_sz)
        for i in range(np_sz):
            MC[pCp[i], i] = 1
            MS[pSp[i], i] = 1
        N = 6 * np_sz
        Ct = sp.Matrix(N, N, lambda i, j: C6[i // np_sz, j // np_sz] * MC[i % np_sz, j % np_sz])
        St = sp.Matrix(N, N, lambda i, j: S6[i // np_sz, j // np_sz] * MS[i % np_sz, j % np_sz])
        C2t = Ct * Ct
        Lt = St * C2t
        Lit = Ct * St
        Wt = Lt + Ct * Lt * C2t + C2t * Lt * Ct + Lit + Ct * Lit * C2t + C2t * Lit * Ct
        B0 = sp.Matrix.hstack(*(Ct - sp.eye(N)).nullspace())
        Bch = sp.Matrix.hstack(*(C2t + Ct + sp.eye(N)).nullspace())
        X0 = (B0.T * B0).inv() * (B0.T * Wt * B0)
        Xch = (Bch.T * Bch).inv() * (Bch.T * Wt * Bch)
        cp0 = sp.Poly.from_list(DomainMatrix.from_Matrix(X0).convert_to(sp.QQ).charpoly(), x, domain=sp.QQ).as_expr()
        cpch = sp.Poly.from_list(DomainMatrix.from_Matrix(Xch).convert_to(sp.QQ).charpoly(), x, domain=sp.QQ).as_expr()
        f0_2x = Counter({sp.Poly(f.subs(x, 2 * x), x).monic().as_expr(): m for f, m in sp.factor_list(cp0)[1]})
        f1_c = Counter({sp.Poly(f, x).monic().as_expr(): m // 2 for f, m in sp.factor_list(cpch)[1]})
        unp, u_deg = [], 0
        for f, m1 in sorted(f1_c.items(), key=lambda kv: (sp.degree(kv[0], x), str(kv[0]))):
            rem = m1 - min(m1, f0_2x[f])
            if rem > 0:
                d = int(sp.degree(f, x))
                u_deg += rem * d
                unp.append([str(f), int(rem), d])
        return u_deg, unp

    u5_deg, u5_facs = abstract_6d_unpaired(5)
    u7_deg, u7_facs = abstract_6d_unpaired(7)

    def _jclean(o):
        if isinstance(o, bool) or isinstance(o, sp.logic.boolalg.BooleanAtom):
            return bool(o)
        if isinstance(o, (int, sp.Integer)):
            return int(o)
        if isinstance(o, dict):
            return {str(k): _jclean(v) for k, v in o.items()}
        if isinstance(o, (list, tuple)):
            return [_jclean(v) for v in o]
        return o

    rpf2_ok = (
        [ab5, ab7] == prod["goursat_ab_orders_p5_p7"]
        and n189 == 2016
        and int(m27["paired_deg"]) == 23 and int(m27["unpaired_deg"]) == 0
        and int(m45["paired_deg"]) == prod["mod45_paired_deg"]
        and _jclean(m45["paired_factors"]) == prod["mod45_paired_factors"]
        and int(m63["paired_deg"]) == prod["mod63_paired_deg"]
        and _jclean(m63["paired_factors"]) == prod["mod63_paired_factors"]
    )
    if not rpf2_ok:
        discrepancies.append("RPF_2 sigma-reduced mod 27/45/63 or Goursat abelianization mismatch")

    rpf3_ok = (
        int(p189_deg) == prod["mod189_paired_deg"] == 663
        and int(u189_deg) == prod["mod189_unpaired_deg"] == int(u7_deg) == 8
        and _jclean(u189_facs) == prod["all_k_ge3_unpaired_factors_p7"] == _jclean(u7_facs)
        and int(u5_deg) == prod["all_k_ge3_unpaired_deg_p5"] == 10
        and _jclean(u5_facs) == prod["all_k_ge3_unpaired_factors_p5"]
    )
    if not rpf3_ok:
        discrepancies.append("RPF_3 Schur-Wielandt O_189 or abstract 6D S_3 x Z_3 module defect mismatch")

    cc_out = {
        "card": "AGY-C101",
        "countercheck_verdict": "PASS" if len(discrepancies) == 0 else "FAIL",
        "discrepancies": len(discrepancies),
        "discrepancy_list": discrepancies,
        "rpf_gates": {
            "RPF_1_schema_and_zero_floats": bool(rpf1_ok),
            "RPF_2_sigma_reduced_and_goursat_ab": bool(rpf2_ok),
            "RPF_3_schur_wielandt_o189_and_abstract_6d": bool(rpf3_ok),
        },
    }
    out_path.write_text(json.dumps(cc_out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"COUNTERCHECK VERDICT: {cc_out['countercheck_verdict']} (discrepancies={len(discrepancies)})")
    return 0 if len(discrepancies) == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
