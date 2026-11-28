#!/usr/bin/env python3
"""Independent zero-shared-code verification and E7/E8 self-conjugacy extension of Q0040 (P-581)."""
from fractions import Fraction as Fr
import itertools
import json
import math
import pathlib
import sys
import numpy as np
import sympy as sp

from census_k_table import load_census_k


class FiniteGroup:
    def __init__(self, elements, mul_fn, ident):
        self.els = list(elements)
        self.n = len(self.els)
        idx = {e: i for i, e in enumerate(self.els)}
        self.table = np.array([[idx[mul_fn(a, b)] for b in self.els] for a in self.els], dtype=np.int64)
        self.id_idx = idx[ident]
        self.inv = np.array([int(np.where(self.table[i] == self.id_idx)[0][0]) for i in range(self.n)], dtype=np.int64)
        self.class_reps, self.class_sizes = self._conjugacy_classes()
        self.aut_size = self._automorphism_order()

    def closure(self, gens):
        seen = {self.id_idx}
        stack = [self.id_idx]
        while stack:
            cur = stack.pop()
            for g in gens:
                nxt = int(self.table[cur, g])
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append(nxt)
        return seen

    def _conjugacy_classes(self):
        visited = set()
        reps, sizes = [], []
        for x in range(self.n):
            if x in visited:
                continue
            cls = {int(self.table[self.table[g, x], self.inv[g]]) for g in range(self.n)}
            visited |= cls
            reps.append(x)
            sizes.append(len(cls))
        return reps, sizes

    def _elem_order(self, x):
        cur = x
        k = 1
        while cur != self.id_idx:
            cur = int(self.table[cur, x])
            k += 1
        return k

    def _automorphism_order(self):
        gen_tuple = None
        for r in (1, 2, 3):
            for cand in itertools.product(range(self.n), repeat=r):
                if len(self.closure(cand)) == self.n:
                    gen_tuple = cand
                    break
            if gen_tuple is not None:
                break
        words = {self.id_idx: ()}
        queue = [self.id_idx]
        while queue:
            nxt_q = []
            for s in queue:
                for gi, g in enumerate(gen_tuple):
                    t = int(self.table[s, g])
                    if t not in words:
                        words[t] = words[s] + (gi,)
                        nxt_q.append(t)
            queue = nxt_q
        orders = [self._elem_order(g) for g in gen_tuple]
        pools = [[h for h in range(self.n) if self._elem_order(h) == o] for o in orders]
        aut_cnt = 0
        for imgs in itertools.product(*pools):
            phi = np.empty(self.n, dtype=np.int64)
            for el, w in words.items():
                v = self.id_idx
                for step in w:
                    v = int(self.table[v, imgs[step]])
                phi[el] = v
            if len(set(phi.tolist())) == self.n and np.array_equal(
                phi[self.table], self.table[phi[:, None], phi[None, :]]
            ):
                aut_cnt += 1
        return aut_cnt


def build_target_groups():
    def sl2_fp(p):
        els = [t for t in itertools.product(range(p), repeat=4) if (t[0] * t[3] - t[1] * t[2]) % p == 1]
        mul = lambda x, y: (
            (x[0] * y[0] + x[1] * y[2]) % p,
            (x[0] * y[1] + x[1] * y[3]) % p,
            (x[2] * y[0] + x[3] * y[2]) % p,
            (x[2] * y[1] + x[3] * y[3]) % p,
        )
        return FiniteGroup(els, mul, (1, 0, 0, 1))

    # Binary octahedral 2O inside Q(sqrt(2)) quaternions: pair (a, b) represents a + b*sqrt(2)
    f_mul = lambda x, y: (x[0] * y[0] + 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])
    f_add = lambda *xs: (sum(x[0] for x in xs), sum(x[1] for x in xs))
    f_neg = lambda x: (-x[0], -x[1])
    q_mul = lambda p, q: (
        f_add(f_mul(p[0], q[0]), f_neg(f_mul(p[1], q[1])), f_neg(f_mul(p[2], q[2])), f_neg(f_mul(p[3], q[3]))),
        f_add(f_mul(p[0], q[1]), f_mul(p[1], q[0]), f_mul(p[2], q[3]), f_neg(f_mul(p[3], q[2]))),
        f_add(f_mul(p[0], q[2]), f_neg(f_mul(p[1], q[3])), f_mul(p[2], q[0]), f_mul(p[3], q[1])),
        f_add(f_mul(p[0], q[3]), f_mul(p[1], q[2]), f_neg(f_mul(p[2], q[1])), f_mul(p[3], q[0])),
    )
    z0, one_f, half_f, r2_half = (Fr(0), Fr(0)), (Fr(1), Fr(0)), (Fr(1, 2), Fr(0)), (Fr(0), Fr(1, 2))
    q_one = (one_f, z0, z0, z0)
    q_gens = [(z0, one_f, z0, z0), (half_f, half_f, half_f, half_f), (r2_half, r2_half, z0, z0)]
    els_2o = {q_one}
    stk = [q_one]
    while stk:
        cur = stk.pop()
        for g in q_gens:
            nxt = q_mul(cur, g)
            if nxt not in els_2o:
                els_2o.add(nxt)
                stk.append(nxt)

    ab_group = lambda p, r: FiniteGroup(
        list(itertools.product(range(p), repeat=r)),
        lambda x, y: tuple((a + b) % p for a, b in zip(x, y)),
        tuple([0] * r),
    )
    return {
        "2T": sl2_fp(3),
        "2O": FiniteGroup(sorted(els_2o), q_mul, q_one),
        "2I": sl2_fp(5),
        "Z3": ab_group(3, 1),
        "Z2_3": ab_group(2, 3),
    }


def surjection_classes(grp, gens, rels):
    k = len(gens)
    g_map = {g: i for i, g in enumerate(gens)}
    tail = np.array(list(itertools.product(range(grp.n), repeat=k - 1)), dtype=np.int64).reshape(-1, k - 1)
    total = 0
    for rep, csize in zip(grp.class_reps, grp.class_sizes):
        cand = np.concatenate([np.full((tail.shape[0], 1), rep, dtype=np.int64), tail], axis=1)
        valid = np.ones(cand.shape[0], dtype=bool)
        for word in rels:
            acc = np.full(cand.shape[0], grp.id_idx, dtype=np.int64)
            for ch in word:
                col = cand[:, g_map[ch.lower()]]
                acc = grp.table[acc, col if ch.islower() else grp.inv[col]]
            valid &= acc == grp.id_idx
        for hom in cand[valid]:
            if len(grp.closure([int(x) for x in hom])) == grp.n:
                total += csize
    assert total % grp.aut_size == 0
    return total, total // grp.aut_size


def h1_f3_rank(gens, rels):
    if not rels:
        return len(gens)
    mat = sp.Matrix([[w.count(g) - w.count(g.upper()) for g in gens] for w in rels])
    # Rank over GF(3)
    a = [[int(mat[r, c]) % 3 for c in range(len(gens))] for r in range(len(rels))]
    rk = 0
    for c in range(len(gens)):
        piv = next((i for i in range(rk, len(a)) if a[i][c] != 0), None)
        if piv is None:
            continue
        a[rk], a[piv] = a[piv], a[rk]
        inv = 1 if a[rk][c] == 1 else 2
        a[rk] = [(x * inv) % 3 for x in a[rk]]
        for i in range(len(a)):
            if i != rk and a[i][c] != 0:
                fac = a[i][c]
                a[i] = [(x - fac * y) % 3 for x, y in zip(a[i], a[rk])]
        rk += 1
    return len(gens) - rk


def check_post_e6_and_chirality():
    # 1. Exact Z_6 kernel of (A, B, exp(2 pi i q)) -> diag(A e^{-4 pi i q}, B e^{6 pi i q}) in S(U(3) x U(2))
    need = math.gcd(3 * 2, 2 * 3)
    ker = [
        (al, be, Fr(n, need))
        for al in (Fr(0), Fr(1, 3), Fr(2, 3))
        for be in (Fr(0), Fr(1, 2))
        for n in range(need)
        if (al - 2 * Fr(n, need)) % 1 == 0 and (be + 3 * Fr(n, need)) % 1 == 0
    ]
    z6_ok = len(ker) == 6 and any(all((k * x) % 1 == 0 for x in g) is False for g in ker for k in (1, 2, 3))

    # 2. Traceless commutant of su(3) (+) su(2) inside su(5) and sin^2(theta_W) = 3/8
    x_mat = sp.Matrix(5, 5, lambda r, c: sp.Symbol(f"m_{r}_{c}"))
    su32_gens = []
    for a, b in ((0, 1), (1, 2), (3, 4)):
        e1 = sp.zeros(5, 5)
        e1[a, b] = 1
        e1[b, a] = 1
        e2 = sp.zeros(5, 5)
        e2[a, b] = sp.I
        e2[b, a] = -sp.I
        su32_gens.extend([e1, e2])
    su32_gens.extend([sp.diag(1, -1, 0, 0, 0), sp.diag(0, 1, -1, 0, 0), sp.diag(0, 0, 0, 1, -1)])
    eqs = [entry for g in su32_gens for entry in list(x_mat * g - g * x_mat)] + [x_mat.trace()]
    sol = sp.solve(eqs, list(x_mat), dict=True)[0]
    y_sub = x_mat.subs(sol)
    free = sorted(y_sub.free_symbols, key=str)
    y_eval = y_sub.subs({free[0]: 1})
    diag_scaled = [int(sp.nsimplify(y_eval[i, i] / y_eval[0, 0] * 2)) for i in range(5)]
    off_zero = all(y_eval[i, j] == 0 for i in range(5) for j in range(5) if i != j)
    t3 = [Fr(0), Fr(0), Fr(0), Fr(1, 2), Fr(-1, 2)]
    yv = [Fr(-d, 6) for d in diag_scaled]
    q_el = [t + y for t, y in zip(t3, yv)]
    sin2_w = sum(t * t for t in t3) / sum(q * q for q in q_el)

    # 3. Algebraic chirality extension: E6 minuscule 27 is complex (-W27 != W27),
    # whereas E7 minuscule 56 (-W56 == W56) and E8 minimal 248 (-Phi_E8 == Phi_E8) are self-conjugate.
    def minuscule_orbit(cartan, hw):
        seen = {hw}
        q = [hw]
        rk = len(cartan)
        while q:
            mu = q.pop(0)
            for i in range(rk):
                if mu[i] == 1:
                    nu = tuple(mu[j] - cartan[i][j] for j in range(rk))
                    if nu not in seen:
                        seen.add(nu)
                        q.append(nu)
        return seen

    c_e6 = [
        [2, -1, 0, 0, 0, 0],
        [-1, 2, -1, 0, 0, 0],
        [0, -1, 2, -1, 0, -1],
        [0, 0, -1, 2, -1, 0],
        [0, 0, 0, -1, 2, 0],
        [0, 0, -1, 0, 0, 2],
    ]
    c_e7 = [
        [2, -1, 0, 0, 0, 0, 0],
        [-1, 2, -1, 0, 0, 0, 0],
        [0, -1, 2, -1, 0, 0, -1],
        [0, 0, -1, 2, -1, 0, 0],
        [0, 0, 0, -1, 2, -1, 0],
        [0, 0, 0, 0, -1, 2, 0],
        [0, 0, -1, 0, 0, 0, 2],
    ]
    w27 = minuscule_orbit(c_e6, (1, 0, 0, 0, 0, 0))
    w56 = minuscule_orbit(c_e7, (0, 0, 0, 0, 0, 1, 0))
    e6_self_dual = {tuple(-x for x in w) for w in w27} == w27
    e7_self_dual = {tuple(-x for x in w) for w in w56} == w56
    # E8 roots (240 roots + 8 zero Cartan weights = 248 adjoint)
    e8_roots = set()
    for i, j in itertools.combinations(range(8), 2):
        for si, sj in itertools.product((1, -1), repeat=2):
            v = [Fr(0)] * 8
            v[i], v[j] = Fr(si), Fr(sj)
            e8_roots.add(tuple(v))
    for signs in itertools.product((1, -1), repeat=8):
        if signs.count(-1) % 2 == 0:
            e8_roots.add(tuple(Fr(s, 2) for s in signs))
    e8_self_dual = {tuple(-x for x in r) for r in e8_roots} == e8_roots and len(e8_roots) + 8 == 248

    return {
        "z6_ok": z6_ok and len(ker) == 6,
        "commutant_ok": len(free) == 1 and off_zero and diag_scaled == [2, 2, 2, -3, -3],
        "sin2_w": sin2_w,
        "chirality": (len(w27), e6_self_dual, len(w56), e7_self_dual, len(e8_roots) + 8, e8_self_dual),
    }


def find_repo_root():
    for start in (pathlib.Path(__file__).resolve().parent, pathlib.Path.cwd().resolve()):
        for d in (start, *start.parents):
            if (d / "frontier").is_dir() and (d / "GENESIS.md").is_file():
                return d
    return None


def run_census_audit(corrupt_first_relators=False):
    rows = load_census_k()
    if corrupt_first_relators:
        for r in rows:
            r["rels"] = [(w[0].swapcase() + w[1:]) if w else w for w in r["rels"]]
    groups = build_target_groups()
    assert (groups["2T"].n, groups["2T"].aut_size) == (24, 24)
    assert (groups["2O"].n, groups["2O"].aut_size) == (48, 48)
    assert (groups["2I"].n, groups["2I"].aut_size) == (120, 120)

    out_rows = []
    for r in rows:
        gens, rels = r["gens"], r["rels"]
        z3_surj, z3_cls = surjection_classes(groups["Z3"], gens, rels)
        rec = {
            "name": r["name"],
            "tets": r["tets"],
            "ngens": len(gens),
            "2T": surjection_classes(groups["2T"], gens, rels)[1],
            "2O": surjection_classes(groups["2O"], gens, rels)[1],
            "2I": surjection_classes(groups["2I"], gens, rels)[1],
            "Z3": z3_cls,
            "Z3_surj": z3_surj,
            "Z3_expected": 3 ** h1_f3_rank(gens, rels) - 1,
            "Z2_3": surjection_classes(groups["Z2_3"], gens, rels)[1],
        }
        out_rows.append(rec)

    root = find_repo_root()
    agree_400 = None
    if root is not None:
        b993_path = root / "frontier" / "B993_cornerstone_verified" / "verification" / "sl23_baserate.json"
        if b993_path.is_file():
            b993 = json.loads(b993_path.read_text(encoding="utf-8"))
            ref = {x["name"]: x["classes"] for x in b993["rows"]}
            agree_400 = sum(1 for x in out_rows if x["name"] in ref and x["2T"] == ref[x["name"]])

    post = check_post_e6_and_chirality()
    by_tets = {
        t: (sum(1 for x in out_rows if x["tets"] == t and x["2T"] >= 1), sum(1 for x in out_rows if x["tets"] == t))
        for t in sorted({x["tets"] for x in out_rows})
    }
    m004 = next(x for x in out_rows if x["name"] == "m004")
    return {
        "N": len(out_rows),
        "e6_cnt": sum(1 for x in out_rows if x["2T"] >= 1),
        "eq2_cnt": sum(1 for x in out_rows if x["2T"] == 2),
        "e7_cnt": sum(1 for x in out_rows if x["2O"] >= 1),
        "e8_cnt": sum(1 for x in out_rows if x["2I"] >= 1),
        "any_exc": sum(1 for x in out_rows if (x["2T"] + x["2O"] + x["2I"]) >= 1),
        "by_tets": by_tets,
        "m004": (m004["2T"], m004["2O"], m004["2I"], m004["Z3"]),
        "agree_400": agree_400,
        "z3_all": all(x["Z3"] >= 1 and x["Z3_surj"] == x["Z3_expected"] for x in out_rows),
        "z2_3_two_gen_zero": all(x["Z2_3"] == 0 for x in out_rows if x["ngens"] == 2),
        "two_gen_cnt": sum(1 for x in out_rows if x["ngens"] == 2),
        "post": post,
    }


def main():
    res = run_census_audit(corrupt_first_relators=False)
    assert res["N"] == 1199
    assert (res["e6_cnt"], res["eq2_cnt"], res["e7_cnt"], res["e8_cnt"], res["any_exc"]) == (384, 304, 362, 609, 926)
    assert res["by_tets"] == {2: (2, 2), 3: (1, 9), 4: (21, 52), 5: (74, 223), 6: (286, 913)}
    assert res["m004"] == (2, 0, 0, 1)
    assert res["agree_400"] == 400
    assert res["z3_all"] and res["z2_3_two_gen_zero"] and res["two_gen_cnt"] == 1041
    assert res["post"]["z6_ok"] and res["post"]["commutant_ok"] and res["post"]["sin2_w"] == Fr(3, 8)
    assert res["post"]["chirality"] == (27, False, 56, True, 248, True)

    print(
        f"DECISIVE: Q0040 rule_K N={res['N']} E6_2T={res['e6_cnt']}/{res['N']} "
        f"exact_two={res['eq2_cnt']}/{res['N']} E7_2O={res['e7_cnt']} E8_2I={res['e8_cnt']} any={res['any_exc']}"
    )
    print(
        f"DECISIVE: Q0040 by_tetrahedra={res['by_tets']} m004={res['m004']} B993_agree={res['agree_400']}/400"
    )
    print(
        f"DECISIVE: Q0040 post_E6 Z6={res['post']['z6_ok']} hypercharge_1D={res['post']['commutant_ok']} "
        f"sin2_thetaW={res['post']['sin2_w']}"
    )
    print(
        f"DECISIVE: Q0040 plants Z3_exact_H1={res['z3_all']} Z2cubed_zero_on_2gen={res['z2_3_two_gen_zero']} "
        f"two_gen_n={res['two_gen_cnt']}"
    )
    print(
        f"DECISIVE: Q0040 chirality_extension (dim,self_conjugate) E6={(27, False)} "
        f"E7={(56, True)} E8={(248, True)}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
