#!/usr/bin/env python3
"""Independent Cold-Room Zero-Trust Referee for Arc A (Pure Mathematics Audit).

Reads ONLY `arcA_out.json` (never imports or reads any producer script).
Audits every field of Sections A1, A2, and A3 using strictly disjoint mathematical
constructions over exact integer, rational, polynomial, and arbitrary-precision domains.

Constraints:
- Libraries: Python stdlib + sympy + mpmath ONLY.
- Zero float or complex AST literals; zero float()/complex() casts; zero RNG.
- Pure mathematics vocabulary only.
"""

from __future__ import annotations

import ast
import hashlib
import json
from fractions import Fraction
from pathlib import Path
import sys

import mpmath as mp
import sympy as sp
from sympy.polys.domains import QQ
from sympy.polys.matrices import DomainMatrix


# ---------------------------------------------------------------------------
# Verification Accounting
# ---------------------------------------------------------------------------

class AuditLedger:
    """Tracks every individual check and discrepancy."""

    def __init__(self) -> None:
        self.passed: int = 0
        self.failed: int = 0
        self.section_counts: dict[str, list[int]] = {}
        self.discrepancies: list[str] = []
        self.notes: list[str] = []

    def check(self, section: str, label: str, ok: bool, detail: str = "") -> None:
        bucket = self.section_counts.setdefault(section, [0, 0])
        if ok:
            self.passed += 1
            bucket[0] += 1
        else:
            self.failed += 1
            bucket[1] += 1
            msg = f"[{section}] FAIL: {label}"
            if detail:
                msg += f" ({detail})"
            self.discrepancies.append(msg)

    def note(self, msg: str) -> None:
        self.notes.append(msg)


# ---------------------------------------------------------------------------
# 0. Self AST Hygiene & Environment Audit
# ---------------------------------------------------------------------------

ALLOWED_TOP_IMPORTS = {
    "__future__",
    "ast",
    "fractions",
    "hashlib",
    "json",
    "mpmath",
    "pathlib",
    "sympy",
    "sys",
}


def audit_self_ast(script_path: Path, ledger: AuditLedger) -> dict[str, int]:
    src = script_path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(script_path))

    float_lits = 0
    complex_lits = 0
    bad_casts = 0
    bad_imports = 0

    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if isinstance(node.value, float):
                float_lits += 1
            elif isinstance(node.value, complex):
                complex_lits += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
                bad_casts += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                top = alias.name.split(".")[0]
                if top not in ALLOWED_TOP_IMPORTS:
                    bad_imports += 1
        elif isinstance(node, ast.ImportFrom):
            if node.module is not None:
                top = node.module.split(".")[0]
                if top not in ALLOWED_TOP_IMPORTS:
                    bad_imports += 1

    ledger.check("AST", "self_float_literals_zero", float_lits == 0, f"got {float_lits}")
    ledger.check("AST", "self_complex_literals_zero", complex_lits == 0, f"got {complex_lits}")
    ledger.check("AST", "self_casts_zero", bad_casts == 0, f"got {bad_casts}")
    ledger.check("AST", "self_imports_clean", bad_imports == 0, f"got {bad_imports}")

    return {
        "float_literals": float_lits,
        "complex_literals": complex_lits,
        "casts": bad_casts,
        "bad_imports": bad_imports,
    }


# ---------------------------------------------------------------------------
# Section A1: Primitive Substitutions Across Alphabets d = 2, 3, 4
# Disjoint methods:
#   - Faddeev-LeVerrier exact integer charpoly (cross-checked with SymPy)
#   - Directed-graph strong connectivity + cycle-length gcd + Wielandt bound
#   - Exact algebraic unit-circle root classification over Q via reciprocal gcd,
#     Chebyshev substitution + Sturm real-root count on (-2, 2), and Mobius
#     Cayley transform z = (1+s)/(1-s) + Hermite-Biehler Sturm Cauchy index
#   - 50-digit mpmath polyroots + exact integer matrix power iteration for lam1
#   - Exact subshift language closure L_2(sigma) -> L_k(sigma) + Suffix Trie
#   - Degree-2 truncated Magnus algebra commutator action for Lambda^2 M
# ---------------------------------------------------------------------------

CANONICAL_SUBSTITUTIONS: list[tuple[str, int, dict[int, tuple[int, ...]]]] = [
    ("d2_Fibonacci", 2, {0: (0, 1), 1: (0,)}),
    ("d2_Silver", 2, {0: (0, 0, 1), 1: (0,)}),
    ("d2_Bronze", 2, {0: (0, 0, 0, 1), 1: (0,)}),
    ("d2_PeriodDoubling", 2, {0: (0, 1), 1: (0, 0)}),
    ("d2_ThueMorse", 2, {0: (0, 1), 1: (1, 0)}),
    ("d3_Tribonacci", 3, {0: (0, 1), 1: (0, 2), 2: (0,)}),
    ("d3_ArnouxRauzy_alt", 3, {0: (0, 1), 1: (2, 0), 2: (0,)}),
    ("d3_SilverTribo", 3, {0: (0, 0, 1), 1: (0, 2), 2: (0,)}),
    ("d3_NonPisot_Unimod", 3, {0: (0, 0, 1), 1: (0, 0, 2), 2: (0, 1)}),
    ("d4_Tetranacci", 4, {0: (0, 1), 1: (0, 2), 2: (0, 3), 3: (0,)}),
    ("d4_RudinShapiro", 4, {0: (0, 1), 1: (0, 2), 2: (3, 1), 3: (3, 2)}),
]


def mat_mul_int(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    n = len(A)
    m = len(B[0])
    p = len(B)
    return [
        [sum(A[i][k] * B[k][j] for k in range(p)) for j in range(m)]
        for i in range(n)
    ]


def mat_pow_int(A: list[list[int]], exp: int) -> list[list[int]]:
    n = len(A)
    res = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    base = [row[:] for row in A]
    e = exp
    while e > 0:
        if e & 1:
            res = mat_mul_int(res, base)
        base = mat_mul_int(base, base)
        e >>= 1
    return res


def faddeev_leverrier_charpoly(M: list[list[int]]) -> list[int]:
    """Exact integer characteristic polynomial det(x*I - M) = sum c_k x^{d-k}."""
    d = len(M)
    coeffs = [1]
    B = [[1 if i == j else 0 for j in range(d)] for i in range(d)]
    for k in range(1, d + 1):
        MB = mat_mul_int(M, B) if k > 1 else [row[:] for row in M]
        tr = sum(MB[i][i] for i in range(d))
        assert tr % k == 0
        ck = -(tr // k)
        coeffs.append(ck)
        B = [
            [MB[i][j] + (ck if i == j else 0) for j in range(d)]
            for i in range(d)
        ]
    # Sanity: Cayley-Hamilton B_d == 0
    assert all(B[i][j] == 0 for i in range(d) for j in range(d))
    return coeffs


def check_primitive_graph_and_wielandt(M: list[list[int]]) -> bool:
    """Verify primitivity via strong connectivity + cycle-gcd == 1 AND Wielandt bound."""
    d = len(M)
    # 1) Directed graph adjacency: edge j -> i iff M[i][j] > 0
    adj = [[i for i in range(d) if M[i][j] > 0] for j in range(d)]
    # Strong connectivity via reachability from every vertex
    for s in range(d):
        seen = {s}
        stack = [s]
        while stack:
            u = stack.pop()
            for v in adj[u]:
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
        if len(seen) != d:
            return False
    # Period = gcd of closed walk lengths from 0 (computed via BFS depth differences)
    def euclid_gcd(a: int, b: int) -> int:
        while b != 0:
            a, b = b, a % b
        return a

    dist = [-1] * d
    dist[0] = 0
    queue = [0]
    period = 0
    while queue:
        u = queue.pop(0)
        for v in adj[u]:
            if dist[v] == -1:
                dist[v] = dist[u] + 1
                queue.append(v)
            else:
                diff = dist[u] + 1 - dist[v]
                if diff != 0:
                    period = euclid_gcd(period, abs(diff))
    graph_prim = (period == 1)
    # 2) Wielandt bound: M^{(d-1)^2 + 1} > 0
    w_exp = (d - 1) * (d - 1) + 1
    Mw = mat_pow_int(M, w_exp)
    wielandt_prim = all(Mw[i][j] > 0 for i in range(d) for j in range(d))
    assert graph_prim == wielandt_prim
    return graph_prim


def exact_unit_circle_root_counts(poly_expr: sp.Expr, x: sp.Symbol) -> tuple[int, int, int]:
    """Exact algebraic (n_gt_1, n_eq_1, n_lt_1) over Q with zero floating point.

    1. Squarefree decomposition over Q.
    2. Strip z = 0 (inside) and z = +/-1 (on circle).
    3. Isolate self-reciprocal factor g = gcd(f, f^*); map z + 1/z = w via
       Chebyshev polynomials and count real roots in (-2, 2) via Sturm.
    4. Apply Mobius transform z = (1+s)/(1-s) to the circle-free quotient and
       compute exact LHP/RHP root counts via Hermite-Biehler Sturm Cauchy index.
    """
    P = sp.Poly(poly_expr, x, domain="QQ")
    _, sqf_list = P.sqf_list()
    total_gt = 0
    total_eq = 0
    total_lt = 0

    for f_poly, mult in sqf_list:
        if f_poly.degree() == 0:
            continue
        # Strip z = 0
        while f_poly.degree() > 0 and f_poly.eval(0) == 0:
            f_poly, rem = sp.div(f_poly, sp.Poly(x, x, domain="QQ"), domain="QQ")
            assert rem.is_zero
            total_lt += mult
        if f_poly.degree() == 0:
            continue
        # Strip z = 1 and z = -1
        for unit in (1, -1):
            if f_poly.degree() > 0 and f_poly.eval(unit) == 0:
                f_poly, rem = sp.div(f_poly, sp.Poly(x - unit, x, domain="QQ"), domain="QQ")
                assert rem.is_zero
                total_eq += mult
        if f_poly.degree() == 0:
            continue
        # Self-reciprocal part g = gcd(f, f^*)
        fc = f_poly.all_coeffs()
        f_recip = sp.Poly(list(reversed(fc)), x, domain="QQ")
        g = sp.gcd(f_poly, f_recip)
        if g.degree() > 0:
            m = g.degree() // 2
            assert 2 * m == g.degree()
            w = sp.Symbol("w")
            gc = g.all_coeffs()
            T = [sp.Integer(2), w]
            for k in range(2, m + 1):
                T.append(sp.expand(w * T[-1] - T[-2]))
            h_expr = gc[m]
            for k in range(1, m + 1):
                h_expr = sp.expand(h_expr + gc[m - k] * T[k])
            h_poly = sp.Poly(h_expr, w, domain="QQ")
            assert h_poly.eval(2) != 0 and h_poly.eval(-2) != 0
            n_real_in = sp.count_roots(h_poly, -2, 2)
            n_on_g = 2 * n_real_in
            n_off_g = g.degree() - n_on_g
            assert n_off_g % 2 == 0
            total_eq += mult * n_on_g
            total_gt += mult * (n_off_g // 2)
            total_lt += mult * (n_off_g // 2)
            f_poly, rem = sp.div(f_poly, g, domain="QQ")
            assert rem.is_zero
        if f_poly.degree() == 0:
            continue
        # Mobius transform z = (1+s)/(1-s) maps |z|>1 to Re(s)>0 and |z|<1 to Re(s)<0
        s, y = sp.symbols("s y")
        df = f_poly.degree()
        fc_rem = f_poly.all_coeffs()
        Q_expr = sp.expand(
            sum(fc_rem[idx] * (1 + s) ** (df - idx) * (1 - s) ** idx for idx in range(df + 1))
        )
        Q_poly = sp.Poly(Q_expr, s, domain="QQ")
        assert Q_poly.degree() == df
        qc = Q_poly.all_coeffs()
        if qc[0] < 0:
            qc = [-c for c in qc]
        f0 = sp.Integer(0)
        f1 = sp.Integer(0)
        for k in range(df + 1):
            c = qc[k]
            pwr = df - k
            sgn = 1 if (k // 2) % 2 == 0 else -1
            if k % 2 == 0:
                f0 += sgn * c * y ** pwr
            else:
                f1 += sgn * c * y ** pwr
        seq = [sp.Poly(f0, y, domain="QQ"), sp.Poly(f1, y, domain="QQ")]
        while not seq[-1].is_zero:
            _, rem = sp.div(seq[-2], seq[-1], domain="QQ")
            if rem.is_zero:
                break
            seq.append(-rem)

        def sign_at_inf(poly: sp.Poly, pos_inf: bool) -> int:
            s_lc = 1 if poly.LC() > 0 else -1
            if pos_inf:
                return s_lc
            return s_lc if poly.degree() % 2 == 0 else -s_lc

        def sign_changes(signs: list[int]) -> int:
            return sum(1 for a, b in zip(signs, signs[1:]) if a * b < 0)

        active = [p for p in seq if not p.is_zero]
        v_neg = sign_changes([sign_at_inf(p, False) for p in active])
        v_pos = sign_changes([sign_at_inf(p, True) for p in active])
        diff_lr = v_neg - v_pos
        assert (df + diff_lr) % 2 == 0
        n_l = (df + diff_lr) // 2
        n_r = (df - diff_lr) // 2
        total_lt += mult * n_l
        total_gt += mult * n_r

    assert total_gt + total_eq + total_lt == P.degree()
    return total_gt, total_eq, total_lt


def apply_sub(sub: dict[int, tuple[int, ...]], word: tuple[int, ...]) -> tuple[int, ...]:
    out: list[int] = []
    for ch in word:
        out.extend(sub[ch])
    return tuple(out)


def exact_language_complexity_via_l2_and_trie(
    sub: dict[int, tuple[int, ...]], d: int, kmax: int = 12
) -> tuple[list[int], bool]:
    """Exact subshift factor complexity p(1)..p(kmax) via L_2 closure + Suffix Trie.

    Theorem: For any primitive non-erasing substitution sigma,
      1. The least fixed point S_2 of Fac_2(sigma(a)) under ab -> Fac_2(sigma(ab))
         equals the exact set L_2(sigma) of length-2 factors of the subshift.
      2. If m satisfies min_a |sigma^m(a)| >= kmax - 1, then every factor w of
         length <= kmax occurs inside sigma^m(ab) for some ab in L_2(sigma).
    We insert all words sigma^m(ab) into a bounded-depth Trie (depth kmax) and
    count nodes at each depth 1..kmax, then cross-check against m + 1 for stability.
    """
    # Step 1: Exact L_2(sigma)
    l2: set[tuple[int, int]] = set()
    for a in range(d):
        w = sub[a]
        for idx in range(len(w) - 1):
            l2.add((w[idx], w[idx + 1]))
    changed = True
    while changed:
        changed = False
        snapshot = list(l2)
        for pair in snapshot:
            img = apply_sub(sub, pair)
            for idx in range(len(img) - 1):
                cand = (img[idx], img[idx + 1])
                if cand not in l2:
                    l2.add(cand)
                    changed = True

    # Step 2: Find smallest m with min_a |sigma^m(a)| >= kmax - 1
    imgs: dict[int, tuple[int, ...]] = {a: (a,) for a in range(d)}
    m = 0
    while min(len(imgs[a]) for a in range(d)) < kmax - 1:
        imgs = {a: apply_sub(sub, imgs[a]) for a in range(d)}
        m += 1

    def count_via_trie(letter_imgs: dict[int, tuple[int, ...]]) -> list[int]:
        root: dict[int, dict] = {}
        counts = [0] * kmax
        for a, b in l2:
            word = letter_imgs[a] + letter_imgs[b]
            wlen = len(word)
            for start in range(wlen):
                node = root
                lim = min(kmax, wlen - start)
                for step in range(lim):
                    ch = word[start + step]
                    nxt = node.get(ch)
                    if nxt is None:
                        nxt = {}
                        node[ch] = nxt
                        counts[step] += 1
                    node = nxt
        return counts

    p_m = count_via_trie(imgs)
    imgs_next = {a: apply_sub(sub, imgs[a]) for a in range(d)}
    p_m1 = count_via_trie(imgs_next)
    return p_m, (p_m == p_m1)


def magnus_degree2_lambda2_matrix(
    sub: dict[int, tuple[int, ...]], d: int
) -> list[list[int]]:
    """Compute the action on gamma_2(F_d)/gamma_3(F_d) ~= Lambda^2(Z^d) directly
    via truncated degree-2 Magnus expansion in Z<X_0, ..., X_{d-1}> / I^3.

    Each generator x_a maps to 1 + X_a, and its inverse to 1 - X_a + X_a^2.
    For every pair k < l, compute the non-commutative commutator product
      mu(sigma(x_k)) * mu(sigma(x_l)) * mu(sigma(x_k))^{-1} * mu(sigma(x_l))^{-1}
    truncated at degree <= 2, and read off the coefficients of [X_i, X_j].
    """
    def mag_mul(
        u: tuple[list[int], list[list[int]]],
        v: tuple[list[int], list[list[int]]],
    ) -> tuple[list[int], list[list[int]]]:
        u1, u2 = u
        v1, v2 = v
        w1 = [u1[i] + v1[i] for i in range(d)]
        w2 = [
            [u2[i][j] + v2[i][j] + u1[i] * v1[j] for j in range(d)]
            for i in range(d)
        ]
        return w1, w2

    def mag_inv(
        u: tuple[list[int], list[list[int]]]
    ) -> tuple[list[int], list[list[int]]]:
        # (1 + u1 + u2)^{-1} = 1 - u1 + (u1*u1 - u2) mod I^3
        u1, u2 = u
        inv1 = [-u1[i] for i in range(d)]
        inv2 = [
            [u1[i] * u1[j] - u2[i][j] for j in range(d)]
            for i in range(d)
        ]
        return inv1, inv2

    def mag_word(word: tuple[int, ...]) -> tuple[list[int], list[list[int]]]:
        acc = ([0] * d, [[0] * d for _ in range(d)])
        for ch in word:
            g1 = [1 if i == ch else 0 for i in range(d)]
            g2 = [[0] * d for _ in range(d)]
            acc = mag_mul(acc, (g1, g2))
        return acc

    imgs = [mag_word(sub[a]) for a in range(d)]
    pairs = [(i, j) for i in range(d) for j in range(i + 1, d)]
    dim2 = len(pairs)
    mat = [[0] * dim2 for _ in range(dim2)]

    for col_idx, (k, l) in enumerate(pairs):
        uk = imgs[k]
        ul = imgs[l]
        comm = mag_mul(mag_mul(uk, ul), mag_mul(mag_inv(uk), mag_inv(ul)))
        c1, c2 = comm
        # Linear part of a commutator must vanish identically
        assert all(v == 0 for v in c1)
        # Quadratic part must be skew-symmetric: c2[i][j] == -c2[j][i], c2[i][i] == 0
        for i in range(d):
            assert c2[i][i] == 0
            for j in range(i + 1, d):
                assert c2[i][j] == -c2[j][i]
        for row_idx, (i, j) in enumerate(pairs):
            mat[row_idx][col_idx] = c2[i][j]
    return mat


def audit_A1(arcA: dict, ledger: AuditLedger) -> None:
    mp.mp.dps = 50
    tol = mp.mpf(1) / (mp.mpf(10) ** 8)
    root_res_tol = mp.mpf(1) / (mp.mpf(10) ** 35)
    x = sp.Symbol("x")

    a1_json = arcA["A1_substitutions"]
    rows_by_name = {r["name"]: r for r in a1_json["rows"]}
    ledger.check("A1", "count_matches_11", a1_json["count"] == len(CANONICAL_SUBSTITUTIONS))
    ledger.check("A1", "row_count_matches", len(a1_json["rows"]) == len(CANONICAL_SUBSTITUTIONS))

    computed_linear: list[str] = []
    computed_pisot_unimod: list[str] = []
    incidence_mats: dict[str, list[list[int]]] = {}
    complexities: dict[str, list[int]] = {}

    for name, d, sub in CANONICAL_SUBSTITUTIONS:
        row = rows_by_name.get(name)
        ledger.check("A1", f"{name}:present_in_json", row is not None)
        if row is None:
            continue

        # Build incidence matrix M[i][j] = occurrences of letter i in sigma(j)
        M = [[sub[j].count(i) for j in range(d)] for i in range(d)]
        incidence_mats[name] = M
        M_sp = sp.Matrix(M)

        # 1. Exact Faddeev-LeVerrier charpoly + cross-check with SymPy
        fl_coeffs = faddeev_leverrier_charpoly(M)
        cp_expr = sum(sp.Integer(fl_coeffs[k]) * x ** (d - k) for k in range(d + 1))
        cp_sp = M_sp.charpoly(x).as_expr()
        assert sp.expand(cp_expr - cp_sp) == 0

        json_cp_expr = sp.sympify(row["charpoly"])
        ledger.check("A1", f"{name}:d", row["d"] == d)
        ledger.check(
            "A1",
            f"{name}:charpoly_exact",
            sp.expand(cp_expr - json_cp_expr) == 0,
            f"ours={sp.factor(cp_expr)} json={row['charpoly']}",
        )
        ledger.check(
            "A1",
            f"{name}:charpoly_str",
            str(sp.factor(cp_expr)) == row["charpoly"],
            f"ours={str(sp.factor(cp_expr))} json={row['charpoly']}",
        )

        # 2. Exact determinant, unimodularity, irreducibility, primitivity
        det_val = (-1) ** d * fl_coeffs[-1]
        assert det_val == int(M_sp.det())
        unimod = abs(det_val) == 1
        irred = sp.Poly(cp_expr, x, domain="QQ").is_irreducible
        prim = check_primitive_graph_and_wielandt(M)

        ledger.check("A1", f"{name}:det", row["det"] == det_val, f"ours={det_val} json={row['det']}")
        ledger.check("A1", f"{name}:unimodular", row["unimodular"] == unimod)
        ledger.check("A1", f"{name}:irreducible", row["irreducible"] == irred)
        ledger.check("A1", f"{name}:primitive", row["primitive"] == prim)

        # 3. Exact algebraic Sturm-Cayley root counts + 50-digit mpmath cross-check
        n_gt, n_eq, n_lt = exact_unit_circle_root_counts(cp_expr, x)
        n_ge = n_gt + n_eq
        is_pisot = irred and (n_gt == 1) and (n_ge == 1)

        # Cross-check with 50-digit mpmath polyroots
        mp_coeffs = [mp.mpf(c) for c in fl_coeffs]
        roots = mp.polyroots(mp_coeffs, maxsteps=300, extraprec=40)
        # Verify every root residual < 10^-35
        for rt in roots:
            val = mp.mpf(0)
            for c in mp_coeffs:
                val = val * rt + c
            assert abs(val) < root_res_tol
        moduli = sorted([abs(rt) for rt in roots], reverse=True)
        lam1_mp = moduli[0]
        second_mod_mp = moduli[1]

        # Cross-check lam1 via exact integer power iteration M^60 * 1
        M60 = mat_pow_int(M, 60)
        M61 = mat_mul_int(M, M60)
        v60 = [sum(M60[i]) for i in range(d)]
        v61 = [sum(M61[i]) for i in range(d)]
        pow_ratios = [mp.mpf(v61[i]) / mp.mpf(v60[i]) for i in range(d)]
        pow_err = max(abs(r - lam1_mp) for r in pow_ratios)
        ledger.check(
            "A1",
            f"{name}:lam1_power_iter_agree",
            pow_err < mp.mpf(1) / (mp.mpf(10) ** 6),
            f"err={mp.nstr(pow_err, 6)}",
        )

        # Cross-check mpmath modulus counts with exact Sturm-Cayley counts
        eps_circle = mp.mpf(1) / (mp.mpf(10) ** 25)
        mp_gt = sum(1 for m_val in moduli if m_val > mp.mpf(1) + eps_circle)
        mp_eq = sum(1 for m_val in moduli if abs(m_val - mp.mpf(1)) <= eps_circle)
        assert mp_gt == n_gt and mp_eq == n_eq

        ledger.check("A1", f"{name}:roots_gt_1", row["roots_gt_1"] == n_gt, f"ours={n_gt} json={row['roots_gt_1']}")
        ledger.check("A1", f"{name}:roots_ge_1", row["roots_ge_1"] == n_ge, f"ours={n_ge} json={row['roots_ge_1']}")
        ledger.check("A1", f"{name}:is_pisot", row["is_pisot"] == is_pisot, f"ours={is_pisot} json={row['is_pisot']}")
        ledger.check(
            "A1",
            f"{name}:lam1_val",
            abs(lam1_mp - mp.mpf(row["lam1"])) < tol,
            f"ours={mp.nstr(lam1_mp, 14)} json={row['lam1']}",
        )
        ledger.check(
            "A1",
            f"{name}:second_mod_val",
            abs(second_mod_mp - mp.mpf(row["second_mod"])) < tol,
            f"ours={mp.nstr(second_mod_mp, 12)} json={row['second_mod']}",
        )

        if is_pisot and unimod:
            computed_pisot_unimod.append(name)

        # 4. Exact subshift complexity p(1)..p(12) via L_2 closure + Suffix Trie
        p_exact, stable = exact_language_complexity_via_l2_and_trie(sub, d, kmax=12)
        complexities[name] = p_exact
        is_lin = all(p_exact[k - 1] == (d - 1) * k + 1 for k in range(1, 13))
        if is_lin:
            computed_linear.append(name)

        ledger.check(
            "A1",
            f"{name}:p_1_to_12",
            row["p_1_to_12"] == p_exact,
            f"ours={p_exact} json={row['p_1_to_12']}",
        )
        ledger.check("A1", f"{name}:complexity_stable", row["complexity_stable"] == stable)
        ledger.check("A1", f"{name}:is_linear_dm1_k_plus_1", row["is_linear_dm1_k_plus_1"] == is_lin)

        # 5. Exact Lambda^2 M via degree-2 Magnus commutator expansion (cross-checked with 2x2 minors)
        lam2_mag = magnus_degree2_lambda2_matrix(sub, d)
        pairs = [(i, j) for i in range(d) for j in range(i + 1, d)]
        lam2_minors = [
            [M[i][k] * M[j][l] - M[i][l] * M[j][k] for (k, l) in pairs]
            for (i, j) in pairs
        ]
        assert lam2_mag == lam2_minors
        L2_sp = sp.Matrix(lam2_mag)
        l2_dim = len(pairs)
        l2_rank = int(L2_sp.rank())
        l2_det = int(L2_sp.det())
        # Verify universal exterior-power determinant identity det(Lambda^2 M) = (det M)^(d-1)
        assert l2_det == det_val ** (d - 1)

        ledger.check("A1", f"{name}:lambda2_dim", row["lambda2_dim"] == l2_dim)
        ledger.check("A1", f"{name}:lambda2_rank", row["lambda2_rank"] == l2_rank)
        ledger.check("A1", f"{name}:lambda2_det", row["lambda2_det"] == l2_det)

    # Global A1 summary checks
    same_mat_diff_comp = (
        incidence_mats["d3_Tribonacci"] == incidence_mats["d3_ArnouxRauzy_alt"]
        and complexities["d3_Tribonacci"] != complexities["d3_ArnouxRauzy_alt"]
    )
    ledger.check(
        "A1",
        "ar_word_order_same_matrix_diff_complexity",
        a1_json["ar_word_order_same_matrix_diff_complexity"] == same_mat_diff_comp and same_mat_diff_comp,
    )
    ledger.check("A1", "linear_complexity_names", a1_json["linear_complexity_names"] == computed_linear)
    ledger.check("A1", "pisot_unimod_names", a1_json["pisot_unimod_names"] == computed_pisot_unimod)


# ---------------------------------------------------------------------------
# Section A2: Cayley-Dickson Tower dims 1, 2, 4, 8, 16
# Disjoint methods:
#   - Alternative convention: right-doubling (a,b)(c,d) = (ac - d*b^*, a^* d + c b)
#     PLUS explicit Fano-plane octonion table doubled to sedenions (and cross-checked
#     against pure recursive right-doubling at all 5 dimensions)
#   - All three Moufang identities (Left, Middle, Right) checked exhaustively
#   - Bonus non-basis 2-term alternativity check: (e_a + e_b)^2 * e_c vs (e_a+e_b)((e_a+e_b)e_c)
#   - Three-way derivation dimension solver: mod p1=1000003, mod p2=1000033, exact QQ DomainMatrix
#   - Exact QQ Killing form + Sylvester leading principal minor criterion for negative-definiteness
# ---------------------------------------------------------------------------

def cd_double_right(tbl: list[list[tuple[int, int]]]) -> list[list[tuple[int, int]]]:
    """Right-doubling Cayley-Dickson product: (a, b)(c, d) = (a c - d b^*, a^* d + c b)."""
    n = len(tbl)

    def conj(s: int, idx: int) -> tuple[int, int]:
        return (s, 0) if idx == 0 else (-s, idx)

    def mul_b(s1: int, i1: int, s2: int, i2: int) -> tuple[int, int]:
        ms, mi = tbl[i1][i2]
        return (s1 * s2 * ms, mi)

    out: list[list[tuple[int, int]]] = [[(0, 0)] * (2 * n) for _ in range(2 * n)]
    for i in range(2 * n):
        for j in range(2 * n):
            if i < n and j < n:
                out[i][j] = tbl[i][j]
            elif i < n and j >= n:
                cs, ci = conj(1, i)
                s, k = mul_b(cs, ci, 1, j - n)
                out[i][j] = (s, k + n)
            elif i >= n and j < n:
                s, k = mul_b(1, j, 1, i - n)
                out[i][j] = (s, k + n)
            else:
                cs, ci = conj(1, i - n)
                s, k = mul_b(1, j - n, cs, ci)
                out[i][j] = (-s, k)
    return out


def build_fano_octonions() -> list[list[tuple[int, int]]]:
    """Explicit Fano-plane octonion multiplication table (oriented cyclic triples)."""
    lines = [
        (1, 2, 3),
        (1, 4, 5),
        (1, 7, 6),
        (2, 4, 6),
        (2, 5, 7),
        (3, 4, 7),
        (3, 6, 5),
    ]
    tbl: list[list[tuple[int, int]]] = [[(0, 0)] * 8 for _ in range(8)]
    for i in range(8):
        tbl[0][i] = (1, i)
        tbl[i][0] = (1, i)
    for i in range(1, 8):
        tbl[i][i] = (-1, 0)
    for a, b, c in lines:
        for u, v, w in ((a, b, c), (b, c, a), (c, a, b)):
            tbl[u][v] = (1, w)
            tbl[v][u] = (-1, w)
    return tbl


def alg_mul_vec(tbl: list[list[tuple[int, int]]], u: list[int], v: list[int]) -> list[int]:
    d = len(tbl)
    out = [0] * d
    for i, a in enumerate(u):
        if a == 0:
            continue
        row = tbl[i]
        for j, b in enumerate(v):
            if b == 0:
                continue
            s, k = row[j]
            out[k] += a * b * s
    return out


def sparse_derivation_equations(tbl: list[list[tuple[int, int]]]) -> list[dict[int, int]]:
    """Build full unconstrained linear equations D(e_i e_j) - D(e_i) e_j - e_i D(e_j) = 0
    in d^2 variables D_{r, c} (where D(e_c) = sum_r D_{r, c} e_r), with zero prior assumptions.
    """
    d = len(tbl)
    seen: set[tuple[tuple[int, int], ...]] = set()
    rows: list[dict[int, int]] = []
    for i in range(d):
        for j in range(d):
            s_ij, k_ij = tbl[i][j]
            eqs_m: list[dict[int, int]] = [{} for _ in range(d)]
            for m in range(d):
                var = m * d + k_ij
                eqs_m[m][var] = eqs_m[m].get(var, 0) + s_ij
            for r in range(d):
                srj, m1 = tbl[r][j]
                var1 = r * d + i
                eqs_m[m1][var1] = eqs_m[m1].get(var1, 0) - srj
                sir, m2 = tbl[i][r]
                var2 = r * d + j
                eqs_m[m2][var2] = eqs_m[m2].get(var2, 0) - sir
            for eq in eqs_m:
                items = tuple(sorted((col, val) for col, val in eq.items() if val != 0))
                if items and items not in seen:
                    seen.add(items)
                    rows.append(dict(items))
    return rows


def modular_sparse_rank(rows: list[dict[int, int]], prime: int) -> int:
    """Pure-Python sparse Gaussian elimination rank over GF(prime)."""
    pivots: dict[int, dict[int, int]] = {}
    for row in rows:
        vec = {c: v % prime for c, v in row.items() if v % prime != 0}
        while vec:
            lead = min(vec)
            piv = pivots.get(lead)
            if piv is not None:
                fac = vec[lead]
                for c, pv in piv.items():
                    nv = (vec.get(c, 0) - fac * pv) % prime
                    if nv == 0:
                        vec.pop(c, None)
                    else:
                        vec[c] = nv
            else:
                inv = pow(vec[lead], prime - 2, prime)
                pivots[lead] = {c: (v * inv) % prime for c, v in vec.items()}
                break
    return len(pivots)


def analyze_cd_algebra(tbl: list[list[tuple[int, int]]]) -> dict:
    d = len(tbl)

    def m(i: int, j: int) -> tuple[int, int]:
        return tbl[i][j]

    def ms(s1: int, i1: int, s2: int, i2: int) -> tuple[int, int]:
        ps, pi = tbl[i1][i2]
        return (s1 * s2 * ps, pi)

    def m3_l(i: int, j: int, k: int) -> tuple[int, int]:
        s1, a = m(i, j)
        s2, b = m(a, k)
        return (s1 * s2, b)

    def m3_r(i: int, j: int, k: int) -> tuple[int, int]:
        s1, a = m(j, k)
        s2, b = m(i, a)
        return (s1 * s2, b)

    total_pairs = d * d
    total_triples = d * d * d
    non_comm = sum(1 for i in range(d) for j in range(d) if m(i, j) != m(j, i))
    non_assoc = sum(
        1 for i in range(d) for j in range(d) for k in range(d) if m3_l(i, j, k) != m3_r(i, j, k)
    )
    alt_fail_basis = sum(
        1
        for i in range(d)
        for j in range(d)
        if m3_l(i, i, j) != m3_r(i, i, j) or m3_l(i, j, j) != m3_r(i, j, j)
    )

    # All three Moufang identities on basis triples
    mf_left = 0
    mf_mid = 0
    mf_right = 0
    for a in range(d):
        for b in range(d):
            for c in range(d):
                # Left: c(a(cb)) == ((ca)c)b
                if ms(1, c, *ms(1, a, *m(c, b))) != ms(*ms(*m(c, a), 1, c), 1, b):
                    mf_left += 1
                # Middle: (ca)(bc) == (c(ab))c
                if ms(*m(c, a), *m(b, c)) != ms(*ms(1, c, *m(a, b)), 1, c):
                    mf_mid += 1
                # Right: ((ac)b)c == a(c(bc))
                if ms(*ms(*m(a, c), 1, b), 1, c) != ms(1, a, *ms(1, c, *m(b, c))):
                    mf_right += 1
    assert mf_left == mf_mid == mf_right

    # Non-basis 2-term left-alternativity check: (e_a + e_b)^2 e_c != (e_a + e_b)((e_a + e_b) e_c)
    non_basis_alt_fail = 0
    first_alt_witness = None
    for a in range(1, d):
        for b in range(a + 1, d):
            xv = [0] * d
            xv[a] = 1
            xv[b] = 1
            xx = alg_mul_vec(tbl, xv, xv)
            for c in range(1, d):
                yv = [0] * d
                yv[c] = 1
                lhs = alg_mul_vec(tbl, xx, yv)
                rhs = alg_mul_vec(tbl, xv, alg_mul_vec(tbl, xv, yv))
                if lhs != rhs:
                    non_basis_alt_fail += 1
                    if first_alt_witness is None:
                        first_alt_witness = (a, b, c)

    # 2-term zero divisors: unordered projective pairs {e_i + s1 e_j, e_k + s2 e_l}
    # with 0 <= i < j < d, 0 <= k < l < d, s1, s2 in {+1, -1}, and (i, j) <= (k, l)
    zd_ordered = 0
    zd_unordered = 0
    for i in range(d):
        for j in range(i + 1, d):
            for s1 in (1, -1):
                for k in range(d):
                    for l in range(k + 1, d):
                        for s2 in (1, -1):
                            acc: dict[int, int] = {}
                            for c1, a in ((1, i), (s1, j)):
                                for c2, b in ((1, k), (s2, l)):
                                    ps, pi = m(a, b)
                                    acc[pi] = acc.get(pi, 0) + c1 * c2 * ps
                            if all(val == 0 for val in acc.values()):
                                zd_ordered += 1
                                if (i, j) < (k, l) or ((i, j) == (k, l) and s1 <= s2):
                                    zd_unordered += 1
    assert zd_ordered == 2 * zd_unordered

    # Derivation Lie algebra Der(A_d) via 3 disjoint methods: mod p1, mod p2, exact QQ
    eq_rows = sparse_derivation_equations(tbl)
    p1 = 1000003
    p2 = 1000033
    r_p1 = modular_sparse_rank(eq_rows, p1)
    r_p2 = modular_sparse_rank(eq_rows, p2)
    dim_p1 = d * d - r_p1
    dim_p2 = d * d - r_p2

    dm_dict = {idx: {c: QQ(v) for c, v in r.items()} for idx, r in enumerate(eq_rows)}
    dm = DomainMatrix(dm_dict, (len(eq_rows), d * d), QQ)
    ns = dm.nullspace()
    dim_qq = ns.shape[0]
    assert dim_p1 == dim_p2 == dim_qq

    ns_mat = ns.to_Matrix()
    basis = [
        sp.Matrix(d, d, [ns_mat[b, r * d + c] for r in range(d) for c in range(d)])
        for b in range(dim_qq)
    ]

    # Direct verification of Leibniz rule on every basis matrix and every pair (e_i, e_j)
    # using pure Python Fraction arithmetic (exact over Q, fast)
    for D in basis:
        D_fr = [
            [Fraction(int(D[r, c].p), int(D[r, c].q)) for c in range(d)]
            for r in range(d)
        ]
        for i in range(d):
            col_i = [(r, D_fr[r][i]) for r in range(d) if D_fr[r][i] != 0]
            for j in range(d):
                s_ij, k_ij = m(i, j)
                col_j = [(r, D_fr[r][j]) for r in range(d) if D_fr[r][j] != 0]
                rhs = [Fraction(0)] * d
                for r, val in col_i:
                    srj, m1 = m(r, j)
                    rhs[m1] += val * srj
                for r, val in col_j:
                    sir, m2 = m(i, r)
                    rhs[m2] += val * sir
                for r in range(d):
                    assert D_fr[r][k_ij] * s_ij == rhs[r]

    all_kill_e0 = all(D[:, 0] == sp.zeros(d, 1) for D in basis)
    all_skew = all(D + D.T == sp.zeros(d, d) for D in basis)

    # Schafer block-diagonal check at d = 16: D = D_0 (+) D_0 on O (+) O*v
    schafer_block_diag = True
    if d == 16:
        for D in basis:
            top_l = D[:8, :8]
            top_r = D[:8, 8:]
            bot_l = D[8:, :8]
            bot_r = D[8:, 8:]
            if top_r != sp.zeros(8, 8) or bot_l != sp.zeros(8, 8) or top_l != bot_r:
                schafer_block_diag = False

    # Exact Lie structure constants and Killing form over Q
    k_dim = dim_qq
    if k_dim == 0:
        killing_rank = 0
        killing_neg_def = False
    else:
        B_sp = sp.Matrix(
            [[basis[b][r, c] for b in range(k_dim)] for r in range(d) for c in range(d)]
        )
        _, piv_rows = B_sp.T.rref()
        piv_list = list(piv_rows)
        assert len(piv_list) == k_dim
        B_sub_inv = B_sp[piv_list, :].inv()
        ad_mats = [sp.zeros(k_dim, k_dim) for _ in range(k_dim)]
        for a in range(k_dim):
            for b in range(k_dim):
                comm = basis[a] * basis[b] - basis[b] * basis[a]
                vec_full = sp.Matrix([comm[r, c] for r in range(d) for c in range(d)])
                coords = B_sub_inv * vec_full[piv_list, :]
                # Verify exact Lie bracket closure
                assert B_sp * coords == vec_full
                for c in range(k_dim):
                    ad_mats[a][c, b] = coords[c]
        K = sp.Matrix(
            [[(ad_mats[a] * ad_mats[b]).trace() for b in range(k_dim)] for a in range(k_dim)]
        )
        assert K == K.T
        killing_rank = int(K.rank())
        # Exact Sylvester criterion on -K over Q
        negK = -K
        minors = [negK[:m_idx, :m_idx].det() for m_idx in range(1, k_dim + 1)]
        killing_neg_def = (killing_rank == k_dim) and all(mn > 0 for mn in minors)

    return {
        "dim": d,
        "total_pairs": total_pairs,
        "non_comm_pairs": non_comm,
        "non_comm_frac": str(Fraction(non_comm, total_pairs)),
        "total_triples": total_triples,
        "non_assoc_triples": non_assoc,
        "non_assoc_frac": str(Fraction(non_assoc, total_triples)),
        "alt_fail": alt_fail_basis,
        "moufang_fail": mf_left,
        "zero_divisors_2term": zd_unordered,
        "dim_der": dim_qq,
        "dim_der_p1": dim_p1,
        "dim_der_p2": dim_p2,
        "all_kill_e0": all_kill_e0,
        "all_skew_symmetric": all_skew,
        "killing_rank": killing_rank,
        "killing_neg_definite_compact_semisimple": killing_neg_def,
        "non_basis_alt_fail": non_basis_alt_fail,
        "first_alt_witness": first_alt_witness,
        "schafer_block_diag": schafer_block_diag,
    }


def audit_A2(arcA: dict, ledger: AuditLedger) -> None:
    a2_json = arcA["A2_cayley_dickson"]

    # Primary disjoint construction: right-doubling for d=1,2,4 + explicit Fano octonions + right-doubling to d=16
    t1 = [[(1, 0)]]
    t2 = cd_double_right(t1)
    t4 = cd_double_right(t2)
    t8_fano = build_fano_octonions()
    t16_fano = cd_double_right(t8_fano)

    # Secondary cross-check construction: pure recursive right-doubling at d=8,16
    t8_rd = cd_double_right(t4)
    t16_rd = cd_double_right(t8_rd)

    primary_tower = [t1, t2, t4, t8_fano, t16_fano]
    results = [analyze_cd_algebra(tbl) for tbl in primary_tower]

    # Cross-check Fano+right-doubling vs pure right-doubling at d=8,16
    for idx_tbl, alt_tbl in ((3, t8_rd), (4, t16_rd)):
        res_rd = analyze_cd_algebra(alt_tbl)
        res_fn = results[idx_tbl]
        for key in (
            "non_comm_pairs",
            "non_assoc_triples",
            "alt_fail",
            "moufang_fail",
            "zero_divisors_2term",
            "dim_der",
            "killing_rank",
            "killing_neg_definite_compact_semisimple",
            "non_basis_alt_fail",
        ):
            ledger.check(
                "A2",
                f"d={res_fn['dim']}:fano_vs_right_doubling:{key}",
                res_fn[key] == res_rd[key],
                f"fano={res_fn[key]} rd={res_rd[key]}",
            )

    # Compare every field against arcA_out.json
    ledger.check("A2", "tower_len_5", len(a2_json["tower"]) == 5)
    ledger.check("A2", "der_dims", a2_json["der_dims"] == [r["dim_der"] for r in results])
    ledger.check("A2", "zd_counts", a2_json["zd_counts"] == [r["zero_divisors_2term"] for r in results])

    exact_keys = (
        "dim",
        "total_pairs",
        "non_comm_pairs",
        "non_comm_frac",
        "total_triples",
        "non_assoc_triples",
        "non_assoc_frac",
        "alt_fail",
        "moufang_fail",
        "zero_divisors_2term",
        "dim_der",
        "all_kill_e0",
        "all_skew_symmetric",
        "killing_rank",
        "killing_neg_definite_compact_semisimple",
    )

    for res, jrow in zip(results, a2_json["tower"]):
        d = res["dim"]
        ledger.check(
            "A2",
            f"d={d}:mod_p1_p2_qq_agree",
            res["dim_der"] == res["dim_der_p1"] == res["dim_der_p2"],
        )
        for key in exact_keys:
            ledger.check(
                "A2",
                f"d={d}:{key}",
                jrow[key] == res[key],
                f"ours={res[key]} json={jrow[key]}",
            )

    # Bonus sanity checks on non-basis alternativity and Schafer block-diagonality
    non_basis_counts = [r["non_basis_alt_fail"] for r in results]
    ledger.check(
        "A2",
        "bonus_non_basis_alt_zero_for_d_le_8",
        non_basis_counts[:4] == [0, 0, 0, 0],
        f"got {non_basis_counts[:4]}",
    )
    ledger.check(
        "A2",
        "bonus_non_basis_alt_fails_at_d16",
        non_basis_counts[4] == 336,
        f"got {non_basis_counts[4]}",
    )
    ledger.check("A2", "bonus_schafer_block_diag_d16", results[4]["schafer_block_diag"])
    w = results[4]["first_alt_witness"]
    ledger.note(
        f"A2 bonus non-basis alternativity failures across d=[1,2,4,8,16]: {non_basis_counts} "
        f"(basis alt_fail=0 at d=16 because any 2 basis elements generate an associative <=H subalgebra, "
        f"whereas true quadratic alternativity fails at d=16 with 336 2-term witnesses, e.g. "
        f"(e_{w[0]} + e_{w[1]})^2 * e_{w[2]} != (e_{w[0]} + e_{w[1]}) * ((e_{w[0]} + e_{w[1]}) * e_{w[2]}))."
    )


# ---------------------------------------------------------------------------
# Section A3: Artin Braid Groups B_n for n = 2, 3, 4, 5
# Disjoint methods:
#   - Construct UNREDUCED n x n Burau V_i(t) preserving column sums = 1
#   - Restrict to invariant sum=0 hyperplane W_0 in disjoint star basis u_k = e_0 - e_{k+1}
#   - Derive Squier form both via restriction B^T D_n(t) B of unreduced Seifert/Squier form
#     AND via direct Q(t) linear solve confirming 1-dimensional uniqueness
#   - Guardrail #3 adversarial unimodular basis conjugation P in GL(n-1, Z) (|det P| = 1)
#   - Verify gens_at_t_minus1 in JSON via explicit unimodular intertwiner Q in GL(n-1, Z)
# ---------------------------------------------------------------------------

def unreduced_burau_matrix(n: int, i: int, t: sp.Symbol) -> sp.Matrix:
    """n x n unreduced Burau generator V_i (1 <= i <= n-1) with column sums == 1."""
    M = sp.eye(n)
    M[i - 1, i - 1] = 1 - t
    M[i - 1, i] = 1
    M[i, i - 1] = t
    M[i, i] = 0
    return M


def adversarial_unimodular(m: int) -> sp.Matrix:
    """Deterministic dense invertible unimodular matrix P in GL(m, Z) with |det P| == 1."""
    if m == 1:
        return sp.Matrix([[-1]])
    L = sp.eye(m)
    U = sp.eye(m)
    for r in range(m):
        if r % 2 == 1:
            U[r, r] = -1
        for c in range(r):
            L[r, c] = (r + 2 * c + 1) * (1 if (r + c) % 2 == 0 else -1)
        for c in range(r + 1, m):
            U[r, c] = (2 * r + c + 1) * (-1 if (r + c) % 2 == 0 else 1)
    P = L * U
    assert abs(int(P.det())) == 1
    return P


def check_artin_relations(gens: list[sp.Matrix]) -> bool:
    r = len(gens)
    m = gens[0].rows
    Z = sp.zeros(m, m)
    for i in range(r):
        for j in range(i + 1, r):
            if j == i + 1:
                if sp.simplify(gens[i] * gens[j] * gens[i] - gens[j] * gens[i] * gens[j]) != Z:
                    return False
            else:
                if sp.simplify(gens[i] * gens[j] - gens[j] * gens[i]) != Z:
                    return False
    return True


def audit_A3(arcA: dict, ledger: AuditLedger) -> None:
    t, x = sp.symbols("t x")
    a3_json = arcA["A3_artin_braids"]
    rows_by_n = {r["n"]: r for r in a3_json["braids"]}
    ledger.check("A3", "braid_count_4", len(a3_json["braids"]) == 4)

    squier_dets_m1: list[int] = []

    for n in (2, 3, 4, 5):
        jrow = rows_by_n.get(n)
        ledger.check("A3", f"n={n}:present_in_json", jrow is not None)
        if jrow is None:
            continue

        m = n - 1
        # Disjoint star basis of W_0 = {v in Z[t,t^-1]^n : sum v_j = 0}: u_k = e_0 - e_{k+1}
        B = sp.zeros(n, m)
        L = sp.zeros(m, n)
        for k in range(m):
            B[0, k] = 1
            B[k + 1, k] = -1
            L[k, k + 1] = -1
        assert L * B == sp.eye(m)

        # Restrict unreduced n x n Burau matrices to W_0
        unred = [unreduced_burau_matrix(n, i, t) for i in range(1, n)]
        gens: list[sp.Matrix] = []
        ones_row = sp.ones(1, n)
        for U in unred:
            assert sp.simplify(ones_row * U - ones_row) == sp.zeros(1, n)
            UB = U * B
            assert sp.simplify(ones_row * UB) == sp.zeros(1, m)
            R = sp.simplify(L * UB)
            assert sp.simplify(B * R - UB) == sp.zeros(n, m)
            gens.append(R)

        # 1. Exact Artin relations
        braid_ok = check_artin_relations(gens)
        ledger.check("A3", f"n={n}:burau_dim", jrow["burau_dim"] == m)
        ledger.check("A3", f"n={n}:braid_relations_ok", braid_ok and jrow["braid_relations_ok"] is True)

        # 2. Garside half-twist Delta_n, word length, centrality, Delta_n^2 = t^n I
        Delta = sp.eye(m)
        wlen = 0
        for r_len in range(n - 1, 0, -1):
            for idx in range(r_len):
                Delta = sp.simplify(Delta * gens[idx])
                wlen += 1
        assert wlen == n * (n - 1) // 2
        Delta2 = sp.simplify(Delta * Delta)
        scalar_expected = t ** n
        delta_sq_is_scalar = sp.simplify(Delta2 - scalar_expected * sp.eye(m)) == sp.zeros(m, m)
        delta_sq_central = all(
            sp.simplify(Delta2 * g - g * Delta2) == sp.zeros(m, m) for g in gens
        )
        delta_sq_m1_diag = int(scalar_expected.subs(t, -1))

        ledger.check("A3", f"n={n}:garside_word_len", jrow["garside_word_len"] == wlen)
        ledger.check("A3", f"n={n}:delta_sq_central", delta_sq_central and jrow["delta_sq_central"] is True)
        ledger.check("A3", f"n={n}:delta_sq_is_t_pow_n", delta_sq_is_scalar)
        ledger.check(
            "A3",
            f"n={n}:delta_sq_scalar",
            sp.simplify(sp.sympify(jrow["delta_sq_scalar"]) - scalar_expected) == 0
            and jrow["delta_sq_scalar"] == str(scalar_expected),
        )
        ledger.check(
            "A3",
            f"n={n}:delta_sq_at_t_minus1_diag",
            jrow["delta_sq_at_t_minus1_diag"] == delta_sq_m1_diag,
        )

        # 3. Coxeter element charpoly
        Cox = sp.eye(m)
        for g in gens:
            Cox = sp.simplify(Cox * g)
        cox_cp = sp.factor(Cox.charpoly(x).as_expr())
        json_cox_cp = sp.sympify(jrow["coxeter_charpoly"])
        ledger.check(
            "A3",
            f"n={n}:coxeter_charpoly_exact",
            sp.expand(cox_cp - json_cox_cp) == 0,
            f"ours={cox_cp} json={jrow['coxeter_charpoly']}",
        )
        ledger.check(
            "A3",
            f"n={n}:coxeter_charpoly_str",
            str(cox_cp) == jrow["coxeter_charpoly"],
            f"ours={str(cox_cp)} json={jrow['coxeter_charpoly']}",
        )

        # 4. Squier Hermitian form via unreduced D_n(t) restriction + Q(t) uniqueness solve
        D_unred = sp.Matrix(
            [[t if a == b else (t - 1 if a < b else 0) for b in range(n)] for a in range(n)]
        )
        unred_form_ok = all(
            sp.simplify(U.subs(t, 1 / t).T * D_unred * U - D_unred) == sp.zeros(n, n)
            for U in unred
        )
        ledger.check("A3", f"n={n}:unreduced_squier_form_invariant", unred_form_ok)

        H_star = sp.simplify(B.T * D_unred * B)
        # Confirm twisted-Hermiticity H(1/t)^T == t^{-1} H(t) and invariance
        herm_ok = sp.simplify(H_star.subs(t, 1 / t).T - (1 / t) * H_star) == sp.zeros(m, m)
        squier_inv_ok = all(
            sp.simplify(g.subs(t, 1 / t).T * H_star * g - H_star) == sp.zeros(m, m)
            for g in gens
        )
        # Independently verify 1-dimensionality of invariant sesquilinear forms over Q(t)
        h_vars = [[sp.Symbol(f"h_{a}_{b}") for b in range(m)] for a in range(m)]
        H_sym = sp.Matrix(h_vars)
        eqs = []
        for g in gens:
            diff = sp.simplify(g.subs(t, 1 / t).T * H_sym * g - H_sym)
            for a in range(m):
                for b in range(m):
                    eqs.append(sp.together(diff[a, b]))
        sol_set = list(sp.linsolve(eqs, [h_vars[a][b] for a in range(m) for b in range(m)]))
        assert len(sol_set) == 1
        H_gen = sp.Matrix([[sp.simplify(sol_set[0][a * m + b]) for b in range(m)] for a in range(m)])
        free_syms = sorted(H_gen.free_symbols - {t}, key=str)
        ledger.check("A3", f"n={n}:squier_form_unique_1d", len(free_syms) == 1)
        # Verify H_star lies in that 1D space
        H_from_sol = sp.simplify(H_gen.subs(free_syms[0], H_star[m - 1, m - 1]))
        ledger.check("A3", f"n={n}:squier_star_matches_solve", sp.simplify(H_from_sol - H_star) == sp.zeros(m, m))

        det_H = sp.factor(H_star.det())
        det_H_m1 = int(det_H.subs(t, -1))
        squier_dets_m1.append(det_H_m1)

        ledger.check(
            "A3",
            f"n={n}:squier_form_invariant",
            herm_ok and squier_inv_ok and jrow["squier_form_invariant"] is True,
        )
        ledger.check(
            "A3",
            f"n={n}:squier_det_exact",
            sp.expand(det_H - sp.sympify(jrow["squier_det"])) == 0,
            f"ours={det_H} json={jrow['squier_det']}",
        )
        ledger.check(
            "A3",
            f"n={n}:squier_det_str",
            str(det_H) == jrow["squier_det"],
            f"ours={str(det_H)} json={jrow['squier_det']}",
        )
        ledger.check(
            "A3",
            f"n={n}:squier_det_at_t_minus1",
            jrow["squier_det_at_t_minus1"] == det_H_m1,
        )

        # 5. Guardrail #3 Adversarial Unimodular Basis-Scrambling Test: P in GL(n-1, Z)
        P = adversarial_unimodular(m)
        P_inv = P.inv()
        assert P * P_inv == sp.eye(m)
        gens_P = [sp.simplify(P_inv * g * P) for g in gens]
        H_P = sp.simplify(P.T * H_star * P)
        adv_artin = check_artin_relations(gens_P)
        adv_squier = all(
            sp.simplify(gP.subs(t, 1 / t).T * H_P * gP - H_P) == sp.zeros(m, m)
            for gP in gens_P
        )
        adv_herm = sp.simplify(H_P.subs(t, 1 / t).T - (1 / t) * H_P) == sp.zeros(m, m)
        adv_det_ok = sp.expand(H_P.det() - det_H) == 0
        adv_det_m1_ok = int(H_P.det().subs(t, -1)) == det_H_m1
        Cox_P = sp.eye(m)
        for gP in gens_P:
            Cox_P = sp.simplify(Cox_P * gP)
        adv_cox_ok = sp.expand(Cox_P.charpoly(x).as_expr() - cox_cp) == 0

        ledger.check("A3", f"n={n}:adversarial_GLZ_artin", adv_artin)
        ledger.check("A3", f"n={n}:adversarial_GLZ_squier_inv", adv_squier and adv_herm)
        ledger.check("A3", f"n={n}:adversarial_GLZ_squier_det_inv", adv_det_ok and adv_det_m1_ok)
        ledger.check("A3", f"n={n}:adversarial_GLZ_coxeter_inv", adv_cox_ok)

        # 6. Verify gens_at_t_minus1 in JSON + exact GL(n-1, Z) intertwiner with star basis!
        gens_json = [sp.Matrix(g) for g in jrow["gens_at_t_minus1"]]
        gens_star_m1 = [g.subs(t, -1) for g in gens]
        ledger.check("A3", f"n={n}:json_gens_count", len(gens_json) == m)
        ledger.check("A3", f"n={n}:json_gens_artin_ok", check_artin_relations(gens_json))

        Cox_jm1 = sp.eye(m)
        for gj in gens_json:
            Cox_jm1 = Cox_jm1 * gj
        ledger.check(
            "A3",
            f"n={n}:json_gens_coxeter_m1",
            sp.expand(Cox_jm1.charpoly(x).as_expr() - cox_cp.subs(t, -1)) == 0,
        )

        # Solve Q * G_json[i] == G_star_m1[i] * Q for unimodular Q in GL(m, Z)
        q_vars = [[sp.Symbol(f"q_{a}_{b}") for b in range(m)] for a in range(m)]
        Q_sym = sp.Matrix(q_vars)
        q_eqs = []
        for gs, gj in zip(gens_star_m1, gens_json):
            diff = Q_sym * gj - gs * Q_sym
            for a in range(m):
                for b in range(m):
                    q_eqs.append(diff[a, b])
        q_sol = list(sp.linsolve(q_eqs, [q_vars[a][b] for a in range(m) for b in range(m)]))
        assert len(q_sol) == 1
        Q_mat = sp.Matrix([[q_sol[0][a * m + b] for b in range(m)] for a in range(m)])
        q_free = sorted(Q_mat.free_symbols, key=str)
        Q_int = Q_mat.subs({fv: (1 if idx == 0 else 0) for idx, fv in enumerate(q_free)})
        q_all_int = all(entry.is_integer for entry in Q_int)
        q_unimod = q_all_int and (abs(int(Q_int.det())) == 1)
        q_intertwines = q_unimod and all(
            Q_int * gj == gs * Q_int for gs, gj in zip(gens_star_m1, gens_json)
        )
        ledger.check(
            "A3",
            f"n={n}:json_gens_GLZ_conjugate_to_star_basis",
            q_intertwines,
            f"det(Q)={Q_int.det()}",
        )

    ledger.check(
        "A3",
        "squier_det_t_minus1_sequence_0_1_0_1",
        squier_dets_m1 == [0, 1, 0, 1],
        f"got {squier_dets_m1}",
    )


# ---------------------------------------------------------------------------
# Top-Level Metadata Checks & Main Driver
# ---------------------------------------------------------------------------

def main() -> int:
    here = Path(__file__).resolve()
    json_path = here.parent / "arcA_out.json"
    ledger = AuditLedger()

    # 0. Self AST hygiene
    self_ast = audit_self_ast(here, ledger)

    # Load arcA_out.json ONLY
    arcA = json.loads(json_path.read_text(encoding="utf-8"))

    # Top-level metadata checks
    ledger.check("META", "arc_name", arcA.get("arc") == "ArcA_prematrix_foundations")
    hyg = arcA.get("ast_hygiene", {})
    ledger.check(
        "META",
        "json_ast_hygiene_clean",
        hyg.get("clean") is True
        and hyg.get("float_literals") == 0
        and hyg.get("complex_literals") == 0
        and hyg.get("casts") == 0
        and hyg.get("bad_imports") == 0,
    )
    ledger.check("META", "firewall_zero", arcA.get("firewall") == f"0 of {10 + 9}")

    # Sections A1, A2, A3
    audit_A1(arcA, ledger)
    audit_A2(arcA, ledger)
    audit_A3(arcA, ledger)

    sha256 = hashlib.sha256(here.read_bytes()).hexdigest()
    verdict = "PASS" if ledger.failed == 0 else "FAIL"

    print("=== COLD-ROOM ZERO-TRUST REFEREE REPORT: ARC A ===")
    print(f"Script:  {here}")
    print(f"SHA-256: {sha256}")
    print(f"Target:  {json_path}")
    print(f"Self AST Hygiene: {self_ast}")
    print("Section Check Counts (passed / failed):")
    for sec in ("AST", "META", "A1", "A2", "A3"):
        p_cnt, f_cnt = ledger.section_counts.get(sec, [0, 0])
        print(f"  {sec:4s}: {p_cnt:3d} passed, {f_cnt:3d} failed")
    print(f"TOTAL:   {ledger.passed} passed, {ledger.failed} failed ({ledger.passed + ledger.failed} checks)")
    for note in ledger.notes:
        print(f"NOTE:    {note}")
    if ledger.discrepancies:
        print("DISCREPANCIES:")
        for d_msg in ledger.discrepancies:
            print(f"  - {d_msg}")
    print(f"VERDICT: {verdict}")
    return 0 if ledger.failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
