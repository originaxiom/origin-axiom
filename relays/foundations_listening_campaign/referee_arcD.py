#!/usr/bin/env python3
"""Independent Cold-Room Zero-Trust Referee for Arc D.

Verifies every claim in arcD_out.json using completely disjoint algebraic
methods (stdlib + sympy only, exact integer/rational arithmetic, zero float
or complex literals, zero RNG, pure-mathematics vocabulary only):

  D1: Exhaustive Lyndon word enumeration (Duval algorithm cross-checked against
      direct aperiodic-minimal-necklace filtering), exact Mobius Witt formula,
      explicit Lyndon bracket polynomials in the free associative algebra, and
      exact Dynkin-Specht-Wever projection rank and span equality.
  D2: First Johnson homomorphism tau_1: IA_n -> Hom(H, Lambda^2 H) for n=2,3,4
      computed via TWO independent disjoint engines:
        (a) Exact class-2 nilpotent Heisenberg group Z^n x Lambda^2(Z^n)
            with (v1, w1) * (v2, w2) = (v1 + v2, w1 + w2 + v1 ^ v2),
        (b) Exact Fox free differential calculus d/dx_j in Z[F_n] with
            Fundamental Fox Identity check, abelianization, and 2-form extraction.
      Verifies Magnus generator invertibility, IA_n membership, exact ranks
      (2,2,0), (9,3,6), (24,4,20), contraction split Hom = Inn (+) Ker(tr),
      SL(n, Z)-equivariance under multiple distinct SL(n, Z) basis changes, and
      non-abelian Aut^+(F_n)-conjugation equivariance of tau_1.
  D3: Exact verification via Fox calculus + class-2 nilpotent arithmetic of the
      Tribonacci ratio sigma_1^{-1} o sigma_2 = K_{1,2}^{-1} in IA_3 (non-inner
      in Out(F_3), nontrivial in 6D outer quotient tau_1(IO_3)), K_{0,1,2}, and
      F_2 degree-2 separation of abab vs aabb (including second-order Fox
      derivatives and exact normalization accounting).
"""

from __future__ import annotations

import ast
import hashlib
import itertools
import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Sequence, Tuple

from sympy import Matrix
from sympy.polys.domains import QQ, ZZ
from sympy.polys.matrices import DomainMatrix


ALLOWED_TOP_IMPORTS = {
    "__future__",
    "ast",
    "fractions",
    "hashlib",
    "itertools",
    "json",
    "pathlib",
    "sys",
    "sympy",
    "typing",
}


class CheckLedger:
    """Exact pass/fail check counter with zero hardcoded verdicts."""

    def __init__(self) -> None:
        self.passed: int = 0
        self.failed: int = 0
        self.failures: List[str] = []
        self.notes: List[str] = []

    def check(self, name: str, condition: bool, detail: str = "") -> None:
        if condition:
            self.passed += 1
        else:
            self.failed += 1
            msg = f"FAIL [{name}]" + (f": {detail}" if detail else "")
            self.failures.append(msg)

    def note(self, msg: str) -> None:
        self.notes.append(msg)

    @property
    def total(self) -> int:
        return self.passed + self.failed


# =============================================================================
# Section 0: AST Hygiene Self-Audit
# =============================================================================


def audit_self_ast(script_path: Path) -> Dict[str, int | bool]:
    source = script_path.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(script_path))
    float_literals = 0
    complex_literals = 0
    casts = 0
    bad_imports = 0

    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if isinstance(node.value, float):
                float_literals += 1
            elif isinstance(node.value, complex):
                complex_literals += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
                casts += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                top = alias.name.split(".")[0]
                if top not in ALLOWED_TOP_IMPORTS:
                    bad_imports += 1
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                top = node.module.split(".")[0]
                if top not in ALLOWED_TOP_IMPORTS:
                    bad_imports += 1

    clean = (
        float_literals == 0
        and complex_literals == 0
        and casts == 0
        and bad_imports == 0
    )
    return {
        "float_literals": float_literals,
        "complex_literals": complex_literals,
        "casts": casts,
        "bad_imports": bad_imports,
        "clean": clean,
    }


# =============================================================================
# Exact Linear Algebra Helpers (SymPy DomainMatrix over QQ)
# =============================================================================


def exact_rank(rows: Sequence[Sequence[int | Fraction]]) -> int:
    if not rows or not rows[0]:
        return 0
    dm_rows = []
    for r in rows:
        dm_rows.append([QQ(v.numerator, v.denominator) if isinstance(v, Fraction) else QQ(int(v)) for v in r])
    dm = DomainMatrix(dm_rows, (len(dm_rows), len(dm_rows[0])), QQ)
    return int(dm.rank())


def exact_nullspace_cols(rows: Sequence[Sequence[int]]) -> List[List[Fraction]]:
    """Return exact rational basis columns for ker(A)."""
    mat = Matrix([[int(x) for x in r] for r in rows])
    ns = mat.nullspace()
    cols: List[List[Fraction]] = []
    for vec in ns:
        col = [Fraction(int(entry.p), int(entry.q)) for entry in vec]
        cols.append(col)
    return cols


def cols_to_rows(cols: Sequence[Sequence[int | Fraction]], nrows: int) -> List[List[int | Fraction]]:
    if not cols:
        return [[] for _ in range(nrows)]
    return [[cols[j][i] for j in range(len(cols))] for i in range(nrows)]


def in_colspace(basis_cols: Sequence[Sequence[int | Fraction]], vec: Sequence[int | Fraction]) -> bool:
    nrows = len(vec)
    if not basis_cols:
        return all(x == 0 for x in vec)
    r0 = exact_rank(cols_to_rows(basis_cols, nrows))
    r1 = exact_rank(cols_to_rows(list(basis_cols) + [list(vec)], nrows))
    return r0 == r1


# =============================================================================
# Section D1: Witt Ranks via Lyndon Words, Lyndon Brackets & DSW Operator
# =============================================================================


def mobius(m: int) -> int:
    if m == 1:
        return 1
    rem = m
    prime_count = 0
    d = 2
    while d * d <= rem:
        if rem % d == 0:
            rem //= d
            if rem % d == 0:
                return 0
            prime_count += 1
        d += 1
    if rem > 1:
        prime_count += 1
    return -1 if (prime_count % 2 == 1) else 1


def witt_formula(n: int, k: int) -> int:
    total = 0
    for d in range(1, k + 1):
        if k % d == 0:
            total += mobius(d) * (n ** (k // d))
    if total % k != 0:
        raise ValueError(f"Witt numerator {total} not divisible by {k}")
    return total // k


def lyndon_words_duval(n: int, max_len: int) -> Dict[int, List[Tuple[int, ...]]]:
    """Generate all Lyndon words of length 1..max_len over {0..n-1} via Duval's algorithm."""
    by_len: Dict[int, List[Tuple[int, ...]]] = {k: [] for k in range(1, max_len + 1)}
    w: List[int] = [-1]
    while w:
        w[-1] += 1
        m = len(w)
        by_len[m].append(tuple(w))
        while len(w) < max_len:
            w.append(w[-m])
        while w and w[-1] == n - 1:
            w.pop()
    return by_len


def lyndon_words_exhaustive(n: int, k: int) -> List[Tuple[int, ...]]:
    """Exhaustively enumerate all n^k words and filter strictly minimal aperiodic rotations."""
    out: List[Tuple[int, ...]] = []
    for w in itertools.product(range(n), repeat=k):
        is_lyndon = True
        for shift in range(1, k):
            if not (w < w[shift:] + w[:shift]):
                is_lyndon = False
                break
        if is_lyndon:
            out.append(w)
    return out


AssocPoly = Dict[Tuple[int, ...], int]


def poly_add(a: AssocPoly, b: AssocPoly, scale_b: int = 1) -> AssocPoly:
    res = dict(a)
    for mon, coeff in b.items():
        val = res.get(mon, 0) + scale_b * coeff
        if val == 0:
            res.pop(mon, None)
        else:
            res[mon] = val
    return res


def poly_mul(a: AssocPoly, b: AssocPoly) -> AssocPoly:
    res: AssocPoly = {}
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            mon = m1 + m2
            val = res.get(mon, 0) + c1 * c2
            if val == 0:
                res.pop(mon, None)
            else:
                res[mon] = val
    return res


def poly_bracket(a: AssocPoly, b: AssocPoly) -> AssocPoly:
    return poly_add(poly_mul(a, b), poly_mul(b, a), -1)


def dsw_monomial(mon: Tuple[int, ...]) -> AssocPoly:
    """Dynkin-Specht-Wever left-normed bracket [...[[x_{i1}, x_{i2}], x_{i3}]..., x_{ik}]."""
    acc: AssocPoly = {(mon[0],): 1}
    for letter in mon[1:]:
        acc = poly_bracket(acc, {(letter,): 1})
    return acc


def dsw_apply(poly: AssocPoly) -> AssocPoly:
    res: AssocPoly = {}
    for mon, coeff in poly.items():
        img = dsw_monomial(mon)
        res = poly_add(res, img, coeff)
    return res


def build_lyndon_brackets(
    lyndon_by_len: Dict[int, List[Tuple[int, ...]]], max_k: int
) -> Dict[Tuple[int, ...], AssocPoly]:
    """Construct standard Lyndon bracket polynomials b(w) in Z<x_0,...,x_{n-1}>."""
    lyndon_set = set()
    for k in range(1, max_k + 1):
        lyndon_set.update(lyndon_by_len[k])

    brackets: Dict[Tuple[int, ...], AssocPoly] = {}
    for k in range(1, max_k + 1):
        for w in lyndon_by_len[k]:
            if k == 1:
                brackets[w] = {w: 1}
            else:
                split_idx = -1
                for i in range(1, k):
                    if w[i:] in lyndon_set:
                        split_idx = i
                        break
                if split_idx < 0:
                    raise ValueError(f"No Lyndon suffix found for {w}")
                u, v = w[:split_idx], w[split_idx:]
                if u not in lyndon_set:
                    raise ValueError(f"Prefix {u} of Lyndon word {w} is not Lyndon")
                brackets[w] = poly_bracket(brackets[u], brackets[v])
    return brackets


def verify_d1(arc_d1: Dict, ledger: CheckLedger) -> None:
    ledger.check(
        "D1.container_keys_exact",
        set(arc_d1.keys()) == {"free_lie_tower"},
        f"keys={set(arc_d1.keys())}",
    )
    tower = arc_d1["free_lie_tower"]
    ledger.check("D1.tower_length", len(tower) == 3, f"got {len(tower)}")
    expected_ns = [2, 3, 4]
    ledger.check("D1.tower_ns", [row["n"] for row in tower] == expected_ns)

    direct_max_k = {2: 4, 3: 4, 4: 3}
    bonus_max_k = {2: 6, 3: 4, 4: 3}

    for row in tower:
        n = row["n"]
        ledger.check(
            f"D1.n{n}.json_keys_exact",
            set(row.keys()) == {"n", "witt_k1_to_k6", "direct_lie_dims", "matches_witt"},
            f"keys={set(row.keys())}",
        )
        duval = lyndon_words_duval(n, 6)

        lyndon_counts: List[int] = []
        witt_counts: List[int] = []
        for k in range(1, 7):
            exh = lyndon_words_exhaustive(n, k)
            ledger.check(
                f"D1.n{n}.k{k}.duval_eq_exhaustive",
                duval[k] == exh,
                f"duval={len(duval[k])}, exh={len(exh)}",
            )
            w_val = witt_formula(n, k)
            ledger.check(
                f"D1.n{n}.k{k}.lyndon_eq_witt",
                len(exh) == w_val,
                f"lyndon={len(exh)}, witt={w_val}",
            )
            lyndon_counts.append(len(exh))
            witt_counts.append(w_val)

        ledger.check(
            f"D1.n{n}.witt_k1_to_k6_match_json",
            lyndon_counts == row["witt_k1_to_k6"],
            f"ref={lyndon_counts}, json={row['witt_k1_to_k6']}",
        )

        # Build explicit Lyndon bracket polynomials in the free associative algebra
        bmax = bonus_max_k[n]
        brackets = build_lyndon_brackets(duval, bmax)

        computed_direct_dims: List[int] = []
        for k in range(1, bmax + 1):
            words_k = duval[k]
            monomials = list(itertools.product(range(n), repeat=k))
            mon_idx = {m: idx for idx, m in enumerate(monomials)}
            dim_assoc = len(monomials)

            # 1. Chen-Fox-Lyndon triangularity & DSW eigenrelation theta_k(b(w)) = k * b(w)
            triangular_ok = True
            dsw_eigen_ok = True
            lyndon_cols: List[List[int]] = []
            for w in words_k:
                poly = brackets[w]
                min_mon = min(poly.keys())
                if min_mon != w or poly[min_mon] != 1:
                    triangular_ok = False
                dsw_img = dsw_apply(poly)
                scaled = {m: k * c for m, c in poly.items()}
                if dsw_img != scaled:
                    dsw_eigen_ok = False
                col = [0] * dim_assoc
                for m, c in poly.items():
                    col[mon_idx[m]] = c
                lyndon_cols.append(col)

            ledger.check(f"D1.n{n}.k{k}.lyndon_triangularity", triangular_ok)
            ledger.check(f"D1.n{n}.k{k}.lyndon_dsw_eigen_k", dsw_eigen_ok)

            # 2. Exact rank of Lyndon brackets over QQ
            rank_lyndon = exact_rank(cols_to_rows(lyndon_cols, dim_assoc))
            ledger.check(
                f"D1.n{n}.k{k}.lyndon_bracket_rank",
                rank_lyndon == len(words_k),
                f"rank={rank_lyndon}, expected={len(words_k)}",
            )

            # 3. Full DSW operator matrix Theta_k on all n^k monomials:
            #    verify Theta_k^2 = k * Theta_k, tr(Theta_k) = k * l_n(k),
            #    rank(Theta_k) = l_n(k), and span(Lyndon) = im(Theta_k).
            theta_cols: List[List[int]] = []
            trace_theta = 0
            for j, m in enumerate(monomials):
                img = dsw_monomial(m)
                col = [0] * dim_assoc
                for m2, c in img.items():
                    col[mon_idx[m2]] = c
                trace_theta += col[j]
                theta_cols.append(col)

            theta_rows = cols_to_rows(theta_cols, dim_assoc)
            dm_theta = DomainMatrix(
                [[ZZ(x) for x in r] for r in theta_rows],
                (dim_assoc, dim_assoc),
                ZZ,
            )
            dm_sq = dm_theta * dm_theta
            dm_scaled = dm_theta.scalarmul(ZZ(k))
            ledger.check(f"D1.n{n}.k{k}.dsw_projection_sq_eq_k", dm_sq == dm_scaled)
            ledger.check(
                f"D1.n{n}.k{k}.dsw_trace_eq_k_witt",
                trace_theta == k * len(words_k),
                f"trace={trace_theta}, expected={k * len(words_k)}",
            )

            rank_dsw = int(dm_theta.to_field().rank())
            ledger.check(
                f"D1.n{n}.k{k}.dsw_image_rank_eq_witt",
                rank_dsw == len(words_k),
                f"rank_dsw={rank_dsw}, witt={len(words_k)}",
            )

            joint_rank = exact_rank(cols_to_rows(lyndon_cols + theta_cols, dim_assoc))
            ledger.check(
                f"D1.n{n}.k{k}.lyndon_spans_exact_free_lie",
                joint_rank == rank_dsw == rank_lyndon,
                f"joint={joint_rank}, dsw={rank_dsw}, lyndon={rank_lyndon}",
            )

            if k <= direct_max_k[n]:
                computed_direct_dims.append(rank_dsw)

        ledger.check(
            f"D1.n{n}.direct_lie_dims_match_json",
            computed_direct_dims == row["direct_lie_dims"],
            f"ref={computed_direct_dims}, json={row['direct_lie_dims']}",
        )
        computed_matches_witt = computed_direct_dims == lyndon_counts[: len(computed_direct_dims)]
        ledger.check(
            f"D1.n{n}.matches_witt_match_json",
            computed_matches_witt == row["matches_witt"] and computed_matches_witt,
        )


# =============================================================================
# Free Group F_n, Nilpotent Class-2 Group G_n, and Exact Fox Calculus
# =============================================================================

Word = Tuple[int, ...]  # 1-based signed letters: +(i+1) for x_i, -(i+1) for x_i^{-1}
Endo = Tuple[Word, ...]  # image tuple (f(x_0), ..., f(x_{n-1}))
GroupRingElem = Dict[Word, int]


def reduce_word(letters: Sequence[int]) -> Word:
    stack: List[int] = []
    for c in letters:
        if c == 0:
            raise ValueError("Zero letter invalid in 1-based free group encoding")
        if stack and stack[-1] == -c:
            stack.pop()
        else:
            stack.append(c)
    return tuple(stack)


def word_mul(u: Word, v: Word) -> Word:
    return reduce_word(list(u) + list(v))


def word_inv(u: Word) -> Word:
    return tuple(-c for c in reversed(u))


def word_comm(u: Word, v: Word) -> Word:
    """Commutator [u, v] = u v u^{-1} v^{-1}."""
    return reduce_word(list(u) + list(v) + list(word_inv(u)) + list(word_inv(v)))


def gen_word(i: int) -> Word:
    return (i + 1,)


def apply_endo(f: Endo, w: Word) -> Word:
    out: List[int] = []
    for c in w:
        if c > 0:
            out.extend(f[c - 1])
        else:
            out.extend(word_inv(f[-c - 1]))
    return reduce_word(out)


def compose_endo(f: Endo, g: Endo) -> Endo:
    """Return (f o g)(x_i) = f(g(x_i))."""
    return tuple(apply_endo(f, img) for img in g)


def id_endo(n: int) -> Endo:
    return tuple(gen_word(i) for i in range(n))


def word_abelianization(w: Word, n: int) -> Tuple[int, ...]:
    v = [0] * n
    for c in w:
        if c > 0:
            v[c - 1] += 1
        else:
            v[-c - 1] -= 1
    return tuple(v)


# --- Disjoint Engine A: Exact Class-2 Nilpotent Heisenberg Group Z^n x Lambda^2(Z^n) ---


def wedge_pairs(n: int) -> List[Tuple[int, int]]:
    return [(p, q) for p in range(n) for q in range(p + 1, n)]


def wedge_vec(v1: Sequence[int], v2: Sequence[int], pairs: Sequence[Tuple[int, int]]) -> Tuple[int, ...]:
    return tuple(v1[p] * v2[q] - v1[q] * v2[p] for p, q in pairs)


def heis_mul(
    g1: Tuple[Tuple[int, ...], Tuple[int, ...]],
    g2: Tuple[Tuple[int, ...], Tuple[int, ...]],
    pairs: Sequence[Tuple[int, int]],
) -> Tuple[Tuple[int, ...], Tuple[int, ...]]:
    v1, w1 = g1
    v2, w2 = g2
    wv = wedge_vec(v1, v2, pairs)
    v = tuple(a + b for a, b in zip(v1, v2))
    w = tuple(a + b + c for a, b, c in zip(w1, w2, wv))
    return (v, w)


def heis_inv(
    g: Tuple[Tuple[int, ...], Tuple[int, ...]]
) -> Tuple[Tuple[int, ...], Tuple[int, ...]]:
    v, w = g
    return (tuple(-a for a in v), tuple(-b for b in w))


def heis_comm(
    g1: Tuple[Tuple[int, ...], Tuple[int, ...]],
    g2: Tuple[Tuple[int, ...], Tuple[int, ...]],
    pairs: Sequence[Tuple[int, int]],
) -> Tuple[Tuple[int, ...], Tuple[int, ...]]:
    return heis_mul(heis_mul(g1, g2, pairs), heis_mul(heis_inv(g1), heis_inv(g2), pairs), pairs)


def eval_heisenberg(word: Word, n: int) -> Tuple[Tuple[int, ...], Tuple[int, ...]]:
    pairs = wedge_pairs(n)
    m = len(pairs)
    acc = (tuple(0 for _ in range(n)), tuple(0 for _ in range(m)))
    for c in word:
        idx = abs(c) - 1
        sgn = 1 if c > 0 else -1
        v_step = tuple(sgn if j == idx else 0 for j in range(n))
        w_step = tuple(0 for _ in range(m))
        acc = heis_mul(acc, (v_step, w_step), pairs)
    return acc


def tau1_heisenberg(f: Endo, n: int) -> List[int]:
    vec: List[int] = []
    for i in range(n):
        diff_word = word_mul(f[i], word_inv(gen_word(i)))
        v, w = eval_heisenberg(diff_word, n)
        if any(x != 0 for x in v):
            raise ValueError(f"Automorphism not in IA_{n}: abelianization residual {v}")
        for entry in w:
            if entry % 2 != 0:
                raise ValueError(f"Expected even Heisenberg commutator entry, got {entry}")
            vec.append(entry // 2)
    return vec


# --- Disjoint Engine B: Exact Fox Free Differential Calculus in Z[F_n] ---


def gr_add(a: GroupRingElem, b: GroupRingElem, scale_b: int = 1) -> GroupRingElem:
    res = dict(a)
    for w, c in b.items():
        val = res.get(w, 0) + scale_b * c
        if val == 0:
            res.pop(w, None)
        else:
            res[w] = val
    return res


def gr_left_mul_word(prefix: Word, elem: GroupRingElem) -> GroupRingElem:
    res: GroupRingElem = {}
    for w, c in elem.items():
        prod = word_mul(prefix, w)
        val = res.get(prod, 0) + c
        if val == 0:
            res.pop(prod, None)
        else:
            res[prod] = val
    return res


def gr_right_mul_word(elem: GroupRingElem, suffix: Word) -> GroupRingElem:
    res: GroupRingElem = {}
    for w, c in elem.items():
        prod = word_mul(w, suffix)
        val = res.get(prod, 0) + c
        if val == 0:
            res.pop(prod, None)
        else:
            res[prod] = val
    return res


def fox_derivatives_word(w: Word, n: int) -> List[GroupRingElem]:
    """Compute exact Fox derivatives d(w)/d(x_j) in Z[F_n] for j = 0..n-1."""
    derivs: List[GroupRingElem] = [{} for _ in range(n)]
    prefix: Word = ()
    for c in w:
        if c > 0:
            j = c - 1
            derivs[j] = gr_add(derivs[j], {prefix: 1})
            prefix = word_mul(prefix, (c,))
        else:
            j = -c - 1
            prefix = word_mul(prefix, (c,))
            derivs[j] = gr_add(derivs[j], {prefix: -1})
    return derivs


def fox_derivatives_gr(elem: GroupRingElem, n: int) -> List[GroupRingElem]:
    """Linearly extend Fox derivatives d/d(x_j) to Z[F_n] (for higher-order Fox derivatives)."""
    totals: List[GroupRingElem] = [{} for _ in range(n)]
    for w, coeff in elem.items():
        dw = fox_derivatives_word(w, n)
        for j in range(n):
            totals[j] = gr_add(totals[j], dw[j], coeff)
    return totals


def verify_fundamental_fox_identity(w: Word, n: int) -> bool:
    """Verify sum_j (dw/dx_j) * (x_j - 1) == w - 1 in Z[F_n]."""
    derivs = fox_derivatives_word(w, n)
    lhs: GroupRingElem = {}
    for j in range(n):
        term_x = gr_right_mul_word(derivs[j], gen_word(j))
        lhs = gr_add(lhs, term_x, 1)
        lhs = gr_add(lhs, derivs[j], -1)
    rhs: GroupRingElem = {}
    rhs = gr_add(rhs, {w: 1}, 1)
    rhs = gr_add(rhs, {(): 1}, -1)
    return lhs == rhs


def gr_augment(elem: GroupRingElem) -> int:
    return sum(elem.values())


def gr_eps1(elem: GroupRingElem, n: int) -> Tuple[int, ...]:
    """Degree-1 abelianized image sum_g c_g * ab(g) in Z^n."""
    acc = [0] * n
    for w, coeff in elem.items():
        ab = word_abelianization(w, n)
        for j in range(n):
            acc[j] += coeff * ab[j]
    return tuple(acc)


def fox_abelianization_matrix(f: Endo, n: int) -> List[List[int]]:
    """Column i is the abelianization of f(x_i), computed via eps(df(x_i)/dx_m)."""
    mat = [[0] * n for _ in range(n)]
    for i in range(n):
        derivs = fox_derivatives_word(f[i], n)
        for m in range(n):
            mat[m][i] = gr_augment(derivs[m])
    return mat


def fox_omega(w: Word, n: int) -> Tuple[int, ...]:
    """Compute Fox 2-form Omega_Fox(w) = sum_j eps_1(dw/dx_j) ^ e_j in Lambda^2(Z^n)."""
    pairs = wedge_pairs(n)
    derivs = fox_derivatives_word(w, n)
    acc = [0] * len(pairs)
    for j in range(n):
        e1 = gr_eps1(derivs[j], n)
        ej = tuple(1 if r == j else 0 for r in range(n))
        term = wedge_vec(e1, ej, pairs)
        for idx in range(len(pairs)):
            acc[idx] += term[idx]
    return tuple(acc)


def tau1_fox(f: Endo, n: int) -> List[int]:
    """Compute tau_1(f) in Hom(H, Lambda^2 H) strictly via Fox differential calculus."""
    ab_mat = fox_abelianization_matrix(f, n)
    ident = [[1 if r == c else 0 for c in range(n)] for r in range(n)]
    if ab_mat != ident:
        raise ValueError(f"Endomorphism not in IA_{n}: M={ab_mat}")

    vec: List[int] = []
    for i in range(n):
        diff_word = word_mul(f[i], word_inv(gen_word(i)))
        om_diff = fox_omega(diff_word, n)
        om_direct = fox_omega(f[i], n)
        if om_diff != om_direct:
            raise ValueError(f"Fox 2-form mismatch: {om_diff} != {om_direct}")
        for entry in om_diff:
            if entry % 2 != 0:
                raise ValueError(f"Expected even Fox 2-form entry, got {entry}")
            vec.append(entry // 2)
    return vec


# =============================================================================
# Magnus Generators, Inner Automorphisms, Contraction & SL(n, Z) Representation
# =============================================================================


def make_K_ij(n: int, i: int, j: int, power: int = 1) -> Endo:
    """K_{ij}^{power}: x_i |-> x_j^{power} x_i x_j^{-power}, others fixed."""
    imgs = [gen_word(m) for m in range(n)]
    if power == 1:
        imgs[i] = reduce_word([j + 1, i + 1, -(j + 1)])
    elif power == -1:
        imgs[i] = reduce_word([-(j + 1), i + 1, j + 1])
    else:
        raise ValueError("Only power +/-1 supported")
    return tuple(imgs)


def make_K_ijk(n: int, i: int, j: int, k: int, power: int = 1) -> Endo:
    """K_{ijk}^{power}: x_i |-> x_i [x_j, x_k]^{power}, others fixed."""
    imgs = [gen_word(m) for m in range(n)]
    c = word_comm(gen_word(j), gen_word(k))
    if power == -1:
        c = word_inv(c)
    elif power != 1:
        raise ValueError("Only power +/-1 supported")
    imgs[i] = word_mul(gen_word(i), c)
    return tuple(imgs)


def make_inner(n: int, k: int) -> Endo:
    """ad_{x_k}: x_i |-> x_k x_i x_k^{-1} for all i."""
    return tuple(reduce_word([k + 1, i + 1, -(k + 1)]) for i in range(n))


def make_nielsen_transvection(n: int, i: int, j: int, power: int = 1) -> Endo:
    """x_i |-> x_i x_j^{power}, others fixed (det = +1 in SL(n, Z))."""
    imgs = [gen_word(m) for m in range(n)]
    if power == 1:
        imgs[i] = reduce_word([i + 1, j + 1])
    elif power == -1:
        imgs[i] = reduce_word([i + 1, -(j + 1)])
    else:
        raise ValueError("Only power +/-1 supported")
    return tuple(imgs)


def make_signed_cyclic_shift(n: int) -> Tuple[Endo, Endo]:
    """Signed cyclic permutation in Aut^+(F_n) with det = +1, plus its exact inverse."""
    # Map x_0 -> x_1, ..., x_{n-2} -> x_{n-1}, x_{n-1} -> x_0^{(-1)^{n-1}}
    # Check determinant of permutation matrix:
    # Cyclic shift (0->1->...->n-1->0) has sign (-1)^{n-1}; flipping x_{n-1} image sign gives det = +1.
    last_sign = -1 if (n % 2 == 0) else 1
    fwd = tuple(
        (i + 2,) if i < n - 1 else (last_sign * 1,)
        for i in range(n)
    )
    inv = tuple(
        (last_sign * n,) if i == 0 else (i,)
        for i in range(n)
    )
    return fwd, inv


def contraction_matrix(n: int) -> List[List[int]]:
    """Canonical GL(n, Z)-equivariant contraction C: Hom(H, Lambda^2 H) -> H.

    C(e_i^* (x) (e_p ^ e_q)) = delta_{i,p} e_q - delta_{i,q} e_p.
    Column index is i * C(n, 2) + pair_idx(p, q).
    """
    pairs = wedge_pairs(n)
    m = len(pairs)
    dim_hom = n * m
    C = [[0] * dim_hom for _ in range(n)]
    for i in range(n):
        for p_idx, (p, q) in enumerate(pairs):
            col = i * m + p_idx
            if i == p:
                C[q][col] += 1
            if i == q:
                C[p][col] -= 1
    return C


def sl_action_matrix(g_mat: List[List[int]], n: int) -> Matrix:
    """Compute exact integer matrix rho(g) = (g^{-1})^T (x) Lambda^2(g) on Hom(H, Lambda^2 H)."""
    G = Matrix(g_mat)
    if G.det() != 1:
        raise ValueError(f"Matrix not in SL({n}, Z): det={G.det()}")
    G_inv_T = G.inv().T

    pairs = wedge_pairs(n)
    m = len(pairs)
    lam2 = Matrix(
        m,
        m,
        lambda a, b: (
            g_mat[pairs[a][0]][pairs[b][0]] * g_mat[pairs[a][1]][pairs[b][1]]
            - g_mat[pairs[a][0]][pairs[b][1]] * g_mat[pairs[a][1]][pairs[b][0]]
        ),
    )

    dim_hom = n * m
    rho = Matrix(
        dim_hom,
        dim_hom,
        lambda row, col: G_inv_T[row // m, col // m] * lam2[row % m, col % m],
    )
    return rho


def build_sl_aut_probes(n: int) -> List[Tuple[str, Endo, Endo]]:
    """Construct multiple deterministic Aut^+(F_n) elements covering generators & dense products."""
    probes: List[Tuple[str, Endo, Endo]] = []

    # 1. Elementary Nielsen transvections (i != j)
    for i in range(n):
        for j in range(n):
            if i != j:
                t_fwd = make_nielsen_transvection(n, i, j, 1)
                t_inv = make_nielsen_transvection(n, i, j, -1)
                probes.append((f"T_{i}_{j}", t_fwd, t_inv))

    # 2. Signed cyclic shift in Aut^+(F_n)
    c_fwd, c_inv = make_signed_cyclic_shift(n)
    probes.append(("signed_shift", c_fwd, c_inv))

    # 3. Dense non-trivial unimodular composites
    def chain(steps: Sequence[Tuple[Endo, Endo]]) -> Tuple[Endo, Endo]:
        fwd = id_endo(n)
        inv = id_endo(n)
        for s_f, s_i in steps:
            fwd = compose_endo(s_f, fwd)
            inv = compose_endo(inv, s_i)
        return fwd, inv

    if n == 2:
        t01 = (make_nielsen_transvection(2, 0, 1, 1), make_nielsen_transvection(2, 0, 1, -1))
        t10 = (make_nielsen_transvection(2, 1, 0, 1), make_nielsen_transvection(2, 1, 0, -1))
        t01m = (make_nielsen_transvection(2, 0, 1, -1), make_nielsen_transvection(2, 0, 1, 1))
        f1, i1 = chain([t01, t10, t01, t10])
        f2, i2 = chain([t10, t01m, (c_fwd, c_inv), t01])
        probes.append(("dense_sl2_A", f1, i1))
        probes.append(("dense_sl2_B", f2, i2))
    elif n == 3:
        steps_a = [
            (make_nielsen_transvection(3, 0, 1, 1), make_nielsen_transvection(3, 0, 1, -1)),
            (make_nielsen_transvection(3, 1, 2, 1), make_nielsen_transvection(3, 1, 2, -1)),
            (make_nielsen_transvection(3, 2, 0, -1), make_nielsen_transvection(3, 2, 0, 1)),
            (c_fwd, c_inv),
            (make_nielsen_transvection(3, 0, 2, 1), make_nielsen_transvection(3, 0, 2, -1)),
        ]
        steps_b = [
            (make_nielsen_transvection(3, 2, 1, 1), make_nielsen_transvection(3, 2, 1, -1)),
            (make_nielsen_transvection(3, 1, 0, -1), make_nielsen_transvection(3, 1, 0, 1)),
            (make_nielsen_transvection(3, 0, 1, 1), make_nielsen_transvection(3, 0, 1, -1)),
            (make_nielsen_transvection(3, 1, 2, 1), make_nielsen_transvection(3, 1, 2, -1)),
        ]
        f1, i1 = chain(steps_a)
        f2, i2 = chain(steps_b)
        probes.append(("dense_sl3_A", f1, i1))
        probes.append(("dense_sl3_B", f2, i2))
    elif n == 4:
        steps_a = [
            (make_nielsen_transvection(4, 0, 1, 1), make_nielsen_transvection(4, 0, 1, -1)),
            (make_nielsen_transvection(4, 1, 2, 1), make_nielsen_transvection(4, 1, 2, -1)),
            (make_nielsen_transvection(4, 2, 3, -1), make_nielsen_transvection(4, 2, 3, 1)),
            (make_nielsen_transvection(4, 3, 0, 1), make_nielsen_transvection(4, 3, 0, -1)),
            (c_fwd, c_inv),
            (make_nielsen_transvection(4, 0, 2, 1), make_nielsen_transvection(4, 0, 2, -1)),
            (make_nielsen_transvection(4, 2, 1, 1), make_nielsen_transvection(4, 2, 1, -1)),
        ]
        steps_b = [
            (make_nielsen_transvection(4, 3, 1, 1), make_nielsen_transvection(4, 3, 1, -1)),
            (make_nielsen_transvection(4, 2, 0, -1), make_nielsen_transvection(4, 2, 0, 1)),
            (make_nielsen_transvection(4, 0, 3, 1), make_nielsen_transvection(4, 0, 3, -1)),
            (make_nielsen_transvection(4, 1, 2, 1), make_nielsen_transvection(4, 1, 2, -1)),
            (make_nielsen_transvection(4, 3, 2, 1), make_nielsen_transvection(4, 3, 2, -1)),
        ]
        f1, i1 = chain(steps_a)
        f2, i2 = chain(steps_b)
        probes.append(("dense_sl4_A", f1, i1))
        probes.append(("dense_sl4_B", f2, i2))

    return probes


# =============================================================================
# Section D2 Verification
# =============================================================================


def verify_d2(arc_d2: Dict, ledger: CheckLedger) -> Dict[int, Dict]:
    ledger.check(
        "D2.container_keys_exact",
        set(arc_d2.keys()) == {"johnson_tower"},
        f"keys={set(arc_d2.keys())}",
    )
    tower = arc_d2["johnson_tower"]
    ledger.check("D2.tower_length", len(tower) == 3, f"got {len(tower)}")
    ledger.check("D2.tower_ns", [row["n"] for row in tower] == [2, 3, 4])

    d2_cache: Dict[int, Dict] = {}

    for row in tower:
        n = row["n"]
        pairs = wedge_pairs(n)
        dim_hom = n * len(pairs)

        # 1. Verify Heisenberg class-2 group laws (associativity, inverse, nilpotency class 2)
        g_gens = [eval_heisenberg(gen_word(i), n) for i in range(n)]
        if n >= 2:
            g0, g1 = g_gens[0], g_gens[1]
            g2 = g_gens[2] if n >= 3 else heis_mul(g0, g1, pairs)
            assoc_l = heis_mul(heis_mul(g0, g1, pairs), g2, pairs)
            assoc_r = heis_mul(g0, heis_mul(g1, g2, pairs), pairs)
            ledger.check(f"D2.n{n}.heisenberg_associativity", assoc_l == assoc_r)
            zero_el = (tuple(0 for _ in range(n)), tuple(0 for _ in range(len(pairs))))
            ledger.check(
                f"D2.n{n}.heisenberg_inverse",
                heis_mul(assoc_l, heis_inv(assoc_l), pairs) == zero_el,
            )
            comm12 = heis_comm(g0, g1, pairs)
            triple_comm = heis_comm(comm12, g2, pairs)
            ledger.check(f"D2.n{n}.heisenberg_class2_nilpotent", triple_comm == zero_el)
            # Check [x_0, x_1] == (0, 2 * e_0 ^ e_1)
            expected_w = tuple(2 if idx == 0 else 0 for idx in range(len(pairs)))
            ledger.check(
                f"D2.n{n}.heisenberg_comm_x0_x1",
                comm12 == (tuple(0 for _ in range(n)), expected_w),
            )

        # 2. Construct all Magnus generators K_{ij} and K_{ijk} + inverses
        magnus_gens: List[Tuple[str, Endo, Endo]] = []
        for i in range(n):
            for j in range(n):
                if i != j:
                    magnus_gens.append(
                        (f"K_{i}_{j}", make_K_ij(n, i, j, 1), make_K_ij(n, i, j, -1))
                    )
        for i in range(n):
            for j in range(n):
                for k in range(j + 1, n):
                    if i != j and i != k:
                        magnus_gens.append(
                            (
                                f"K_{i}_{j}_{k}",
                                make_K_ijk(n, i, j, k, 1),
                                make_K_ijk(n, i, j, k, -1),
                            )
                        )

        ident = id_endo(n)
        ident_mat = [[1 if r == c else 0 for c in range(n)] for r in range(n)]
        ia_cols: List[List[int]] = []

        all_inv_ok = True
        all_fox_id_ok = True
        all_ia_ok = True
        all_engines_agree = True

        for name, g_fwd, g_inv in magnus_gens:
            if compose_endo(g_fwd, g_inv) != ident or compose_endo(g_inv, g_fwd) != ident:
                all_inv_ok = False
            for w_img in g_fwd:
                if not verify_fundamental_fox_identity(w_img, n):
                    all_fox_id_ok = False
            if fox_abelianization_matrix(g_fwd, n) != ident_mat:
                all_ia_ok = False
            v_fox = tau1_fox(g_fwd, n)
            v_heis = tau1_heisenberg(g_fwd, n)
            if v_fox != v_heis:
                all_engines_agree = False
            ia_cols.append(v_fox)

        ledger.check(f"D2.n{n}.magnus_all_invertible", all_inv_ok)
        ledger.check(f"D2.n{n}.magnus_fundamental_fox_identity", all_fox_id_ok)
        ledger.check(f"D2.n{n}.magnus_all_in_IA", all_ia_ok)
        ledger.check(f"D2.n{n}.magnus_fox_eq_heisenberg", all_engines_agree)

        # Verify homomorphism property tau_1(g1 o g2) == tau_1(g1) + tau_1(g2)
        hom_ok = True
        sample_pairs = [(0, len(magnus_gens) - 1), (0, 1)]
        for a_idx, b_idx in sample_pairs:
            _, g1, _ = magnus_gens[a_idx]
            _, g2, _ = magnus_gens[b_idx]
            comp = compose_endo(g1, g2)
            t_comp_fox = tau1_fox(comp, n)
            t_comp_heis = tau1_heisenberg(comp, n)
            t_sum = [x + y for x, y in zip(ia_cols[a_idx], ia_cols[b_idx])]
            if not (t_comp_fox == t_comp_heis == t_sum):
                hom_ok = False
        ledger.check(f"D2.n{n}.tau1_homomorphism_law", hom_ok)

        # 3. Inner automorphisms ad_{x_k}
        inn_cols: List[List[int]] = []
        inn_product_ok = True
        inn_engines_ok = True
        for k in range(n):
            ad_k = make_inner(n, k)
            # Verify ad_{x_k} == prod_{i != k} K_{i, k} directly in Aut(F_n)
            prod_k = id_endo(n)
            for i in range(n):
                if i != k:
                    prod_k = compose_endo(make_K_ij(n, i, k, 1), prod_k)
            if prod_k != ad_k:
                inn_product_ok = False
            v_fox = tau1_fox(ad_k, n)
            v_heis = tau1_heisenberg(ad_k, n)
            if v_fox != v_heis:
                inn_engines_ok = False
            inn_cols.append(v_fox)

        ledger.check(f"D2.n{n}.inn_eq_product_of_K_ik", inn_product_ok)
        ledger.check(f"D2.n{n}.inn_fox_eq_heisenberg", inn_engines_ok)

        # At n = 2, prove constructively that IA_2 = Inn(F_2) (every Magnus generator IS inner!)
        if n == 2:
            k01 = make_K_ij(2, 0, 1, 1)
            k10 = make_K_ij(2, 1, 0, 1)
            ledger.check(
                "D2.n2.IA2_equals_Inn_F2_constructively",
                k01 == make_inner(2, 1) and k10 == make_inner(2, 0),
            )

        # 4. Exact ranks and contraction split Hom(H, Lambda^2 H) = Inn (+) Ker(tr)
        ia_rows = cols_to_rows(ia_cols, dim_hom)
        inn_rows = cols_to_rows(inn_cols, dim_hom)
        rank_ia = exact_rank(ia_rows)
        rank_inn = exact_rank(inn_rows)
        rank_io = rank_ia - rank_inn

        # Also check exact integer surjectivity: |det(M_IA)| == 1
        ia_det = abs(int(Matrix(ia_rows).det()))
        ledger.check(
            f"D2.n{n}.tau1_surjective_over_Z",
            ia_det == 1,
            f"|det(M_IA)|={ia_det}",
        )

        # Verify Inn subset IA
        inn_in_ia = all(in_colspace(ia_cols, c) for c in inn_cols)
        ledger.check(f"D2.n{n}.Inn_subset_IA", inn_in_ia)

        C_rows = contraction_matrix(n)
        C_mat = Matrix(C_rows)
        M_inn = Matrix(inn_rows)
        C_M_inn = C_mat * M_inn
        expected_C_M_inn = -(n - 1) * Matrix.eye(n)
        ledger.check(
            f"D2.n{n}.contraction_on_Inn_eq_minus_n_minus_1_I",
            C_M_inn == expected_C_M_inn,
        )
        inn_contraction_rank = exact_rank(
            [[int(C_M_inn[r, c]) for c in range(n)] for r in range(n)]
        )

        ker_cols = exact_nullspace_cols(C_rows)
        ker_dim = len(ker_cols)
        if ker_dim > 0:
            M_ker = Matrix(cols_to_rows(ker_cols, dim_hom))
            ledger.check(f"D2.n{n}.C_times_Ker_is_zero", (C_mat * M_ker).is_zero_matrix)
        else:
            M_ker = Matrix(dim_hom, 0, [])

        joint_rank = exact_rank(cols_to_rows(list(inn_cols) + list(ker_cols), dim_hom))
        direct_sum_ok = (joint_rank == dim_hom) and (rank_inn + ker_dim == dim_hom)
        ledger.check(
            f"D2.n{n}.direct_sum_Inn_plus_Ker",
            direct_sum_ok,
            f"joint={joint_rank}, inn={rank_inn}, ker={ker_dim}, dim={dim_hom}",
        )

        # 5. Exact SL(n, Z)-invariance & Aut^+(F_n)-conjugation equivariance (Guardrail #3)
        sl_probes = build_sl_aut_probes(n)
        sl_probes_valid_all = True
        sl_rho_inv_all = True
        sl_dense_nontrivial = False
        sl_inv_inn_all = True
        sl_inv_ker_all = True
        sl_contraction_eq_all = True
        sl_scrambled_ranks_all = True
        aut_conj_equiv_all = True
        sl_hom_ok = True
        distinct_sl_mats = set()

        prev_g: Matrix | None = None
        prev_rho: Matrix | None = None

        # Choose representative IA generators for non-abelian conjugation test
        conj_test_gens: List[Endo] = [make_K_ij(n, 0, 1, 1)]
        if n >= 3:
            conj_test_gens.append(make_K_ijk(n, 0, 1, 2, 1))
            conj_test_gens.append(make_K_ij(n, 1, 2, -1))
        if n >= 4:
            conj_test_gens.append(make_K_ijk(n, 3, 0, 2, 1))

        for probe_name, a_fwd, a_inv in sl_probes:
            if compose_endo(a_fwd, a_inv) != ident or compose_endo(a_inv, a_fwd) != ident:
                sl_probes_valid_all = False
                continue
            g_rows = fox_abelianization_matrix(a_fwd, n)
            g_inv_rows = fox_abelianization_matrix(a_inv, n)
            G_mat = Matrix(g_rows)
            if int(G_mat.det()) != 1 or G_mat * Matrix(g_inv_rows) != Matrix.eye(n):
                sl_probes_valid_all = False
                continue
            distinct_sl_mats.add(tuple(tuple(r) for r in g_rows))
            nz_entries = sum(1 for r in g_rows for x in r if x != 0)
            max_abs = max(abs(x) for r in g_rows for x in r)
            if probe_name.startswith("dense_") and nz_entries >= min(n * n, n + 3) and max_abs >= 2:
                sl_dense_nontrivial = True

            rho_g = sl_action_matrix(g_rows, n)
            rho_g_inv = sl_action_matrix(g_inv_rows, n)
            if rho_g * rho_g_inv != Matrix.eye(dim_hom):
                sl_rho_inv_all = False
            if prev_g is not None and prev_rho is not None:
                prod_rows = [[int((prev_g * G_mat)[r, c]) for c in range(n)] for r in range(n)]
                if sl_action_matrix(prod_rows, n) != prev_rho * rho_g:
                    sl_hom_ok = False
            prev_g, prev_rho = G_mat, rho_g

            # Contraction equivariance: C * rho(g) == g * C
            if C_mat * rho_g != G_mat * C_mat:
                sl_contraction_eq_all = False

            # Subspace invariance of Inn
            rot_inn = rho_g * M_inn
            rot_inn_cols = [
                [Fraction(int(rot_inn[r, c].p), int(rot_inn[r, c].q)) for r in range(dim_hom)]
                for c in range(n)
            ]
            if exact_rank(cols_to_rows(list(inn_cols) + rot_inn_cols, dim_hom)) != rank_inn:
                sl_inv_inn_all = False

            # Subspace invariance of Ker(tr)
            if ker_dim > 0:
                rot_ker = rho_g * M_ker
                if not (C_mat * rot_ker).is_zero_matrix:
                    sl_inv_ker_all = False
                rot_ker_cols = [
                    [Fraction(int(rot_ker[r, c].p), int(rot_ker[r, c].q)) for r in range(dim_hom)]
                    for c in range(ker_dim)
                ]
                if exact_rank(cols_to_rows(list(ker_cols) + rot_ker_cols, dim_hom)) != ker_dim:
                    sl_inv_ker_all = False
                if exact_rank(cols_to_rows(rot_inn_cols + rot_ker_cols, dim_hom)) != dim_hom:
                    sl_scrambled_ranks_all = False
            else:
                if exact_rank(cols_to_rows(rot_inn_cols, dim_hom)) != dim_hom:
                    sl_scrambled_ranks_all = False

            # Non-abelian Aut^+(F_n) conjugation equivariance:
            # tau_1(alpha o f o alpha^{-1}) == rho(ab(alpha)) * tau_1(f)
            if probe_name.startswith("dense_") or probe_name == "signed_shift":
                for f_ia in conj_test_gens:
                    f_conj = compose_endo(a_fwd, compose_endo(f_ia, a_inv))
                    lhs_fox = tau1_fox(f_conj, n)
                    lhs_heis = tau1_heisenberg(f_conj, n)
                    rhs_vec = rho_g * Matrix(tau1_fox(f_ia, n))
                    rhs_list = [int(rhs_vec[r, 0]) for r in range(dim_hom)]
                    if not (lhs_fox == lhs_heis == rhs_list):
                        aut_conj_equiv_all = False

        # Negative-control sensitivity check: dropping wedge cocycle collapses tau_1 to 0,
        # and for n >= 3 a coordinate axis e_0^* (x) (e_0 ^ e_1) is NOT SL(n, Z)-invariant.
        abelian_collapse_ok = True
        for _, g_fwd, _ in magnus_gens:
            for i in range(n):
                diff_w = word_mul(g_fwd[i], word_inv(gen_word(i)))
                if word_abelianization(diff_w, n) != tuple(0 for _ in range(n)):
                    abelian_collapse_ok = False
        ledger.check(f"D2.n{n}.control_abelianization_collapses_IA", abelian_collapse_ok)
        if n >= 3:
            e0 = Matrix([1 if r == 0 else 0 for r in range(dim_hom)])
            _, dense_fwd, _ = [p for p in sl_probes if p[0].startswith("dense_")][0]
            rho_dense = sl_action_matrix(fox_abelianization_matrix(dense_fwd, n), n)
            rot_e0 = [int((rho_dense * e0)[r, 0]) for r in range(dim_hom)]
            ledger.check(
                f"D2.n{n}.control_noninvariant_line_moves",
                exact_rank(cols_to_rows([[1 if r == 0 else 0 for r in range(dim_hom)], rot_e0], dim_hom)) == 2,
            )

        ledger.check(f"D2.n{n}.sl_probes_valid_det_1", sl_probes_valid_all)
        ledger.check(f"D2.n{n}.sl_rho_invertible", sl_rho_inv_all)
        ledger.check(f"D2.n{n}.sl_dense_nontrivial_probe", sl_dense_nontrivial)
        ledger.check(
            f"D2.n{n}.sl_multiple_distinct_probes_tested",
            len(distinct_sl_mats) >= 5,
            f"n_distinct={len(distinct_sl_mats)}",
        )
        ledger.check(f"D2.n{n}.sl_rep_homomorphism", sl_hom_ok)
        ledger.check(f"D2.n{n}.sl_contraction_equivariance", sl_contraction_eq_all)
        ledger.check(f"D2.n{n}.sl_invariant_Inn", sl_inv_inn_all)
        ledger.check(f"D2.n{n}.sl_invariant_Ker", sl_inv_ker_all)
        ledger.check(f"D2.n{n}.sl_scrambled_direct_sum", sl_scrambled_ranks_all)
        ledger.check(f"D2.n{n}.aut_conjugation_equivariance", aut_conj_equiv_all)

        # 6. Compare every single JSON field in D2
        expected_fields = {
            "n": n,
            "dim_Hom_H_L2H": dim_hom,
            "n_magnus_gens": len(magnus_gens),
            "rank_tau1_IA": rank_ia,
            "rank_tau1_Inn": rank_inn,
            "rank_tau1_IO_outer": rank_io,
            "inn_contraction_rank": inn_contraction_rank,
            "ker_contraction_dim": ker_dim,
            "direct_sum_Inn_plus_Ker": direct_sum_ok,
            "sl_invariant_Inn": sl_inv_inn_all,
            "sl_invariant_Ker": sl_inv_ker_all,
        }
        ledger.check(
            f"D2.n{n}.json_keys_exact",
            set(row.keys()) == set(expected_fields.keys()),
            f"diff={set(row.keys()) ^ set(expected_fields.keys())}",
        )
        for k_name, ref_val in expected_fields.items():
            ledger.check(
                f"D2.n{n}.field_{k_name}_match_json",
                row[k_name] == ref_val,
                f"ref={ref_val}, json={row[k_name]}",
            )

        d2_cache[n] = {
            "inn_cols": inn_cols,
            "ker_cols": ker_cols,
            "C_mat": C_mat,
            "sl_probes": sl_probes,
        }

    return d2_cache


# =============================================================================
# Section D3 Verification: Tribonacci Ratio, K_{0,1,2}, and F_2 Separation
# =============================================================================


def verify_d3(arc_d3: Dict, d2_cache: Dict[int, Dict], ledger: CheckLedger) -> None:
    inn_cols_3 = d2_cache[3]["inn_cols"]
    ker_cols_3 = d2_cache[3]["ker_cols"]
    C_mat_3: Matrix = d2_cache[3]["C_mat"]

    # 1. Arc A1 Tribonacci automorphisms sigma_1 and sigma_2 in Aut^+(F_3)
    #    sigma_1: x0 -> x0 x1, x1 -> x0 x2, x2 -> x0
    #    sigma_2: x0 -> x0 x1, x1 -> x2 x0, x2 -> x0
    sigma_1: Endo = ((1, 2), (1, 3), (1,))
    sigma_1_inv: Endo = ((3,), (-3, 1), (-3, 2))
    sigma_2: Endo = ((1, 2), (3, 1), (1,))
    sigma_2_inv: Endo = ((3,), (-3, 1), (2, -3))

    id3 = id_endo(3)
    ledger.check(
        "D3.sigma1_invertible",
        compose_endo(sigma_1, sigma_1_inv) == id3 and compose_endo(sigma_1_inv, sigma_1) == id3,
    )
    ledger.check(
        "D3.sigma2_invertible",
        compose_endo(sigma_2, sigma_2_inv) == id3 and compose_endo(sigma_2_inv, sigma_2) == id3,
    )

    m_s1 = fox_abelianization_matrix(sigma_1, 3)
    m_s2 = fox_abelianization_matrix(sigma_2, 3)
    ledger.check("D3.sigma1_sigma2_same_abelianization", m_s1 == m_s2)
    ledger.check("D3.sigma1_det_plus_1", int(Matrix(m_s1).det()) == 1)

    # Compute exact ratio rho = sigma_1^{-1} o sigma_2 in Aut(F_3)
    tribo_ratio = compose_endo(sigma_1_inv, sigma_2)
    k12_inv = make_K_ij(3, 1, 2, -1)
    ledger.check(
        "D3.tribo_ratio_equals_K12_inv_in_Aut_F3",
        tribo_ratio == k12_inv,
        f"ratio={tribo_ratio}, K12_inv={k12_inv}",
    )

    # Fundamental Fox identity on tribo_ratio images
    ledger.check(
        "D3.tribo_ratio_fundamental_fox_id",
        all(verify_fundamental_fox_identity(w, 3) for w in tribo_ratio),
    )

    ident3_mat = [[1 if r == c else 0 for c in range(3)] for r in range(3)]
    tribo_in_ia3 = fox_abelianization_matrix(tribo_ratio, 3) == ident3_mat
    ledger.check("D3.tribo_ratio_in_IA3", tribo_in_ia3)
    ledger.check("D3.tribo_ratio_in_IA3_match_json", tribo_in_ia3 == arc_d3["tribo_ratio_in_IA3"])

    # Compute tau_1(tribo_ratio) via BOTH Fox calculus and Heisenberg group
    tribo_vec_fox = tau1_fox(tribo_ratio, 3)
    tribo_vec_heis = tau1_heisenberg(tribo_ratio, 3)
    ledger.check("D3.tribo_ratio_fox_eq_heisenberg", tribo_vec_fox == tribo_vec_heis)
    ledger.check(
        "D3.tribo_ratio_johnson_vec_match_json",
        tribo_vec_fox == arc_d3["tribo_ratio_johnson_vec"],
        f"ref={tribo_vec_fox}, json={arc_d3['tribo_ratio_johnson_vec']}",
    )

    # Strictly non-inner in Out(F_3) and nontrivial projection into 6D ker(tr) = tau_1(IO_3)
    tribo_is_non_inner = not in_colspace(inn_cols_3, tribo_vec_fox)
    ledger.check("D3.tribo_ratio_strictly_non_inner", tribo_is_non_inner)
    ledger.check(
        "D3.tribo_ratio_is_non_inner_match_json",
        tribo_is_non_inner == arc_d3["tribo_ratio_is_non_inner_IO3"],
    )

    # Explicit decomposition tribo_vec = v_inn + v_ker inside Hom = Inn (+) Ker(tr)
    # Using C(v_inn) = C(v_tribo) and C(ad_{x_k}) = -2 e_k
    c_tribo = C_mat_3 * Matrix(tribo_vec_fox)
    inn_coeffs = [Fraction(-int(c_tribo[k, 0]), 2) for k in range(3)]
    v_inn = [
        sum(inn_coeffs[k] * inn_cols_3[k][r] for k in range(3))
        for r in range(9)
    ]
    v_ker = [Fraction(tribo_vec_fox[r]) - v_inn[r] for r in range(9)]
    ledger.check(
        "D3.tribo_ratio_ker_component_in_6D_Ker",
        in_colspace(ker_cols_3, v_ker) and any(x != 0 for x in v_ker),
        f"v_ker={v_ker}",
    )

    # Basis-scrambling check (Guardrail #3): conjugate tribo_ratio by dense SL(3, Z) lifts
    tribo_basis_inv_ok = True
    for probe_name, a_fwd, a_inv in d2_cache[3]["sl_probes"]:
        if probe_name.startswith("dense_"):
            g_rows = fox_abelianization_matrix(a_fwd, 3)
            rho_g = sl_action_matrix(g_rows, 3)
            conj = compose_endo(a_fwd, compose_endo(tribo_ratio, a_inv))
            v_conj = tau1_fox(conj, 3)
            v_rot = [int((rho_g * Matrix(tribo_vec_fox))[r, 0]) for r in range(9)]
            if v_conj != v_rot or in_colspace(inn_cols_3, v_conj):
                tribo_basis_inv_ok = False
    ledger.check("D3.tribo_ratio_non_inner_SL3_basis_invariant", tribo_basis_inv_ok)

    # 2. K_{0,1,2} in IA_3
    k012 = make_K_ijk(3, 0, 1, 2, 1)
    k012_inv = make_K_ijk(3, 0, 1, 2, -1)
    ledger.check(
        "D3.k012_invertible",
        compose_endo(k012, k012_inv) == id3 and compose_endo(k012_inv, k012) == id3,
    )
    ledger.check(
        "D3.k012_fundamental_fox_id",
        all(verify_fundamental_fox_identity(w, 3) for w in k012),
    )
    k012_vec_fox = tau1_fox(k012, 3)
    k012_vec_heis = tau1_heisenberg(k012, 3)
    ledger.check("D3.k012_fox_eq_heisenberg", k012_vec_fox == k012_vec_heis)
    ledger.check(
        "D3.k012_johnson_vec_match_json",
        k012_vec_fox == arc_d3["k012_johnson_vec"],
        f"ref={k012_vec_fox}, json={arc_d3['k012_johnson_vec']}",
    )

    k012_is_non_inner = not in_colspace(inn_cols_3, k012_vec_fox)
    ledger.check("D3.k012_strictly_non_inner", k012_is_non_inner)
    ledger.check(
        "D3.k012_is_non_inner_match_json",
        k012_is_non_inner == arc_d3["k012_is_non_inner_IO3"],
    )
    ledger.check(
        "D3.k012_lies_purely_in_Ker_tr",
        (C_mat_3 * Matrix(k012_vec_fox)).is_zero_matrix and in_colspace(ker_cols_3, k012_vec_fox),
    )
    ledger.check(
        "D3.k012_and_tribo_independent_mod_Inn",
        exact_rank(cols_to_rows(list(inn_cols_3) + [k012_vec_fox, tribo_vec_fox], 9)) == 5,
    )

    # 3. F_2 word-order separation: w1 = abab vs w2 = aabb
    w_abab: Word = (1, 2, 1, 2)
    w_aabb: Word = (1, 1, 2, 2)

    ledger.check("D3.f2_abab_fundamental_fox_id", verify_fundamental_fox_identity(w_abab, 2))
    ledger.check("D3.f2_aabb_fundamental_fox_id", verify_fundamental_fox_identity(w_aabb, 2))

    # Degree-1 abelianization via Fox augmentation and via Heisenberg group
    d_abab = fox_derivatives_word(w_abab, 2)
    d_aabb = fox_derivatives_word(w_aabb, 2)
    ab_fox_1 = tuple(gr_augment(d_abab[j]) for j in range(2))
    ab_fox_2 = tuple(gr_augment(d_aabb[j]) for j in range(2))
    v_h1, w_h1 = eval_heisenberg(w_abab, 2)
    v_h2, w_h2 = eval_heisenberg(w_aabb, 2)
    ledger.check("D3.f2_deg1_identical_abelianization", ab_fox_1 == ab_fox_2 == v_h1 == v_h2 == (2, 2))

    # Degree-2 separation via Fox 2-form, Heisenberg group, AND second-order Fox derivatives
    om_1 = fox_omega(w_abab, 2)
    om_2 = fox_omega(w_aabb, 2)
    ledger.check("D3.f2_fox_omega_eq_heisenberg", om_1 == w_h1 == (2,) and om_2 == w_h2 == (4,))

    # Second-order Fox derivatives eps(d_i (d_j w)) = degree-2 Magnus coefficients c_{ij}(w)
    c_abab = [[gr_augment(fox_derivatives_gr(d_abab[j], 2)[i]) for j in range(2)] for i in range(2)]
    c_aabb = [[gr_augment(fox_derivatives_gr(d_aabb[j], 2)[i]) for j in range(2)] for i in range(2)]
    ledger.check("D3.f2_second_order_fox_abab", c_abab == [[1, 3], [1, 1]], f"got {c_abab}")
    ledger.check("D3.f2_second_order_fox_aabb", c_aabb == [[1, 4], [0, 1]], f"got {c_aabb}")

    # Antisymmetric degree-2 pairing: (c_01 - c_10)(abab) - (c_01 - c_10)(aabb)
    # Equals Omega_Fox(abab) - Omega_Fox(aabb) == Heis_w(abab) - Heis_w(aabb) == -2
    antisym_diff_fox2 = (c_abab[0][1] - c_abab[1][0]) - (c_aabb[0][1] - c_aabb[1][0])
    antisym_diff_omega = om_1[0] - om_2[0]
    antisym_diff_heis = w_h1[0] - w_h2[0]
    ledger.check(
        "D3.f2_deg2_antisym_three_way_agreement",
        antisym_diff_fox2 == antisym_diff_omega == antisym_diff_heis == -2,
        f"fox2={antisym_diff_fox2}, omega={antisym_diff_omega}, heis={antisym_diff_heis}",
    )

    # Also verify exact commutator exponent in F_2 / gamma_3(F_2):
    # (abab) * (aabb)^{-1} == [a, b]^{-1} mod gamma_3(F_2) (exponent -1, half of antisym diff -2)
    ratio_word = word_mul(w_abab, word_inv(w_aabb))
    v_rat, w_rat = eval_heisenberg(ratio_word, 2)
    om_rat = fox_omega(ratio_word, 2)
    ledger.check("D3.f2_ratio_word_in_commutator_subgroup", v_rat == (0, 0) and w_rat == om_rat == (-2,))
    comm_ab = word_comm(gen_word(0), gen_word(1))
    check_trivial_mod_g3 = eval_heisenberg(word_mul(ratio_word, comm_ab), 2)
    ledger.check(
        "D3.f2_abab_eq_aabb_comm_inv_mod_gamma3",
        check_trivial_mod_g3 == ((0, 0), (0,)),
        f"got {check_trivial_mod_g3}",
    )
    gamma2_comm_exp = w_rat[0] // 2
    ledger.check("D3.f2_gamma2_comm_exponent_is_minus_1", gamma2_comm_exp == -1)

    first_sep_deg = 2 if (ab_fox_1 == ab_fox_2 and antisym_diff_omega != 0) else 1
    ledger.check(
        "D3.f2_first_sep_deg_match_json",
        first_sep_deg == arc_d3["f2_word_pair_first_sep_deg"],
        f"ref={first_sep_deg}, json={arc_d3['f2_word_pair_first_sep_deg']}",
    )
    ledger.check(
        "D3.f2_deg2_comm_coeff_match_json",
        antisym_diff_omega == arc_d3["f2_word_pair_deg2_comm_coeff"],
        f"ref_antisym={antisym_diff_omega}, json={arc_d3['f2_word_pair_deg2_comm_coeff']}",
    )
    ledger.note(
        "Normalization audit (D3.f2): abab vs aabb has exact Heisenberg/Fox 2-form "
        "antisymmetric difference Omega(abab) - Omega(aabb) = (c_01 - c_10)(abab) - "
        "(c_01 - c_10)(aabb) = -2 (matching arcD_out.json), which equals 2 * (-1) "
        "where -1 is the [a, b]-exponent of (abab)(aabb)^{-1} in gamma_2(F_2)/gamma_3(F_2) "
        "and the coefficient of [A, B] = AB - BA in mu_2(abab) - mu_2(aabb)."
    )

    expected_d3_keys = {
        "f2_word_pair_deg2_comm_coeff",
        "f2_word_pair_first_sep_deg",
        "k012_is_non_inner_IO3",
        "k012_johnson_vec",
        "tribo_ratio_in_IA3",
        "tribo_ratio_is_non_inner_IO3",
        "tribo_ratio_johnson_vec",
    }
    ledger.check(
        "D3.json_keys_exact",
        set(arc_d3.keys()) == expected_d3_keys,
        f"diff={set(arc_d3.keys()) ^ expected_d3_keys}",
    )


# =============================================================================
# Main Audit Driver
# =============================================================================


def main() -> int:
    script_path = Path(__file__).resolve()
    json_path = script_path.parent / "arcD_out.json"

    ledger = CheckLedger()

    # 0. Self AST hygiene & SHA-256
    self_ast = audit_self_ast(script_path)
    ledger.check("SELF.ast_hygiene_clean", bool(self_ast["clean"]), str(self_ast))
    script_sha256 = hashlib.sha256(script_path.read_bytes()).hexdigest()

    # Load arcD_out.json and audit top-level structure
    arc_out = json.loads(json_path.read_text(encoding="utf-8"))
    expected_top_keys = {
        "arc",
        "ast_hygiene",
        "firewall",
        "D1_witt_free_lie",
        "D2_torelli_johnson",
        "D3_word_order_separation",
    }
    ledger.check(
        "META.top_keys_exact",
        set(arc_out.keys()) == expected_top_keys,
        f"diff={set(arc_out.keys()) ^ expected_top_keys}",
    )
    ledger.check("META.arc_name", arc_out["arc"] == "ArcD_faithful_aut_fn")
    ledger.check("META.firewall_clean", arc_out["firewall"] == "0 of 19")
    ah = arc_out["ast_hygiene"]
    ledger.check(
        "META.json_ast_hygiene_clean",
        ah.get("clean") is True
        and ah.get("float_literals") == 0
        and ah.get("complex_literals") == 0
        and ah.get("casts") == 0
        and ah.get("bad_imports") == 0,
        str(ah),
    )

    # D1, D2, D3 disjoint verifications
    verify_d1(arc_out["D1_witt_free_lie"], ledger)
    d2_cache = verify_d2(arc_out["D2_torelli_johnson"], ledger)
    verify_d3(arc_out["D3_word_order_separation"], d2_cache, ledger)

    verdict = "PASS" if ledger.failed == 0 else "FAIL"
    report = {
        "referee": "referee_arcD.py",
        "target_json": str(json_path.name),
        "script_sha256": script_sha256,
        "self_ast_hygiene": self_ast,
        "checks_passed": ledger.passed,
        "checks_failed": ledger.failed,
        "checks_total": ledger.total,
        "failures": ledger.failures,
        "notes": ledger.notes,
        "verdict": verdict,
    }
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
