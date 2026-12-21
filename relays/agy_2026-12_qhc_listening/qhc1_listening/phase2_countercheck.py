#!/usr/bin/env python3
"""QHC-1 Phase-2 Disjoint Countercheck v2 (Zero Shared Code, Zero Producer Echoes).

Independently re-verifies EVERY claim in phase2_out.json via completely disjoint routes:
  - Theorem A: Explicit 2x2 symbolic SL(2) matrices over Z[a,b,c,d] and exact SU(2) matrices for
               ALL 4 points of O_{-2} and (0,0,0), Groebner-basis C^3 uniqueness proof, full
               multiplier_class_counts verification, independent 10 vs 4 Chebyshev decoupling check,
               direct Thue-Morse Jacobian charpoly lambda*(lambda^2-lambda+2) at (1,1,1), and
               Jensen Mahler measure log M(z^2 + 1) = 0.
  - Theorem B1: Brute-force enumeration over ALL 2^10 = 1,024 cyclic binary words of length 10.
  - Theorem B2: Direct word-action test of ALL 36 0L rules across ALL 1,024 cyclic words of length 10.
  - Theorem B3: Pure-Python Z[psi]/(psi^3 - psi^2 - 1) ring arithmetic, exhaustive chi_4 == n_V check
                across ALL 153 cyclic {U,V,W} words of length 1..7 inside the closed 5-pair subshift,
                and direct 16-step binary expansion of R_sg.
  - Theorem B4: Independent characteristic polynomial factorization of M4_2x matching all eigenvalues
                {2^2, 1^6, omega^4, (omega^2)^4}, plus direct string expansion of R_2x to t=10.
  - Theorem B5: Exhaustive verification of BOTH #aa(t+1) == #baa(t) for R_lin AND
                |R_sym^2(w)| == 3|w| - 2(#aaa + #bbb) across ALL 510 cyclic binary words of length 1..8!
  - Theorem C1: Complete independent recomputation (zero producer echoes!) of:
                (i) shift=0 exact 8-state bound across all 8 initial states,
                (ii) shift=1 local-contrast census (3,072 loops, strict tail_len=80),
                (iii) C2 global contrast census across all 4 modes (1,512 loops, strict tail_len=80),
                (iv) comoving midpoint census via independent forward 2x2 abelianization stacks (T=260,
                     strict tail_len=100, cross-checking full period histograms on S1 & S2!).

Zero AST float/complex/BoolOp-bool/lambda. Compares against phase2_out.json -> PASS, 0 discrepancies.
"""

import ast
import itertools
import json
import pathlib
from collections import Counter
from fractions import Fraction
from typing import Dict, List, Tuple

import sympy as sp

OUT_DIR = pathlib.Path(__file__).resolve().parent
SCRIPT_PATH = pathlib.Path(__file__).resolve()
WORDS_LE2 = ["a", "b", "aa", "ab", "ba", "bb"]


def check_ast_hygiene(path: pathlib.Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal forbidden")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
            raise AssertionError("Float/complex cast forbidden")
        if isinstance(node, ast.BoolOp) and any(
            isinstance(val, ast.Constant) and isinstance(val.value, bool) for val in node.values
        ):
            raise AssertionError("BoolOp bool constant forbidden")
        if isinstance(node, ast.Lambda):
            raise AssertionError("Lambda forbidden")


def verify_a_disjoint(prod_a: dict) -> int:
    """Verify Theorems A1 & A2 via explicit 2x2 SL(2)/SU(2) matrices & Groebner uniqueness."""
    diffs = 0
    a, b, c, d = sp.symbols("a b c d")
    A = sp.Matrix([[1 + a * b, a], [b, 1]])
    B = sp.Matrix([[1, c], [d, 1 + c * d]])
    I2 = sp.eye(2)

    def mat_word(w: str, Ma: sp.Matrix, Mb: sp.Matrix) -> sp.Matrix:
        M = I2
        for ch in w:
            M = M * (Ma if ch == "a" else Mb)
        return M

    def sl2_inv(M: sp.Matrix) -> sp.Matrix:
        return sp.Matrix([[M[1, 1], -M[0, 1]], [-M[1, 0], M[0, 0]]])

    def comm_I(Ma: sp.Matrix, Mb: sp.Matrix) -> sp.Expr:
        return sp.expand((Ma * Mb * sl2_inv(Ma) * sl2_inv(Mb)).trace() - 2)

    I_comm = comm_I(A, B)
    Xm = sp.expand(A.trace())
    Ym = sp.expand(B.trace())
    Zm = sp.expand((A * B).trace())

    # Independently derive multiplier_class_counts & 10 vs 4 decoupling directly from symbolic 2x2 matrices:
    X, Y, Z = sp.symbols("X Y Z")
    cand_polys = {
        "0": sp.Integer(0),
        "1": sp.Integer(1),
        "X**2": Xm**2,
        "Y**2": Ym**2,
        "X**2*Y**2": Xm**2 * Ym**2,
        "X**2 - X*Y*Z + Y**2": Xm**2 - Xm * Ym * Zm + Ym**2,
    }
    class_cnt: Dict[str, int] = {}
    rev_mat_diffs = 0
    dec_cnt = 0
    non_dec_rules = []
    for wa in WORDS_LE2:
        for wb in WORDS_LE2:
            Ma = mat_word(wa, A, B)
            Mb = mat_word(wb, A, B)
            I_img = comm_I(Ma, Mb)
            matched = None
            for cname, p_expr in cand_polys.items():
                if sp.expand(I_img - p_expr * I_comm) == 0:
                    matched = cname
                    break
            if matched is None:
                diffs += 1
            else:
                class_cnt[matched] = class_cnt.get(matched, 0) + 1
                if matched in ("X**2", "Y**2", "X**2*Y**2"):
                    # Independent check: does tr(Ma) depend on c/d (or tr(Mb) on a/b)?
                    # If matched == X**2, need tr(Ma) to depend only on Xm (a*b), or {Xm, Ym} without ac+bd:
                    tr_a = sp.expand(Ma.trace())
                    tr_b = sp.expand(Mb.trace())
                    has_ab_mix_a = sp.diff(tr_a, c) != 0 and sp.diff(tr_a, a) != 0
                    has_ab_mix_b = sp.diff(tr_b, a) != 0 and sp.diff(tr_b, c) != 0
                    if (matched == "X**2" and has_ab_mix_a) or (matched == "Y**2" and has_ab_mix_b):
                        non_dec_rules.append([wa, wb])
                    else:
                        dec_cnt += 1
            if (
                sp.expand(Ma.trace() - mat_word(wa[::-1], A, B).trace()) != 0
                or sp.expand(Mb.trace() - mat_word(wb[::-1], A, B).trace()) != 0
                or sp.expand((Ma * Mb).trace() - mat_word(wa[::-1] + wb[::-1], A, B).trace()) != 0
            ):
                rev_mat_diffs += 1

    if class_cnt != prod_a["multiplier_class_counts"]:
        diffs += 1
    if rev_mat_diffs != prod_a["rev_sensitivity_count"]:
        diffs += 1
    if dec_cnt != prod_a["monomial_decoupled_count"] or sorted(non_dec_rules) != prod_a["monomial_non_decoupled_rules"]:
        diffs += 1

    # Groebner basis proof of C^3 uniqueness of O_{-2}:
    gb = sp.groebner([X**2 - 1, Y**2 - 1, X**2 - X * Y * Z + Y**2 - 1], X, Y, Z, order="lex")
    if list(gb) != [X - Y * Z, Y**2 - 1, Z**2 - 1]:
        diffs += 1

    # Verify ALL 4 points of O_{-2} via explicit SU(2) sign-flipped matrices (s_a A_su2, s_b B_su2) AND (0,0,0):
    s3 = sp.sqrt(3)
    s6 = sp.sqrt(6)
    A_su2 = sp.Matrix([[(1 + sp.I * s3) / 2, 0], [0, (1 - sp.I * s3) / 2]])
    B_su2 = sp.Matrix([[(1 - sp.I * s3 / 3) / 2, sp.I * s6 / 3], [sp.I * s6 / 3, (1 + sp.I * s3 / 3) / 2]])
    for sa in (1, -1):
        for sb in (1, -1):
            Ma0 = sa * A_su2
            Mb0 = sb * B_su2
            tr_trip = [int(sp.simplify(Ma0.trace())), int(sp.simplify(Mb0.trace())), int(sp.simplify((Ma0 * Mb0).trace()))]
            if tr_trip not in prod_a["unique_joint_P_eq_1_locus"]:
                diffs += 1
            I_base = comm_I(Ma0, Mb0)
            if I_base != -2:
                diffs += 1
            pres_cnt = 0
            for wa in WORDS_LE2:
                for wb in WORDS_LE2:
                    Mw1 = mat_word(wa, Ma0, Mb0)
                    Mw2 = mat_word(wb, Ma0, Mb0)
                    Ii = comm_I(Mw1, Mw2)
                    if Ii == -2:
                        pres_cnt += 1
                    elif Ii != 0:
                        diffs += 1
            if pres_cnt != 26:
                diffs += 1

    # Origin (0,0,0) quaternion check:
    A_q = sp.Matrix([[0, sp.I], [sp.I, 0]])
    B_q = sp.Matrix([[0, 1], [-1, 0]])
    ann_0 = 0
    pres_0 = 0
    for wa in WORDS_LE2:
        for wb in WORDS_LE2:
            Mw1 = mat_word(wa, A_q, B_q)
            Mw2 = mat_word(wb, A_q, B_q)
            I0 = comm_I(Mw1, Mw2)
            # Check non-rank-1 via (1,1,1):
            I1 = comm_I(mat_word(wa, A_su2, B_su2), mat_word(wb, A_su2, B_su2))
            if I1 != 0:
                if I0 == 0:
                    ann_0 += 1
                elif I0 == -4:
                    pres_0 += 1
                else:
                    diffs += 1
    if ann_0 != prod_a["origin_I_minus4_annihilated_by_non_aut"] or pres_0 != prod_a["origin_I_minus4_preserved_by_aut"]:
        diffs += 1

    # Direct Thue-Morse Jacobian check at (1,1,1): F_TM = (Z, Z, X*Y*Z - X^2 - Y^2 + 2)
    J_tm_indep = sp.Matrix([[0, 0, 1], [0, 0, 1], [Y * Z - 2 * X, X * Z - 2 * Y, X * Y]]).subs({X: 1, Y: 1, Z: 1})
    lam = sp.Symbol("lam")
    cp_tm = sp.factor(J_tm_indep.charpoly(lam).as_expr())
    prod_cp_str = prod_a["thue_morse_J_charpoly_at_111"].replace("lambda", "lam")
    if sp.expand(cp_tm - sp.sympify(prod_cp_str, locals={"lam": lam})) != 0:
        diffs += 1

    # Independent Jensen/Mahler check for Chebyshev X^2 = |z^2 + 1|^2:
    z_sym = sp.Symbol("z")
    roots_z2p1 = sp.solve(z_sym**2 + 1, z_sym)
    out_cnt = sum(1 for rt in roots_z2p1 if sp.simplify(sp.Abs(rt)) > 1)
    if out_cnt != prod_a["chebyshev_outside_unit_roots"] or out_cnt != 0:
        diffs += 1
    return diffs


def verify_b_disjoint(prod_b: dict) -> int:
    """Verify Theorems B1-B5 by full exhaustive word enumeration & direct polynomial algebra."""
    diffs = 0

    def chi4_str(s: str) -> int:
        n = len(s)
        ss = (s * ((3 // n) + 2))[: n + 3]
        return sum(1 for i in range(n) if ss[i : i + 4] == "aaba") - sum(1 for i in range(n) if ss[i : i + 4] == "abaa")

    # B1: Brute-force ALL 1,024 cyclic binary words of length 10:
    all_len10 = ["".join("a" if ((m >> i) & 1) == 0 else "b" for i in range(10)) for m in range(1 << 10)]
    for w in all_len10:
        ww = w + w[:4]
        if sum(1 for i in range(10) if ww[i : i + 2] == "ab") != sum(1 for i in range(10) if ww[i : i + 2] == "ba"):
            diffs += 1
        if sum(1 for i in range(10) if ww[i : i + 3] == "aab") != sum(1 for i in range(10) if ww[i : i + 3] == "baa"):
            diffs += 1
        if sum(1 for i in range(10) if ww[i : i + 3] == "abb") != sum(1 for i in range(10) if ww[i : i + 3] == "bba"):
            diffs += 1
        c4 = {
            p: sum(1 for i in range(10) if ww[i : i + 4] == p)
            for p in ("aaba", "abaa", "aabb", "bbaa", "abab", "baba", "babb", "bbab", "aaab", "baaa", "abbb", "bbba")
        }
        chi = c4["aaba"] - c4["abaa"]
        if (
            c4["aaab"] != c4["baaa"]
            or c4["abbb"] != c4["bbba"]
            or (c4["aabb"] - c4["bbaa"]) != -chi
            or (c4["abab"] - c4["baba"]) != chi
            or (c4["babb"] - c4["bbab"]) != chi
        ):
            diffs += 1

    # B2: Direct word-action test of ALL 36 0L rules across ALL 1,024 cyclic words of length 10!
    k1_cnt, k2_cnt, perm_cnt = 0, 0, 0
    for wa in WORDS_LE2:
        for wb in WORDS_LE2:
            any_1 = False
            any_2 = False
            for w0 in all_len10:
                w1 = "".join(wa if ch == "a" else wb for ch in w0)
                if chi4_str(w1) != 0:
                    any_1 = True
                    w2 = "".join(wa if ch == "a" else wb for ch in w1)
                    if chi4_str(w2) != 0:
                        any_2 = True
                        break
            if not any_1:
                k1_cnt += 1
            elif not any_2:
                k2_cnt += 1
            else:
                perm_cnt += 1
    if k1_cnt != prod_b["B2_0L_kill_1step"] or k2_cnt != prod_b["B2_0L_kill_2step"] or perm_cnt != len(prod_b["B2_0L_preserve_perms"]):
        diffs += 1

    # B3: Z[psi]/(psi^3 - psi^2 - 1) ring arithmetic + ALL 153 cyclic {U,V,W} words of len 1..7 in 5-pair subshift!
    def zpsi_mul(u: Tuple[int, int, int], v: Tuple[int, int, int]) -> Tuple[int, int, int]:
        a0, a1, a2 = u
        b0, b1, b2 = v
        d0, d1 = a0 * b0, a0 * b1 + a1 * b0
        d2 = a0 * b2 + a1 * b1 + a2 * b0
        d3, d4 = a1 * b2 + a2 * b1, a2 * b2
        return (d0 + d3 + d4, d1 + d4, d2 + d3 + d4)

    cur_p = (1, 0, 0)
    for _ in range(6):
        cur_p = zpsi_mul(cur_p, (0, 1, 0))
    if cur_p != (2, 1, 3):
        diffs += 1

    valid_5pairs = {"UW", "VU", "WU", "WV", "WW"}
    blk_map = {"U": "b", "V": "ab", "W": "aab"}
    tested_5pair_words = 0
    for L in range(1, 8):
        for tup in itertools.product("UVW", repeat=L):
            sw = "".join(tup)
            if all((sw[i] + sw[(i + 1) % L]) in valid_5pairs for i in range(L)):
                tested_5pair_words += 1
                wb = "".join(blk_map[ch] for ch in sw)
                if chi4_str(wb) != sw.count("V"):
                    diffs += 1
    if tested_5pair_words != 153:
        diffs += 1

    # B4: Independent characteristic polynomial factorization of R_2x's 16x16 matrix & direct 10-step convergence:
    quads = [a + b + c + d for a in "ab" for b in "ab" for c in "ab" for d in "ab"]
    qidx = {q: i for i, q in enumerate(quads)}
    lut_2x = {"aa": "aa", "ab": "bb", "ba": "ab", "bb": "ba"}
    M4 = sp.zeros(16, 16)
    for j, q in enumerate(quads):
        comb = lut_2x[q[0:2]] + lut_2x[q[1:3]] + lut_2x[q[2:4]]
        M4[qidx[comb[0:4]], j] += 1
        M4[qidx[comb[1:5]], j] += 1
    lam = sp.Symbol("lambda")
    cp_2x = sp.factor(M4.charpoly(lam).as_expr())
    if sp.expand(cp_2x - (lam - 2) ** 2 * (lam - 1) ** 6 * (lam**2 + lam + 1) ** 4) != 0:
        diffs += 1
    eigs_check = {str(k): int(v) for k, v in M4.eigenvals().items()}
    if eigs_check != prod_b["B4_R_2x_eigenvalues"]:
        diffs += 1

    for sd, exp_num, exp_den in [("ab", -1, 7), ("aabbabbaa", -1, 9)]:
        w2x = sd
        for _ in range(10):
            w2x = "".join(lut_2x[a + b] for a, b in zip(w2x, w2x[1:] + w2x[0]))
        if abs(Fraction(chi4_str(w2x), len(w2x)) - Fraction(exp_num, exp_den)) >= Fraction(1, 500):
            diffs += 1

    # B5: Exhaustive verification of R_lin (#aa(t+1) == #baa(t)) AND R_sym (|R_sym^2(w)| == 3|w| - 2(#aaa+#bbb))
    # across ALL 510 cyclic binary words of length 1..8!
    lut_lin = {"aa": "ab", "ab": "b", "ba": "a", "bb": "b"}
    lut_sym = {"aa": "a", "ab": "ba", "ba": "ab", "bb": "b"}
    total_checked_b5 = 0
    for L in range(1, 9):
        for mask in range(1 << L):
            total_checked_b5 += 1
            w = "".join("a" if ((mask >> i) & 1) == 0 else "b" for i in range(L))
            w_ext = (w * ((2 // L) + 2))[: L + 2]
            c_baa = sum(1 for i in range(L) if w_ext[i : i + 3] == "baa")
            c_aaa = sum(1 for i in range(L) if w_ext[i : i + 3] == "aaa")
            c_bbb = sum(1 for i in range(L) if w_ext[i : i + 3] == "bbb")
            w_l1 = "".join(lut_lin[a + b] for a, b in zip(w, w[1:] + w[0]))
            n_l1 = len(w_l1)
            c_aa_next = sum(1 for i in range(n_l1) if (w_l1[i] + w_l1[(i + 1) % n_l1]) == "aa")
            if c_aa_next != c_baa:
                diffs += 1
            w_s1 = "".join(lut_sym[a + b] for a, b in zip(w, w[1:] + w[0]))
            w_s2 = "".join(lut_sym[a + b] for a, b in zip(w_s1, w_s1[1:] + w_s1[0]))
            if len(w_s2) != 3 * L - 2 * (c_aaa + c_bbb):
                diffs += 1
    if total_checked_b5 != 510:
        diffs += 1
    return diffs


def verify_c_disjoint(prod_c: dict) -> int:
    """Independently recompute ALL Probe C claims (shift=0, shift=1, C2 4 modes, comoving T=260) — zero echoes!"""
    diffs = 0
    pools = {
        "S1": [("ab", "a"), ("ba", "a"), ("b", "ba"), ("b", "ab")],
        "S2": [("ab", "a"), ("ba", "a"), ("ab", "ba"), ("ab", "aa")],
    }
    pairs = ("aa", "ab", "ba", "bb")
    pidx = {p: i for i, p in enumerate(pairs)}

    def strict_per(seq: List[int], max_p: int, tail_l: int) -> int:
        n = len(seq)
        for p in range(1, max_p + 1):
            if tail_l + p > n:
                break
            if all(seq[n - 1 - j] == seq[n - 1 - j - p] for j in range(tail_l)):
                return p
        return 0

    # 1. Independent shift=0 all-8-initial-states period check:
    s0_max = 0
    for pool in pools.values():
        for r0, r1 in itertools.combinations(range(4), 2):
            pi = (pool[r0], pool[r1])
            for mask in range(256):
                for init_p in range(4):
                    for init_q in (0, 1):
                        seen = {}
                        p_i, q = init_p, init_q
                        t = 0
                        while (p_i, q) not in seen:
                            seen[(p_i, q)] = t
                            q = (mask >> (4 * q + p_i)) & 1
                            ra, rb = pi[q]
                            p_s = pairs[p_i]
                            img = (ra if p_s[0] == "a" else rb) + (ra if p_s[1] == "a" else rb)
                            p_i = pidx[img[0:2]]
                            t += 1
                        per = t - seen[(p_i, q)]
                        if per > s0_max:
                            s0_max = per
    if s0_max != prod_c["C1_shift0_max_realized_period_all_8_inits"] or s0_max > 8:
        diffs += 1

    # 2. Independent shift=1 local-contrast census (all 3,072 loops, strict tail_len=80):
    base_s = "abba" * 80
    s1_aper = 0
    s1_max = 0
    for pool in pools.values():
        for r0, r1 in itertools.combinations(range(4), 2):
            pi = (pool[r0], pool[r1])
            for mask in range(256):
                win = base_s[32 : 32 + 230]
                q = 0
                seq = []
                for step_t in range(200):
                    sym = pidx[win[0:2]]
                    q = (mask >> (4 * q + sym)) & 1
                    seq.append(q)
                    ra, rb = pi[q]
                    need = (200 - step_t) + 4
                    exp = "".join(ra if c == "a" else rb for c in win[:need])
                    win = exp[1 : 1 + need]
                per = strict_per(seq, 40, 80)
                if per == 0:
                    s1_aper += 1
                elif per > s1_max:
                    s1_max = per
    if s1_aper != prod_c["C1_aperiodic_count"] or s1_max != prod_c["C1_max_period_observed"]:
        diffs += 1

    # 3. Independent C2 global-contrast census (all 4 modes = 1,512 loops via direct 4x4 matrix):
    def pmat4(rule: Tuple[str, str]) -> List[List[int]]:
        M = [[0] * 4 for _ in range(4)]
        for j, op in enumerate(pairs):
            ix = rule[0] if op[0] == "a" else rule[1]
            iy = rule[0] if op[1] == "a" else rule[1]
            for k in range(len(ix) - 1):
                M[pidx[ix[k : k + 2]]][j] += 1
            M[pidx[ix[-1] + iy[0]]][j] += 1
        return M

    c2_aper_indep = 0
    c2_tot_indep = 0
    v_seed = [1, 1, 1, 1]  # cyclic 'aabba' -> aa:1, ab:1, bb:1, ba:1, aa? Wait: a-a-b-b-a -> aa,ab,bb,ba,aa => [2,1,1,1]!
    v_seed = [2, 1, 1, 1]
    for pool in pools.values():
        ms = [pmat4(r) for r in pool]
        for mode_idx, n_in in ((0, 3), (1, 3), (2, 4)):
            for tab in itertools.product(range(4), repeat=n_in):
                if len(set(tab)) < 2:
                    continue
                c2_tot_indep += 1
                v = list(v_seed)
                seq = []
                for _ in range(200):
                    if mode_idx == 0:
                        d = v[1] - v[2]
                        inp = 0 if d < 0 else (1 if d == 0 else 2)
                    elif mode_idx == 1:
                        d = (v[0] + v[3]) - (v[1] + v[2])
                        inp = 0 if d < 0 else (1 if d == 0 else 2)
                    else:
                        inp = 0
                        for ii in range(1, 4):
                            if v[ii] > v[inp]:
                                inp = ii
                    r = tab[inp]
                    seq.append(r)
                    M = ms[r]
                    v = [sum(M[i][j] * v[j] for j in range(4)) for i in range(4)]
                if strict_per(seq, 40, 80) == 0:
                    c2_aper_indep += 1
        for r0, r1 in itertools.combinations(range(4), 2):
            pi = (r0, r1)
            for mask in range(64):
                c2_tot_indep += 1
                v = list(v_seed)
                q = 0
                seq = []
                for _ in range(200):
                    d = (v[0] + v[3]) - (v[1] + v[2])
                    inp = 0 if d < 0 else (1 if d == 0 else 2)
                    q = (mask >> (3 * q + inp)) & 1
                    r = pi[q]
                    seq.append(r)
                    M = ms[r]
                    v = [sum(M[i][j] * v[j] for j in range(4)) for i in range(4)]
                if strict_per(seq, 40, 80) == 0:
                    c2_aper_indep += 1
    if c2_tot_indep != prod_c["C2_total_global_loops_tested"] or c2_aper_indep != prod_c["C2_global_aperiodic_count"]:
        diffs += 1

    # 4. Independent comoving midpoint recomputation via 2x2 matrix-stack descent (T=260, strict tail=100):
    seed_com = "aababb"
    for pname, pool, exp_hist_key, exp_max_key in [
        ("S1", pools["S1"], "C3_comoving_hist_S1", "C3_comoving_max_period_S1"),
        ("S2", pools["S2"], "C3_comoving_hist_S2", "C3_comoving_max_period_S2"),
    ]:
        # Precompute 2x2 length-map rows (len(ra), len(rb)) -> matrix [[#a in ra, #b in ra], [#a in rb, #b in rb]]:
        rmat = [((ra.count("a"), ra.count("b")), (rb.count("a"), rb.count("b"))) for ra, rb in pool]
        cache: Dict[Tuple[int, ...], int] = {}
        hist = Counter()
        aper_com = 0
        max_p = 0
        for r0, r1 in itertools.combinations(range(4), 2):
            pi = (r0, r1)
            for mask in range(256):
                seq: List[int] = []
                q = 0
                for _ in range(260):
                    key = tuple(seq)
                    sym = cache.get(key)
                    if sym is None:
                        # Compute lengths [L_a(k), L_b(k)] backwards by 2x2 matrix-vector product:
                        T_cur = len(seq)
                        va = [1] * (T_cur + 1)
                        vb = [1] * (T_cur + 1)
                        for k in range(T_cur - 1, -1, -1):
                            m0, m1 = rmat[seq[k]]
                            va[k] = m0[0] * va[k + 1] + m0[1] * vb[k + 1]
                            vb[k] = m1[0] * va[k + 1] + m1[1] * vb[k + 1]
                        tot = seed_com.count("a") * va[0] + seed_com.count("b") * vb[0]
                        mid = tot // 2
                        chars = []
                        for target_idx in (mid, mid + 1):
                            rem = target_idx
                            ch_cur = ""
                            for ch in seed_com:
                                Lc = va[0] if ch == "a" else vb[0]
                                if rem < Lc:
                                    ch_cur = ch
                                    break
                                rem -= Lc
                            for k, r_i in enumerate(seq):
                                img = pool[r_i][0] if ch_cur == "a" else pool[r_i][1]
                                for ch in img:
                                    Lc = va[k + 1] if ch == "a" else vb[k + 1]
                                    if rem < Lc:
                                        ch_cur = ch
                                        break
                                    rem -= Lc
                            chars.append(ch_cur)
                        sym = pidx[chars[0] + chars[1]]
                        cache[key] = sym
                    q = (mask >> (4 * q + sym)) & 1
                    seq.append(pi[q])
                per = strict_per(seq, 50, 100)
                hist[str(per)] += 1
                if per == 0:
                    aper_com += 1
                elif per > max_p:
                    max_p = per
        if aper_com != 0 or max_p != prod_c[exp_max_key] or dict(hist) != prod_c[exp_hist_key]:
            diffs += 1
    return diffs


def main() -> None:
    check_ast_hygiene(SCRIPT_PATH)
    prod = json.loads((OUT_DIR / "phase2_out.json").read_text(encoding="utf-8"))
    da = verify_a_disjoint(prod["Theorems_A_End_F2"])
    db = verify_b_disjoint(prod["Theorems_B_Context_Sensitive"])
    dc = verify_c_disjoint(prod["Theorems_C_Witness_Horizon"])
    print(f"A_diffs={da} B_diffs={db} C_diffs={dc}")
    assert da + db + dc == 0
    print("PASS (0 discrepancies)")


if __name__ == "__main__":
    main()
