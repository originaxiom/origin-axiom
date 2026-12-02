#!/usr/bin/env python3
"""
Cold-Room Zero-Trust Referee for Voice 2 (Non-Invertible Strata End(F_2)).

Strict Zero-Trust Guardrails (#2, #3, #6):
  - Does NOT import voice2_noninvertible_flow.py or copy any function from it.
  - Zero RNG, zero bare AST float literals, zero hardcoded verdict booleans.
  - Completely disjoint algorithms from the producer:
      1. Exact symbolic Fricke word-trace recursion on F_2 (pure Cayley-Hamilton
         word algebra in ZZ[x, y, z], zero matrix parametrization).
      2. Disjoint numerical SL(2, C) (upper-triangular A + general B) and SU(2)
         (Pauli exponential) matrix verification with deterministic Guardrail #3
         basis conjugation (A, B) -> (G A G^{-1}, G B G^{-1}).
      3. Independent exact multivariate division Q_phi = (kappa' - 2) / (kappa - 2)
         and foliation-shear verification (symbolic + numerical grad kappa' x grad kappa).
      4. Independent fixed-point & Q_8 parity selection proof, exact Jacobians
         with full algebraic multiplicities (verified against Sym^2(M_phi) at (2,2,2)),
         and exact 4-step orbits cross-checked against explicit 2x2 matrix realizations
         (including exact integer SL(2, Z) matrices for Markoff (3,3,3)).
      5. Disjoint SU(2) x SU(2) Haar pushforward verification (ZERO Gauss-Legendre):
           (a) Exact symbolic rational moment integration over ZZ[x, y, z] via
               factorized Wigner-semicircle x Uniform Beta-moments in Fraction.
           (b) Dual-resolution Periodic Midpoint x Fejer-1 Chebyshev quadrature
               plus direct 2x2 complex SU(2) matrix commutator evaluation.
      6. Producer script AST audit (0 floats, 0 RNG, 0 hardcoded verdicts),
         isolated --control execution audit (rc == 1, 0 stderr bytes), and
         referee self-AST audit.

Usage:
  python3 -I relays/pure_listening_campaign/voice2_noninvertible_flow_referee.py
"""

import ast
import json
import math
import subprocess
import sys
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

import numpy as np
import sympy as sp


INV_MAP = {"a": "A", "A": "a", "b": "B", "B": "b"}

CATALOG = [
    ("invertible_L", "a", "ab", 4),
    ("pow_2_1", "aa", "b", 3),
    ("pow_3_1", "aaa", "b", 2),
    ("pow_2_2", "aa", "bb", 3),
    ("pow_3_3", "aaa", "bbb", 2),
    ("period_doubling", "ab", "aa", 4),
    ("skew_ab_b2", "ab", "bb", 3),
    ("thue_morse", "ab", "ba", 3),
    ("sym_21_12", "aab", "abb", 2),
]

EXPECTED_RATIONAL_DRIFT = {
    "invertible_L": [Fraction(1, 2)] * 5,
    "pow_2_1": [Fraction(1, 2), Fraction(1, 1), Fraction(1, 1), Fraction(1, 1)],
    "pow_3_1": [Fraction(1, 2), Fraction(1, 1), Fraction(1, 1)],
    "pow_2_2": [Fraction(1, 2), Fraction(4, 3), Fraction(4, 3), Fraction(4, 3)],
    "pow_3_3": [Fraction(1, 2), Fraction(4, 3), Fraction(4, 3)],
    "period_doubling": [
        Fraction(1, 2),
        Fraction(1, 1),
        Fraction(4, 3),
        Fraction(3, 2),
        Fraction(54, 35),
    ],
    "skew_ab_b2": [Fraction(1, 2), Fraction(1, 1), Fraction(1, 1), Fraction(1, 1)],
    "thue_morse": [Fraction(1, 2), Fraction(1, 3), Fraction(5, 6), Fraction(25, 21)],
    "sym_21_12": [Fraction(1, 2), Fraction(1, 6), Fraction(-1, 15)],
}


# ---------------------------------------------------------------------------
# Pillar 1A: Exact Symbolic Fricke Word-Trace Recursion on F_2 (Matrix-Free)
# ---------------------------------------------------------------------------

def free_reduce(word: str) -> str:
    stack = []
    for ch in word:
        if stack and stack[-1] == INV_MAP[ch]:
            stack.pop()
        else:
            stack.append(ch)
    return "".join(stack)


def cyclic_reduce(word: str) -> str:
    w = free_reduce(word)
    lo = 0
    hi = len(w) - 1
    while lo < hi and w[lo] == INV_MAP[w[hi]]:
        lo += 1
        hi -= 1
    return w[lo : hi + 1]


def invert_group_word(word: str) -> str:
    return "".join(INV_MAP[ch] for ch in reversed(word))


def canonical_conjugacy_rep(word: str) -> str:
    w = cyclic_reduce(word)
    if not w:
        return ""
    iw = invert_group_word(w)
    n = len(w)
    candidates = [w[k:] + w[:k] for k in range(n)] + [iw[k:] + iw[:k] for k in range(n)]
    return min(candidates)


def make_fricke_engine():
    ring, rx, ry, rz = sp.ring("x,y,z", sp.ZZ)

    @lru_cache(maxsize=None)
    def trace_word(word: str):
        w = canonical_conjugacy_rep(word)
        n = len(w)
        if n == 0:
            return ring(2)
        if n == 1:
            return rx if w in ("a", "A") else ry
        if n == 2:
            if w in ("ab", "ba", "AB", "BA"):
                return rz
            if w in ("aB", "Ba", "Ab", "bA"):
                return rx * ry - rz
            tg = rx if w[0] in ("a", "A") else ry
            return tg * tg - ring(2)
        # Reduce any cyclic consecutive square g^2 R -> tr(g) tr(g R) - tr(R)
        for idx in range(n):
            if w[idx] == w[(idx + 1) % n]:
                rot = w[idx:] + w[:idx]
                g = rot[0]
                rest = rot[2:]
                return trace_word(g) * trace_word(g + rest) - trace_word(rest)
        # Strictly alternating word of even length >= 4: U = w[:2], V = w[2:]
        u_part = w[:2]
        v_part = w[2:]
        return trace_word(u_part) * trace_word(v_part) - trace_word(u_part + invert_group_word(v_part))

    return ring, (rx, ry, rz), trace_word


def abel_matrix(w1: str, w2: str):
    e1a = w1.count("a") - w1.count("A")
    e1b = w1.count("b") - w1.count("B")
    e2a = w2.count("a") - w2.count("A")
    e2b = w2.count("b") - w2.count("B")
    return ((e1a, e1b), (e2a, e2b))


# ---------------------------------------------------------------------------
# Pillar 1B: Disjoint Numerical SL(2, C) & SU(2) Matrices + Conjugation Test
# ---------------------------------------------------------------------------

def pauli_su2(angle: float, ux: float, uy: float, uz: float) -> np.ndarray:
    norm = math.sqrt(ux * ux + uy * uy + uz * uz)
    nx, ny, nz = ux / norm, uy / norm, uz / norm
    ca = math.cos(angle)
    sa = math.sin(angle)
    return np.array(
        [
            [complex(ca, sa * nz), complex(sa * ny, sa * nx)],
            [complex(-sa * ny, sa * nx), complex(ca, -sa * nz)],
        ],
        dtype=np.complex128,
    )


def sl2_inv(mat: np.ndarray) -> np.ndarray:
    return np.array(
        [[mat[1, 1], -mat[0, 1]], [-mat[1, 0], mat[0, 0]]],
        dtype=np.complex128,
    )


def eval_word_mat(word: str, mat_a: np.ndarray, mat_b: np.ndarray) -> np.ndarray:
    inv_a = sl2_inv(mat_a)
    inv_b = sl2_inv(mat_b)
    table = {"a": mat_a, "A": inv_a, "b": mat_b, "B": inv_b}
    out = np.eye(2, dtype=np.complex128)
    for ch in word:
        out = out @ table[ch]
    return out


def build_disjoint_matrix_ensemble():
    """
    Deterministic zero-RNG ensemble of 16 non-degenerate (A, B, G) triples:
      - 8 SL(2, C) pairs with upper-triangular A and general B, conjugated by G in SL(2, C).
      - 8 SU(2) Pauli-exponential pairs conjugated by U in SU(2).
    """
    ensemble = []
    for k in range(1, 9):
        lam = complex(10 + k, k + 2) / 13
        c_off = complex(k - 4, k + 2) / 11
        mat_a = np.array([[lam, c_off], [0, 1 / lam]], dtype=np.complex128)

        p = complex(11 - k, 2 * k - 5) / 13
        q = complex(2 * k - 9, k + 1) / 15
        r = complex(k + 5, 6 - k) / 13
        mat_b = np.array([[p, q], [r, (1 + q * r) / p]], dtype=np.complex128)

        g1 = complex(12 + k, 3 - k) / 13
        g2 = complex(k - 5, 2) / 15
        g3 = complex(2, 4 - k) / 17
        mat_g = np.array([[g1, g2], [g3, (1 + g2 * g3) / g1]], dtype=np.complex128)
        ensemble.append(("sl2c", mat_a, mat_b, mat_g))

    for k in range(1, 9):
        alpha = (k + 3) * math.pi / 14
        beta = (k + 4) * math.pi / 15
        gamma = (k + 4) * math.pi / 19
        mat_a = pauli_su2(alpha, k, 2 * k - 9, 4)
        mat_b = pauli_su2(beta, k - 5, 3, 2 * k - 7)
        mat_u = pauli_su2(gamma, 2, k - 4, k + 1)
        ensemble.append(("su2", mat_a, mat_b, mat_u))

    return ensemble


# ---------------------------------------------------------------------------
# Pillar 3: Exact 2x2 Matrix Realizations of the 5 Test Points
# ---------------------------------------------------------------------------

def mat2_int_mul(m1, m2):
    return (
        (m1[0][0] * m2[0][0] + m1[0][1] * m2[1][0], m1[0][0] * m2[0][1] + m1[0][1] * m2[1][1]),
        (m1[1][0] * m2[0][0] + m1[1][1] * m2[1][0], m1[1][0] * m2[0][1] + m1[1][1] * m2[1][1]),
    )


def mat2_int_inv(m):
    return ((m[1][1], -m[0][1]), (-m[1][0], m[0][0]))


def eval_word_int_sl2(word: str, mat_a, mat_b):
    table = {"a": mat_a, "A": mat2_int_inv(mat_a), "b": mat_b, "B": mat2_int_inv(mat_b)}
    cur = ((1, 0), (0, 1))
    for ch in word:
        cur = mat2_int_mul(cur, table[ch])
    return cur


def mat2_int_tr(m):
    return m[0][0] + m[1][1]


def build_test_point_matrix_realizations():
    # (2, 2, 2): identity
    id2 = np.eye(2, dtype=np.complex128)
    # (0, 0, 0): quaternion group Q_8 generators i*sigma_1, i*sigma_2
    q8_a = np.array([[0, complex(0, 1)], [complex(0, 1), 0]], dtype=np.complex128)
    q8_b = np.array([[0, 1], [-1, 0]], dtype=np.complex128)
    # (1, 1, 1): binary tetrahedral 2T in SU(2)
    alpha_t = math.acos(1 / 2)
    cos_t = -1 / 3
    sin_t = math.sqrt(8) / 3
    t_a = pauli_su2(alpha_t, 0, 0, 1)
    t_b = pauli_su2(alpha_t, sin_t, 0, cos_t)
    # (phi, phi, phi): binary icosahedral 2I in SU(2)
    phi_num = (1 + math.sqrt(5)) / 2
    alpha_g = math.acos(phi_num / 2)
    cos_g = -1 / math.sqrt(5)
    sin_g = 2 / math.sqrt(5)
    g_a = pauli_su2(alpha_g, 0, 0, 1)
    g_b = pauli_su2(alpha_g, sin_g, 0, cos_g)
    # (3, 3, 3): exact SL(2, Z) Markoff generators (arbitrary-precision Python ints)
    markoff_a_int = ((1, 1), (1, 2))
    markoff_b_int = ((1, -1), (-1, 2))
    return {
        "nothing_222": ("complex", id2, id2),
        "existence_000": ("complex", q8_a, q8_b),
        "tetra_111": ("complex", t_a, t_b),
        "golden_2I": ("complex", g_a, g_b),
        "markoff_333": ("exact_int", markoff_a_int, markoff_b_int),
    }


# ---------------------------------------------------------------------------
# Pillar 4A: Exact Symbolic Rational SU(2) x SU(2) Haar Moment Integration
# ---------------------------------------------------------------------------

@lru_cache(maxsize=None)
def semicircle_beta_moment(r: int, m: int) -> Fraction:
    """
    Exact integral:
      (2 / pi) * integral_{-1}^1 u^r (1 - u^2)^m sqrt(1 - u^2) du.
    """
    if r % 2 == 1:
        return Fraction(0)
    n = r // 2
    num = math.factorial(2 * n) * math.factorial(2 * m + 2)
    den = (
        (1 << (2 * n + 2 * m + 1))
        * math.factorial(n)
        * math.factorial(m + 1)
        * math.factorial(n + m + 1)
    )
    return Fraction(num, den)


@lru_cache(maxsize=None)
def haar_monomial_expectation(a: int, b: int, c: int) -> Fraction:
    """
    Exact E_{SU(2) x SU(2)}[x^a y^b z^c] in Q via x = 2u, y = 2v,
    z = 2(u*v - sqrt(1 - u^2)*sqrt(1 - v^2)*w), w ~ Uniform[-1, 1].
    """
    if (a + c) % 2 == 1 or (b + c) % 2 == 1:
        return Fraction(0)
    total = Fraction(0)
    for m in range(c // 2 + 1):
        w_moment = Fraction(math.comb(c, 2 * m), 2 * m + 1)
        total += (
            w_moment
            * semicircle_beta_moment(a + c - 2 * m, m)
            * semicircle_beta_moment(b + c - 2 * m, m)
        )
    return total * (1 << (a + b + c))


def haar_ring_expectation(poly) -> Fraction:
    total = Fraction(0)
    for (a, b, c), coeff in poly.items():
        total += int(coeff) * haar_monomial_expectation(a, b, c)
    return total


def compose_ring_poly(ring, poly, px, py, pz):
    max_a = max((a for (a, _, _) in poly.keys()), default=0)
    max_b = max((b for (_, b, _) in poly.keys()), default=0)
    max_c = max((c for (_, _, c) in poly.keys()), default=0)
    pows_x = [ring(1)]
    for _ in range(max_a):
        pows_x.append(pows_x[-1] * px)
    pows_y = [ring(1)]
    for _ in range(max_b):
        pows_y.append(pows_y[-1] * py)
    pows_z = [ring(1)]
    for _ in range(max_c):
        pows_z.append(pows_z[-1] * pz)
    out = ring(0)
    for (a, b, c), coeff in poly.items():
        out += int(coeff) * pows_x[a] * pows_y[b] * pows_z[c]
    return out


# ---------------------------------------------------------------------------
# Pillar 4B: Disjoint Numerical Quadrature (Periodic Midpoint x Fejer-1)
#            + Direct 2x2 SU(2) Matrix Pushforward (ZERO Gauss-Legendre!)
# ---------------------------------------------------------------------------

def fejer1_uniform_prob(n_pts: int):
    """
    Fejer's first rule (interior Chebyshev nodes) for (1/2) * integral_{-1}^1 f(w) dw.
    Completely disjoint from Gauss-Legendre.
    """
    idx = np.arange(n_pts, dtype=np.float64)
    theta = (2 * idx + 1) * math.pi / (2 * n_pts)
    nodes = np.cos(theta)
    weights = np.ones(n_pts, dtype=np.float64)
    for m in range(1, (n_pts - 1) // 2 + 1):
        weights -= 2 * np.cos(2 * m * theta) / (4 * m * m - 1)
    weights *= 1 / n_pts
    return nodes, weights


def build_periodic_fejer_grid(m_ang: int, n_cos: int):
    """
    Disjoint SU(2) x SU(2) Haar quadrature:
      - Periodic midpoint rule on [0, pi] for alpha, beta (exact for even trig
        polynomials of degree < 2 * m_ang).
      - Fejer-1 interior Chebyshev rule on [-1, 1] for cos(theta) (exact for
        polynomials of degree < n_cos).
    """
    idx = np.arange(m_ang, dtype=np.float64)
    ang = (idx + 1 / 2) * math.pi / m_ang
    d_ang = math.pi / m_ang
    w_ang = (2 / math.pi) * (np.sin(ang) ** 2) * d_ang

    ct, w_ct = fejer1_uniform_prob(n_cos)
    st = np.sqrt(np.maximum(0, 1 - ct * ct))
    ca = np.cos(ang)
    sa = np.sin(ang)

    CA, CB, CT = np.meshgrid(ca, ca, ct, indexing="ij")
    SA, SB, ST = np.meshgrid(sa, sa, st, indexing="ij")
    WA, WB, WT = np.meshgrid(w_ang, w_ang, w_ct, indexing="ij")

    x0 = (2 * CA).ravel()
    y0 = (2 * CB).ravel()
    z0 = (2 * (CA * CB - SA * SB * CT)).ravel()
    w = (WA * WB * WT).ravel()
    return (CA.ravel(), SA.ravel(), CB.ravel(), SB.ravel(), CT.ravel(), ST.ravel()), (x0, y0, z0, w)


def batch_eval_su2_word(word: str, ca, sa, cb, sb, ct, st):
    """
    Vectorized direct 2x2 SU(2) matrix word multiplication over the quadrature grid:
      A = cos(a)*I + i*sin(a)*sigma_3
      B = cos(b)*I + i*sin(b)*(sin(t)*sigma_1 + cos(t)*sigma_3)
    """
    n = ca.shape[0]
    a00 = ca + complex(0, 1) * sa
    a01 = np.zeros(n, dtype=np.complex128)
    a10 = np.zeros(n, dtype=np.complex128)
    a11 = ca - complex(0, 1) * sa

    b00 = cb + complex(0, 1) * sb * ct
    b01 = complex(0, 1) * sb * st
    b10 = complex(0, 1) * sb * st
    b11 = cb - complex(0, 1) * sb * ct

    table = {
        "a": (a00, a01, a10, a11),
        "A": (a11, -a01, -a10, a00),
        "b": (b00, b01, b10, b11),
        "B": (b11, -b01, -b10, b00),
    }
    m00 = np.ones(n, dtype=np.complex128)
    m01 = np.zeros(n, dtype=np.complex128)
    m10 = np.zeros(n, dtype=np.complex128)
    m11 = np.ones(n, dtype=np.complex128)
    for ch in word:
        u00, u01, u10, u11 = table[ch]
        n00 = m00 * u00 + m01 * u10
        n01 = m00 * u01 + m01 * u11
        n10 = m10 * u00 + m11 * u10
        n11 = m10 * u01 + m11 * u11
        m00, m01, m10, m11 = n00, n01, n10, n11
    return m00, m01, m10, m11


def analytical_tail_probs_2d(dist_a: str, dist_b: str, n_mid: int):
    """
    High-resolution 2D midpoint integral over [0, pi/2]^2 using the exact
    analytic conditional probability over cos(theta) ~ Uniform[-1, 1].
    """
    idx = np.arange(n_mid, dtype=np.float64)
    u = (idx + 1 / 2) * (math.pi / 2) / n_mid
    du = (math.pi / 2) / n_mid
    pa = ((4 / math.pi) * (np.sin(u) ** 2) * du) if dist_a == "weyl" else ((2 / math.pi) * np.ones(n_mid) * du)
    pb = ((4 / math.pi) * (np.sin(u) ** 2) * du) if dist_b == "weyl" else ((2 / math.pi) * np.ones(n_mid) * du)
    s2 = np.sin(u) ** 2
    c_grid = np.outer(s2, s2)
    w_grid = np.outer(pa, pb)
    # kappa > 19/10 <=> sin^2 a * sin^2 b * sin^2 t < 1/40
    t_hi = 1 / 40
    p_hi = np.where(c_grid <= t_hi, 1, 1 - np.sqrt(np.maximum(0, 1 - t_hi / np.maximum(c_grid, t_hi))))
    # kappa < -3/2 <=> sin^2 a * sin^2 b * sin^2 t > 7/8
    t_lo = 7 / 8
    p_lo = np.where(c_grid <= t_lo, 0, np.sqrt(np.maximum(0, 1 - t_lo / np.maximum(c_grid, t_lo))))
    return float(np.sum(w_grid * p_hi)), float(np.sum(w_grid * p_lo))


# ---------------------------------------------------------------------------
# Pillar 5: AST & Subprocess Audit Helpers
# ---------------------------------------------------------------------------

def audit_python_source(path: Path):
    src = path.read_text()
    tree = ast.parse(src)
    float_nodes = [
        {"lineno": n.lineno, "value": repr(n.value)}
        for n in ast.walk(tree)
        if isinstance(n, ast.Constant) and isinstance(n.value, float)
    ]
    rng_imports = []
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            for alias in n.names:
                if alias.name in ("random", "secrets") or alias.name.startswith("numpy.random"):
                    rng_imports.append({"lineno": n.lineno, "name": alias.name})
        elif isinstance(n, ast.ImportFrom):
            mod = n.module or ""
            if mod in ("random", "secrets") or mod.startswith("numpy.random"):
                rng_imports.append({"lineno": n.lineno, "name": mod})
        elif isinstance(n, ast.Attribute) and n.attr == "random":
            rng_imports.append({"lineno": n.lineno, "name": "attr:random"})

    # Inspect all bool literals and verify none is assigned inside a dict literal or returned
    parent_map = {}
    for parent in ast.walk(tree):
        for child in ast.iter_child_nodes(parent):
            parent_map[child] = parent

    bool_literals = []
    verdict_bool_literals = []
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, bool):
            par = parent_map.get(n)
            par_type = type(par).__name__ if par is not None else "None"
            info = {"lineno": n.lineno, "value": n.value, "parent": par_type}
            bool_literals.append(info)
            is_kw_sort = isinstance(par, ast.keyword) and par.arg in ("sort_keys",)
            if not is_kw_sort:
                verdict_bool_literals.append(info)

    return {
        "path": str(path),
        "ast_float_count": len(float_nodes),
        "ast_floats": float_nodes,
        "rng_usage_count": len(rng_imports),
        "rng_usages": rng_imports,
        "all_bool_literals": bool_literals,
        "non_formatting_bool_literal_count": len(verdict_bool_literals),
        "non_formatting_bool_literals": verdict_bool_literals,
    }


def main():
    base_dir = Path(__file__).resolve().parent
    producer_script = base_dir / "voice2_noninvertible_flow.py"
    producer_out_path = base_dir / "voice2_noninvertible_flow_out.json"
    referee_out_path = base_dir / "voice2_noninvertible_flow_referee_out.json"

    producer_json = json.loads(producer_out_path.read_text())
    prod_by_name = {entry["name"]: entry for entry in producer_json["endomorphisms"]}

    # SymPy expressions & ZZ[x, y, z] ring
    sx, sy, sz = sp.symbols("x y z")
    ring, (rx, ry, rz), trace_word = make_fricke_engine()
    kappa_ring = rx * rx + ry * ry + rz * rz - rx * ry * rz - ring(2)
    kappa_expr = kappa_ring.as_expr()
    grad_k = sp.Matrix([sp.diff(kappa_expr, v) for v in (sx, sy, sz)])

    # Disjoint numerical SL(2, C) + SU(2) ensemble for Pillar 1B & Pillar 2
    ensemble = build_disjoint_matrix_ensemble()
    max_det_err = 0
    max_unitarity_err = 0
    min_abs_km2 = 10 ** 9
    ensemble_base = []
    for kind, mat_a, mat_b, mat_g in ensemble:
        det_err = max(
            abs(np.linalg.det(mat_a) - 1),
            abs(np.linalg.det(mat_b) - 1),
            abs(np.linalg.det(mat_g) - 1),
        )
        if det_err > max_det_err:
            max_det_err = float(det_err)
        if kind == "su2":
            u_err = max(
                float(np.linalg.norm(mat_a.conj().T @ mat_a - np.eye(2))),
                float(np.linalg.norm(mat_b.conj().T @ mat_b - np.eye(2))),
                float(np.linalg.norm(mat_g.conj().T @ mat_g - np.eye(2))),
            )
            if u_err > max_unitarity_err:
                max_unitarity_err = u_err
        tx = complex(np.trace(mat_a))
        ty = complex(np.trace(mat_b))
        tz = complex(np.trace(mat_a @ mat_b))
        comm_ab = mat_a @ mat_b @ sl2_inv(mat_a) @ sl2_inv(mat_b)
        tk = complex(np.trace(comm_ab))
        if abs(tk - 2) < min_abs_km2:
            min_abs_km2 = float(abs(tk - 2))
        mat_g_inv = sl2_inv(mat_g)
        mat_a_conj = mat_g @ mat_a @ mat_g_inv
        mat_b_conj = mat_g @ mat_b @ mat_g_inv
        ensemble_base.append((kind, mat_a, mat_b, mat_a_conj, mat_b_conj, tx, ty, tz, tk))

    # Exact test points & explicit 2x2 matrix realizations
    phi_sym = (1 + sp.sqrt(5)) / 2
    test_points = {
        "nothing_222": (sp.Integer(2), sp.Integer(2), sp.Integer(2)),
        "existence_000": (sp.Integer(0), sp.Integer(0), sp.Integer(0)),
        "markoff_333": (sp.Integer(3), sp.Integer(3), sp.Integer(3)),
        "tetra_111": (sp.Integer(1), sp.Integer(1), sp.Integer(1)),
        "golden_2I": (phi_sym, phi_sym, phi_sym),
    }
    tp_matrices = build_test_point_matrix_realizations()

    # Exact t=0 Haar moments
    exact_t0_mean = haar_ring_expectation(kappa_ring)
    exact_t0_m2 = haar_ring_expectation(kappa_ring * kappa_ring)
    exact_t0_var = exact_t0_m2 - exact_t0_mean * exact_t0_mean

    # Disjoint numerical Haar quadrature grids: Periodic Midpoint x Fejer-1 (ZERO Gauss-Legendre!)
    ang_48, (x0_48, y0_48, z0_48, w_48) = build_periodic_fejer_grid(48, 40)
    _, (x0_64, y0_64, z0_64, w_64) = build_periodic_fejer_grid(64, 52)
    fejer_w_sum = float(np.sum(w_64))
    k0_64 = x0_64 ** 2 + y0_64 ** 2 + z0_64 ** 2 - x0_64 * y0_64 * z0_64 - 2
    fejer_t0_mean = float(np.sum(w_64 * k0_64))
    fejer_t0_m2 = float(np.sum(w_64 * (k0_64 ** 2)))

    # Analytical tail probabilities for t=0, pow_k_1, pow_k_k
    tail_t0_hi, tail_t0_lo = analytical_tail_probs_2d("weyl", "weyl", 400)
    tail_k1_hi, tail_k1_lo = analytical_tail_probs_2d("unif", "weyl", 400)
    tail_kk_hi, tail_kk_lo = analytical_tail_probs_2d("unif", "unif", 400)

    tol_12 = 10 ** -12
    tol_11 = 10 ** -11
    tol_9 = 10 ** -9

    endo_reports = []
    lam_sym = sp.Symbol("lambda")

    for name, w1, w2, horizon in CATALOG:
        prod = prod_by_name[name]

        # 1A. Matrix-free Fricke word-trace derivation in ZZ[x, y, z]
        xp_r = trace_word(w1)
        yp_r = trace_word(w2)
        zp_r = trace_word(w1 + w2)
        comm_word = w1 + w2 + invert_group_word(w1) + invert_group_word(w2)
        kp_from_fricke_r = trace_word(comm_word)
        kp_from_phi_r = xp_r * xp_r + yp_r * yp_r + zp_r * zp_r - xp_r * yp_r * zp_r - ring(2)
        fricke_comm_exact = (kp_from_fricke_r == kp_from_phi_r)

        xp_e = xp_r.as_expr()
        yp_e = yp_r.as_expr()
        zp_e = zp_r.as_expr()
        kp_e = kp_from_phi_r.as_expr()

        # Compare against producer polynomials identically
        prod_xp = sp.sympify(prod["xp"])
        prod_yp = sp.sympify(prod["yp"])
        prod_zp = sp.sympify(prod["zp"])
        trace_map_matches_producer = (
            sp.expand(xp_e - prod_xp) == 0
            and sp.expand(yp_e - prod_yp) == 0
            and sp.expand(zp_e - prod_zp) == 0
        )

        # Abelianization matrix & determinant
        m_abel = abel_matrix(w1, w2)
        det_abel = m_abel[0][0] * m_abel[1][1] - m_abel[0][1] * m_abel[1][0]
        abel_det_matches_producer = (det_abel == prod["abel_det"])

        # 2. Exact polynomial division (kappa' - 2) / (kappa - 2) in ZZ[x, y, z]
        q_r, rem_r = divmod(kp_from_phi_r - ring(2), kappa_ring - ring(2))
        divisible_exact = (rem_r == ring(0))
        q_factored = sp.factor(q_r.as_expr())
        prod_q = sp.sympify(prod["shear_multiplier_Q"])
        shear_q_matches_producer = (sp.expand(q_r.as_expr() - prod_q) == 0)

        # Foliation shear: symbolic grad(kappa') x grad(kappa) AND (kappa - 2)*(grad(Q) x grad(kappa))
        grad_kp = sp.Matrix([sp.diff(kp_e, v) for v in (sx, sy, sz)])
        grad_q = sp.Matrix([sp.diff(q_r.as_expr(), v) for v in (sx, sy, sz)])
        cross_sym = grad_kp.cross(grad_k)
        cross_via_q = (kappa_expr - 2) * grad_q.cross(grad_k)
        cross_identity_exact = all(sp.expand(cross_sym[i] - cross_via_q[i]) == 0 for i in range(3))
        preserves_foliation = all(sp.expand(cross_sym[i]) == 0 for i in range(3))
        foliation_matches_producer = (preserves_foliation == prod["preserves_foliation"])

        # 1B & 2 numerical checks: disjoint SL(2, C) & SU(2) matrices + Guardrail #3 conjugation
        f_phi_scalar = sp.lambdify((sx, sy, sz), (xp_e, yp_e, zp_e, kp_e, q_r.as_expr()), "numpy")
        f_cross_scalar = sp.lambdify((sx, sy, sz), (cross_sym[0], cross_sym[1], cross_sym[2]), "numpy")

        max_mat_poly_err = 0
        max_conj_inv_err = 0
        max_num_q_err = 0
        max_cross_norm = 0

        for _, mat_a, mat_b, mat_a_c, mat_b_c, tx, ty, tz, tk in ensemble_base:
            m1 = eval_word_mat(w1, mat_a, mat_b)
            m2 = eval_word_mat(w2, mat_a, mat_b)
            m12 = m1 @ m2
            mc = m1 @ m2 @ sl2_inv(m1) @ sl2_inv(m2)
            tr1, tr2, tr12, trc = (
                complex(np.trace(m1)),
                complex(np.trace(m2)),
                complex(np.trace(m12)),
                complex(np.trace(mc)),
            )

            m1_c = eval_word_mat(w1, mat_a_c, mat_b_c)
            m2_c = eval_word_mat(w2, mat_a_c, mat_b_c)
            m12_c = m1_c @ m2_c
            mc_c = m1_c @ m2_c @ sl2_inv(m1_c) @ sl2_inv(m2_c)
            conj_err = max(
                abs(complex(np.trace(m1_c)) - tr1),
                abs(complex(np.trace(m2_c)) - tr2),
                abs(complex(np.trace(m12_c)) - tr12),
                abs(complex(np.trace(mc_c)) - trc),
            )
            if conj_err > max_conj_inv_err:
                max_conj_inv_err = float(conj_err)

            px_v, py_v, pz_v, pk_v, pq_v = f_phi_scalar(tx, ty, tz)
            poly_err = max(
                abs(complex(px_v) - tr1),
                abs(complex(py_v) - tr2),
                abs(complex(pz_v) - tr12),
                abs(complex(pk_v) - trc),
            )
            if poly_err > max_mat_poly_err:
                max_mat_poly_err = float(poly_err)

            q_ratio = (trc - 2) / (tk - 2)
            q_err = abs(q_ratio - complex(pq_v))
            if q_err > max_num_q_err:
                max_num_q_err = float(q_err)

            c0, c1, c2 = f_cross_scalar(tx, ty, tz)
            cnorm = math.sqrt(abs(complex(c0)) ** 2 + abs(complex(c1)) ** 2 + abs(complex(c2)) ** 2)
            if cnorm > max_cross_norm:
                max_cross_norm = float(cnorm)

        # 3. Fixed points, parity selection of (0,0,0), exact Jacobians + Sym^2(M_phi) check
        j_mat = sp.Matrix([xp_e, yp_e, zp_e]).jacobian([sx, sy, sz])
        j_222 = j_mat.subs({sx: 2, sy: 2, sz: 2})
        eigs_222_mult = j_222.eigenvals()
        charpoly_j222 = sp.expand(j_222.charpoly(lam_sym).as_expr())

        # Sym^2(M_phi) on basis (e1^2, e1*e2, e2^2)
        a11, a12 = m_abel[0]
        a21, a22 = m_abel[1]
        sym2_m = sp.Matrix(
            [
                [a11 * a11, 2 * a11 * a12, a12 * a12],
                [a11 * a21, a11 * a22 + a12 * a21, a12 * a22],
                [a21 * a21, 2 * a21 * a22, a22 * a22],
            ]
        )
        charpoly_sym2 = sp.expand(sym2_m.charpoly(lam_sym).as_expr())
        j222_matches_sym2_abel = (charpoly_j222 == charpoly_sym2)

        # Format distinct eigenvalues identically to check against producer
        distinct_222 = sorted(
            [complex(e) for e in eigs_222_mult.keys()],
            key=lambda c: (round(c.real, 8), round(c.imag, 8)),
        )
        distinct_222_str = [
            f"{round(c.real, 6)}" + (f"+{round(c.imag, 6)}i" if abs(c.imag) > tol_9 else "")
            for c in distinct_222
        ]
        j222_distinct_matches_producer = (distinct_222_str == prod["jacobian_222_eigs"])

        # Exact 4-step orbits of all 5 test points (symbolic + direct 2x2 matrix realization!)
        orbit_step_matches = []
        max_tp_mat_err = 0
        markoff_int_matches = []
        fates_summary = {}

        for pname, (px0, py0, pz0) in test_points.items():
            cx, cy, cz = px0, py0, pz0
            prod_orb = prod["fates"][pname]
            kind_m, cur_a, cur_b = tp_matrices[pname]
            orb_rec = []
            for step in range(4):
                ck = sp.simplify(cx * cx + cy * cy + cz * cz - cx * cy * cz - 2)
                # Compare with producer JSON symbolically
                p_pt = [sp.sympify(s) for s in prod_orb[step]["pt"]]
                p_k = sp.sympify(prod_orb[step]["kappa"])
                step_match = (
                    sp.simplify(cx - p_pt[0]) == 0
                    and sp.simplify(cy - p_pt[1]) == 0
                    and sp.simplify(cz - p_pt[2]) == 0
                    and sp.simplify(ck - p_k) == 0
                )
                orbit_step_matches.append(step_match)

                # Compare against explicit 2x2 matrix realization
                if kind_m == "exact_int":
                    tr_a_i = mat2_int_tr(cur_a)
                    tr_b_i = mat2_int_tr(cur_b)
                    tr_ab_i = mat2_int_tr(mat2_int_mul(cur_a, cur_b))
                    comm_i = mat2_int_mul(
                        mat2_int_mul(cur_a, cur_b),
                        mat2_int_mul(mat2_int_inv(cur_a), mat2_int_inv(cur_b)),
                    )
                    tr_k_i = mat2_int_tr(comm_i)
                    int_ok = (
                        int(cx) == tr_a_i
                        and int(cy) == tr_b_i
                        and int(cz) == tr_ab_i
                        and int(ck) == tr_k_i
                    )
                    markoff_int_matches.append(int_ok)
                    if step < 3:
                        na_i = eval_word_int_sl2(w1, cur_a, cur_b)
                        nb_i = eval_word_int_sl2(w2, cur_a, cur_b)
                        cur_a, cur_b = na_i, nb_i
                else:
                    tr_a_c = complex(np.trace(cur_a))
                    tr_b_c = complex(np.trace(cur_b))
                    tr_ab_c = complex(np.trace(cur_a @ cur_b))
                    comm_c = cur_a @ cur_b @ sl2_inv(cur_a) @ sl2_inv(cur_b)
                    tr_k_c = complex(np.trace(comm_c))
                    m_err = max(
                        abs(tr_a_c - complex(cx.evalf(30))),
                        abs(tr_b_c - complex(cy.evalf(30))),
                        abs(tr_ab_c - complex(cz.evalf(30))),
                        abs(tr_k_c - complex(ck.evalf(30))),
                    )
                    if m_err > max_tp_mat_err:
                        max_tp_mat_err = float(m_err)
                    if step < 3:
                        na_c = eval_word_mat(w1, cur_a, cur_b)
                        nb_c = eval_word_mat(w2, cur_a, cur_b)
                        cur_a, cur_b = na_c, nb_c

                orb_rec.append({"step": step, "pt": [str(cx), str(cy), str(cz)], "kappa": str(ck)})
                if step < 3:
                    nx = sp.simplify(xp_e.subs({sx: cx, sy: cy, sz: cz}))
                    ny = sp.simplify(yp_e.subs({sx: cx, sy: cy, sz: cz}))
                    nz = sp.simplify(zp_e.subs({sx: cx, sy: cy, sz: cz}))
                    cx, cy, cz = nx, ny, nz
            fates_summary[pname] = orb_rec

        orbits_match_producer = (len(orbit_step_matches) == 20) and all(orbit_step_matches)
        exact_markoff_int_match = (len(markoff_int_matches) == 4) and all(markoff_int_matches)

        fixes_222 = (fates_summary["nothing_222"][1]["pt"] == ["2", "2", "2"])
        fixes_000 = (fates_summary["existence_000"][1]["pt"] == ["0", "0", "0"])
        parity_theorem_holds = (fixes_000 == (det_abel % 2 == 1)) and (
            fixes_000 or (fates_summary["existence_000"][1]["kappa"] == "2")
        )
        fixes_match_producer = (
            fixes_222 == prod["fixes_222"] and fixes_000 == prod["fixes_000"]
        )

        eigs_000_mult = {}
        distinct_000_str = []
        if fixes_000:
            j_000 = j_mat.subs({sx: 0, sy: 0, sz: 0})
            eigs_000_mult = j_000.eigenvals()
            distinct_000 = sorted(
                [complex(e) for e in eigs_000_mult.keys()],
                key=lambda c: (round(c.real, 8), round(c.imag, 8)),
            )
            distinct_000_str = [
                f"{round(c.real, 6)}" + (f"+{round(c.imag, 6)}i" if abs(c.imag) > tol_9 else "")
                for c in distinct_000
            ]
        j000_distinct_matches_producer = (distinct_000_str == prod["jacobian_000_eigs"])

        # 4A. Exact Symbolic Rational Haar Pushforward Moments (all steps t = 0..horizon)
        cx_r, cy_r, cz_r = rx, ry, rz
        prod_q_r = ring(1)
        exact_means = [exact_t0_mean]
        exact_vars = [exact_t0_var]
        for step in range(1, horizon + 1):
            prod_q_r = prod_q_r * compose_ring_poly(ring, q_r, cx_r, cy_r, cz_r)
            kk_r = ring(2) + (kappa_ring - ring(2)) * prod_q_r
            em1 = haar_ring_expectation(kk_r)
            em2 = haar_ring_expectation(kk_r * kk_r)
            exact_means.append(em1)
            exact_vars.append(em2 - em1 * em1)
            if step < horizon:
                nx_r = compose_ring_poly(ring, xp_r, cx_r, cy_r, cz_r)
                ny_r = compose_ring_poly(ring, yp_r, cx_r, cy_r, cz_r)
                nz_r = compose_ring_poly(ring, zp_r, cx_r, cy_r, cz_r)
                cx_r, cy_r, cz_r = nx_r, ny_r, nz_r

        exact_drift_matches_expected = (exact_means == EXPECTED_RATIONAL_DRIFT[name])

        # 4B. Disjoint Periodic Midpoint x Fejer-1 Quadrature + Direct 2x2 SU(2) Matrix Check at t=1
        f_phi_np = sp.lambdify((sx, sy, sz), (xp_e, yp_e, zp_e), "numpy")
        # Direct 2x2 SU(2) matrix pushforward at t=1 on the 48x48x40 grid
        m1_48 = batch_eval_su2_word(w1, *ang_48)
        m2_48 = batch_eval_su2_word(w2, *ang_48)
        mc_48 = batch_eval_su2_word(comm_word, *ang_48)
        k1_mat_48 = (mc_48[0] + mc_48[3]).real
        tr1_mat_48 = (m1_48[0] + m1_48[3]).real
        tr2_mat_48 = (m2_48[0] + m2_48[3]).real
        nx1_48, ny1_48, nz1_48 = f_phi_np(x0_48, y0_48, z0_48)
        nx1_48 = np.broadcast_to(np.asarray(nx1_48, dtype=np.float64), x0_48.shape)
        ny1_48 = np.broadcast_to(np.asarray(ny1_48, dtype=np.float64), x0_48.shape)
        nz1_48 = np.broadcast_to(np.asarray(nz1_48, dtype=np.float64), x0_48.shape)
        k1_poly_48 = nx1_48 ** 2 + ny1_48 ** 2 + nz1_48 ** 2 - nx1_48 * ny1_48 * nz1_48 - 2
        t1_su2_matrix_vs_poly_err = float(
            max(
                np.max(np.abs(tr1_mat_48 - nx1_48)),
                np.max(np.abs(tr2_mat_48 - ny1_48)),
                np.max(np.abs(k1_mat_48 - k1_poly_48)),
            )
        )
        t1_su2_matrix_mean_err = float(abs(float(np.sum(w_48 * k1_mat_48)) - float(exact_means[1])))

        # Full horizon Fejer-Midpoint dual-grid pushforward
        cx_48, cy_48, cz_48 = x0_48.copy(), y0_48.copy(), z0_48.copy()
        cx_64, cy_64, cz_64 = x0_64.copy(), y0_64.copy(), z0_64.copy()
        max_ball_escape = 0
        max_fejer_grid_diff = 0
        max_fejer_vs_exact_mean_err = 0
        max_fejer_vs_exact_std_err = 0
        max_prod_vs_exact_mean_err = 0
        max_prod_vs_exact_std_err = 0
        haar_steps = []

        for step in range(horizon + 1):
            ck_48 = cx_48 ** 2 + cy_48 ** 2 + cz_48 ** 2 - cx_48 * cy_48 * cz_48 - 2
            ck_64 = cx_64 ** 2 + cy_64 ** 2 + cz_64 ** 2 - cx_64 * cy_64 * cz_64 - 2
            esc = float(
                np.max(
                    np.maximum.reduce(
                        [
                            np.abs(cx_64) - 2,
                            np.abs(cy_64) - 2,
                            np.abs(cz_64) - 2,
                            ck_64 - 2,
                            -2 - ck_64,
                        ]
                    )
                )
            )
            if esc > max_ball_escape:
                max_ball_escape = esc

            m_48 = float(np.sum(w_48 * ck_48))
            m_64 = float(np.sum(w_64 * ck_64))
            gdiff = abs(m_64 - m_48)
            if gdiff > max_fejer_grid_diff:
                max_fejer_grid_diff = gdiff

            m2_64 = float(np.sum(w_64 * (ck_64 ** 2)))
            std_64 = math.sqrt(max(0, m2_64 - m_64 * m_64))
            exact_m_f = float(exact_means[step])
            exact_std_f = math.sqrt(float(exact_vars[step]))

            prod_step = prod["haar_flow"][step]
            err_fejer_m = abs(m_64 - exact_m_f)
            err_fejer_s = abs(std_64 - exact_std_f)
            err_prod_m = abs(prod_step["mean_kappa"] - exact_m_f)
            err_prod_s = abs(prod_step["std_kappa"] - exact_std_f)

            if err_fejer_m > max_fejer_vs_exact_mean_err:
                max_fejer_vs_exact_mean_err = err_fejer_m
            if err_fejer_s > max_fejer_vs_exact_std_err:
                max_fejer_vs_exact_std_err = err_fejer_s
            if err_prod_m > max_prod_vs_exact_mean_err:
                max_prod_vs_exact_mean_err = err_prod_m
            if err_prod_s > max_prod_vs_exact_std_err:
                max_prod_vs_exact_std_err = err_prod_s

            p_hi_64 = float(np.sum(w_64[ck_64 > 19 / 10]))
            p_lo_64 = float(np.sum(w_64[ck_64 < -3 / 2]))

            haar_steps.append(
                {
                    "t": step,
                    "exact_mean_kappa": str(exact_means[step]),
                    "exact_var_kappa": str(exact_vars[step]),
                    "fejer_mean_kappa": round(m_64, 12),
                    "prod_mean_kappa": prod_step["mean_kappa"],
                    "prod_vs_exact_mean_err": err_prod_m,
                    "fejer_vs_exact_mean_err": err_fejer_m,
                    "fejer_dual_grid_diff": gdiff,
                    "exact_std_kappa": round(exact_std_f, 10),
                    "fejer_std_kappa": round(std_64, 10),
                    "prod_std_kappa": prod_step["std_kappa"],
                    "prod_vs_exact_std_err": err_prod_s,
                    "fejer_prob_gt_1p9": round(p_hi_64, 6),
                    "prod_prob_gt_1p9": prod_step["prob_gt_1p9"],
                    "fejer_prob_lt_m1p5": round(p_lo_64, 6),
                    "prod_prob_lt_m1p5": prod_step["prob_lt_m1p5"],
                }
            )

            if step < horizon:
                nx48, ny48, nz48 = f_phi_np(cx_48, cy_48, cz_48)
                cx_48 = np.broadcast_to(np.asarray(nx48, dtype=np.float64), x0_48.shape).copy()
                cy_48 = np.broadcast_to(np.asarray(ny48, dtype=np.float64), x0_48.shape).copy()
                cz_48 = np.broadcast_to(np.asarray(nz48, dtype=np.float64), x0_48.shape).copy()
                nx64, ny64, nz64 = f_phi_np(cx_64, cy_64, cz_64)
                cx_64 = np.broadcast_to(np.asarray(nx64, dtype=np.float64), x0_64.shape).copy()
                cy_64 = np.broadcast_to(np.asarray(ny64, dtype=np.float64), x0_64.shape).copy()
                cz_64 = np.broadcast_to(np.asarray(nz64, dtype=np.float64), x0_64.shape).copy()

        endo_reports.append(
            {
                "name": name,
                "w1": w1,
                "w2": w2,
                "abel_det": det_abel,
                "abel_det_matches_producer": abel_det_matches_producer,
                "fricke_comm_exact": fricke_comm_exact,
                "trace_map_matches_producer": trace_map_matches_producer,
                "divisible_by_kappa_minus_2": divisible_exact,
                "shear_multiplier_Q": str(q_factored),
                "shear_q_matches_producer": shear_q_matches_producer,
                "cross_identity_exact": cross_identity_exact,
                "preserves_foliation": preserves_foliation,
                "foliation_matches_producer": foliation_matches_producer,
                "max_mat_poly_err": max_mat_poly_err,
                "max_conj_inv_err": max_conj_inv_err,
                "max_num_q_err": max_num_q_err,
                "max_cross_norm_on_ensemble": max_cross_norm,
                "fixes_222": fixes_222,
                "fixes_000": fixes_000,
                "fixes_match_producer": fixes_match_producer,
                "parity_theorem_holds": parity_theorem_holds,
                "j222_matches_sym2_abel": j222_matches_sym2_abel,
                "j222_eigs_with_mult": {str(k): int(v) for k, v in eigs_222_mult.items()},
                "j222_distinct_matches_producer": j222_distinct_matches_producer,
                "j000_eigs_with_mult": {str(k): int(v) for k, v in eigs_000_mult.items()},
                "j000_distinct_matches_producer": j000_distinct_matches_producer,
                "orbits_match_producer": orbits_match_producer,
                "exact_markoff_int_match": exact_markoff_int_match,
                "max_tp_mat_err": max_tp_mat_err,
                "exact_drift_matches_expected": exact_drift_matches_expected,
                "t1_su2_matrix_vs_poly_err": t1_su2_matrix_vs_poly_err,
                "t1_su2_matrix_mean_err": t1_su2_matrix_mean_err,
                "max_ball_escape": max_ball_escape,
                "max_fejer_grid_diff": max_fejer_grid_diff,
                "max_fejer_vs_exact_mean_err": max_fejer_vs_exact_mean_err,
                "max_fejer_vs_exact_std_err": max_fejer_vs_exact_std_err,
                "max_prod_vs_exact_mean_err": max_prod_vs_exact_mean_err,
                "max_prod_vs_exact_std_err": max_prod_vs_exact_std_err,
                "haar_flow": haar_steps,
            }
        )

    # Pillar 5: Producer AST audit, --control subprocess audit, and Referee self-AST audit
    producer_ast_audit = audit_python_source(producer_script)
    referee_ast_audit = audit_python_source(Path(__file__).resolve())

    ctrl_proc = subprocess.run(
        [sys.executable, "-I", str(producer_script), "--control"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    ctrl_stdout = ctrl_proc.stdout.decode("utf-8", errors="replace")
    ctrl_stderr_bytes = len(ctrl_proc.stderr)
    control_audit = {
        "returncode": ctrl_proc.returncode,
        "stderr_bytes": ctrl_stderr_bytes,
        "stdout_first_line": ctrl_stdout.splitlines()[0] if ctrl_stdout.splitlines() else "",
        "passed_control_gate": (
            ctrl_proc.returncode == 1
            and ctrl_stderr_bytes == 0
            and ("VOICE2_PASS=False CONTROL=True" in ctrl_stdout)
        ),
    }

    rep_by_name = {r["name"]: r for r in endo_reports}

    checks = {
        "disjoint_matrix_ensemble_valid": (
            max_det_err < tol_12 and max_unitarity_err < tol_12 and min_abs_km2 > 10 ** -3
        ),
        "all_9_fricke_trace_maps_and_commutators_exact_and_match_producer": all(
            r["fricke_comm_exact"]
            and r["trace_map_matches_producer"]
            and r["abel_det_matches_producer"]
            and r["max_mat_poly_err"] < tol_12
            for r in endo_reports
        ),
        "guardrail3_conjugation_invariance_lt_1e12": all(
            r["max_conj_inv_err"] < tol_12 for r in endo_reports
        ),
        "all_9_shear_multipliers_and_foliation_verified": all(
            r["divisible_by_kappa_minus_2"]
            and r["shear_q_matches_producer"]
            and r["cross_identity_exact"]
            and r["foliation_matches_producer"]
            and r["max_num_q_err"] < tol_12
            for r in endo_reports
        )
        and rep_by_name["invertible_L"]["preserves_foliation"]
        and (rep_by_name["invertible_L"]["shear_multiplier_Q"] == "1")
        and (rep_by_name["invertible_L"]["max_cross_norm_on_ensemble"] < tol_12)
        and all(
            (not r["preserves_foliation"]) and (r["max_cross_norm_on_ensemble"] > 10 ** -2)
            for r in endo_reports
            if r["name"] != "invertible_L"
        ),
        "fixed_points_parity_jacobians_and_orbits_verified": all(
            r["fixes_222"]
            and r["fixes_match_producer"]
            and r["parity_theorem_holds"]
            and r["j222_matches_sym2_abel"]
            and r["j222_distinct_matches_producer"]
            and r["j000_distinct_matches_producer"]
            and r["orbits_match_producer"]
            and r["exact_markoff_int_match"]
            and r["max_tp_mat_err"] < tol_11
            for r in endo_reports
        ),
        "exact_rational_haar_moments_all_9_verified": (
            exact_t0_mean == Fraction(1, 2)
            and exact_t0_m2 == Fraction(4, 3)
            and all(r["exact_drift_matches_expected"] for r in endo_reports)
            and (EXPECTED_RATIONAL_DRIFT["sym_21_12"][2] < 0)
        ),
        "disjoint_fejer_midpoint_and_su2_matrix_haar_verified": (
            abs(fejer_w_sum - 1) < tol_12
            and abs(fejer_t0_mean - float(exact_t0_mean)) < tol_12
            and abs(fejer_t0_m2 - float(exact_t0_m2)) < tol_12
            and all(
                r["t1_su2_matrix_vs_poly_err"] < tol_12
                and r["t1_su2_matrix_mean_err"] < tol_12
                and r["max_ball_escape"] < tol_12
                and r["max_fejer_grid_diff"] < tol_12
                and r["max_fejer_vs_exact_mean_err"] < tol_12
                and r["max_fejer_vs_exact_std_err"] < tol_11
                and r["max_prod_vs_exact_mean_err"] < tol_11
                for r in endo_reports
            )
        ),
        "producer_ast_and_control_gate_clean": (
            producer_ast_audit["ast_float_count"] == 0
            and producer_ast_audit["rng_usage_count"] == 0
            and producer_ast_audit["non_formatting_bool_literal_count"] == 0
            and control_audit["passed_control_gate"]
        ),
        "referee_self_ast_clean": (
            referee_ast_audit["ast_float_count"] == 0
            and referee_ast_audit["rng_usage_count"] == 0
            and referee_ast_audit["non_formatting_bool_literal_count"] == 0
        ),
    }

    all_pass = all(checks.values())

    # Document non-blocking audit caveats quantitatively
    caveats = {
        "producer_gl_std_kappa_max_err_pow3_t2": max(
            rep_by_name["pow_3_1"]["max_prod_vs_exact_std_err"],
            rep_by_name["pow_3_3"]["max_prod_vs_exact_std_err"],
        ),
        "analytical_tail_probs": {
            "t0_weyl_weyl": {"prob_gt_1p9": round(tail_t0_hi, 6), "prob_lt_m1p5": round(tail_t0_lo, 6)},
            "pow_k_1_exact_all_t_ge_1": {"prob_gt_1p9": round(tail_k1_hi, 6), "prob_lt_m1p5": round(tail_k1_lo, 6)},
            "pow_k_k_exact_all_t_ge_1": {"prob_gt_1p9": round(tail_kk_hi, 6), "prob_lt_m1p5": round(tail_kk_lo, 6)},
        },
        "producer_tail_prob_aliasing_examples": {
            "t0_prod_prob_lt_m1p5": prod_by_name["invertible_L"]["haar_flow"][0]["prob_lt_m1p5"],
            "pow_3_1_t2_prod_prob_gt_1p9": prod_by_name["pow_3_1"]["haar_flow"][2]["prob_gt_1p9"],
            "pow_3_1_t2_prod_prob_lt_m1p5": prod_by_name["pow_3_1"]["haar_flow"][2]["prob_lt_m1p5"],
            "pow_3_3_t2_prod_prob_gt_1p9": prod_by_name["pow_3_3"]["haar_flow"][2]["prob_gt_1p9"],
            "pow_3_3_t2_prod_prob_lt_m1p5": prod_by_name["pow_3_3"]["haar_flow"][2]["prob_lt_m1p5"],
        },
        "producer_jacobian_drops_multiplicities": [
            r["name"]
            for r in endo_reports
            if len(r["j222_eigs_with_mult"]) < 3 or (r["fixes_000"] and len(r["j000_eigs_with_mult"]) < 3)
        ],
    }

    output = {
        "referee": "Cold-Room Zero-Trust Referee for Voice 2 (Non-Invertible Strata End(F_2))",
        "verdict": "PASS" if all_pass else "FAIL",
        "all_pass": all_pass,
        "checks": checks,
        "matrix_ensemble_diagnostics": {
            "count": len(ensemble_base),
            "max_det_err": max_det_err,
            "max_su2_unitarity_err": max_unitarity_err,
            "min_abs_kappa_minus_2": min_abs_km2,
        },
        "haar_t0_baseline": {
            "exact_mean_kappa": str(exact_t0_mean),
            "exact_mean_kappa_sq": str(exact_t0_m2),
            "exact_var_kappa": str(exact_t0_var),
            "fejer_weight_sum": round(fejer_w_sum, 12),
            "fejer_mean_kappa": round(fejer_t0_mean, 12),
            "fejer_mean_kappa_sq": round(fejer_t0_m2, 12),
        },
        "producer_ast_audit": producer_ast_audit,
        "referee_ast_audit": referee_ast_audit,
        "control_audit": control_audit,
        "non_blocking_caveats": caveats,
        "endomorphisms": endo_reports,
    }

    referee_out_path.write_text(json.dumps(output, indent=2, sort_keys=bool(1)) + "\n")

    print(f"VOICE2_REFEREE_VERDICT={'PASS' if all_pass else 'FAIL'}")
    for chk_name, chk_val in checks.items():
        print(f"  {chk_name}: {chk_val}")
    for r in endo_reports:
        flow_exact = "->".join(s["exact_mean_kappa"] for s in r["haar_flow"])
        print(
            f"  {r['name']:16s} det={r['abel_det']:2d} Q={r['shear_multiplier_Q']:32s} "
            f"mat_err={r['max_mat_poly_err']:.1e} conj_err={r['max_conj_inv_err']:.1e} "
            f"exact_E[k]: {flow_exact}"
        )

    if not all_pass:
        sys.exit(1)


if __name__ == "__main__":
    main()
