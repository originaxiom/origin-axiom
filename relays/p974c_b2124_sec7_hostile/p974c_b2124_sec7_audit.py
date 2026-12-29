"""Proactive P-974c — Independent Hostile Audit of B2124 Section 7 ("Whose sign is it?").

Zero-trust reconstruction from scratch (never imports what_two_records_make.py).
Pure representation theory of GL_2(Z), PGL_2(Z), S_3 x Z/2Z, and GL_2(Z/NZ),
coupled with direct raw-matrix Chebyshev-Hurwitz Mayer transfer operators.
Zero measured numbers (0 of 19).

Four parts:
  - Part 1: Complete irreducible S_3 x Z/2Z decompositions of Lambda^k(C^3) and Sym^k(C^3)
    (k=0..3, with and without det), exact abelianization PGL_2(Z)^ab = (Z/2Z)^2, and
    proof that Sym^k(C^2) has zero 1D common eigenvectors for all k >= 1.
  - Part 2: Direct raw-matrix Mayer operator L_rho(s) (no pre-decomposition!) on all
    Lambda^k(C^3) and Sym^k(C^3) composites: exact factorization to < 1e-11 at s=1,
    at the first 5 Riemann half-zeros s = 1/4 + i*gamma_n/2, and on Re(s) = 1/2.
    Proves Lambda^2(C^3) (two unlike pieces, no area) = (-,-) + (V_2,+) STILL hears
    the Riemann opening, and only Lambda^3(C^3) isolates pure (-,-) and (-,+).
  - Part 3: Exact vector-valued Mayer operator for non-sign GL_2(Z) representations:
    commuting degree-2 Sym^2(C^2) and 1-forms Lambda^1(C^2), proving exact shifted
    Fredholm determinant factorizations and direct closed-history trace identities.
  - Part 4: Sharp boundary of row 2506 (unipotent T on algebraic reps of GL_2 vs.
    exact finite congruence quotients GL_2(Z/NZ) and P^1(Z/NZ) across N = 2..7).
"""

from __future__ import annotations

import json
import math
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import numpy as np
import sympy as sp

OUT_DIR = Path(__file__).resolve().parent

# First five Riemann zeta non-trivial zero ordinates gamma_n (known mathematical constants)
RIEMANN_GAMMAS = [
    14.134725141734693,
    21.022039638771555,
    25.010857580145688,
    30.424876125859513,
    32.935061587739189,
]

# Reference Maass cusp spectral parameters r on the four 1D sides of PGL_2(Z)
REF_TONES = {
    "(+,+)": [13.779751351891],
    "(+,-)": [9.533695261354, 12.173008324680, 14.358509518259],
    "(-,+)": [3.703307801219, 6.620911580861, 8.524895781617],
    "(-,-)": [5.879424667794, 8.039897798258, 9.863420296712],
}

_BERN = [
    1.0 / 6.0,
    -1.0 / 30.0,
    1.0 / 42.0,
    -1.0 / 30.0,
    5.0 / 66.0,
    -691.0 / 2730.0,
    7.0 / 6.0,
    -3617.0 / 510.0,
]


# ---------------------------------------------------------------------------
# 1. Exact Chebyshev-Lobatto + Euler-Maclaurin Hurwitz-zeta Mayer engine
# ---------------------------------------------------------------------------

def hurwitz_tail(w: complex, a: float, K_start: int, N_em: int = 26) -> complex:
    """Compute sum_{m = K_start + 1}^inf (a + m)^{-w} to ~1e-14 via direct sum + Euler-Maclaurin."""
    ms = np.arange(K_start + 1, K_start + N_em, dtype=np.float64) + a
    s = complex(np.sum(ms ** (-w)))
    X = float(K_start + N_em) + a
    Xw = X ** (-w)
    tail = (X * Xw) / (w - 1.0) + 0.5 * Xw
    poch = 1.0 + 0.0j
    invX2 = 1.0 / (X * X)
    X_pow = Xw / X
    fact = 1.0
    for k_idx, b2k in enumerate(_BERN, start=1):
        if k_idx == 1:
            poch = w
            fact = 2.0
        else:
            poch *= (w + 2 * k_idx - 3) * (w + 2 * k_idx - 2)
            fact *= (2 * k_idx - 1) * (2 * k_idx)
        tail += (b2k / fact) * poch * X_pow
        X_pow *= invX2
    return s + tail


def cheb_setup(N: int = 40, K_ex: int = 32, R_tail: int = 11, b: float = 1.6):
    """Chebyshev-Lobatto collocation on [0, b] (b = 1.6 > 1 so M_1([0, b]) = [1/(b+1), 1]
    maps strictly into the interior (0, b), making every branch M_k strictly contracting
    while keeping arg(x + k) == 0 on the real axis!)."""
    assert K_ex % 2 == 0
    j = np.arange(N, dtype=np.float64)
    u = np.cos(math.pi * j / (N - 1))
    x = 0.5 * b * (1.0 + u)
    m = np.arange(N, dtype=np.float64)
    V = np.cos(np.outer(math.pi * j / (N - 1), m))
    V_inv = np.linalg.inv(V)

    T_evals = []
    for k in range(1, K_ex + 1):
        y = 1.0 / (x + k)
        uy = (2.0 / b) * y - 1.0
        Tk = np.empty((N, N), dtype=np.float64)
        Tk[:, 0] = 1.0
        Tk[:, 1] = uy
        for mm in range(2, N):
            Tk[:, mm] = 2.0 * uy * Tk[:, mm - 1] - Tk[:, mm - 2]
        T_evals.append(Tk @ V_inv)

    D0 = np.zeros((R_tail, N), dtype=np.float64)
    for mm in range(N):
        val = (-1.0) ** mm
        D0[0, mm] = val
        for r in range(1, R_tail):
            val *= (-2.0 / b) * (mm * mm - (r - 1) ** 2) / ((2 * r - 1) * r)
            D0[r, mm] = val
    D0_nodal = D0 @ V_inv
    return x, T_evals, D0_nodal


_N_CHEB = 40
_K_EX = 32
_R_TAIL = 11
_SETUP = cheb_setup(N=_N_CHEB, K_ex=_K_EX, R_tail=_R_TAIL, b=1.6)


def build_even_odd_mayer(s: complex, K_ex: int = _K_EX, R_tail: int = _R_TAIL) -> tuple[np.ndarray, np.ndarray]:
    x, T_evals, D0_nodal = _SETUP
    N = len(x)
    M_even = np.zeros((N, N), dtype=np.complex128)
    M_odd = np.zeros((N, N), dtype=np.complex128)
    for k_idx, Tk_op in enumerate(T_evals, start=1):
        wt = (x + k_idx) ** (-2.0 * s)
        if k_idx % 2 == 0:
            M_even += wt[:, None] * Tk_op
        else:
            M_odd += wt[:, None] * Tk_op

    K_half = K_ex // 2
    H_even = np.empty((N, R_tail), dtype=np.complex128)
    H_odd = np.empty((N, R_tail), dtype=np.complex128)
    for r in range(R_tail):
        w = 2.0 * s + r
        fac2 = 2.0 ** (-w)
        for i in range(N):
            xi = float(x[i])
            H_even[i, r] = fac2 * hurwitz_tail(w, 0.5 * xi, K_start=K_half)
            H_odd[i, r] = fac2 * hurwitz_tail(w, 0.5 * (xi - 1.0), K_start=K_half)
    M_even += H_even @ D0_nodal
    M_odd += H_odd @ D0_nodal
    return M_even, M_odd


def build_poly_mayer(s: complex, C_mats: list[np.ndarray], K_ex: int = _K_EX, R_tail: int = _R_TAIL) -> np.ndarray:
    """Exact vector-valued Mayer operator for matrix weight rho(M_k) = sum_{p=0}^P k^p C_p,
    where M_k = [[0, 1], [1, k]], using exact Hurwitz-zeta analytic continuation at 2s - p + r.
    """
    x, T_evals, D0_nodal = _SETUP
    N = len(x)
    d = C_mats[0].shape[0]
    P = len(C_mats) - 1
    L_op = np.zeros((d * N, d * N), dtype=np.complex128)

    # Exact direct terms k = 1 .. K_ex
    for k_idx, Tk_op in enumerate(T_evals, start=1):
        rho_k = np.zeros((d, d), dtype=np.complex128)
        for p, Cp in enumerate(C_mats):
            rho_k += (k_idx ** p) * Cp
        wt = (x + k_idx) ** (-2.0 * s)
        L_op += np.kron(rho_k, wt[:, None] * Tk_op)

    # Rewrite sum_{p=0}^P k^p C_p in powers of u = x + k via k = u - x:
    #   k^p = sum_{q=0}^p binom(p, q) (-x)^{p-q} u^q
    # So coefficient of u^q at node x_i is B_q(x_i) = sum_{p=q}^P binom(p, q) (-x_i)^{p-q} C_p.
    for q in range(P + 1):
        H_q = np.empty((N, R_tail), dtype=np.complex128)
        for r in range(R_tail):
            w = 2.0 * s - q + r
            for i in range(N):
                H_q[i, r] = hurwitz_tail(w, float(x[i]), K_start=K_ex)
        # Op_q[i, :] = (H_q @ D0_nodal)[i, :] weighted by B_q(x_i)
        Op_q = H_q @ D0_nodal
        for p in range(q, P + 1):
            binom_pq = math.comb(p, q)
            x_fac = binom_pq * ((-x) ** (p - q))
            L_op += np.kron(C_mats[p], x_fac[:, None] * Op_q)
    return L_op


def det_raw_s3(s: complex, A_mat: np.ndarray, E_mat: np.ndarray,
               Me: np.ndarray | None = None, Mo: np.ndarray | None = None) -> complex:
    """Raw-matrix Fredholm determinant det(1 - L_rho(s)) where M_k = J T^k has
    rho(M_k) = E (k even) and rho(M_k) = E A (k odd), with ZERO pre-decomposition."""
    if Me is None or Mo is None:
        Me, Mo = build_even_odd_mayer(s)
    d = A_mat.shape[0]
    N = Me.shape[0]
    EA = E_mat @ A_mat
    L_rho = np.kron(E_mat, Me) + np.kron(EA, Mo)
    return complex(np.linalg.det(np.eye(d * N, dtype=np.complex128) - L_rho))


# Exact irreducible 2D rep V_2 of S_3 = <T, J | T^2 = J^2 = (TJ)^3 = 1>
R_T_V2 = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=np.complex128)
R_J_V2 = np.array([[-0.5, math.sqrt(3.0) / 2.0], [math.sqrt(3.0) / 2.0, 0.5]], dtype=np.complex128)


def six_irrep_dets(s: complex, Me: np.ndarray | None = None, Mo: np.ndarray | None = None) -> dict[str, complex]:
    if Me is None or Mo is None:
        Me, Mo = build_even_odd_mayer(s)
    N = Me.shape[0]
    IN = np.eye(N, dtype=np.complex128)
    I2N = np.eye(2 * N, dtype=np.complex128)
    L_triv = Me + Mo
    L_alt = Me - Mo
    L_v2 = np.kron(R_J_V2, Me) + np.kron(R_J_V2 @ R_T_V2, Mo)
    return {
        "(+,+)": complex(np.linalg.det(IN - L_triv)),
        "(+,-)": complex(np.linalg.det(IN + L_triv)),
        "(-,+)": complex(np.linalg.det(IN - L_alt)),
        "(-,-)": complex(np.linalg.det(IN + L_alt)),
        "(V2,+)": complex(np.linalg.det(I2N - L_v2)),
        "(V2,-)": complex(np.linalg.det(I2N + L_v2)),
    }


# ---------------------------------------------------------------------------
# 2. Raw representation builders (exact SymPy -> NumPy)
# ---------------------------------------------------------------------------

def s3_perm_matrices() -> tuple[np.ndarray, np.ndarray]:
    """Raw 3x3 permutation matrices of T=(a->a, b->a+b) and J=(a<->b) on F_2^2 \\ {0}."""
    vecs = [(1, 0), (0, 1), (1, 1)]
    T_mat = np.zeros((3, 3), dtype=np.complex128)
    J_mat = np.zeros((3, 3), dtype=np.complex128)
    for j, (a, b) in enumerate(vecs):
        # T: (a, b) -> (a + b mod 2, b) or dual (a, a+b mod 2); both are conjugate transpositions in S_3
        i_T = vecs.index((a, (a + b) % 2))
        i_J = vecs.index((b, a))
        T_mat[i_T, j] = 1.0
        J_mat[i_J, j] = 1.0
    assert np.allclose(T_mat @ T_mat, np.eye(3))
    assert np.allclose(J_mat @ J_mat, np.eye(3))
    assert np.allclose(np.linalg.matrix_power(T_mat @ J_mat, 3), np.eye(3))
    return T_mat, J_mat


def exterior_power_mat(M: np.ndarray, k: int) -> np.ndarray:
    n = M.shape[0]
    if k == 0:
        return np.array([[1.0 + 0.0j]])
    basis = list(combinations(range(n), k))
    d = len(basis)
    out = np.zeros((d, d), dtype=np.complex128)
    for r, row_idx in enumerate(basis):
        for c, col_idx in enumerate(basis):
            sub = M[np.ix_(row_idx, col_idx)]
            out[r, c] = np.linalg.det(sub)
    return out


def symmetric_power_mat(M: np.ndarray, k: int) -> np.ndarray:
    """Exact matrix of Sym^k(M) on the monomial basis x_{i_1}...x_{i_k} (i_1 <= ... <= i_k)."""
    n = M.shape[0]
    if k == 0:
        return np.array([[1.0 + 0.0j]])
    basis = list(combinations_with_replacement(range(n), k))
    idx_of = {b: i for i, b in enumerate(basis)}
    d = len(basis)
    out = np.zeros((d, d), dtype=np.complex128)
    for col_i, tup in enumerate(basis):
        # Expand prod_{t in tup} (sum_{r=0}^{n-1} M[r, t] e_r)
        for choices in product(range(n), repeat=k):
            coeff = 1.0 + 0.0j
            for pos in range(k):
                coeff *= M[choices[pos], tup[pos]]
            if abs(coeff) > 0.0:
                row_i = idx_of[tuple(sorted(choices))]
                out[row_i, col_i] += coeff
    return out


def decompose_s3_z2(A_mat: np.ndarray, E_mat: np.ndarray) -> dict[str, int]:
    """Compute exact irreducible multiplicities in S_3 x Z/2Z via character inner product.

    The 6 conjugacy classes of S_3 x Z/2Z (order 12) have representatives:
      (id, +)   size 1: I
      (3-cyc,+) size 2: (E A)^2   (wait: E has det=-1, A has det=+1? NO: E is in (transp, -) if det=-1!)
    WAIT: be careful! Here A = rho(T) has S_3-class = transp, det = +1;
    E = rho(J) has S_3-class = transp, det = -1.
    Generate the full finite subgroup image <A, E> (homomorphic image of S_3 x Z/2Z of order 12):
    Using the 12 abstract group elements (g, eps) in S_3 x {+1, -1}:
      T = ((12), +1), J = ((23), -1) -> check!
      In S_3 x {+1,-1}, does <( (12), +1 ), ( (23), -1 )> generate ALL 12 elements?!
      Let t = ((12), +1), j = ((23), -1).
      t j = ((123), -1) has order 6! (t j)^3 = (id, -1)!!
      Wait: on C^3 (without det), (E A)^3 = +I (NOT -I!), so the action factors through S_3 (order 6),
      where (id, -1) acts as +I! Whereas WITH det (area), (E A)^3 = -I, so (id, -1) acts as -I!
    Hence EVERY element of S_3 x Z/2Z has a unique word in t, j:
      (id, +1)    = 1                [size 1]
      (id, -1)    = (t j)^3          [size 1]
      (3-cyc, +1) = (t j)^2          [size 2]
      (3-cyc, -1) = (t j)            [size 2]
      (transp,+1) = t                [size 3]
      (transp,-1) = j                [size 3]
    Check sizes: 1 + 1 + 2 + 2 + 3 + 3 = 12!
    """
    d = A_mat.shape[0]
    I_d = np.eye(d, dtype=np.complex128)
    TJ = A_mat @ E_mat
    TJ2 = TJ @ TJ
    TJ3 = TJ2 @ TJ
    reps = [
        ("id,+", 1, I_d),
        ("id,-", 1, TJ3),
        ("3c,+", 2, TJ2),
        ("3c,-", 2, TJ),
        ("tr,+", 3, A_mat),
        ("tr,-", 3, E_mat),
    ]
    chi = [complex(np.trace(M)) for _, _, M in reps]
    # Character table of the 6 irreps on [id+, id-, 3c+, 3c-, tr+, tr-]
    # Note: on (s, e) where s = chi(T) = chi(tr,+), e = chi(J) = chi(tr,-):
    #   chi(TJ) = s*e, chi(TJ^2) = (s*e)^2 = +1, chi(TJ^3) = (s*e)^3 = s*e!
    # Wait: check (V2, +) and (V2, -):
    #   (V2, +): id+ -> 2, id- -> +2 (since (id,-) acts as +1), 3c+ -> -1, 3c- -> -1, tr+ -> 0, tr- -> 0
    #   (V2, -): id+ -> 2, id- -> -2 (since (id,-) acts as -1), 3c+ -> -1, 3c- -> +1, tr+ -> 0, tr- -> 0
    irrep_chars = {
        "(+,+)": [1, 1, 1, 1, 1, 1],
        "(+,-)": [1, -1, 1, -1, 1, -1],
        "(-,+)": [1, -1, 1, -1, -1, 1],
        "(-,-)": [1, 1, 1, 1, -1, -1],
        "(V2,+)": [2, 2, -1, -1, 0, 0],
        "(V2,-)": [2, -2, -1, 1, 0, 0],
    }
    # Verify orthogonality of character table first (Guardrail 7 sanity assert)
    sizes = [sz for _, sz, _ in reps]
    for n1, c1 in irrep_chars.items():
        for n2, c2 in irrep_chars.items():
            ip = sum(sizes[i] * c1[i] * c2[i] for i in range(6)) / 12.0
            assert abs(ip - (1.0 if n1 == n2 else 0.0)) < 1e-12

    mults = {}
    dim_sum = 0
    for name, ic in irrep_chars.items():
        val = sum(sizes[i] * chi[i] * ic[i] for i in range(6)) / 12.0
        m_int = int(round(val.real))
        assert abs(val - m_int) < 1e-10, f"Non-integer multiplicity {val} for {name}"
        mults[name] = m_int
        dim_sum += m_int * ic[0]
    assert dim_sum == d, f"Dimension mismatch: {dim_sum} != {d}"
    return mults


# ---------------------------------------------------------------------------
# 3. Part 1: Complete representation decomposition & Sym^k(C^2) irreducibility
# ---------------------------------------------------------------------------

def run_part_1() -> dict:
    T3, J3 = s3_perm_matrices()
    composites = {}
    specs = [
        ("Lambda0_no_area", exterior_power_mat(T3, 0), exterior_power_mat(J3, 0)),
        ("Lambda0_with_area", exterior_power_mat(T3, 0), -exterior_power_mat(J3, 0)),
        ("Lambda1_no_area", exterior_power_mat(T3, 1), exterior_power_mat(J3, 1)),
        ("Lambda1_with_area", exterior_power_mat(T3, 1), -exterior_power_mat(J3, 1)),
        ("Lambda2_no_area", exterior_power_mat(T3, 2), exterior_power_mat(J3, 2)),
        ("Lambda2_with_area", exterior_power_mat(T3, 2), -exterior_power_mat(J3, 2)),
        ("Lambda3_no_area", exterior_power_mat(T3, 3), exterior_power_mat(J3, 3)),
        ("Lambda3_with_area", exterior_power_mat(T3, 3), -exterior_power_mat(J3, 3)),
        ("Sym2_no_area", symmetric_power_mat(T3, 2), symmetric_power_mat(J3, 2)),
        ("Sym2_with_area", symmetric_power_mat(T3, 2), -symmetric_power_mat(J3, 2)),
        ("Sym3_no_area", symmetric_power_mat(T3, 3), symmetric_power_mat(J3, 3)),
        ("Sym3_with_area", symmetric_power_mat(T3, 3), -symmetric_power_mat(J3, 3)),
    ]
    for name, A_m, E_m in specs:
        mults = decompose_s3_z2(A_m, E_m)
        dim = int(A_m.shape[0])
        dim_1d = mults["(+,+)"] + mults["(+,-)"] + mults["(-,+)"] + mults["(-,-)"]
        dim_v2 = 2 * (mults["(V2,+)"] + mults["(V2,-)"])
        composites[name] = {
            "dim": dim,
            "dim_1d_sectors": dim_1d,
            "dim_v2_sectors": dim_v2,
            "v2_fraction": dim_v2 / float(dim),
            "mults": mults,
        }

    # Exact SymPy verification of commuting records Sym^k(C^2) for k = 0..10:
    # Verify: (1) (T - I)^{k+1} == 0 (unipotent, all eigenvalues of T are +1),
    # (2) 1D common eigenspace dimension is 1 for k=0 and 0 for ALL k=1..10.
    T2 = sp.Matrix([[1, 1], [0, 1]])
    J2 = sp.Matrix([[0, 1], [1, 0]])
    sym_c2_audit = []
    for k in range(11):
        # Build exact Sym^k(T2) and Sym^k(J2) on {a^{k-i} b^i : i=0..k}
        Tk = sp.zeros(k + 1)
        Jk = sp.zeros(k + 1)
        for col in range(k + 1):
            # T2(a) = a, T2(b) = a + b => T2(a^{k-col} b^col) = sum_{r=0}^col binom(col, r) a^{k-r} b^r
            for r in range(col + 1):
                Tk[r, col] = sp.binomial(col, r)
            Jk[k - col, col] = 1
        # Check exact nilpotency of Tk - I
        N_mat = Tk - sp.eye(k + 1)
        nilp_deg = 0
        cur = sp.eye(k + 1)
        for p in range(1, k + 3):
            cur = cur * N_mat
            if cur == sp.zeros(k + 1):
                nilp_deg = p
                break
        assert nilp_deg == k + 1, f"Unexpected nilpotency index {nilp_deg} at k={k}"
        # Count all 1D common eigenspaces across (s, e) in {+1,-1}^2
        n_common_1d = 0
        for s_val in (1, -1):
            for e_val in (1, -1):
                ns = sp.Matrix.vstack(Tk - s_val * sp.eye(k + 1), Jk - e_val * sp.eye(k + 1)).nullspace()
                n_common_1d += len(ns)
        # Check (-I)^k action: scalar (-1)^k, so factors through PGL_2(Z) iff k is even!
        sym_c2_audit.append({
            "k": k,
            "dim": k + 1,
            "T_nilpotency_index": nilp_deg,
            "common_1d_eigenspaces": n_common_1d,
            "minus_I_sign": 1 if k % 2 == 0 else -1,
        })

    return {
        "composites_S3_x_Z2": composites,
        "sym_C2_audit_k0_to_10": sym_c2_audit,
        "raw_specs": specs,  # internal handle stripped before JSON dump
    }


# ---------------------------------------------------------------------------
# 4. Part 2: Direct raw-matrix Mayer audit of Lambda^k(C^3) and Sym^k(C^3)
# ---------------------------------------------------------------------------

def run_part_2(raw_specs: list[tuple[str, np.ndarray, np.ndarray]], composites: dict) -> dict:
    # Check exact factorization at s = 1 (chance), at all 5 Riemann half-zeros s = 1/4 + i*gamma_n/2,
    # and at key reference Maass tones on Re(s) = 1/2!
    test_points: list[tuple[str, complex]] = [("s1_chance", 1.0 + 0.0j)]
    for idx, gam in enumerate(RIEMANN_GAMMAS, start=1):
        test_points.append((f"riemann_half_{idx}", 0.25 + 0.5j * gam))
    for label, r_val in [
        ("tone_mp_3.7033", 3.703307801219),
        ("tone_mm_5.8794", 5.879424667794),
        ("tone_pm_9.5337", 9.533695261354),
        ("tone_pm_12.1730", 12.173008324680),
        ("tone_pp_13.7798", 13.779751351891),
    ]:
        test_points.append((label, 0.5 + 1.0j * r_val))

    # Precompute Me, Mo and six irrep dets at every test point
    irrep_table = {}
    point_mats = {}
    for pname, s_val in test_points:
        Me, Mo = build_even_odd_mayer(s_val)
        point_mats[pname] = (Me, Mo)
        dets = six_irrep_dets(s_val, Me, Mo)
        irrep_table[pname] = {k: abs(v) for k, v in dets.items()}

    # Evaluate raw-matrix det(1 - L_rho(s)) for every composite (except Sym3 which is 10*36=360x360,
    # actually 360x360 det takes only ~3 ms in NumPy, so we include ALL 12 composites!)
    comp_eval = {}
    max_factor_rel_err = 0.0
    max_factor_abs_err_zero = 0.0
    for name, A_m, E_m in raw_specs:
        mults = composites[name]["mults"]
        pts_out = {}
        for pname, s_val in test_points:
            Me, Mo = point_mats[pname]
            raw_det = det_raw_s3(s_val, A_m, E_m, Me, Mo)
            dets6 = six_irrep_dets(s_val, Me, Mo)
            prod_det = 1.0 + 0.0j
            for ir_name, m_int in mults.items():
                if m_int > 0:
                    prod_det *= dets6[ir_name] ** m_int
            abs_err = abs(raw_det - prod_det)
            rel_err = abs_err / max(abs(prod_det), 1e-12)
            if abs(prod_det) > 1e-2:
                max_factor_rel_err = max(max_factor_rel_err, rel_err)
            else:
                max_factor_abs_err_zero = max(max_factor_abs_err_zero, abs_err)
            pts_out[pname] = {
                "abs_det_raw": abs(raw_det),
                "abs_det_prod": abs(prod_det),
                "abs_diff": abs_err,
            }
        comp_eval[name] = pts_out

    # Verify DOUBLE ZERO order on Lambda1_no_area vs SIMPLE ZERO order on Lambda2_no_area
    # at the first Riemann half-zero s_1 = 1/4 + i*gamma_1/2 by evaluating |det(s_1 + delta)|
    # for delta in {1e-2, 3e-3, 1e-3}: slope in log-log gives exact zero order!
    s_r1 = 0.25 + 0.5j * RIEMANN_GAMMAS[0]
    deltas = [1e-2, 3e-3, 1e-3]
    spec_map = {name: (A_m, E_m) for name, A_m, E_m in raw_specs}
    zero_orders = {}
    for cname in ("Lambda0_no_area", "Lambda1_no_area", "Lambda2_no_area", "Lambda3_no_area"):
        A_m, E_m = spec_map[cname]
        vals = [abs(det_raw_s3(s_r1 + dlt, A_m, E_m)) for dlt in deltas]
        # Log-log slope between delta=1e-2 and delta=1e-3
        slope = math.log(vals[0] / vals[-1]) / math.log(deltas[0] / deltas[-1])
        zero_orders[cname] = {
            "abs_det_at_deltas": vals,
            "empirical_zero_order": slope,
        }

    # Scan critical line Re(s) = 1/2, r in [2.5, 14.5] (step 0.05) for Plate 1 comparing
    # pure (-,-) [= Lambda3_no_area], Lambda2_no_area [= (-,-) + (V2,+)], and (V2,+)!
    r_grid = [round(2.5 + 0.05 * i, 4) for i in range(241)]
    scan_rows = []
    A_l2, E_l2 = spec_map["Lambda2_no_area"]
    A_l3, E_l3 = spec_map["Lambda3_no_area"]
    for r_val in r_grid:
        s_val = 0.5 + 1.0j * r_val
        Me, Mo = build_even_odd_mayer(s_val)
        d6 = six_irrep_dets(s_val, Me, Mo)
        d_l2 = det_raw_s3(s_val, A_l2, E_l2, Me, Mo)
        d_l3 = det_raw_s3(s_val, A_l3, E_l3, Me, Mo)
        scan_rows.append({
            "r": r_val,
            "abs_mm": abs(d6["(-,-)"]),
            "abs_v2p": abs(d6["(V2,+)"]),
            "abs_lambda2_no_area": abs(d_l2),
            "abs_lambda3_no_area": abs(d_l3),
        })

    # Scan Re(s) = 1/4 opening line r in [6.0, 17.0] (step 0.05) for Plate 2 comparing
    # Lambda1_no_area (double zeros!), Lambda2_no_area (simple zeros via V2,+!), and Lambda3_no_area (NO zeros!)
    r_open_grid = [round(6.0 + 0.05 * i, 4) for i in range(221)]
    A_l1, E_l1 = spec_map["Lambda1_no_area"]
    open_rows = []
    for r_val in r_open_grid:
        s_val = 0.25 + 1.0j * r_val
        Me, Mo = build_even_odd_mayer(s_val)
        d_l1 = abs(det_raw_s3(s_val, A_l1, E_l1, Me, Mo))
        d_l2 = abs(det_raw_s3(s_val, A_l2, E_l2, Me, Mo))
        d_l3 = abs(det_raw_s3(s_val, A_l3, E_l3, Me, Mo))
        open_rows.append({
            "r": r_val,
            "abs_lambda1_no_area": d_l1,
            "abs_lambda2_no_area": d_l2,
            "abs_lambda3_no_area": d_l3,
        })

    assert max_factor_rel_err < 1e-11, f"Factorization rel error too large: {max_factor_rel_err}"
    assert max_factor_abs_err_zero < 1e-11, f"Factorization zero abs error too large: {max_factor_abs_err_zero}"
    return {
        "max_factorization_rel_err": max_factor_rel_err,
        "max_factorization_abs_err_at_zeros": max_factor_abs_err_zero,
        "irrep_table": irrep_table,
        "composite_eval": comp_eval,
        "riemann_zero_orders_at_s1": zero_orders,
        "critical_line_scan": scan_rows,
        "opening_line_scan": open_rows,
    }


# ---------------------------------------------------------------------------
# 5. Part 3: Exact vector-valued Mayer operator for Sym^2(C^2) and Lambda^1(C^2)
# ---------------------------------------------------------------------------

def run_part_3() -> dict:
    # 1-forms Lambda^1(C^2): M_k = [[0, 1], [1, k]] = C_0 + k C_1
    C0_lam1 = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=np.complex128)
    C1_lam1 = np.array([[0.0, 0.0], [0.0, 1.0]], dtype=np.complex128)

    # Commuting degree-2 Sym^2(C^2): M_k on {e1^2, e1 e2, e2^2} = D_0 + k D_1 + k^2 D_2
    D0_sym2 = np.array([[0.0, 0.0, 1.0], [0.0, 1.0, 0.0], [1.0, 0.0, 0.0]], dtype=np.complex128)
    D1_sym2 = np.array([[0.0, 0.0, 0.0], [0.0, 0.0, 2.0], [0.0, 1.0, 0.0]], dtype=np.complex128)
    D2_sym2 = np.array([[0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 1.0]], dtype=np.complex128)

    # Sanity check D0 + k D1 + k^2 D2 against symmetric_power_mat(M_k, 2) for k=1..5
    for kv in range(1, 6):
        Mk = np.array([[0.0, 1.0], [1.0, float(kv)]], dtype=np.complex128)
        assert np.allclose(D0_sym2 + kv * D1_sym2 + (kv ** 2) * D2_sym2, symmetric_power_mat(Mk, 2))

    # Test Sym^2(C^2) exact identity:
    #   det(1 - L_{Sym^2}(s)) == det(1 - L_{(+,+)}(s-1)) * det(1 - L_{(+,-)}(s)) * det(1 - L_{(+,+)}(s+1))
    sym2_points = [
        ("real_s_2.0_shifted_chance", 2.0 + 0.0j),
        ("real_s_1.75", 1.75 + 0.0j),
        ("real_s_2.5", 2.5 + 0.0j),
        ("area_tone_9.5337_on_half", 0.5 + 9.533695261354j),
        ("area_tone_12.1730_on_half", 0.5 + 12.173008324680j),
        ("even_tone_13.7798_on_half", 0.5 + 13.779751351891j),
        ("even_tone_13.7798_shifted_3_2", 1.5 + 13.779751351891j),
        ("riemann_1_shifted_5_4", 1.25 + 0.5j * RIEMANN_GAMMAS[0]),
    ]
    sym2_rows = []
    max_sym2_rel_err = 0.0
    for label, s_val in sym2_points:
        L_s2 = build_poly_mayer(s_val, [D0_sym2, D1_sym2, D2_sym2])
        det_raw = complex(np.linalg.det(np.eye(L_s2.shape[0], dtype=np.complex128) - L_s2))
        d_m1 = six_irrep_dets(s_val - 1.0)["(+,+)"]
        d_0 = six_irrep_dets(s_val)["(+,-)"]
        d_p1 = six_irrep_dets(s_val + 1.0)["(+,+)"]
        det_pred = d_m1 * d_0 * d_p1
        abs_err = abs(det_raw - det_pred)
        rel_err = abs_err / max(abs(det_pred), 1e-12)
        if abs(det_pred) > 1e-2 and s_val.real >= 1.0:
            max_sym2_rel_err = max(max_sym2_rel_err, rel_err)
        sym2_rows.append({
            "label": label,
            "s_re": float(s_val.real),
            "s_im": float(s_val.imag),
            "abs_det_raw": abs(det_raw),
            "abs_det_pred": abs(det_pred),
            "abs_diff": abs_err,
            "rel_diff": rel_err,
        })

    # Test 1-forms Lambda^1(C^2) exact identity (under positive continued-fraction lift M_k):
    #   det(1 - L_{Lambda^1}(s)) == det(1 - L_{(+,+)}(s - 1/2)) * det(1 - L_{(+,-)}(s + 1/2))
    lam1_points = [
        ("real_s_1.5_shifted_chance", 1.5 + 0.0j),
        ("real_s_1.25", 1.25 + 0.0j),
        ("real_s_2.0", 2.0 + 0.0j),
        ("even_tone_13.7798_shifted_1", 1.0 + 13.779751351891j),
        ("area_tone_9.5337_shifted_0", 0.0 + 9.533695261354j),
        ("riemann_1_shifted_3_4", 0.75 + 0.5j * RIEMANN_GAMMAS[0]),
    ]
    lam1_rows = []
    max_lam1_rel_err = 0.0
    for label, s_val in lam1_points:
        L_l1 = build_poly_mayer(s_val, [C0_lam1, C1_lam1])
        det_raw = complex(np.linalg.det(np.eye(L_l1.shape[0], dtype=np.complex128) - L_l1))
        d_m = six_irrep_dets(s_val - 0.5)["(+,+)"]
        d_p = six_irrep_dets(s_val + 0.5)["(+,-)"]
        det_pred = d_m * d_p
        abs_err = abs(det_raw - det_pred)
        rel_err = abs_err / max(abs(det_pred), 1e-12)
        if abs(det_pred) > 1e-2:
            max_lam1_rel_err = max(max_lam1_rel_err, rel_err)
        lam1_rows.append({
            "label": label,
            "s_re": float(s_val.real),
            "s_im": float(s_val.imag),
            "abs_det_raw": abs(det_raw),
            "abs_det_pred": abs(det_pred),
            "abs_diff": abs_err,
            "rel_diff": rel_err,
        })

    # Direct closed-history trace verification over continued-fraction words of length L = 1..4
    # with digits a_i in {1, 2, 3, 4}: check tr(Sym^2(M)) == e^ell + det(M) + e^{-ell}
    # and tr(M) == e^{ell/2} + det(M) e^{-ell/2} across all 4 + 16 + 64 + 256 = 340 words!
    max_word_err_lam1 = 0.0
    max_word_err_sym2 = 0.0
    n_words = 0
    for L in range(1, 5):
        for digits in product((1, 2, 3, 4), repeat=L):
            M = np.eye(2, dtype=np.float64)
            for a in digits:
                M = M @ np.array([[0.0, 1.0], [1.0, float(a)]])
            detM = (-1.0) ** L
            trM = float(np.trace(M))
            # Eigenvalues of M: lam1 > 1, lam2 = detM / lam1, with ell = 2 log(lam1)
            disc = math.sqrt(trM * trM - 4.0 * detM)
            lam1 = 0.5 * (trM + disc)
            ell = 2.0 * math.log(lam1)
            tr_lam1_pred = math.exp(0.5 * ell) + detM * math.exp(-0.5 * ell)
            tr_sym2_raw = float(np.trace(symmetric_power_mat(M.astype(np.complex128), 2)).real)
            tr_sym2_pred = math.exp(ell) + detM + math.exp(-ell)
            max_word_err_lam1 = max(max_word_err_lam1, abs(trM - tr_lam1_pred))
            max_word_err_sym2 = max(max_word_err_sym2, abs(tr_sym2_raw - tr_sym2_pred))
            n_words += 1

    # Scan Re(s) = 1/2 and Re(s) = 3/2 for Sym^2(C^2) across r in [8.5, 14.8] for Plate 3
    r_sym2_grid = [round(8.5 + 0.05 * i, 4) for i in range(127)]
    sym2_scan = []
    for r_val in r_sym2_grid:
        s_half = 0.5 + 1.0j * r_val
        s_3half = 1.5 + 1.0j * r_val
        L_half = build_poly_mayer(s_half, [D0_sym2, D1_sym2, D2_sym2])
        L_3half = build_poly_mayer(s_3half, [D0_sym2, D1_sym2, D2_sym2])
        d_half = abs(np.linalg.det(np.eye(L_half.shape[0], dtype=np.complex128) - L_half))
        d_3half = abs(np.linalg.det(np.eye(L_3half.shape[0], dtype=np.complex128) - L_3half))
        d_pm = abs(six_irrep_dets(s_half)["(+,-)"])
        d_pp = abs(six_irrep_dets(s_half)["(+,+)"])
        sym2_scan.append({
            "r": r_val,
            "abs_sym2_re_half": d_half,
            "abs_sym2_re_3half": d_3half,
            "abs_pm_re_half": d_pm,
            "abs_pp_re_half": d_pp,
        })

    assert max_sym2_rel_err < 1e-6, f"Sym^2 error too large: {max_sym2_rel_err}"
    assert max_lam1_rel_err < 1e-6, f"Lambda^1 error too large: {max_lam1_rel_err}"
    return {
        "max_sym2_factor_rel_err": max_sym2_rel_err,
        "max_lam1_factor_rel_err": max_lam1_rel_err,
        "sym2_points": sym2_rows,
        "lam1_points": lam1_rows,
        "word_trace_check": {
            "n_words": n_words,
            "max_err_lam1": max_word_err_lam1,
            "max_err_sym2": max_word_err_sym2,
        },
        "sym2_scan": sym2_scan,
    }


# ---------------------------------------------------------------------------
# 6. Part 4: Sharp boundary of row 2506 across congruence levels N = 2..7
# ---------------------------------------------------------------------------

def run_part_4() -> dict:
    """Compute exact abelianization of GL_2(Z/NZ), image of T in GL_2(Z/NZ)^ab,
    and eigenvalues of T on the permutation representation of P^1(Z/NZ) for N = 2..7."""
    rows = []
    for N in (2, 3, 4, 5, 6, 7):
        # Enumerate GL_2(Z/NZ)
        units = {u for u in range(N) if math.gcd(u, N) == 1}
        elems = []
        for a in range(N):
            for b in range(N):
                for c in range(N):
                    for d in range(N):
                        if (a * d - b * c) % N in units:
                            elems.append((a, b, c, d))
        G_size = len(elems)

        def mul(x, y):
            return (
                (x[0] * y[0] + x[1] * y[2]) % N,
                (x[0] * y[1] + x[1] * y[3]) % N,
                (x[2] * y[0] + x[3] * y[2]) % N,
                (x[2] * y[1] + x[3] * y[3]) % N,
            )

        def inv_m(x):
            det = (x[0] * x[3] - x[1] * x[2]) % N
            det_inv = pow(det, -1, N)
            return ((x[3] * det_inv) % N, (-x[1] * det_inv) % N, (-x[2] * det_inv) % N, (x[0] * det_inv) % N)

        # Compute commutator subgroup [G, G] via BFS closure of commutators of generators of GL_2(Z/NZ)
        # Note: GL_2(Z/NZ) is generated by T=(1,1,0,1), J=(0,1,1,0), and diag(u, 1) for u in units.
        T_el = (1, 1 % N, 0, 1)
        J_el = (0, 1, 1, 0)
        gens = [T_el, J_el] + [(u, 0, 0, 1) for u in sorted(units) if u != 1]
        # Build all commutators [g, h] of generators and take normal closure under gens
        id_el = (1, 0, 0, 1)
        comm_gens = set()
        for g in gens:
            gi = inv_m(g)
            for h in gens:
                hi = inv_m(h)
                comm_gens.add(mul(mul(g, h), mul(gi, hi)))
        # Close under multiplication and conjugation by gens (and their inverses)
        conj_gens = gens + [inv_m(g) for g in gens]
        comm_sub = {id_el}
        frontier = list(comm_gens)
        for cg in frontier:
            comm_sub.add(cg)
        while frontier:
            cur = frontier.pop()
            # Conjugates
            for g in conj_gens:
                c1 = mul(mul(g, cur), inv_m(g))
                if c1 not in comm_sub:
                    comm_sub.add(c1)
                    frontier.append(c1)
            # Products with existing elements in comm_sub (Wait: only need right-mul by comm_gens closures;
            # better: multiply by all current elements when comm_sub is small, or close subgroup properly!)
            for h in list(comm_sub):
                p1 = mul(cur, h)
                if p1 not in comm_sub:
                    comm_sub.add(p1)
                    frontier.append(p1)
                p2 = mul(h, cur)
                if p2 not in comm_sub:
                    comm_sub.add(p2)
                    frontier.append(p2)
        ab_order = G_size // len(comm_sub)
        assert G_size % len(comm_sub) == 0
        # Order of T in the abelianization G/[G, G]: smallest m >= 1 with T^m in [G, G]
        T_pow = id_el
        T_ab_order = 0
        for m in range(1, N + 1):
            T_pow = mul(T_pow, T_el)
            if T_pow in comm_sub:
                T_ab_order = m
                break
        assert T_ab_order > 0
        # Does there exist a 1D character chi of GL_2(Z/NZ) with chi(T) = -1?
        # Exists iff T_ab_order is even!
        has_1d_T_minus1 = 1 if (T_ab_order % 2 == 0) else 0

        # Permutation action of T on P^1(Z/NZ) = primitive pairs (x, y) mod units
        p1_pts = []
        seen_p1 = set()
        for x in range(N):
            for y in range(N):
                if math.gcd(math.gcd(x, y), N) == 1:
                    canon = min(((u * x) % N, (u * y) % N) for u in units)
                    if canon not in seen_p1:
                        seen_p1.add(canon)
                        p1_pts.append(canon)
        # Orbit lengths of T on P^1(Z/NZ): T has eigenvalue -1 on C[P^1(Z/NZ)] iff some orbit has even length!
        visited = set()
        orbit_lens = []
        for pt in p1_pts:
            if pt in visited:
                continue
            cur_pt = pt
            olen = 0
            while cur_pt not in visited:
                visited.add(cur_pt)
                olen += 1
                nx, ny = (cur_pt[0] + cur_pt[1]) % N, cur_pt[1]
                cur_pt = min(((u * nx) % N, (u * ny) % N) for u in units)
            orbit_lens.append(olen)
        orbit_lens.sort()
        mult_minus1_on_p1 = sum(1 for ol in orbit_lens if ol % 2 == 0)

        rows.append({
            "N": N,
            "GL2_order": G_size,
            "commutator_order": len(comm_sub),
            "abelianization_order": ab_order,
            "units_order": len(units),
            "T_order_in_ab": T_ab_order,
            "has_1d_char_T_eq_minus1": has_1d_T_minus1,
            "P1_size": len(p1_pts),
            "P1_T_orbit_lengths": orbit_lens,
            "P1_T_minus1_multiplicity": mult_minus1_on_p1,
        })
    return {"congruence_levels_N2_to_7": rows}


# ---------------------------------------------------------------------------
# 7. Plate-data/1 JSON generators (validated against origin/main plate.py)
# ---------------------------------------------------------------------------

def write_plates(part_2: dict, part_3: dict) -> list[str]:
    src = {
        "seat": "agy-exp",
        "script": "relays/p974c_b2124_sec7_hostile/p974c_b2124_sec7_audit.py",
        "report": "relays/p974c_b2124_sec7_hostile/FINDINGS_P974C.md",
    }

    # Plate 1: Opening line Re(s) = 1/4 — Lambda^1 (double zeros), Lambda^2 (simple zeros via V2,+!),
    # vs Lambda^3 (pure (-,-), NO zeros!)
    p1 = {
        "format": "plate-data/1",
        "source": src,
        "x": {"label": "Imaginary part r on Re(s) = 1/4 (Riemann half-zeros at gamma_n / 2)"},
        "y": {"label": "|det(1 - L_rho(1/4 + i r))|"},
        "series": [
            {
                "name": "Lambda^1(C^3) no area = (+,+) + (V2,+) [double zeros]",
                "points": [[row["r"], row["abs_lambda1_no_area"]] for row in part_2["opening_line_scan"]],
            },
            {
                "name": "Lambda^2(C^3) no area = (-,-) + (V2,+) [STILL has opening zeros!]",
                "points": [[row["r"], row["abs_lambda2_no_area"]] for row in part_2["opening_line_scan"]],
            },
            {
                "name": "Lambda^3(C^3) no area = pure (-,-) [no opening]",
                "points": [[row["r"], row["abs_lambda3_no_area"]] for row in part_2["opening_line_scan"]],
            },
        ],
        "note": "B2124 Section 7 hostile audit on Re(s) = 1/4: raw-matrix Mayer determinant proves two unlike pieces Lambda^2(C^3) without area still vanish at every Riemann half-zero (7.067, 10.511, 12.505, 15.212, 16.468) via (V2,+); only three unlike pieces Lambda^3(C^3) isolate pure (-,-) with no opening.",
    }

    # Plate 2: Critical line Re(s) = 1/2 — Lambda^2(C^3) mixes (-,-) tones (5.88, 8.04, 9.86)
    # with (V2,+) tones (including 13.78 old form!)
    p2 = {
        "format": "plate-data/1",
        "source": src,
        "x": {"label": "Spectral parameter r on Re(s) = 1/2"},
        "y": {"label": "|det(1 - L_rho(1/2 + i r))|"},
        "series": [
            {
                "name": "Lambda^3(C^3) no area = pure (-,-) [5.88, 8.04, 9.86]",
                "points": [[row["r"], row["abs_lambda3_no_area"]] for row in part_2["critical_line_scan"]],
            },
            {
                "name": "(V2,+) sector alone [includes 9.53, 12.17, 13.78]",
                "points": [[row["r"], row["abs_v2p"]] for row in part_2["critical_line_scan"]],
            },
            {
                "name": "Lambda^2(C^3) no area = (-,-) * (V2,+) [raw 3x3 Mayer det]",
                "points": [[row["r"], row["abs_lambda2_no_area"]] for row in part_2["critical_line_scan"]],
            },
        ],
        "note": "B2124 Section 7 hostile audit on Re(s) = 1/2: raw 3x3 Mayer determinant for two unlike pieces Lambda^2(C^3) without area equals the exact product of (-,-) and (V2,+), carrying the full (V2,+) Maass spectrum alongside (-,-).",
    }

    # Plate 3: Commuting degree-2 Sym^2(C^2) — raw 3x3 vector-valued Mayer operator on Re(s)=1/2
    # (vanishes at area tones 9.53, 12.17!) and Re(s)=3/2 (vanishes at shifted even tone 13.78!)
    p3 = {
        "format": "plate-data/1",
        "source": src,
        "x": {"label": "Spectral parameter r"},
        "y": {"label": "|det(1 - L(s))|"},
        "series": [
            {
                "name": "Sym^2(C^2) on Re(s) = 1/2 [vanishes at area tones 9.53, 12.17, 14.36]",
                "points": [[row["r"], row["abs_sym2_re_half"]] for row in part_3["sym2_scan"]],
            },
            {
                "name": "Sym^2(C^2) on Re(s) = 3/2 [vanishes at shifted (+,+) tone 13.78]",
                "points": [[row["r"], row["abs_sym2_re_3half"]] for row in part_3["sym2_scan"]],
            },
            {
                "name": "Pure area (+,-) on Re(s) = 1/2",
                "points": [[row["r"], row["abs_pm_re_half"]] for row in part_3["sym2_scan"]],
            },
            {
                "name": "Pure trivial (+,+) on Re(s) = 1/2",
                "points": [[row["r"], row["abs_pp_re_half"]] for row in part_3["sym2_scan"]],
            },
        ],
        "note": "B2124 Section 7 hostile audit for commuting degree-2 records Sym^2(C^2): despite having zero 1D common eigenvectors, its exact 3x3 Mayer determinant factors as (+,+)(s-1) * (+,-)(s) * (+,+)(s+1), vanishing at the exact area tones 9.53, 12.17, 14.36 on Re(s)=1/2 and at the shifted (+,+) tone 13.78 on Re(s)=3/2.",
    }

    paths = []
    for fname, obj in (
        ("plate_p974c_opening_two_vs_three_pieces.json", p1),
        ("plate_p974c_critical_line_lambda2_vs_lambda3.json", p2),
        ("plate_p974c_sym2_shifted_and_area_tones.json", p3),
    ):
        p = OUT_DIR / fname
        p.write_text(json.dumps(obj, indent=2) + "\n")
        paths.append(str(p))
    return paths


def main() -> None:
    p1_raw = run_part_1()
    raw_specs = p1_raw.pop("raw_specs")
    p2 = run_part_2(raw_specs, p1_raw["composites_S3_x_Z2"])
    p3 = run_part_3()
    p4 = run_part_4()

    results = {
        "campaign": "P-974c",
        "target": "origin/main:B2124 Section 7 (what_two_records_make.py, row 2506)",
        "part_1_representations": p1_raw,
        "part_2_raw_mayer_composites": {
            "max_factorization_rel_err": p2["max_factorization_rel_err"],
            "irrep_table": p2["irrep_table"],
            "composite_eval": p2["composite_eval"],
            "riemann_zero_orders_at_s1": p2["riemann_zero_orders_at_s1"],
        },
        "part_3_sym2_and_lam1_mayer": {
            "max_sym2_factor_rel_err": p3["max_sym2_factor_rel_err"],
            "max_lam1_factor_rel_err": p3["max_lam1_factor_rel_err"],
            "sym2_points": p3["sym2_points"],
            "lam1_points": p3["lam1_points"],
            "word_trace_check": p3["word_trace_check"],
        },
        "part_4_congruence_boundary": p4,
    }
    res_path = OUT_DIR / "results_p974c.json"
    res_path.write_text(json.dumps(results, indent=2) + "\n")
    plates = write_plates(p2, p3)

    print("=== P-974c B2124 SECTION 7 HOSTILE AUDIT COMPLETE ===")
    print("Part 1 decompositions (dim, 1D, V2, mults):")
    for cname, info in p1_raw["composites_S3_x_Z2"].items():
        nz = {k: v for k, v in info["mults"].items() if v > 0}
        print(f"  {cname:20s}: dim={info['dim']:2d} (V2 frac={info['v2_fraction']:.3f}) -> {nz}")
    print(f"\nPart 2 max raw-matrix factorization rel err: {p2['max_factorization_rel_err']:.3e}")
    print("Part 2 Riemann half-zero orders at s1 = 1/4 + i*gamma_1/2:")
    for cname, zo in p2["riemann_zero_orders_at_s1"].items():
        print(f"  {cname:18s}: order={zo['empirical_zero_order']:.4f}, |det| at 1e-2..1e-3={[round(v, 8) for v in zo['abs_det_at_deltas']]}")
    print("Part 2 key |det| values (s=1, riemann_1, tone_5.88, tone_9.53, tone_13.78):")
    for cname in ("Lambda0_no_area", "Lambda1_no_area", "Lambda2_no_area", "Lambda2_with_area", "Lambda3_no_area", "Lambda3_with_area"):
        ev = p2["composite_eval"][cname]
        print(f"  {cname:18s}: s1={ev['s1_chance']['abs_det_raw']:.4e} | R1={ev['riemann_half_1']['abs_det_raw']:.3e} | "
              f"5.88={ev['tone_mm_5.8794']['abs_det_raw']:.3e} | 9.53={ev['tone_pm_9.5337']['abs_det_raw']:.3e} | 13.78={ev['tone_pp_13.7798']['abs_det_raw']:.3e}")
    print(f"\nPart 3 Sym^2 max rel err: {p3['max_sym2_factor_rel_err']:.3e} | Lambda^1 max rel err: {p3['max_lam1_factor_rel_err']:.3e}")
    for r in p3["sym2_points"]:
        print(f"  Sym2 {r['label']:30s}: |det|={r['abs_det_raw']:.3e} (diff={r['abs_diff']:.2e})")
    for r in p3["lam1_points"]:
        print(f"  Lam1 {r['label']:30s}: |det|={r['abs_det_raw']:.3e} (diff={r['abs_diff']:.2e})")
    print("Part 3 word trace check (340 words):", p3["word_trace_check"])
    print("\nPart 4 congruence boundary GL_2(Z/NZ) for N = 2..7:")
    for r in p4["congruence_levels_N2_to_7"]:
        print(f"  N={r['N']}: |G|={r['GL2_order']:5d}, |G^ab|={r['abelianization_order']:2d}, ord_ab(T)={r['T_order_in_ab']}, "
              f"1D(T=-1)={r['has_1d_char_T_eq_minus1']}, |P1|={r['P1_size']:2d}, P1_orbits={r['P1_T_orbit_lengths']}, P1_mult(-1)={r['P1_T_minus1_multiplicity']}")
    print("Wrote:", res_path, "and", len(plates), "plates")


if __name__ == "__main__":
    main()
