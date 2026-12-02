#!/usr/bin/env python3
"""AGY-W2 Disjoint Zero-Trust Countercheck — Quadratic Forms, Independent Mayer N=28, FreeGroup Relators.

Shares ZERO algorithms or modules with w2_weave_parity_producer.py:
  1. Independently enumerates primitive hyperbolic conjugacy classes in PSL(2, Z) (T <= 200) and
     det = -1 classes in PGL(2, Z) (|tr| <= 50) via Lagrange-Gauss reduced indefinite binary
     quadratic forms a x^2 + b x y + c y^2 and fundamental Pell / negative-Pell minimality,
     classifying all five Klein-four V_4 stabilizer sectors directly on form cycles:
       P:       [a, b, c] -> [-a, b, -c]
       inv:     [a, b, c] -> [-c, b, -a]
       P o inv: [a, b, c] -> [c, b, a]
  2. Independently builds Mayer's Gauss transfer operator at truncation N = 28 (vs producer N = 40)
     and checks both separate Euler products det(1 - L_s), det(1 + L_s) and the pure det = -1
     ratio formula at s = 3, 4 using quadratic-form norms.
  3. Independently builds explicit reduced free-group words in F_2 = <a, b>, verifies commutator
     preservation [phi(a), phi(b)] ~ [a, b] and abelianization matrix M_phi, and counts
     Epi(pi_1(M_phi), 2T) and Epi(pi_1(M_phi), 2O) directly from group relator satisfaction
     against w2_out.json across all 24 (LR)^k tower bundles and all 154 necklace bundles.

0 of 19.
"""

import ast
import json
import math
import pathlib
import sys
from collections import Counter
from typing import Any, Dict, List, Set, Tuple

import mpmath as mp
import sympy as sp

SCRIPT_PATH = pathlib.Path(__file__).resolve()
PROD_JSON_PATH = SCRIPT_PATH.with_name("w2_out.json")
OUT_JSON_PATH = SCRIPT_PATH.with_name("w2_countercheck_out.json")
OUT_TXT_PATH = SCRIPT_PATH.with_name("w2_countercheck_run.txt")


def check_own_ast() -> Dict[str, Any]:
    tree = ast.parse(SCRIPT_PATH.read_text(encoding="utf-8"))
    fl = cx = casts = bool_const = lambdas = bad_imp = 0
    forb = ("numpy", "scipy", "random", "frontier", "w2_weave_parity_producer")
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant):
            if isinstance(n.value, float):
                fl += 1
            elif isinstance(n.value, complex):
                cx += 1
        elif isinstance(n, ast.Call) and isinstance(n.func, ast.Name):
            if n.func.id in ("float", "complex"):
                casts += 1
        elif isinstance(n, ast.BoolOp):
            for v in n.values:
                if isinstance(v, ast.Constant) and isinstance(v.value, bool):
                    bool_const += 1
        elif isinstance(n, ast.Lambda):
            lambdas += 1
        elif isinstance(n, ast.Import):
            for a in n.names:
                if any(b in a.name for b in forb):
                    bad_imp += 1
        elif isinstance(n, ast.ImportFrom):
            mod = n.module or ""
            if any(b in mod for b in forb):
                bad_imp += 1
    clean = (fl == 0) and (cx == 0) and (casts == 0) and (bool_const == 0) and (lambdas == 0) and (bad_imp == 0)
    return {
        "float_literals": fl,
        "complex_literals": cx,
        "casts": casts,
        "boolop_constants": bool_const,
        "lambdas": lambdas,
        "bad_imports": bad_imp,
        "clean": clean,
    }


# ---------------------------------------------------------------------------
# Route 1: Lagrange-Gauss Reduced Indefinite Binary Quadratic Forms
# ---------------------------------------------------------------------------

Form = Tuple[int, int, int]


def isqrt_floor(n: int) -> int:
    return math.isqrt(n)


def reduced_forms_of_disc(delta: int) -> List[Form]:
    s = isqrt_floor(delta)
    assert s * s < delta
    forms: List[Form] = []
    # Reduced condition: 0 < sqrt(delta) - b < 2|a| < sqrt(delta) + b  =>  1 <= b <= s
    for b in range(1, s + 1):
        if (delta - b * b) % 4 != 0:
            continue
        prod_minus_ac = (delta - b * b) // 4  # -a*c > 0
        # 2|a| > sqrt(delta) - b  =>  2|a| >= s + 1 - b
        # 2|a| < sqrt(delta) + b  =>  2|a| <= s + b
        lo_2a = s + 1 - b
        hi_2a = s + b
        for abs_a in range(1, hi_2a // 2 + 1):
            two_a = 2 * abs_a
            if (two_a < lo_2a) or (two_a > hi_2a):
                continue
            if prod_minus_ac % abs_a != 0:
                continue
            abs_c = prod_minus_ac // abs_a
            for sgn in (1, -1):
                a = sgn * abs_a
                c = -sgn * abs_c
                if math.gcd(math.gcd(abs(a), b), abs(c)) == 1:
                    forms.append((a, b, c))
    return forms


def gauss_right_step(f: Form, s: int) -> Form:
    a, b, c = f
    # Next form [c, b', c'] where b' == -b (mod 2|c|) and s - 2|c| < b' <= s
    m = 2 * abs(c)
    k = (s + b) // m
    b_next = k * m - b
    assert (s - m < b_next) and (b_next <= s)
    delta = b * b - 4 * a * c
    c_next = (b_next * b_next - delta) // (4 * c)
    return (c, b_next, c_next)


def reduce_indefinite(f: Form, delta: int) -> Form:
    s = isqrt_floor(delta)
    a, b, c = f
    while not ((b > 0) and (b <= s) and (2 * abs(a) >= s + 1 - b) and (2 * abs(a) <= s + b)):
        m = 2 * abs(c)
        # Pick b' == -b (mod m) closest to s from below if m <= s, else with |b'| minimal
        if m <= s:
            k = (s + b) // m
            b_next = k * m - b
        else:
            r = (-b) % m
            b_next = r if (2 * r <= m) else (r - m)
            if b_next <= 0 and (b_next + m <= s):
                b_next += m
        c_next = (b_next * b_next - delta) // (4 * c)
        a, b, c = c, b_next, c_next
    return (a, b, c)


def form_cycles_of_disc(delta: int) -> List[Tuple[Form, ...]]:
    s = isqrt_floor(delta)
    forms = reduced_forms_of_disc(delta)
    visited: Set[Form] = set()
    cycles: List[Tuple[Form, ...]] = []
    for f in forms:
        if f in visited:
            continue
        cyc: List[Form] = []
        cur = f
        while cur not in visited:
            visited.add(cur)
            cyc.append(cur)
            cur = gauss_right_step(cur, s)
        assert cur == f
        cycles.append(tuple(cyc))
    return cycles


def is_minimal_pell_plus4(T: int, g: int, delta: int) -> bool:
    for g0 in range(1, g):
        val = delta * g0 * g0 + 4
        r = isqrt_floor(val)
        if r * r == val:
            return False
    return True


def is_minimal_pell_minus4(t: int, g: int, delta: int) -> bool:
    for g0 in range(1, g):
        val = delta * g0 * g0 - 4
        if val > 0:
            r = isqrt_floor(val)
            if r * r == val:
                return False
    return True


def enumerate_psl2_by_forms(max_trace: int = 200) -> List[Dict[str, Any]]:
    rows: List[Dict[str, Any]] = []
    cycle_cache: Dict[int, List[Tuple[Form, ...]]] = {}
    for T in range(3, max_trace + 1):
        D = T * T - 4
        max_g = isqrt_floor(D)
        for g in range(1, max_g + 1):
            if D % (g * g) != 0:
                continue
            delta = D // (g * g)
            if (delta % 4) not in (0, 1):
                continue
            if not is_minimal_pell_plus4(T, g, delta):
                continue
            if delta not in cycle_cache:
                cycle_cache[delta] = form_cycles_of_disc(delta)
            cycles = cycle_cache[delta]
            form_to_idx: Dict[Form, int] = {}
            for idx, cyc in enumerate(cycles):
                for f in cyc:
                    form_to_idx[f] = idx
            for idx, cyc in enumerate(cycles):
                a, b, c = cyc[0]
                f_p = (-a, b, -c)
                f_inv = (-c, b, -a)
                f_pinv = (c, b, a)
                assert (f_p in form_to_idx) and (f_inv in form_to_idx) and (f_pinv in form_to_idx)
                p_self = (form_to_idx[f_p] == idx)
                recip = (form_to_idx[f_inv] == idx)
                pinv_self = (form_to_idx[f_pinv] == idx)
                if p_self and recip:
                    sec = "V4_full"
                elif p_self and (not recip):
                    sec = "P_only"
                elif (not p_self) and recip:
                    sec = "inv_only"
                elif pinv_self:
                    sec = "P_inv_only"
                else:
                    sec = "trivial_chiral4"
                rows.append({
                    "trace": T,
                    "g": g,
                    "delta": delta,
                    "v4_sector": sec,
                    "p_self_dual": p_self,
                    "reciprocal": recip,
                    "p_inv_self_dual": pinv_self,
                })
    return rows


def enumerate_det_minus1_by_forms(max_t: int = 50) -> List[Dict[str, Any]]:
    rows: List[Dict[str, Any]] = []
    cycle_cache: Dict[int, List[Tuple[Form, ...]]] = {}
    for t in range(1, max_t + 1):
        D = t * t + 4
        max_g = isqrt_floor(D)
        for g in range(1, max_g + 1):
            if D % (g * g) != 0:
                continue
            delta = D // (g * g)
            if (delta % 4) not in (0, 1):
                continue
            if not is_minimal_pell_minus4(t, g, delta):
                continue
            if delta not in cycle_cache:
                cycle_cache[delta] = form_cycles_of_disc(delta)
            cycles = cycle_cache[delta]
            form_to_idx: Dict[Form, int] = {}
            for idx, cyc in enumerate(cycles):
                for f in cyc:
                    form_to_idx[f] = idx
            # When t^2 - delta g^2 = -4 is minimal, every proper cycle of discriminant delta is P-self-dual
            # ([-a, b, -c] lies at the half-period of cyc!) and corresponds 1-to-1 to a primitive det = -1 class!
            for idx, cyc in enumerate(cycles):
                a, b, c = cyc[0]
                f_p = (-a, b, -c)
                f_inv = (-c, b, -a)
                assert (f_p in form_to_idx) and (f_inv in form_to_idx)
                assert form_to_idx[f_p] == idx
                palindromic = (form_to_idx[f_inv] == idx)
                rows.append({
                    "trace": t,
                    "square_trace": t * t + 2,
                    "g": g,
                    "delta": delta,
                    "palindromic": palindromic,
                })
    return rows


# ---------------------------------------------------------------------------
# Route 2: Independent Mayer Truncation N = 28
# ---------------------------------------------------------------------------

def mayer_det_n28(s_int: int, sign: int) -> Any:
    N = 28
    mp.mp.dps = 32
    s_c = mp.mpf(s_int)
    zvals = [mp.zeta(2 * s_c + m) - 1 for m in range(2 * N)]
    M = mp.zeros(N, N)
    for j in range(N):
        for k in range(N):
            acc = mp.mpf(0)
            for r in range(k + 1):
                c_kr = int(sp.binomial(k, r))
                rf = mp.rf(2 * s_c + r, j) / mp.factorial(j)
                term = c_kr * rf * zvals[r + j]
                acc = (acc + term) if (r % 2 == 0) else (acc - term)
            M[j, k] = acc if ((j + k) % 2 == 0) else (-acc)
    return mp.det(mp.eye(N) - sign * M)


# ---------------------------------------------------------------------------
# Route 3: Explicit Free-Group Word Substitutions and Relator Surjection Check
# ---------------------------------------------------------------------------

def reduce_f2_word(w: List[int]) -> List[int]:
    out: List[int] = []
    for x in w:
        if out and (out[-1] == -x):
            out.pop()
        else:
            out.append(x)
    return out


def invert_f2_word(w: List[int]) -> List[int]:
    return [-x for x in reversed(w)]


def cyclic_reduce_f2(w: List[int]) -> List[int]:
    rw = reduce_f2_word(w)
    i = 0
    j = len(rw) - 1
    while (i < j) and (rw[i] == -rw[j]):
        i += 1
        j -= 1
    return rw[i:j + 1]


def build_f2_automorphism(word: str, neg: bool) -> Tuple[List[int], List[int]]:
    # Compose homomorphisms as alpha_-I o phi (distinct in Aut(F_2) from phi o alpha_-I by inner conjugacy,
    # testing Out^+(F_2) invariance of the mapping torus group pi_1(M_phi)!):
    wa = [-1] if neg else [1]
    wb = [-2] if neg else [2]
    for ch in word:
        if ch == "L":
            wa, wb = reduce_f2_word(wa), reduce_f2_word(wa + wb)
        else:
            wa, wb = reduce_f2_word(wa + wb), reduce_f2_word(wb)
    comm = cyclic_reduce_f2(wa + wb + invert_f2_word(wa) + invert_f2_word(wb))
    assert len(comm) == 4
    doubled = comm + comm
    assert any(doubled[i:i + 4] == [1, 2, -1, -2] for i in range(4))
    return wa, wb


def abelianize_f2_pair(wa: List[int], wb: List[int]) -> List[List[int]]:
    a11 = sum(1 if x == 1 else (-1 if x == -1 else 0) for x in wa)
    a21 = sum(1 if x == 2 else (-1 if x == -2 else 0) for x in wa)
    a12 = sum(1 if x == 1 else (-1 if x == -1 else 0) for x in wb)
    a22 = sum(1 if x == 2 else (-1 if x == -2 else 0) for x in wb)
    return [[a11, a12], [a21, a22]]


def build_2T_from_generators():
    # Generate SL(2, F_3) inside GL(2, F_3) solely from S = [[0, 2], [1, 0]] and T = [[1, 1], [0, 1]]
    def mm(X, Y):
        return (
            ((X[0][0] * Y[0][0] + X[0][1] * Y[1][0]) % 3, (X[0][0] * Y[0][1] + X[0][1] * Y[1][1]) % 3),
            ((X[1][0] * Y[0][0] + X[1][1] * Y[1][0]) % 3, (X[1][0] * Y[0][1] + X[1][1] * Y[1][1]) % 3),
        )

    ident = ((1, 0), (0, 1))
    gens = [((0, 2), (1, 0)), ((1, 1), (0, 1))]
    elems = [ident]
    seen = {ident}
    q = [ident]
    while q:
        u = q.pop()
        for g in gens:
            w = mm(u, g)
            if w not in seen:
                seen.add(w)
                elems.append(w)
                q.append(w)
    assert len(elems) == 24
    idx = {e: i for i, e in enumerate(elems)}
    mul = [[idx[mm(e1, e2)] for e2 in elems] for e1 in elems]
    inv = [next(j for j in range(24) if mul[i][j] == 0) for i in range(24)]
    return mul, inv


def build_2O_from_4x4_matrices():
    # Represent quaternions (a + b i + c j + d k) as 4x4 real matrices over Z[sqrt(2)]/2:
    # Generator g1 = (1 + i)/sqrt(2) = (sqrt(2) + sqrt(2) i)/2, g2 = (1 + j)/sqrt(2) = (sqrt(2) + sqrt(2) j)/2!
    # Two generators g1, g2 generate ALL 48 elements of 2O!
    def z2_add(u, v):
        return (u[0] + v[0], u[1] + v[1])

    def z2_mul(u, v):
        return (u[0] * v[0] + 2 * u[1] * v[1], u[0] * v[1] + u[1] * v[0])

    def mat_mul_div2(A, B):
        C = []
        for r in range(4):
            row = []
            for c in range(4):
                acc = (0, 0)
                for k in range(4):
                    acc = z2_add(acc, z2_mul(A[r][k], B[k][c]))
                assert (acc[0] % 2 == 0) and (acc[1] % 2 == 0)
                row.append((acc[0] // 2, acc[1] // 2))
            C.append(tuple(row))
        return tuple(C)

    def quat_left_mat(a, b, c, d):
        def neg(u):
            return (-u[0], -u[1])

        return (
            (a, neg(b), neg(c), neg(d)),
            (b, a, neg(d), c),
            (c, d, a, neg(b)),
            (d, neg(c), b, a),
        )

    z = (0, 0)
    ident = quat_left_mat((2, 0), z, z, z)
    g1 = quat_left_mat((0, 1), (0, 1), z, z)
    g2 = quat_left_mat((0, 1), z, (0, 1), z)
    elems = [ident]
    seen = {ident}
    stk = [ident]
    while stk:
        u = stk.pop()
        for g in (g1, g2):
            w = mat_mul_div2(u, g)
            if w not in seen:
                seen.add(w)
                elems.append(w)
                stk.append(w)
    assert len(elems) == 48
    idx = {e: i for i, e in enumerate(elems)}
    mul = [[idx[mat_mul_div2(e1, e2)] for e2 in elems] for e1 in elems]
    inv = [next(j for j in range(48) if mul[i][j] == 0) for i in range(48)]
    return mul, inv


def eval_f2_word_in_group(w: List[int], a: int, b: int, mul: List[List[int]], inv: List[int]) -> int:
    acc = 0
    ai = inv[a]
    bi = inv[b]
    for tok in w:
        if tok == 1:
            g = a
        elif tok == -1:
            g = ai
        elif tok == 2:
            g = b
        else:
            g = bi
        acc = mul[acc][g]
    return acc


def count_relator_epis(
    word: str,
    neg: bool,
    wa: List[int],
    wb: List[int],
    mul: List[List[int]],
    inv: List[int],
) -> int:
    n = len(mul)
    conj_mask = [[0] * n for _ in range(n)]
    for t in range(n):
        ti = inv[t]
        bit = 1 << t
        for x in range(n):
            conj_mask[x][mul[mul[t][x]][ti]] |= bit
    use_token_eval = (len(wa) + len(wb)) <= 1000
    total = 0
    for a in range(n):
        for b in range(n):
            # Evaluate alpha_-I o phi(a, b) via straight-line homomorphism steps
            xa = inv[a] if neg else a
            xb = inv[b] if neg else b
            for ch in word:
                if ch == "L":
                    xa, xb = xa, mul[xa][xb]
                else:
                    xa, xb = mul[xa][xb], xb
            if use_token_eval:
                pa_tok = eval_f2_word_in_group(wa, a, b, mul, inv)
                pb_tok = eval_f2_word_in_group(wb, a, b, mul, inv)
                assert (xa == pa_tok) and (xb == pb_tok)
            cm = conj_mask[a][xa] & conj_mask[b][xb]
            if cm == 0:
                continue
            while cm:
                lb = cm & (-cm)
                t = lb.bit_length() - 1
                cm ^= lb
                seen = 1
                cnt = 1
                stk = [0]
                while stk:
                    u = stk.pop()
                    for g in (a, b, t):
                        w = mul[u][g]
                        if not ((seen >> w) & 1):
                            seen |= (1 << w)
                            cnt += 1
                            if cnt == n:
                                break
                            stk.append(w)
                    if cnt == n:
                        break
                if cnt == n:
                    total += 1
    return total


def main() -> int:
    ast_rep = check_own_ast()
    assert ast_rep["clean"], f"Countercheck AST failure: {ast_rep}"

    prod_data = json.loads(PROD_JSON_PATH.read_text(encoding="utf-8"))
    discrepancies: List[str] = []

    # 1. Quadratic-form cross-check of W1 and W2
    form_psl2 = enumerate_psl2_by_forms(200)
    form_detm1 = enumerate_det_minus1_by_forms(50)

    w1 = prod_data["W1_parity_weave"]
    if len(form_psl2) != w1["total_psl2_geodesics_T_le_200"]:
        discrepancies.append(f"PSL2 total mismatch: forms={len(form_psl2)} vs prod={w1['total_psl2_geodesics_T_le_200']}")

    for sh in w1["shell_summaries"]:
        mx = sh["max_trace"]
        sub = [r for r in form_psl2 if r["trace"] <= mx]
        sc = Counter(r["v4_sector"] for r in sub)
        for k, v in sh["v4_sector_counts"].items():
            if sc[k] != v:
                discrepancies.append(f"Shell {mx} sector {k}: forms={sc[k]} vs prod={v}")

    w2 = prod_data["W2_det_minus1_past_trace_50"]
    if len(form_detm1) != w2["total_det_minus1_t_le_50"]:
        discrepancies.append(f"det=-1 total mismatch: forms={len(form_detm1)} vs prod={w2['total_det_minus1_t_le_50']}")
    np_forms = [r for r in form_detm1 if not r["palindromic"]]
    if len(np_forms) != w2["non_palindromic_count"]:
        discrepancies.append(f"det=-1 non-palindromic mismatch: forms={len(np_forms)} vs prod={w2['non_palindromic_count']}")
    if np_forms[0]["trace"] != 12 or np_forms[0]["square_trace"] != 146 or np_forms[0]["delta"] != 148:
        discrepancies.append(f"First non-palindromic form mismatch: {np_forms[0]}")

    # 2. Independent Mayer N = 28 separate Euler & ratio checks at s = 3, 4
    mayer_checks = []
    for s_int in (3, 4):
        mp.mp.dps = 32
        s_val = mp.mpf(s_int)
        de = mp.re(mayer_det_n28(s_int, 1))
        do = mp.re(mayer_det_n28(s_int, -1))
        # Separate P-even and P-odd Euler products from reduced quadratic-form norms (T <= 200)
        pe_sq = mp.mpf(1)
        po_sq = mp.mpf(1)
        for r in form_psl2:
            T_mp = mp.mpf(r["trace"])
            lam = (T_mp + mp.sqrt(T_mp * T_mp - 4)) / 2
            if r["p_self_dual"]:
                # Single thread, N_odd = lam
                for m in range(20):
                    term = lam ** (-(s_val + m))
                    if term < mp.mpf(10) ** (-28):
                        break
                    alt = -1 if (m % 2 == 1) else 1
                    pe_sq *= (1 - alt * term) ** 2
                    po_sq *= (1 + alt * term) ** 2
            else:
                # Each member of a P-pair appears twice in form_psl2, so its squared contribution equals (1 - lam^{-2(s+m)})^2
                N_pair = lam * lam
                for m in range(20):
                    term = N_pair ** (-(s_val + m))
                    if term < mp.mpf(10) ** (-28):
                        break
                    fac = 1 - term
                    pe_sq *= fac
                    po_sq *= fac
        pe = mp.sqrt(pe_sq)
        po = mp.sqrt(po_sq)
        even_nlog = int(mp.floor(-mp.log10(abs(de - pe) / abs(de))))
        odd_nlog = int(mp.floor(-mp.log10(abs(do - po) / abs(do))))
        num = mp.mpf(1)
        den = mp.mpf(1)
        for r in form_detm1:
            t_mp = mp.mpf(r["trace"])
            lam = (t_mp + mp.sqrt(t_mp * t_mp + 4)) / 2
            N_g = lam * lam
            for m in range(20):
                term = N_g ** (-(s_val + m))
                if term < mp.mpf(10) ** (-28):
                    break
                alt = -1 if (m % 2 == 1) else 1
                num *= (1 - alt * term)
                den *= (1 + alt * term)
        rel_ratio = abs((de / do) - (num / den)) / abs(de / do)
        neg_log = int(mp.floor(-mp.log10(rel_ratio)))
        # Analytical tail of t <= 50 (N_g >= 2605) at s = 3 is ~ 15 * 10^(-10) (floor(-log10) == 8); at s = 4 N=28 gives >= 9
        min_ratio_nlog = 8 if s_int == 3 else 9
        min_sep_nlog = 6 if s_int == 3 else 8
        if (neg_log < min_ratio_nlog) or (even_nlog < min_sep_nlog) or (odd_nlog < min_sep_nlog):
            discrepancies.append(
                f"Mayer N=28 accuracy below analytical tail at s={s_int}: even={even_nlog}, odd={odd_nlog}, ratio={neg_log}"
            )
        mayer_checks.append({
            "s": s_int,
            "even_T200_neg_log10_err": even_nlog,
            "odd_T200_neg_log10_err": odd_nlog,
            "ratio_t50_neg_log10_err": neg_log,
        })

    # 3. FreeGroup relator cross-check of ALL 24 tower bundles + ALL 154 necklace bundles
    mul2t, inv2t = build_2T_from_generators()
    mul2o, inv2o = build_2O_from_4x4_matrices()
    w3 = prod_data["W3_m207_and_monodromy_family"]
    checked_bundles = 0
    for b in w3["lr_power_tower_k_1_to_12"] + w3["all_necklace_bundles_len_2_to_8"]:
        wa, wb = build_f2_automorphism(b["word"], b["negated"])
        mat = abelianize_f2_pair(wa, wb)
        if mat != b["matrix"]:
            discrepancies.append(f"Matrix mismatch on {b['label']}: {mat} vs {b['matrix']}")
        e2t = count_relator_epis(b["word"], b["negated"], wa, wb, mul2t, inv2t)
        e2o = count_relator_epis(b["word"], b["negated"], wa, wb, mul2o, inv2o)
        if e2t != b["epi_2T"]:
            discrepancies.append(f"Epi(2T) mismatch on {b['label']}: {e2t} vs {b['epi_2T']}")
        if e2o != b["epi_2O"]:
            discrepancies.append(f"Epi(2O) mismatch on {b['label']}: {e2o} vs {b['epi_2O']}")
        checked_bundles += 1

    verdict = "PASS" if len(discrepancies) == 0 else "FAIL"
    out = {
        "countercheck": "AGY-W2_disjoint_quadratic_forms_and_freegroup",
        "verdict": verdict,
        "discrepancy_count": len(discrepancies),
        "discrepancies": discrepancies,
        "ast_hygiene": ast_rep,
        "psl2_forms_count_T_le_200": len(form_psl2),
        "det_minus1_forms_count_t_le_50": len(form_detm1),
        "det_minus1_non_palindromic_forms": len(np_forms),
        "mayer_n28_ratio_checks": mayer_checks,
        "freegroup_bundles_verified": checked_bundles,
    }
    raw_json = json.dumps(out, indent=2, sort_keys=True) + "\n"
    OUT_JSON_PATH.write_text(raw_json, encoding="utf-8")
    summary = (
        f"=== AGY-W2 DISJOINT COUNTERCHECK ===\n"
        f"Verdict: {verdict} (discrepancies: {len(discrepancies)})\n"
        f"PSL(2, Z) reduced-form cycles (T <= 200): {len(form_psl2)}\n"
        f"PGL(2, Z) det=-1 reduced-form cycles (t <= 50): {len(form_detm1)} (non-palindromic: {len(np_forms)})\n"
        f"Mayer N=28 ratio checks: {mayer_checks}\n"
        f"FreeGroup relator bundles verified (2T & 2O): {checked_bundles}\n"
    )
    OUT_TXT_PATH.write_text(summary, encoding="utf-8")
    sys.stdout.write(summary)
    return 0 if len(discrepancies) == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
