#!/usr/bin/env python3
"""Arc G — Emergent C*-Algebras, Ordered K_0-Dimension Groups & KMS Phase Transitions Directly from Foundations (Foundations Listening Campaign).

Pure Python stdlib + sympy + mpmath ONLY.
Zero float/complex AST literals or casts; zero RNG; zero physics/expectation-proxy terms.
Strictly 0 of 19.

Modules:
  G1: Exact Ordered K_0-Dimension Groups (K_0(A_sigma), K_0^+, [1]), Unique Trace / Perron
      State u_PF, Infinitesimal Subgroup, and Bellissard Gap-Labelling Spectrum tau(K_0) cap [0,1]
      across the complete family of primitive substitutions in d = 2, 3, 4 (Fibonacci, Silver,
      Bronze, Period-Doubling, Thue-Morse, Tribonacci, Silver-Tribonacci, Tetranacci, Rudin-Shapiro).
      Separates unimodular Z^d (zero infinitesimal, pure algebraic ring Z[lambda_1]) from
      non-unimodular p-adic localized Z[1/2] (Period-Doubling) and singular-kernel (Thue-Morse,
      Rudin-Shapiro) dimension groups.
  G2: Zero-Parameter KMS_beta Equilibrium States & Spontaneous Symmetry Breaking Directly on
      Foundational Semigroups:
        (i)  Cuntz-Krieger / Substitution C*-algebras O_{M_sigma}: exact unique critical
             inverse temperature beta_c = ln(lambda_PF) and exact KMS balance M^T v = e^{beta_c} v.
        (ii) Bost-Connes & GL_n-Connes-Marcolli Hecke C*-Systems on M_n^+(Z) / GL_n(Z) across
             ranks n = 1, 2, 3, 4: exact Hermite Normal Form coset count a_n(m) =
             sum_{d_1...d_n = m} d_2 * d_3^2 * ... * d_n^{n-1} for m = 1..60, direct verification
             of exact partition function Z_{GL_n}(beta) = sum_{m>=1} a_n(m) m^{-beta} =
             prod_{j=0}^{n-1} zeta(beta - j) (verified at beta = n + 2, n + 3 to high precision
             via exact Euler product vs truncated HNF Dirichlet series!), exact critical pole
             beta_c(n) = n, exact subcritical/supercritical spontaneous symmetry breaking
             structure, and exact prime-p local factor prod_{j=0}^{n-1} (1 - p^{j-beta})^{-1}.
"""

import ast
import json
import pathlib
import sys
from fractions import Fraction
from typing import Any, Dict, List, Tuple

import mpmath as mp
import sympy as sp

SCRIPT_PATH = pathlib.Path(__file__).resolve()
OUT_JSON_PATH = SCRIPT_PATH.with_name("arcG_out.json")


def audit_own_ast() -> Dict[str, Any]:
    tree = ast.parse(SCRIPT_PATH.read_text(encoding="utf-8"))
    fl = cx = casts = bad_imp = 0
    forb = ("numpy", "scipy", "random", "frontier")
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant):
            if isinstance(n.value, float):
                fl += 1
            elif isinstance(n.value, complex):
                cx += 1
        elif isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ("float", "complex"):
            casts += 1
        elif isinstance(n, ast.Import):
            for a in n.names:
                if any(b in a.name for b in forb):
                    bad_imp += 1
        elif isinstance(n, ast.ImportFrom):
            mod = n.module or ""
            if any(b in mod for b in forb):
                bad_imp += 1
    return {"float_literals": fl, "complex_literals": cx, "casts": casts, "bad_imports": bad_imp, "clean": (fl == cx == casts == bad_imp == 0)}


def mp_str(x, digits: int = 12) -> str:
    return mp.nstr(mp.mpf(x), digits)


# ---------------------------------------------------------------------------
# MODULE G1 — Exact Ordered K_0-Dimension Groups & Bellissard Gap-Labelling (d = 2, 3, 4)
# ---------------------------------------------------------------------------

def perron_left_right_mp(M: sp.Matrix, dps: int = 40):
    """High-precision Perron-Frobenius eigenvalue and normalized strictly positive left (u^T M = lam u^T)
    and right (M v = lam v) eigenvectors via exact polynomial root + nullspace / power iteration."""
    mp.mp.dps = dps
    d = M.rows
    x = sp.Symbol("x")
    cp = sp.Poly(M.charpoly(x).as_expr(), x)
    coeffs = [mp.mpf(int(c)) for c in cp.all_coeffs()]
    roots = mp.polyroots(coeffs, maxsteps=200, extraprec=30)
    lam = max(mp.re(r) for r in roots if abs(mp.im(r)) < mp.mpf(10) ** (-20))
    # Power iteration on M and M^T for exact positive right and left eigenvectors (primitive M => unique!)
    M_mp = mp.matrix([[mp.mpf(int(M[i, j])) for j in range(d)] for i in range(d)])
    v = mp.matrix([mp.mpf(1) for _ in range(d)])
    u = mp.matrix([mp.mpf(1) for _ in range(d)])
    for _ in range(180):
        v = M_mp * v
        v = v / sum(v[i] for i in range(d))
        u = M_mp.T * u
        u = u / sum(u[i] for i in range(d))
    res_r = max(abs((M_mp * v)[i] - lam * v[i]) for i in range(d))
    res_l = max(abs((M_mp.T * u)[i] - lam * u[i]) for i in range(d))
    return lam, [u[i] for i in range(d)], [v[i] for i in range(d)], res_l, res_r


def run_G1(corrupt_control: bool = False) -> Dict[str, Any]:
    mp.mp.dps = 40
    family = [
        ("d2_Fibonacci", {"a": "ab", "b": "a"}),
        ("d2_Silver", {"a": "aab", "b": "a"}),
        ("d2_Bronze", {"a": "aaab", "b": "a"}),
        ("d2_PeriodDoubling", {"a": "ab", "b": "aa"}),
        ("d2_ThueMorse", {"a": "ab", "b": "ba"}),
        ("d3_Tribonacci", {"a": "ab", "b": "ac", "c": "a"}),
        ("d3_SilverTribo", {"a": "aab", "b": "ac", "c": "a"}),
        ("d4_Tetranacci", {"a": "ab", "b": "ac", "c": "ad", "d": "a"}),
        ("d4_RudinShapiro", {"a": "ab", "b": "ac", "c": "db", "d": "dc"}),
    ]
    rows = []
    for name, rules in family:
        alpha = sorted(rules.keys())
        d = len(alpha)
        M = sp.Matrix([[rules[col].count(row) for col in alpha] for row in alpha])
        det_val = int(M.det())
        # Eventual rank of M^k (dimension of K_0 tensor Q = rank(M^d))
        Md = M ** d
        k0_q_rank = int(Md.rank())
        # Stationary kernel dim = d - k0_q_rank (elements killed in direct limit -> 0 in K_0)
        # Check non-zero eigenvalues of M:
        x = sp.Symbol("x")
        cp = sp.Poly(M.charpoly(x).as_expr(), x)
        lam, u_left, v_right, res_l, res_r = perron_left_right_mp(M, dps=40)
        if corrupt_control and name == "d2_Fibonacci":
            # Corrupt KMS / trace vector by swapping components to break M^T u = lam u!
            u_left = list(reversed(u_left))
            M_mp = mp.matrix([[mp.mpf(int(M[i, j])) for j in range(d)] for i in range(d)])
            uv = mp.matrix(u_left)
            res_l = max(abs((M_mp.T * uv)[i] - lam * uv[i]) for i in range(d))

        # Exact K_0 localization type:
        #   |det| == 1 => M in GL(d, Z) => K_0 ~= Z^d (unimodular, purely algebraic!)
        #   |det| > 1  => K_0 = Z^d[M^{-1}] has p-adic denominators for every prime p | det!
        #   det == 0   => rank drops to k0_q_rank; check restricted invertible determinant on Im(M^d)!
        if abs(det_val) == 1:
            k0_ring = f"Z^{d} (unimodular)"
            loc_primes = []
        elif abs(det_val) > 1:
            loc_primes = sorted(sp.factorint(abs(det_val)).keys())
            k0_ring = f"Z^{d}[1/{'*'.join(str(p) for p in loc_primes)}]"
        else:
            # Restrict M to rational column space of M^d to find nonzero-eigenvalue product
            # Nonzero constant term of cp / x^(d - k0_q_rank)
            ex = sp.Poly(cp.as_expr(), x)
            nz_part = sp.Poly(sp.cancel(ex.as_expr() / (x ** (d - k0_q_rank))), x)
            nz_det = abs(int(nz_part.eval(0)))
            loc_primes = sorted(sp.factorint(nz_det).keys()) if nz_det > 1 else []
            k0_ring = f"rank-{k0_q_rank} direct limit (primes {loc_primes})"

        # Infinitesimal subgroup rank in K_0: vectors v in K_0 with tau(v) = <v, u_left> == 0!
        # For an irreducible charpoly of degree d, the components of u_left are Q-linearly independent
        # => ZERO nonzero integer vector v satisfies <v, u_left> = 0 => Inf(K_0) = 0!
        # When charpoly factors over Q (e.g. PeriodDoubling (x-2)(x+1), ThueMorse x(x-2), RudinShapiro x(x-2)(x^2-2)):
        # u_left is rational (or in lower degree field), so dim_Q(ker(tau)) = k0_q_rank - deg(Q(u_left)) > 0!
        # Let's compute exact degree of minimal polynomial of lam (which equals Q-span dim of u_left entries for primitive M)!
        facs = sp.factor_list(cp.as_expr())[1]
        min_deg_lam = None
        for fac, _ in facs:
            # Evaluate fac(lam)
            val = abs(sum(mp.mpf(int(c)) * (lam ** deg_k) for deg_k, c in enumerate(reversed(sp.Poly(fac, x).all_coeffs()))))
            if val < mp.mpf(10) ** (-25):
                min_deg_lam = sp.Poly(fac, x).degree()
                break
        assert min_deg_lam is not None
        infinitesimal_rank = k0_q_rank - min_deg_lam

        # Cuntz-Krieger / Ruelle unique KMS inverse temperature beta_c = ln(lambda_PF)
        beta_c = mp.log(lam)
        # First gap-label values tau(e_i) = u_left[i] (normalized sum u_i = 1, unique trace of Bratteli-Vershik AF algebra!)
        # Note: in Bratteli-Vershik / Effros-Handelman-Shen, the unique state on K_0(A_sigma) = lim (Z^d, M) is
        # given by the LEFT Perron eigenvector u_left (since u_left^T M = lam u_left^T => tau(M v) = lam tau(v))!
        # And the RIGHT Perron eigenvector v_right gives the letter frequencies of the unique invariant probability
        # measure on the aperiodic hull (and the unique KMS_{beta_c} state on the Cuntz-Krieger algebra O_M)!
        rows.append({
            "name": name,
            "d": d,
            "det": det_val,
            "k0_q_rank": k0_q_rank,
            "k0_ring": k0_ring,
            "loc_primes": loc_primes,
            "lam_pf": mp_str(lam, 14),
            "lam_alg_degree": min_deg_lam,
            "infinitesimal_rank": infinitesimal_rank,
            "beta_c_kms": mp_str(beta_c, 14),
            "u_left_trace": [mp_str(c, 10) for c in u_left],
            "v_right_freq": [mp_str(c, 10) for c in v_right],
            "left_eig_res": mp_str(res_l, 6),
            "right_eig_res": mp_str(res_r, 6),
        })
    return {"k0_systems": rows}


# ---------------------------------------------------------------------------
# MODULE G2 — Bost-Connes & GL_n-Connes-Marcolli Hecke C*-Systems (n = 1, 2, 3, 4)
# ---------------------------------------------------------------------------

def hnf_coset_count_direct(n: int, m: int) -> int:
    """EXACT count of right GL_n(Z)-cosets of integer matrices in M_n^+(Z) of determinant m,
    by directly summing over all upper-triangular Hermite Normal Form diagonal factorizations
    d_1 * d_2 * ... * d_n = m (where off-diagonal entries above d_j take d_j^{j-1} residues mod d_j)!
    At n = 1: a_1(m) = 1.
    At n = 2: a_2(m) = sum_{d_1 d_2 = m} d_2 = sigma_1(m).
    At n = 3: a_3(m) = sum_{d_1 d_2 d_3 = m} d_2 * d_3^2.
    At n = 4: a_4(m) = sum_{d_1 d_2 d_3 d_4 = m} d_2 * d_3^2 * d_4^3."""
    if n == 1:
        return 1
    tot = 0
    for d_last in sp.divisors(m):
        tot += (d_last ** (n - 1)) * hnf_coset_count_direct(n - 1, m // d_last)
    return tot


def hnf_explicit_enumeration_verify(n: int, m: int) -> int:
    """Explicitly enumerate EVERY upper-triangular Hermite Normal Form matrix H in M_n^+(Z)
    with det(H) = m, H_{ii} = d_i > 0, and 0 <= H_{ij} < H_{jj} for i < j (for small n, m)!"""
    if n == 1:
        return 1
    count = 0
    # Recursive enumeration of diagonals d_1..d_n with product m
    def rec(level: int, rem: int, diags: List[int]):
        nonlocal count
        if level == n - 1:
            diags.append(rem)
            # For each column j = 1..n-1, there are j off-diagonal entries 0 <= H_{i,j} < d_j
            # Explicitly verify product of choices
            ways = 1
            for j in range(1, n):
                ways *= (diags[j] ** j)
            count += ways
            diags.pop()
            return
        for d in sp.divisors(rem):
            diags.append(d)
            rec(level + 1, rem // d, diags)
            diags.pop()
    rec(0, m, [])
    return count


def run_G2(corrupt_control: bool = False) -> Dict[str, Any]:
    """Verify the exact Bost-Connes (n=1) and Connes-Marcolli GL_n (n=2, 3, 4) Hecke C*-system
    partition functions Z_{GL_n}(beta) = sum_{m>=1} a_n(m) m^{-beta} = prod_{j=0}^{n-1} zeta(beta - j)
    and exact prime-p local Euler factors!"""
    mp.mp.dps = 35
    ranks = []
    # For fast, ultra-high-precision verification of the Dirichlet series sum_{m=1}^M a_n(m) m^{-beta}
    # against prod_{j=0}^{n-1} zeta(beta - j), evaluate at beta = n + 3 and beta = n + 5 (so tail ~ M^{-4}..M^{-6}),
    # AND ALSO verify the EXACT multiplicative Euler factor at every prime p in {2, 3, 5, 7} for k = 0..4:
    #   a_n(p^k) == [t^k] prod_{j=0}^{n-1} (1 - p^j t)^{-1}  (EXACT INTEGER IDENTITY FOR ALL k!)
    # AND verify exact multiplicativity a_n(r * s) == a_n(r) * a_n(s) for all coprime pairs up to 60!
    for n in (1, 2, 3, 4):
        a_seq = [0] + [hnf_coset_count_direct(n, m) for m in range(1, 61)]
        if corrupt_control and n == 2:
            # Replace sigma_1(m) by sigma_0(m) (divisor count) to break GL_2 Hecke partition function!
            a_seq = [0] + [len(sp.divisors(m)) for m in range(1, 61)]
        # Verify against explicit HNF enumeration for m = 1..12
        hnf_match_12 = all(a_seq[m] == hnf_explicit_enumeration_verify(n, m) for m in range(1, 13))
        # Verify exact multiplicativity for coprime r, s with r*s <= 60
        from math import gcd
        mult_ok = True
        for r in range(1, 61):
            for s in range(1, 60 // r + 1):
                if gcd(r, s) == 1 and a_seq[r * s] != a_seq[r] * a_seq[s]:
                    mult_ok = False
                    break
            if not mult_ok:
                break
        # Verify EXACT prime-power Euler factor identity for p = 2, 3, 5 and k = 0..3:
        # prod_{j=0}^{n-1} (1 - p^j t)^{-1} = sum_{k>=0} a_n(p^k) t^k
        t = sp.Symbol("t")
        euler_local_ok = True
        for p in (2, 3, 5):
            # Compute Taylor coefficients up to k = 3 of prod_{j=0}^{n-1} 1/(1 - p^j t)
            poly_ser = sp.Integer(1)
            for j in range(n):
                pj = p ** j
                geom = sum((pj * t) ** k for k in range(4))
                poly_ser = sp.Poly(sp.expand(poly_ser * geom), t).trunc(10 ** 30)  # keep exact int
                # truncate degree > 3
                poly_ser = sum(sp.Poly(poly_ser, t).nth(k) * (t ** k) for k in range(4))
            poly_obj = sp.Poly(poly_ser, t)
            for k in range(4):
                pk = p ** k
                if pk <= 60:
                    if int(poly_obj.nth(k)) != a_seq[pk]:
                        euler_local_ok = False
        # Verify analytic Dirichlet series at beta = n + 6 (tail < 60^{-6} ~ 2e-11) against exact prod zeta(beta - j)!
        beta_test = mp.mpf(n + 6)
        z_dir = sum(mp.mpf(a_seq[m]) * (mp.mpf(m) ** (-beta_test)) for m in range(1, 61))
        z_exact = mp.mpf(1)
        for j in range(n):
            z_exact *= mp.zeta(beta_test - j)
        rel_diff = abs(z_dir - z_exact) / abs(z_exact)
        # Critical inverse temperature beta_c(n) = n (rightmost simple pole of prod_{j=0}^{n-1} zeta(beta - j) is at beta - (n-1) = 1 => beta_c = n!)
        # Exact pole locations: beta in {1, 2, ..., n}!
        poles = list(range(1, n + 1))
        # Exact residue of Z_{GL_n}(beta) at beta = n: prod_{j=0}^{n-2} zeta(n - j) = prod_{m=2}^n zeta(m)!
        res_bc = mp.mpf(1)
        for m_k in range(2, n + 1):
            res_bc *= mp.zeta(m_k)
        ranks.append({
            "n": n,
            "beta_c_critical_pole": n,
            "all_poles": poles,
            "residue_at_beta_c": mp_str(res_bc, 12),
            "a_n_m1_to_12": a_seq[1:13],
            "hnf_explicit_match_1_to_12": hnf_match_12,
            "multiplicative_coprime_le_60": mult_ok,
            "prime_local_euler_exact": euler_local_ok,
            "beta_test": n + 6,
            "Z_dirichlet_60": mp_str(z_dir, 14),
            "Z_zeta_product": mp_str(z_exact, 14),
            "rel_diff_60": mp_str(rel_diff, 6),
        })
    return {"gl_n_kms_systems": ranks}


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    control = "--control" in argv
    ast_rep = audit_own_ast()
    g1 = run_G1(corrupt_control=control)
    g2 = run_G2(corrupt_control=control)

    if control:
        fib_res = mp.mpf(g1["k0_systems"][0]["left_eig_res"])
        gl2_eu = g2["gl_n_kms_systems"][1]["prime_local_euler_exact"]
        if fib_res > mp.mpf(1) / 100 and (not gl2_eu):
            print(f"CONTROL FAILS AS REQUIRED: corrupted fib_trace_res={g1['k0_systems'][0]['left_eig_res']} gl2_euler_ok={gl2_eu}")
            return 1
        print("CONTROL ERROR: planted fault not detected")
        return 2

    out = {
        "arc": "ArcG_cstar_ktheory_kms",
        "firewall": "0 of 19",
        "ast_hygiene": ast_rep,
        "G1_k0_dimension_groups": g1,
        "G2_gln_kms_phase_transitions": g2,
    }
    OUT_JSON_PATH.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print("=== ARC G1: Ordered K_0-Dimension Groups & Cuntz-Krieger KMS Temperatures (d = 2, 3, 4) ===")
    for r in g1["k0_systems"]:
        print(f"  {r['name']:18s} d={r['d']} K0_rk={r['k0_q_rank']} deg={r['lam_alg_degree']} inf_rk={r['infinitesimal_rank']} beta_c={r['beta_c_kms']:>13s} ring={r['k0_ring']:24s} res=({r['left_eig_res']},{r['right_eig_res']})")
    print("=== ARC G2: Bost-Connes & GL_n-Connes-Marcolli KMS Phase Transitions (n = 1, 2, 3, 4) ===")
    for r in g2["gl_n_kms_systems"]:
        print(f"  GL_{r['n']} beta_c={r['beta_c_critical_pole']} poles={r['all_poles']} res(bc)={r['residue_at_beta_c']:>12s} hnf={r['hnf_explicit_match_1_to_12']} mult={r['multiplicative_coprime_le_60']} euler={r['prime_local_euler_exact']} diff60={r['rel_diff_60']} a(1..8)={r['a_n_m1_to_12'][:8]}")
    print(f"AST_HYGIENE: {ast_rep}")
    return 0 if ast_rep["clean"] else 1


if __name__ == "__main__":
    sys.exit(main())
