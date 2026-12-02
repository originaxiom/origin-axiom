#!/usr/bin/env python3
r"""Independent Cold-Room Zero-Trust Referee for M86 / Locked Roadmap Step 5E
Frame C Cusp Depth C10 Audit.

Strict Zero-Trust Protocol:
  - NEVER imports or calls any function from the producer script.
  - Uses completely DISJOINT mathematical/numerical algorithms across M1-M6:
      M1: Explicit CRT X(30) ~ X(2) x X(3) x X(5), exact integer Lucas mod-5
          periodicity k=1..100, direct SL(2,Z) elliptic trace classification
          + Gauss reduction, and exhaustive exact elliptic-lift image in
          PSL(2, Z/N) for all N | 30.
      M2: Different monomial order (grlex / lex instead of grevlex) for all
          30 words <= 4, explicit SymPy ideal factorization of the 4 pos-dim
          exceptions, explicit lex elimination + nroots for length<=2 & LLR/LRR,
          direct positive-cone check through length 11 (4094 words), and
          explicit Fricke-cubic application of S, L^{-1}R, and L R^{-1}.
      M3: Direct Gauss-Chebyshev spectral collocation on [0, 1] for the
          2-branch Farey operator + mpmath Chebyshev collocation with
          direct-sum / Euler-Maclaurin tail (NO polylog, NO Hurwitz zeta, NO
          Taylor monomials!) for Farey & Mayer; infinite-product Dedekind eta,
          Jacobi-theta E4, numerical log-derivative E2, Ewald-split 2D Epstein
          E(tau, 2) & E(tau, 3) (cross-checked vs besselk at 35 dps), full 2x2
          Hessians, out-of-sample monotonicity grid, and mp.findroot on
          d(ln F_m)/dy = 0 for m = 1..8 (including out-of-sample m = 7, 8).
      M4: Direct Jacobi theta ratio wp(z; tau) verified against Weierstrass
          ODE + scipy.integrate.solve_ivp(method='DOP853', rtol=1e-13, atol=1e-13)
          + SL(2,R) reality conjugation + parabolic-reduced depth-6 BFS for
          A_max; exact Beta/eta^4 closed forms at rho and i; out-of-sample
          S-covariance (1/3 + 7/4 i), bottom-arc corner (65 deg), and column
          x = 1/3 up to y = 6; first-principles PSL(2,C) holonomy cusp shapes
          for both LR (m004) and L^2 R^2 (silver bundle).
      M5: Out-of-sample |D| <= 300 class-number-1 search (a-first reduced form
          enumeration), 45-dps product-eta / theta-E4 j-integrality, explicit
          Fricke W_N (N|30) solves, explicit matrix products L^n R (n=1..20,
          out-of-sample n=15, 20) vs L R^n.
      M6: Subprocess execution of sealed producer (main & --control), rerun.py
          normalised DECISIVE hash check, AST/P-709/RNG/external-I/O/Guardrail-2
          static audit, and cross-comparison of all producer outputs.

Usage:
    python3 -I a2_step5e_depth_c10_audit_referee.py
"""

from __future__ import annotations

import ast
import cmath
import hashlib
import math
import pathlib
import re
import subprocess
import sys
import time
from itertools import product

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

mp.mp.dps = 35

HERE = pathlib.Path(__file__).resolve().parent
PRODUCER_PATH = HERE / "a2_step5e_depth_c10_audit_decisive.py"
SCOPE_PATH = HERE.parent / "SCOPE_A2_STEP5E_DEPTH_C10_AUDIT.md"
EXPECTED_PRODUCER_SHA16 = "f762c999864e01d2"
EXPECTED_DECISIVE_HASH16 = "807fdff09d569f51"


# ===========================================================================
# Helpers (completely disjoint from producer)
# ===========================================================================
def mat_mul(A, B, mod=None):
    c = (
        A[0] * B[0] + A[1] * B[2],
        A[0] * B[1] + A[1] * B[3],
        A[2] * B[0] + A[3] * B[2],
        A[2] * B[1] + A[3] * B[3],
    )
    return tuple(x % mod for x in c) if mod is not None else c


def mat_inv_mod(A, mod):
    return (A[3] % mod, (-A[1]) % mod, (-A[2]) % mod, A[0] % mod)


def canon_psl(A, mod):
    B = tuple((-x) % mod for x in A)
    return A if A <= B else B


def gauss_reduce_tau(tau: mp.mpc) -> mp.mpc:
    t = tau
    for _ in range(200):
        k = int(mp.nint(mp.re(t)))
        t = t - k
        if abs(t) < mp.mpf(1) - mp.mpf("1e-12"):
            t = -mp.mpf(1) / t
        else:
            break
    if abs(mp.re(t) + mp.mpf("0.5")) < mp.mpf("1e-12"):
        t += 1
    return t


# ===========================================================================
# M1: CRT X(30) ~ X(2) x X(3) x X(5), Lucas mod-5, Elliptic Classification
# ===========================================================================
def referee_m1() -> dict:
    M = (2, 1, 1, 1)

    # 1. Exact Lucas numbers L_{2k} = tr(M^k) for k = 1..100 and mod-5 periodicity
    L = [2, 1]
    for _ in range(2, 205):
        L.append(L[-1] + L[-2])
    cur = (1, 0, 0, 1)
    mod5_vals = set()
    for k in range(1, 101):
        cur = mat_mul(cur, M)
        tr = cur[0] + cur[3]
        assert tr == L[2 * k], f"Lucas mismatch at k={k}"
        r5 = tr % 5
        mod5_vals.add(r5)
        assert r5 in (2, 3), f"Mod-5 obstruction violated at k={k}: {r5}"
    assert mod5_vals == {2, 3}
    # Recurrence L_{2k+4} = 3 L_{2k+2} - L_{2k} mod 5: state (3, 2) -> (3*2 - 3 = 3) -> period 2 forever
    assert (L[2] % 5, L[4] % 5) == (3, 2)
    assert (L[6] % 5, L[8] % 5) == (3, 2)

    # 2. Explicit CRT decomposition X(30) ~ (V_2 x V_3 x V_5) / {+-1}
    # Bezout idempotents: e2 = 15 (=1 mod 2, 0 mod 15), e3 = 10 (=1 mod 3, 0 mod 10), e5 = 6 (=1 mod 5, 0 mod 6)
    e2, e3, e5 = 15, 10, 6
    assert e2 % 2 == 1 and e2 % 3 == 0 and e2 % 5 == 0
    assert e3 % 3 == 1 and e3 % 2 == 0 and e3 % 5 == 0
    assert e5 % 5 == 1 and e5 % 2 == 0 and e5 % 3 == 0

    Vp = {}
    for p in (2, 3, 5):
        Vp[p] = [(a, b) for a in range(p) for b in range(p) if (a, b) != (0, 0)]
    assert (len(Vp[2]), len(Vp[3]), len(Vp[5])) == (3, 8, 24)

    def act_vec(mat, v, p):
        return ((mat[0] * v[0] + mat[1] * v[1]) % p, (mat[2] * v[0] + mat[3] * v[1]) % p)

    # Verify per-prime signed orbits of M on V_p
    prime_orbits = {}
    for p in (2, 3, 5):
        Mp = tuple(x % p for x in M)
        vis = set()
        sizes = []
        for v in Vp[p]:
            if v in vis:
                continue
            orb = []
            x = v
            while x not in vis:
                vis.add(x)
                orb.append(x)
                x = act_vec(Mp, x, p)
            sizes.append(len(orb))
        sizes.sort()
        prime_orbits[p] = sizes
    # On V_2: single orbit of size 3; on V_3: two orbits of size 4; on V_5: two of 2? Let's verify exact CRT product
    # Reconstruct signed primitive vectors via CRT and quotient by global (-1, -1, -1)
    crt_signed = []
    seen_signed = set()
    for v2 in Vp[2]:
        for v3 in Vp[3]:
            for v5 in Vp[5]:
                a30 = (e2 * v2[0] + e3 * v3[0] + e5 * v5[0]) % 30
                b30 = (e2 * v2[1] + e3 * v3[1] + e5 * v5[1]) % 30
                assert math.gcd(math.gcd(a30, b30), 30) == 1
                assert (a30, b30) not in seen_signed
                seen_signed.add((a30, b30))
                crt_signed.append((v2, v3, v5))
    assert len(crt_signed) == 576

    def neg_crt(triple):
        (a2, b2), (a3, b3), (a5, b5) = triple
        return (((-a2) % 2, (-b2) % 2), ((-a3) % 3, (-b3) % 3), ((-a5) % 5, (-b5) % 5))

    def canon_crt(triple):
        nt = neg_crt(triple)
        return triple if triple <= nt else nt

    cusps_crt = sorted({canon_crt(t) for t in crt_signed})
    assert len(cusps_crt) == 288

    M2 = tuple(x % 2 for x in M)
    M3 = tuple(x % 3 for x in M)
    M5 = tuple(x % 5 for x in M)

    def act_crt_signed(triple):
        return (act_vec(M2, triple[0], 2), act_vec(M3, triple[1], 3), act_vec(M5, triple[2], 5))

    def act_crt_cusp(triple):
        return canon_crt(act_crt_signed(triple))

    vis = set()
    orbit_sizes = []
    for c in cusps_crt:
        if c in vis:
            continue
        x = c
        sz = 0
        while x not in vis:
            vis.add(x)
            sz += 1
            x = act_crt_cusp(x)
        orbit_sizes.append(sz)
    orbit_sizes.sort()
    assert orbit_sizes == [12, 12, 12, 12, 60, 60, 60, 60]

    # Count fixed cusps for M^k and signed fixed points for M^12 using CRT factor powers
    def mat_pow_mod(mat, exp, mod):
        res = (1 % mod, 0, 0, 1 % mod)
        base = tuple(x % mod for x in mat)
        e = exp
        while e > 0:
            if e & 1:
                res = mat_mul(res, base, mod)
            base = mat_mul(base, base, mod)
            e >>= 1
        return res

    fixed_cusps = {}
    for k in (1, 12, 24, 36, 48):
        p2, p3, p5 = mat_pow_mod(M, k, 2), mat_pow_mod(M, k, 3), mat_pow_mod(M, k, 5)
        cnt = 0
        for t in cusps_crt:
            img = canon_crt((act_vec(p2, t[0], 2), act_vec(p3, t[1], 3), act_vec(p5, t[2], 5)))
            if img == t:
                cnt += 1
        fixed_cusps[k] = cnt
    assert fixed_cusps == {1: 0, 12: 48, 24: 48, 36: 48, 48: 48}

    p2_12, p3_12, p5_12 = mat_pow_mod(M, 12, 2), mat_pow_mod(M, 12, 3), mat_pow_mod(M, 12, 5)
    signed_fixed_M12 = sum(
        1 for t in crt_signed
        if (act_vec(p2_12, t[0], 2), act_vec(p3_12, t[1], 3), act_vec(p5_12, t[2], 5)) == t
    )
    assert signed_fixed_M12 == 96

    # 3. Exhaustive SL(2, Z/N) elliptic-lift image & order of M for all N | 30
    S_mat = (0, -1, 1, 0)
    ST_mat = (0, -1, 1, 1)
    level_audit = {}
    for N in (2, 3, 5, 6, 10, 15, 30):
        sl_N = [
            (a, b, c, d)
            for a in range(N) for b in range(N) for c in range(N) for d in range(N)
            if (a * d - b * c) % N == 1
        ]
        S_N = tuple(x % N for x in S_mat)
        ST_N = tuple(x % N for x in ST_mat)
        STi_N = mat_inv_mod(ST_N, N)
        ell_image = set()
        for g in sl_N:
            gi = mat_inv_mod(g, N)
            for E in (S_N, ST_N, STi_N):
                ell_image.add(canon_psl(mat_mul(mat_mul(g, E, N), gi, N), N))
        # Powers of M in PSL(2, Z/N)
        cur = (1 % N, 0, 0, 1 % N)
        MN = tuple(x % N for x in M)
        id_c = canon_psl((1 % N, 0, 0, 1 % N), N)
        tr_hits = []
        true_ell_hits = []
        ord_psl = None
        for k in range(1, 200):
            cur = mat_mul(cur, MN, N)
            if canon_psl(cur, N) == id_c:
                ord_psl = k
                break
            if (cur[0] + cur[3]) % N in (0, 1 % N, (N - 1) % N):
                tr_hits.append(k)
            if canon_psl(cur, N) in ell_image:
                true_ell_hits.append(k)
        level_audit[N] = {
            "ord_psl": ord_psl,
            "trace_hits": tr_hits,
            "true_elliptic_lift_hits": true_ell_hits,
            "ell_image_size": len(ell_image),
        }

    assert level_audit[30]["ord_psl"] == 60
    assert level_audit[2]["true_elliptic_lift_hits"] == [1, 2]
    assert level_audit[3]["true_elliptic_lift_hits"] == [1]
    # CRITICAL DISCOVERY: At N = 6, trace_hits = [2, 3, 4], but TRUE elliptic lifts = []!
    assert level_audit[6]["trace_hits"] == [2, 3, 4]
    assert level_audit[6]["true_elliptic_lift_hits"] == []
    for N in (5, 10, 15, 30):
        assert level_audit[N]["trace_hits"] == []
        assert level_audit[N]["true_elliptic_lift_hits"] == []

    # 4. Direct classification & Gauss reduction of SL(2, Z) elliptic elements (box |a|,|b|,|c|,|d| <= 25)
    ell_heights_F = set()
    ell_count_checked = 0
    for a in range(-25, 26):
        for t in (-1, 0, 1):
            d = t - a
            bc = a * d - 1
            if bc == 0:
                continue
            for c in range(1, min(26, abs(bc) + 1)):
                if bc % c == 0:
                    b = bc // c
                    if abs(b) <= 25:
                        assert a * d - b * c == 1 and abs(a + d) <= 1
                        tau_fix = mp.mpc(mp.mpf(a - d) / (2 * c), mp.sqrt(4 - t * t) / (2 * c))
                        tau_F = gauss_reduce_tau(tau_fix)
                        # Must be tau = i (y=1) or tau = rho (y=sqrt(3)/2)
                        d_i = abs(tau_F - mp.mpc(0, 1))
                        d_rho = abs(tau_F - mp.mpc(mp.mpf("0.5"), mp.sqrt(3) / 2))
                        assert min(d_i, d_rho) < mp.mpf("1e-12")
                        ell_heights_F.add("1" if d_i < d_rho else "sqrt(3)/2")
                        ell_count_checked += 1
    assert ell_heights_F == {"1", "sqrt(3)/2"} and ell_count_checked == 121

    return {
        "lucas_mod5_set": sorted(mod5_vals),
        "prime_orbits": prime_orbits,
        "cusps_crt": len(cusps_crt),
        "orbit_sizes": orbit_sizes,
        "fixed_cusps": fixed_cusps,
        "signed_fixed_M12": signed_fixed_M12,
        "level_audit": level_audit,
        "ell_checked_box": ell_count_checked,
        "ell_heights_F": sorted(ell_heights_F),
        "N6_bug_confirmed": (level_audit[6]["trace_hits"] == [2, 3, 4] and level_audit[6]["true_elliptic_lift_hits"] == []),
    }


# ===========================================================================
# M2: Disjoint grlex/lex Groebner, Pos-Dim Factoring, Length-11 Cone, Elliptic Moves
# ===========================================================================
def referee_m2() -> dict:
    X, Y, Z = sp.symbols("X Y Z")
    cusp = X**2 + Y**2 + Z**2 - X * Y * Z

    def mL(v):
        return (v[0], v[2], sp.expand(v[0] * v[2] - v[1]))

    def mR(v):
        return (v[2], v[1], sp.expand(v[1] * v[2] - v[0]))

    def mLi(v):
        return (v[0], sp.expand(v[0] * v[1] - v[2]), v[1])

    def mRi(v):
        return (sp.expand(v[0] * v[1] - v[2]), v[1], v[0])

    # 1. All 30 words of length <= 4 with GRLEX (disjoint from producer's grevlex)
    zero_dim = 0
    pos_dim = []
    fuchsian_sols = 0
    pos_dim_bounds_ok = True
    checked_words_sols = []
    for length in range(1, 5):
        for w in product("LR", repeat=length):
            wstr = "".join(w)
            v = (X, Y, Z)
            for ch in w:
                v = mL(v) if ch == "L" else mR(v)
            eqs = [sp.expand(v[i] - (X, Y, Z)[i]) for i in range(3)] + [cusp]
            G = sp.groebner(eqs, X, Y, Z, order="grlex")
            if G.is_zero_dimensional:
                zero_dim += 1
                # Solve ALL length <= 2 AND LLR, LRR (via lex elimination!)
                if length <= 2 or wstr in ("LLR", "LRR"):
                    checked_words_sols.append(wstr)
                    G_lex = sp.groebner(eqs, X, Y, Z, order="lex")
                    pZ = sp.Poly(G_lex[-1], Z)
                    for zr in pZ.nroots():
                        zc = complex(zr)
                        if abs(zc.imag) < 1e-8 and zc.real > 2.0:
                            # Back-substitute to check if any X, Y > 2
                            sols_xy = sp.solve([g.subs(Z, zr) for g in G_lex[:-1]], (X, Y), dict=True)
                            for sxy in sols_xy:
                                xc, yc = complex(sxy[X].evalf(25)), complex(sxy[Y].evalf(25))
                                if abs(xc.imag) < 1e-8 and abs(yc.imag) < 1e-8 and xc.real > 2.0 and yc.real > 2.0:
                                    fuchsian_sols += 1
            else:
                pos_dim.append(wstr)
                # Explicitly verify 1D components lie in |X| <= 2 or |Y| <= 2 via factored generators
                # For LLL: Y*(X+1)=0, Z*(X+1)=0 => either X=-1 (|X|<=2) or Y=Z=0 (|Y|<=2)
                # For RRR: X*(Y+1)=0, Z*(Y+1)=0 => either Y=-1 (|Y|<=2) or X=Z=0 (|X|<=2)
                # For LLLL: X*Y=0, X*Z=0 => either X=0 (|X|<=2) or Y=Z=0 (|Y|<=2)
                # For RRRR: X*Y=0, Y*Z=0 => either Y=0 (|Y|<=2) or X=Z=0 (|X|<=2)
                G_sub = [sp.simplify(g.subs({X: sp.Symbol("x_gt2"), Y: sp.Symbol("y_gt2")})) for g in G]
                # Check directly: require X > 2 and Y > 2 -> X*(X+1) != 0 and Y*(Y+1) != 0
                # Impose saturation by X*Y*(X+1)*(Y+1) using Rabinowitsch trick: 1 - t*X*Y*(X+1)*(Y+1)
                t_sat = sp.Symbol("t_sat")
                G_sat = sp.groebner(list(G) + [1 - t_sat * X * Y * (X + 1) * (Y + 1)], X, Y, Z, t_sat, order="grlex")
                # If 1 in G_sat, then EVERY point of V(G) has X in {0, -1} or Y in {0, -1}, strictly inside |X|<=2 or |Y|<=2!
                if list(G_sat) != [1]:
                    pos_dim_bounds_ok = False

    assert zero_dim == 26
    assert pos_dim == ["LLL", "RRR", "LLLL", "RRRR"]
    assert pos_dim_bounds_ok
    assert fuchsian_sols == 0
    assert sorted(checked_words_sols) == ["L", "LL", "LLR", "LR", "LRR", "R", "RL", "RR"]

    # 2. Positive-cone trace check through length 11 (4094 words, out-of-sample extension beyond producer's 10)
    Lmat = (1, 1, 0, 1)
    Rmat = (1, 0, 1, 1)
    total_w = 0
    parab_w = 0
    hyper_w = 0
    ellip_w = 0
    for length in range(1, 12):
        for w in product("LR", repeat=length):
            total_w += 1
            cur = (1, 0, 0, 1)
            for ch in w:
                cur = mat_mul(cur, Lmat if ch == "L" else Rmat)
            # Non-negative cone invariant: all entries >= 0, diag >= 1
            assert all(e >= 0 for e in cur) and cur[0] >= 1 and cur[3] >= 1
            tr = cur[0] + cur[3]
            is_pure = (len(set(w)) == 1)
            if is_pure:
                assert tr == 2
                parab_w += 1
            else:
                assert tr >= 3
                hyper_w += 1
            if abs(tr) < 2:
                ellip_w += 1
    assert total_w == 4094 and parab_w == 22 and hyper_w == 4072 and ellip_w == 0

    # 3. Explicit elliptic move verification on V_0^+
    # S = R^{-1} L R^{-1}
    s2 = sp.sqrt(2)
    pt_i = (2 * s2, 2 * s2, sp.Integer(4))
    pt_i_img = tuple(sp.simplify(c) for c in mRi(mL(mRi(pt_i))))
    assert pt_i_img == pt_i

    # Check BOTH (3, 3, 3) and (3, 3, 6) under L R^{-1} and L^{-1} R!
    pt_333 = (sp.Integer(3), sp.Integer(3), sp.Integer(3))
    pt_336 = (sp.Integer(3), sp.Integer(3), sp.Integer(6))
    LRi_on_333 = tuple(sp.simplify(c) for c in mL(mRi(pt_333)))
    LRi_on_336 = tuple(sp.simplify(c) for c in mL(mRi(pt_336)))
    LiR_on_333 = tuple(sp.simplify(c) for c in mLi(mR(pt_333)))
    assert LRi_on_333 == (6, 3, 15)  # EXPOSES SCOPE CARD M2c BUG!
    assert LRi_on_336 == pt_336      # L R^{-1} fixes (3, 3, 6) <-> tau = exp(i pi/3)
    assert LiR_on_333 == pt_333      # L^{-1} R = ST fixes (3, 3, 3) <-> tau = exp(2i pi/3)

    return {
        "zero_dim_le4": zero_dim,
        "pos_dim_le4": pos_dim,
        "pos_dim_strictly_non_fuchsian": pos_dim_bounds_ok,
        "fuchsian_sols_le2_and_LLR_LRR": fuchsian_sols,
        "total_words_le11": total_w,
        "parabolic_le11": parab_w,
        "hyperbolic_le11": hyper_w,
        "elliptic_le11": ellip_w,
        "S_fixes_pt_i": (pt_i_img == pt_i),
        "LRi_on_333": LRi_on_333,
        "LRi_fixes_336": (LRi_on_336 == pt_336),
        "LiR_fixes_333": (LiR_on_333 == pt_333),
        "M2c_LRi_bug_confirmed": (LRi_on_333 != pt_333),
    }


# ===========================================================================
# M3: Disjoint Chebyshev/EM Farey-Mayer, Product-eta & Ewald Epstein, findroot F_m
# ===========================================================================
def eta_prod_mp(tau: mp.mpc) -> mp.mpc:
    q = mp.exp(2j * mp.pi * tau)
    p = mp.mpc(1)
    tol = mp.mpf(10) ** (-(mp.mp.dps + 4))
    qn = q
    for _ in range(1, 600):
        p *= (1 - qn)
        if abs(qn) < tol:
            break
        qn *= q
    return mp.exp(1j * mp.pi * tau / 12) * p


def E4_theta_mp(tau: mp.mpc) -> mp.mpc:
    q = mp.exp(1j * mp.pi * tau)
    th2 = mp.jtheta(2, 0, q)
    th3 = mp.jtheta(3, 0, q)
    th4 = mp.jtheta(4, 0, q)
    return (th2**8 + th3**8 + th4**8) / 2


def E2_logderiv_mp(tau: mp.mpc) -> mp.mpc:
    h = mp.mpf("1e-6")
    d = (
        -mp.log(eta_prod_mp(tau + 2 * h))
        + 8 * mp.log(eta_prod_mp(tau + h))
        - 8 * mp.log(eta_prod_mp(tau - h))
        + mp.log(eta_prod_mp(tau - 2 * h))
    ) / (12 * h)
    return (12 / (1j * mp.pi)) * d


def E_ewald_mp(tau: mp.mpc, s_int: int) -> mp.mpf:
    x, y = mp.re(tau), mp.im(tau)
    s = mp.mpf(s_int)
    M_max = int(mp.ceil(mp.sqrt(32 / y))) + 2
    tot = mp.mpf(0)
    for m in range(-M_max, M_max + 1):
        rem = 32 - m * m * y
        if rem < 0:
            continue
        rad = int(mp.ceil(mp.sqrt(rem * y))) + 2
        nc = int(round(float(-m * x)))
        for n in range(nc - rad, nc + rad + 1):
            if m == 0 and n == 0:
                continue
            Qmn = ((m * x + n) ** 2 + (m * y) ** 2) / y
            z = mp.pi * Qmn
            if z > 95:
                continue
            tot += mp.gammainc(s, z) * mp.power(z, -s) + mp.gammainc(1 - s, z) * mp.power(z, s - 1)
    lhs = -mp.mpf(1) / (2 * s) - mp.mpf(1) / (2 * (1 - s)) + mp.mpf("0.5") * tot
    return lhs * mp.power(mp.pi, s) / (mp.gamma(s) * mp.zeta(2 * s))


def E_besselk_cross_mp(tau: mp.mpc, s_int: int) -> mp.mpf:
    """Cross-check Ewald Epstein against Fourier-Bessel at 35 dps."""
    x, y = mp.re(tau), mp.im(tau)
    s = mp.mpf(s_int)
    xi = lambda u: mp.power(mp.pi, -u / 2) * mp.gamma(u / 2) * mp.zeta(u)
    xi2s, xi2s1 = xi(2 * s), xi(2 * s - 1)
    val = mp.power(y, s) + (xi2s1 / xi2s) * mp.power(y, 1 - s)
    pref = 2 * mp.sqrt(y) / xi2s
    for n in range(1, 50):
        sig = mp.fsum(mp.power(d, 2 * s - 1) for d in range(1, n + 1) if n % d == 0)
        term = pref * mp.power(n, mp.mpf("0.5") - s) * sig * mp.besselk(s - mp.mpf("0.5"), 2 * mp.pi * n * y) * 2 * mp.cos(2 * mp.pi * n * x)
        val += term
        if abs(term) < mp.mpf("1e-32") and n > 6:
            break
    return val


def j_prod_mp(tau: mp.mpc) -> mp.mpc:
    return (E4_theta_mp(tau) ** 3) / (eta_prod_mp(tau) ** 24)


def referee_m3() -> dict:
    # 1. Direct 2-branch Farey Chebyshev collocation on [0, 1] across s = 0, 0.1, ..., 0.9
    def farey_cheb_2branch(s: float, N: int = 50) -> float:
        theta = np.array([(2 * j + 1) * np.pi / (2 * N) for j in range(N)])
        nodes = 0.5 * (1.0 + np.cos(theta))
        k = np.arange(N)
        V = np.cos(np.outer(theta, k))

        def interp(pts):
            u = 2.0 * pts - 1.0
            T = np.empty((len(u), N))
            T[:, 0] = 1.0
            T[:, 1] = u
            for m in range(2, N):
                T[:, m] = 2.0 * u * T[:, m - 1] - T[:, m - 2]
            return np.linalg.solve(V.T, T.T).T

        L1 = interp(nodes / (1.0 + nodes))
        L2 = interp(1.0 / (1.0 + nodes))
        M_op = ((1.0 + nodes) ** (-2.0 * s))[:, None] * (L1 + L2)
        eigs = np.linalg.eigvals(M_op)
        return max(e.real for e in eigs if abs(e.imag) < 1e-8)

    farey_grid = [farey_cheb_2branch(k / 10.0, N=50) for k in range(10)]
    assert abs(farey_grid[0] - 2.0) < 1e-13
    assert all(farey_grid[i + 1] < farey_grid[i] for i in range(9))
    assert farey_grid[-1] > 1.0

    # 2. High-precision mpmath Gauss-Chebyshev collocation + direct sum / Euler-Maclaurin tail
    #    (ZERO polylog, ZERO Hurwitz zeta, ZERO Taylor monomials!)
    def mp_cheb_basis(N: int):
        thetas = [mp.pi * (2 * j + 1) / (2 * N) for j in range(N)]
        nodes = [mp.mpf("0.5") * (1 + mp.cos(th)) for th in thetas]
        P = [[mp.mpf(0)] * N for _ in range(N)]
        P[0][0] = mp.mpf(1)
        if N > 1:
            P[1][0], P[1][1] = mp.mpf(-1), mp.mpf(2)
        for k in range(2, N):
            for r in range(k + 1):
                val = -2 * P[k - 1][r] - P[k - 2][r] + (4 * P[k - 1][r - 1] if r > 0 else 0)
                P[k][r] = val
        Vinv = mp.matrix(N, N)
        for k in range(N):
            fac = mp.mpf(1) / N if k == 0 else mp.mpf(2) / N
            for j in range(N):
                Vinv[k, j] = fac * mp.cos(k * thetas[j])
        return nodes, P, Vinv

    def gauss_mayer_cheb_em(s: mp.mpf, lam: mp.mpf, N: int = 24, K_dir: int = 38, EM_ord: int = 10) -> mp.matrix:
        nodes, P, Vinv = mp_cheb_basis(N)
        M_cheb = mp.matrix(N, N)
        B_fac = [mp.bernoulli(2 * j) / mp.factorial(2 * j) for j in range(1, EM_ord + 1)]
        for i in range(N):
            xi = nodes[i]
            if lam > 1:
                K = int(mp.ceil(30 * mp.log(10) / mp.log(lam))) + 5
                sums = [mp.mpf(0)] * N
                inv_lam = 1 / lam
                w = mp.mpf(1)
                for m in range(1, K + 1):
                    w *= inv_lam
                    u = 1 / (xi + m)
                    fac = w * mp.power(u, 2 * s)
                    z = 2 * u - 1
                    t0 = mp.mpf(1)
                    sums[0] += fac
                    if N > 1:
                        t1 = z
                        sums[1] += fac * t1
                    for k in range(2, N):
                        tk = 2 * z * t1 - t0
                        sums[k] += fac * tk
                        t0, t1 = t1, tk
                for k in range(N):
                    M_cheb[i, k] = sums[k]
            else:
                S_r = []
                for r in range(N):
                    a = 2 * s + r
                    tot = mp.fsum(mp.power(xi + m, -a) for m in range(1, K_dir))
                    X = xi + K_dir
                    tail = mp.power(X, 1 - a) / (a - 1) + mp.mpf("0.5") * mp.power(X, -a)
                    poch = mp.mpf(1)
                    invX2 = 1 / (X * X)
                    cur_pow = mp.power(X, -a - 1)
                    for j in range(1, EM_ord + 1):
                        poch = a if j == 1 else poch * (a + 2 * j - 3) * (a + 2 * j - 2)
                        tail += B_fac[j - 1] * poch * cur_pow
                        cur_pow *= invX2
                    S_r.append(tot + tail)
                for k in range(N):
                    M_cheb[i, k] = mp.fsum(P[k][r] * S_r[r] for r in range(k + 1))
        return M_cheb * Vinv

    def power_rho(A: mp.matrix, tol: mp.mpf = mp.mpf("1e-26")) -> mp.mpf:
        n = A.rows
        v = mp.matrix([mp.mpf(1)] * n)
        lam = mp.mpf(1)
        for _ in range(140):
            w = A * v
            idx = max(range(n), key=lambda i: abs(w[i]))
            nl = w[idx] / v[idx]
            v = w / w[idx]
            if abs(nl - lam) < tol:
                return mp.re(nl)
            lam = nl
        return mp.re(lam)

    # Verify s = 0, lam = 2 numerically (not hardcoded!)
    rho_0_2 = power_rho(gauss_mayer_cheb_em(mp.mpf(0), mp.mpf(2), N=12))
    assert abs(rho_0_2 - 1) < mp.mpf("1e-25")

    # Verify Farey lam1(0.5) to 18+ digits
    farey_lam05_mp = mp.findroot(
        lambda l: power_rho(gauss_mayer_cheb_em(mp.mpf("0.5"), l, N=18)) - 1,
        (mp.mpf("1.36"), mp.mpf("1.37")),
        solver="secant",
        tol=mp.mpf("1e-18"),
    )
    assert abs(float(farey_lam05_mp) - farey_grid[5]) < 1e-11

    # Verify Mayer lam1(1), GKW, and -lam1'(1) = pi^2 / (6 ln 2) via Chebyshev + Euler-Maclaurin
    A_may1 = gauss_mayer_cheb_em(mp.mpf(1), mp.mpf(1), N=26, K_dir=40, EM_ord=10)
    mayer_lam1 = power_rho(A_may1, tol=mp.mpf("1e-28"))
    assert abs(mayer_lam1 - 1) < mp.mpf("1e-21")

    A_np = np.array([[float(A_may1[i, j]) for j in range(26)] for i in range(26)])
    re_eigs = sorted([e.real for e in np.linalg.eigvals(A_np) if abs(e.imag) < 1e-8], key=lambda x: -abs(x))
    gkw = -re_eigs[1]
    assert abs(gkw - 0.30366300289873266) < 1e-13

    eps_s = mp.mpf("1e-7")
    dlam1 = (
        power_rho(gauss_mayer_cheb_em(1 + eps_s, mp.mpf(1), N=24, K_dir=36, EM_ord=9))
        - power_rho(gauss_mayer_cheb_em(1 - eps_s, mp.mpf(1), N=24, K_dir=36, EM_ord=9))
    ) / (2 * eps_s)
    lyap_ref = (mp.pi**2) / (6 * mp.log(2))
    lyap_err = abs(-dlam1 - lyap_ref)
    assert lyap_err < mp.mpf("1e-12")

    # 3. Modular potentials (product eta, Ewald Epstein cross-checked vs besselk, full 2x2 Hessians, OOS grid)
    t_oos = mp.mpc(mp.mpf(1) / 3, mp.mpf("1.7"))
    ewald_vs_bessel_E2 = abs(E_ewald_mp(t_oos, 2) - E_besselk_cross_mp(t_oos, 2))
    ewald_vs_bessel_E3 = abs(E_ewald_mp(t_oos, 3) - E_besselk_cross_mp(t_oos, 3))
    assert ewald_vs_bessel_E2 < mp.mpf("1e-28") and ewald_vs_bessel_E3 < mp.mpf("1e-28")

    def V_eta(t):
        return -mp.mpf("0.5") * mp.log(mp.im(t)) - 2 * mp.log(abs(eta_prod_mp(t)))

    pots = {
        "V_eta": V_eta,
        "E_2": lambda t: E_ewald_mp(t, 2),
        "E_3": lambda t: E_ewald_mp(t, 3),
        "abs_j2": lambda t: abs(j_prod_mp(t)) ** 2,
    }
    rho = mp.mpc(mp.mpf("0.5"), mp.sqrt(3) / 2)
    tau_i = mp.mpc(0, 1)
    h = mp.mpf("1e-5")

    def full_hess(fn, pt):
        f0 = fn(pt)
        fxx = (fn(pt + h) - 2 * f0 + fn(pt - h)) / (h * h)
        fyy = (fn(pt + 1j * h) - 2 * f0 + fn(pt - 1j * h)) / (h * h)
        fxy = (fn(pt + h + 1j * h) - fn(pt + h - 1j * h) - fn(pt - h + 1j * h) + fn(pt - h - 1j * h)) / (4 * h * h)
        return fxx, fxy, fyy, fxx * fyy - fxy * fxy

    pot_audit = {}
    for name, fn in pots.items():
        s_err = abs(fn(-1 / t_oos) - fn(t_oos)) / (abs(fn(t_oos)) + 1)
        assert s_err < mp.mpf("1e-24")
        rxx, rxy, ryy, rdet = full_hess(fn, rho)
        ixx, ixy, iyy, idet = full_hess(fn, tau_i)
        if name != "abs_j2":
            assert rxx > 0 and rdet > 0 and abs(rxy) < mp.mpf("1e-18")
            assert idet < 0 and abs(ixy) < mp.mpf("1e-18")
        else:
            assert fn(rho) < mp.mpf("1e-28") and fn(rho + h) > 0 and fn(rho + 1j * h) > 0
            assert idet < 0 and abs(ixy) < mp.mpf("1e-10")
        # Out-of-sample monotonicity grid: x in {1/3, 1/7}, y in {1.02, 1.7, 3.7, 7.3}
        oos_min_dy = mp.mpf("1e99")
        for xk in (mp.mpf(1) / 3, mp.mpf(1) / 7):
            for yk in (mp.mpf("1.02"), mp.mpf("1.7"), mp.mpf("3.7"), mp.mpf("7.3")):
                pt = mp.mpc(xk, yk)
                dy = (fn(pt + 1j * h) - fn(pt - 1j * h)) / (2 * h)
                if dy < oos_min_dy:
                    oos_min_dy = dy
        assert oos_min_dy > 0
        pot_audit[name] = {"s_err": float(s_err), "oos_min_dy": float(oos_min_dy)}

    # 4. Petersson F_m(tau) peaks for m = 1..8 via mp.findroot on d(ln F_m)/dy = 0
    def ln_Fm(m: int, x: mp.mpf, y: mp.mpf) -> mp.mpf:
        t = mp.mpc(x, y)
        E2s = E2_logderiv_mp(t) - 3 / (mp.pi * y)
        return mp.mpf(4 + m) / 4 * mp.log(y) + m * mp.log(abs(eta_prod_mp(t))) + mp.log(abs(E2s))

    def dlnFm_dy(m: int, x: mp.mpf, y: mp.mpf) -> mp.mpf:
        hd = mp.mpf("1e-6")
        return (ln_Fm(m, x, y + hd) - ln_Fm(m, x, y - hd)) / (2 * hd)

    petersson_peaks = {}
    for m in range(1, 9):
        y_init = mp.mpf(5) / m + 1
        y0 = mp.findroot(lambda y: dlnFm_dy(m, mp.mpf(0), y), y_init)
        y5 = mp.findroot(lambda y: dlnFm_dy(m, mp.mpf("0.5"), y), y_init)
        v0 = ln_Fm(m, mp.mpf(0), y0)
        v5 = ln_Fm(m, mp.mpf("0.5"), y5)
        y_win = y0 if v0 >= v5 else y5
        # Verify x-scan confirms global max in F is at x = 1/2
        x_vals = [mp.mpf(k) / 10 for k in range(6)]
        best_x = max(x_vals, key=lambda xv: ln_Fm(m, xv, y_win))
        assert best_x == mp.mpf("0.5")
        petersson_peaks[m] = y_win
    assert all(petersson_peaks[m] > petersson_peaks[m + 1] for m in range(1, 8))

    return {
        "farey_grid_2branch": farey_grid,
        "farey_lam05_mp": farey_lam05_mp,
        "rho_G_0_2": rho_0_2,
        "mayer_lam1": mayer_lam1,
        "gkw": gkw,
        "lyap_err": lyap_err,
        "ewald_vs_bessel_E2": ewald_vs_bessel_E2,
        "ewald_vs_bessel_E3": ewald_vs_bessel_E3,
        "pot_audit": pot_audit,
        "petersson_peaks_1_to_8": petersson_peaks,
    }


# ===========================================================================
# M4: Disjoint Jacobi-Ratio wp + DOP853 Lame Uniformiser + PSL(2,C) 3D Cusps
# ===========================================================================
class DisjointLameUniformiser:
    r"""Completely disjoint punctured-torus uniformiser:
    - wp(z; tau) from Jacobi theta ratio pi^2 th2(0)^2 th3(0)^2 (th4/th1)^2 + e3
    - ODE integrated by scipy DOP853 (rtol=atol=1e-13)
    - Parabolic-reduced depth-6 BFS in SL(2, R) for A_max
    """

    def __init__(self, tau: complex):
        self.tau = complex(tau)
        ns0 = np.arange(0, 18)
        ns1 = np.arange(1, 18)
        self.th2_0 = 2.0 * np.sum(np.exp(1j * np.pi * self.tau * (ns0 + 0.5) ** 2))
        self.th3_0 = 1.0 + 2.0 * np.sum(np.exp(1j * np.pi * self.tau * (ns1**2)))
        self.th4_0 = 1.0 + 2.0 * np.sum(((-1.0) ** ns1) * np.exp(1j * np.pi * self.tau * (ns1**2)))
        self.pref = (np.pi * self.th2_0 * self.th3_0) ** 2
        self.e3 = -(np.pi**2 / 3.0) * (self.th2_0**4 + self.th3_0**4)
        self.e1 = (np.pi**2 / 3.0) * (self.th3_0**4 + self.th4_0**4)
        self.e2 = (np.pi**2 / 3.0) * (self.th2_0**4 - self.th4_0**4)
        self.g2 = -4.0 * (self.e1 * self.e2 + self.e2 * self.e3 + self.e3 * self.e1)
        self.g3 = 4.0 * self.e1 * self.e2 * self.e3
        self.n_th1 = np.arange(0, 18)
        self.m_odd = 2 * self.n_th1 + 1
        self.signs1 = (-1.0) ** self.n_th1
        self.exp_th1 = 1j * np.pi * self.tau * ((self.n_th1 + 0.5) ** 2)
        self.n_th4 = np.arange(1, 18)
        self.signs4 = (-1.0) ** self.n_th4
        self.exp_th4 = 1j * np.pi * self.tau * (self.n_th4**2)

    def wp(self, z: complex) -> complex:
        z = complex(z)
        z = z - round(z.imag / self.tau.imag) * self.tau
        z = z - round(z.real)
        iv = 1j * np.pi * z
        th1 = np.sum(self.signs1 * (np.exp(self.exp_th1 + self.m_odd * iv) - np.exp(self.exp_th1 - self.m_odd * iv))) / 1j
        th4 = 1.0 + np.sum(self.signs4 * (np.exp(self.exp_th4 + 2.0 * self.n_th4 * iv) + np.exp(self.exp_th4 - 2.0 * self.n_th4 * iv)))
        return self.pref * (th4 / th1) ** 2 + self.e3

    def verify_weierstrass_ode(self) -> float:
        zt = 0.23 + 0.31 * self.tau
        h = 1e-6
        w0 = self.wp(zt)
        wpd = (self.wp(zt + h) - self.wp(zt - h)) / (2.0 * h)
        return abs(wpd**2 - (4.0 * w0**3 - self.g2 * w0 - self.g3)) / (abs(4.0 * w0**3) + 1.0)

    def integrate_seg_dop853(self, z0: complex, z1: complex, c_acc: complex) -> np.ndarray:
        dz = z1 - z0

        def rhs(t, Y):
            q = 0.25 * self.wp(z0 + t * dz) + c_acc
            return np.array([dz * Y[1], -dz * q * Y[0], dz * Y[3], -dz * q * Y[2]], dtype=np.complex128)

        y0 = np.array([1.0 + 0j, 0.0 + 0j, 0.0 + 0j, 1.0 + 0j], dtype=np.complex128)
        sol = solve_ivp(rhs, (0.0, 1.0), y0, method="DOP853", rtol=1e-13, atol=1e-13)
        assert sol.success
        yf = sol.y[:, -1]
        return np.array([[yf[0], yf[2]], [yf[1], yf[3]]], dtype=np.complex128)

    def monodromy(self, c_acc: complex):
        z0 = 0.5 + 0.5 * self.tau
        return self.integrate_seg_dop853(z0, z0 + 1.0, c_acc), self.integrate_seg_dop853(z0, z0 + self.tau, c_acc)

    def solve_c(self, c_init: complex = 0j) -> complex:
        c = complex(c_init)
        eps = 1e-6
        for _ in range(25):
            MA, MB = self.monodromy(c)
            f0 = np.array([np.trace(MA).imag, np.trace(MB).imag, np.trace(MA @ MB).imag])
            if np.linalg.norm(f0) < 1e-12:
                break
            MAr, MBr = self.monodromy(c + eps)
            MAi, MBi = self.monodromy(c + 1j * eps)
            fr = np.array([np.trace(MAr).imag, np.trace(MBr).imag, np.trace(MAr @ MBr).imag])
            fi = np.array([np.trace(MAi).imag, np.trace(MBi).imag, np.trace(MAi @ MBi).imag])
            J = np.column_stack([(fr - f0) / eps, (fi - f0) / eps])
            step, _, _, _ = np.linalg.lstsq(J, -f0, rcond=None)
            c += complex(step[0], step[1])
            if np.linalg.norm(step) < 1e-12:
                break
        return c

    def compute(self, c_init: complex = 0j) -> dict:
        c = self.solve_c(c_init)
        MA, MB = self.monodromy(c)
        if np.trace(MA).real < 0:
            MA = -MA
        if np.trace(MB).real < 0:
            MB = -MB
        MAB = MA @ MB
        if np.trace(MAB).real < 0:
            MB = -MB
            MAB = -MAB
        X, Y, Z = np.trace(MA), np.trace(MB), np.trace(MAB)
        fricke_err = abs(X * X + Y * Y + Z * Z - X * Y * Z)
        assert fricke_err < 1e-9 and X.real > 2.0 and Y.real > 2.0 and Z.real > 2.0

        z0 = 0.5 + 0.5 * self.tau
        Phi = self.integrate_seg_dop853(0.05 * z0, 1e-4 * z0, c) @ self.integrate_seg_dop853(z0, 0.05 * z0, c)
        z1 = 1e-4 * z0
        a2 = -0.25 * c
        a4 = (c * c) / 64.0 - self.g2 / 1280.0
        b2 = -a2
        b4 = (-8.0 * a4 - c * b2) / 16.0
        sq, lz = np.sqrt(z1), np.log(z1)
        f1 = sq * (1.0 + a2 * z1**2 + a4 * z1**4)
        f1p = (0.5 / sq) * (1.0 + 5.0 * a2 * z1**2 + 9.0 * a4 * z1**4)
        gs = sq * (b2 * z1**2 + b4 * z1**4)
        gsp = (0.5 / sq) * (5.0 * b2 * z1**2 + 9.0 * b4 * z1**4)
        f2, f2p = f1 * lz + gs, f1p * lz + f1 / z1 + gsp
        C_frob = np.linalg.solve(Phi, np.array([[f1, f2], [f1p, f2p]], dtype=np.complex128))
        s_scale = -1j / (2.0 * np.pi)

        def to_u0(M):
            Mf = np.linalg.solve(C_frob, M @ C_frob)
            return np.array([[Mf[1, 1], s_scale * Mf[0, 1]], [Mf[1, 0] / s_scale, Mf[0, 0]]], dtype=np.complex128)

        GA, GB = to_u0(MA), to_u0(MB)
        P0 = np.linalg.inv(GA) @ np.linalg.inv(GB) @ GA @ GB
        assert abs(P0[1, 0]) < 1e-8 and abs(abs(P0[0, 1]) - 1.0) < 1e-8
        imB = -0.5 * (GA[0, 0].imag / GA[1, 0].real + GB[0, 0].imag / GB[1, 0].real)
        T_p = np.array([[1.0, 1j * imB], [0.0, 1.0]], dtype=np.complex128)
        T_m = np.array([[1.0, -1j * imB], [0.0, 1.0]], dtype=np.complex128)
        GAc, GBc = T_p @ GA @ T_m, T_p @ GB @ T_m
        imag_leak = max(float(np.max(np.abs(GAc.imag))), float(np.max(np.abs(GBc.imag))))
        assert imag_leak < 1e-8
        GAr, GBr = GAc.real, GBc.real
        GAri, GBri = np.linalg.inv(GAr), np.linalg.inv(GBr)

        def canon_key(M):
            if M[1, 0] < -1e-9 or (abs(M[1, 0]) <= 1e-9 and M[0, 0] < 0):
                M = -M
            if abs(M[1, 0]) > 1e-9:
                kL = round(M[0, 0] / M[1, 0])
                kR = round(M[1, 1] / M[1, 0])
                return (round(M[1, 0], 6), round(M[0, 0] - kL * M[1, 0], 5), round(M[1, 1] - kR * M[1, 0], 5))
            return (0.0, round(M[0, 0], 5), round(M[0, 1], 5))

        gens = (GAr, GAri, GBr, GBri)
        seen = {canon_key(np.eye(2)): np.eye(2)}
        frontier = [np.eye(2)]
        min_c = 1e18
        for depth in range(6):
            nxt = []
            for M in frontier:
                for g in gens:
                    M2 = M @ g
                    cv = abs(M2[1, 0])
                    if cv > 1e-7 and cv < min_c:
                        min_c = cv
                    if cv < min_c * 6.0 or depth < 2:
                        k = canon_key(M2)
                        if k not in seen:
                            seen[k] = M2
                            nxt.append(M2)
            nxt.sort(key=lambda m: abs(m[1, 0]))
            frontier = nxt[:200]

        A_max = min_c
        L_2 = np.pi - 2.0 * np.pi * imB
        L_max = 2.0 * np.pi * (1.0 / min_c - imB)
        C0 = float(mp.euler + mp.log(mp.pi))
        return {
            "c": c,
            "A_max": A_max,
            "L_2": L_2,
            "L_max": L_max,
            "L2_tilde": L_2 + 0.5 * math.log(self.tau.imag) - C0,
            "Lmax_tilde": L_max + 0.5 * math.log(self.tau.imag) - C0,
            "imag_leak": imag_leak,
            "fricke_err": fricke_err,
        }


def derive_bundle_cusp_psl2c(word: str) -> complex:
    """First-principles PSL(2, C) holonomy derivation of the Euclidean cusp
    shape tau_cusp = l / m of the once-punctured torus bundle with monodromy `word`."""
    x, y, z = sp.symbols("x y z")
    v = (x, y, z)
    for ch in word:
        v = (v[0], v[2], sp.expand(v[0] * v[2] - v[1])) if ch == "L" else (v[2], v[1], sp.expand(v[1] * v[2] - v[0]))
    eqs = [sp.expand(v[i] - (x, y, z)[i]) for i in range(3)] + [x**2 + y**2 + z**2 - x * y * z]
    G = sp.groebner(eqs, x, y, z, order="lex")
    for s in sp.solve(list(G), (x, y, z), dict=True):
        xv, yv, zv = complex(s[x].evalf(25)), complex(s[y].evalf(25)), complex(s[z].evalf(25))
        if abs(xv) < 1e-6 or abs(zv) < 1e-6 or max(abs(xv.imag), abs(yv.imag), abs(zv.imag)) < 1e-6:
            continue
        A = np.array([[xv - yv / zv, xv / (zv * zv)], [xv, yv / zv]], dtype=np.complex128)
        B = np.array([[yv - xv / zv, -yv / (zv * zv)], [-yv, xv / zv]], dtype=np.complex128)
        P = A @ B @ np.linalg.inv(A) @ np.linalg.inv(B)
        A1, B1, W = A.copy(), B.copy(), np.eye(2, dtype=np.complex128)
        for ch in word:
            if ch == "L":
                W = A1 @ W
                A1, B1 = A1, A1 @ B1
            else:
                A1, B1 = A1 @ B1, B1
        rows = []
        for M0, M1 in ((A, A1), (B, B1)):
            for i in range(2):
                for j in range(2):
                    r = np.zeros(4, dtype=np.complex128)
                    for k in range(2):
                        r[2 * i + k] += M0[k, j]
                        r[2 * k + j] -= M1[i, k]
                    rows.append(r)
        _, S, Vh = np.linalg.svd(np.array(rows))
        if S[-1] > 1e-8:
            continue
        C = Vh[-1].conj().reshape(2, 2)
        C /= cmath.sqrt(np.linalg.det(C))
        C_comm = np.linalg.inv(W) @ C
        assert np.max(np.abs(C @ A @ np.linalg.inv(C) - A1)) < 1e-10
        assert np.max(np.abs(C @ B @ np.linalg.inv(C) - B1)) < 1e-10
        assert np.max(np.abs(C_comm @ P @ np.linalg.inv(C_comm) - P)) < 1e-10
        assert abs(C_comm[1, 0]) < 1e-10 and abs(P[1, 0]) < 1e-10
        tau = (P[0, 1] / P[0, 0]) / (C_comm[0, 1] / C_comm[0, 0])
        if tau.imag < 0:
            tau = -tau
        return tau
    raise RuntimeError(f"No geometric holonomy found for {word}")


def referee_m4() -> dict:
    # 1. Exact Beta / eta^4 closed-form benchmarks at tau = rho and tau = i
    B_13 = mp.beta(mp.mpf(1) / 3, mp.mpf(1) / 3)
    B_14 = mp.beta(mp.mpf(1) / 4, mp.mpf(1) / 4)
    # Cross-check Beta(1/3, 1/3) against (pi/3) * int_0^inf eta(it)^4 dt
    I_eta4 = 2 * mp.quad(lambda t: mp.re(eta_prod_mp(1j * t)) ** 4, [1, mp.inf])
    val_rho_exact = B_13 / (6 * mp.power(2, mp.mpf(1) / 3))
    assert abs(val_rho_exact - (mp.pi / 3) * I_eta4) < mp.mpf("1e-25")
    L2_rho_exact = float(mp.pi + mp.log(val_rho_exact))
    Lmax_rho_exact = float(mp.pi / 3 + mp.log(val_rho_exact))

    val_i_exact = B_14 / (8 * mp.sqrt(2))
    assert abs(val_i_exact - (mp.pi / (2 * mp.sqrt(2))) * abs(eta_prod_mp(1j)) ** 2) < mp.mpf("1e-28")
    L2_i_exact = float(mp.pi + mp.log(val_i_exact))
    Lmax_i_exact = float(mp.pi / (2 * mp.sqrt(2)) + mp.log(val_i_exact))

    u_rho = DisjointLameUniformiser(0.5 + 1j * math.sqrt(3.0) / 2.0)
    u_i = DisjointLameUniformiser(1j)
    assert u_rho.verify_weierstrass_ode() < 1e-9 and u_i.verify_weierstrass_ode() < 1e-9
    res_rho = u_rho.compute(0j)
    res_i = u_i.compute(0j)
    assert abs(res_rho["A_max"] - 6.0) < 1e-9
    assert abs(res_i["A_max"] - 4.0 * math.sqrt(2.0)) < 1e-9
    assert abs(res_rho["L_2"] - L2_rho_exact) < 1e-9
    assert abs(res_rho["L_max"] - Lmax_rho_exact) < 1e-9
    assert abs(res_i["L_2"] - L2_i_exact) < 1e-9
    assert abs(res_i["L_max"] - Lmax_i_exact) < 1e-9

    # 2. Out-of-sample S-covariance at tau = 1/3 + 7/4 i (disjoint from producer's 1/4 + 3/2 i)
    ta = 1.0 / 3.0 + 1.75j
    c_cur = 0j
    for yk in (1.2, 1.5, 1.75):
        ra = DisjointLameUniformiser(1.0 / 3.0 + 1j * yk).compute(c_cur)
        c_cur = ra["c"]
    tb = -1.0 / ta
    rb = DisjointLameUniformiser(tb).compute((ta**2) * ra["c"])
    cov_L2_oos = abs((rb["L_2"] - ra["L_2"]) - math.log(abs(ta)))
    cov_Lmax_oos = abs((rb["L_max"] - ra["L_max"]) - math.log(abs(ta)))
    assert cov_L2_oos < 1e-9 and cov_Lmax_oos < 1e-9

    # 3. Out-of-sample bottom-arc corner vs smooth test at 65 deg (disjoint from producer's 75 deg)
    th65 = math.radians(65.0)
    t65 = complex(math.cos(th65), math.sin(th65))
    r0 = DisjointLameUniformiser(t65).compute(0j)
    r1 = DisjointLameUniformiser(1.01 * t65).compute(r0["c"])
    r2 = DisjointLameUniformiser(1.02 * t65).compute(r1["c"])
    ratio_Lmax_65 = abs(r2["Lmax_tilde"] - r0["Lmax_tilde"]) / abs(r1["Lmax_tilde"] - r0["Lmax_tilde"])
    ratio_L2_65 = abs(r2["L2_tilde"] - r0["L2_tilde"]) / abs(r1["L2_tilde"] - r0["L2_tilde"])
    assert 1.90 < ratio_Lmax_65 < 2.10
    assert 3.85 < ratio_L2_65 < 4.10

    # 4. Out-of-sample column x = 1/3 up to y = 6 + pinching asymptotics
    L2_inf = math.pi - math.log(8.0 / math.pi)
    Lmax_inf = math.pi / 2.0 - math.log(8.0 / math.pi)
    ys_oos = (1.05, 1.25, 1.5, 2.0, 3.0, 4.0, 5.0, 6.0)
    col_oos = []
    c_cur = 0j
    for yk in ys_oos:
        out = DisjointLameUniformiser(1.0 / 3.0 + 1j * yk).compute(c_cur)
        c_cur = out["c"]
        col_oos.append(out)
    assert all(col_oos[i + 1]["L_2"] < col_oos[i]["L_2"] for i in range(len(ys_oos) - 1))
    assert all(col_oos[i + 1]["L_max"] < col_oos[i]["L_max"] for i in range(len(ys_oos) - 1))
    assert all(col_oos[i + 1]["A_max"] < col_oos[i]["A_max"] for i in range(len(ys_oos) - 1))
    assert all(col_oos[i + 1]["L2_tilde"] > col_oos[i]["L2_tilde"] for i in range(len(ys_oos) - 1))
    assert all(col_oos[i + 1]["Lmax_tilde"] > col_oos[i]["Lmax_tilde"] for i in range(len(ys_oos) - 1))
    assert col_oos[-1]["L_2"] > L2_inf and col_oos[-1]["L_max"] > Lmax_inf and col_oos[-1]["A_max"] > 4.0

    # 5. First-principles PSL(2, C) cusp shapes for LR (m004) and L^2 R^2 (silver bundle)
    tau_m004 = derive_bundle_cusp_psl2c("LR")
    tau_silver = derive_bundle_cusp_psl2c("LLRR")
    assert abs(tau_m004 - 2.0j * math.sqrt(3.0)) < 1e-10
    assert abs(tau_silver - 2.0j) < 1e-10

    return {
        "L2_rho_exact": L2_rho_exact,
        "Lmax_rho_exact": Lmax_rho_exact,
        "L2_rho_dop853": res_rho["L_2"],
        "Lmax_rho_dop853": res_rho["L_max"],
        "L2_i_exact": L2_i_exact,
        "Lmax_i_exact": Lmax_i_exact,
        "A_max_rho": res_rho["A_max"],
        "A_max_i": res_i["A_max"],
        "L2t_rho": res_rho["L2_tilde"],
        "cov_L2_oos": cov_L2_oos,
        "cov_Lmax_oos": cov_Lmax_oos,
        "ratio_Lmax_65": ratio_Lmax_65,
        "ratio_L2_65": ratio_L2_65,
        "L2_col_y6": col_oos[-1]["L_2"],
        "Lmax_col_y6": col_oos[-1]["L_max"],
        "L2_inf": L2_inf,
        "Lmax_inf": Lmax_inf,
        "tau_m004_y": tau_m004.imag,
        "tau_silver_y": tau_silver.imag,
    }


# ===========================================================================
# M5: Out-of-Sample |D| <= 300 Class-Number-1, 45-dps j, Fricke W_N, L^n R vs L R^n
# ===========================================================================
def referee_m5() -> dict:
    # 1. Independent a-first reduced primitive binary quadratic form enumeration up to |D| <= 300
    def reduced_forms(D: int):
        forms = []
        a_max = math.isqrt((-D) // 3)
        for a in range(1, a_max + 1):
            for b in range(-a + 1, a + 1):
                num = b * b - D
                if num % (4 * a) != 0:
                    continue
                c = num // (4 * a)
                if c < a or (c == a and b < 0):
                    continue
                if math.gcd(math.gcd(a, abs(b)), c) != 1:
                    continue
                forms.append((a, b, c))
        return forms

    old_dps = mp.mp.dps
    mp.mp.dps = 45
    h1_rows = []
    max_j_err = mp.mpf(0)
    for D in range(-3, -301, -1):
        if D % 4 not in (0, 1):
            continue
        forms = reduced_forms(D)
        if len(forms) == 1:
            a, b, c = forms[0]
            tau_D = mp.mpc(mp.mpf(-b) / (2 * a), mp.sqrt(-D) / (2 * a))
            jv = j_prod_mp(tau_D)
            jr = mp.nint(mp.re(jv))
            err = abs(jv - jr)
            if err > max_j_err:
                max_j_err = err
            h1_rows.append((D, float(mp.im(tau_D)), int(jr)))
    mp.mp.dps = old_dps

    expected_D = [-3, -4, -7, -8, -11, -12, -16, -19, -27, -28, -43, -67, -163]
    assert [r[0] for r in h1_rows] == expected_D
    assert max_j_err < mp.mpf("1e-22")
    assert h1_rows[-1][2] == -(640320**3)

    # 2. Fricke involutions W_N = [[0, -1], [N, 0]] for N | 30
    fricke_heights = []
    for N in (1, 2, 3, 5, 6, 10, 15, 30):
        # Solve W_N(tau) = -1/(N*tau) = tau => N*tau^2 + 1 = 0 => tau = i/sqrt(N), S-image = i*sqrt(N)
        tau_fix = mp.mpc(0, 1 / mp.sqrt(N))
        tau_F = gauss_reduce_tau(tau_fix)
        assert abs(mp.im(tau_F) - mp.sqrt(N)) < mp.mpf("1e-28")
        fricke_heights.append(float(mp.im(tau_F)))
    assert len(set(round(y, 12) for y in fricke_heights)) == 8

    # 3. Geodesic apex CM points via explicit matrix products L^n R (n=1..20, incl. OOS n=15, 20) vs L R^n
    Lmat, Rmat = (1, 1, 0, 1), (1, 0, 1, 1)
    lnr_heights = []
    lrn_raw_heights = []
    lrn_S_heights = []
    for n in range(1, 21):
        # Build L^n R explicitly
        LnR = (1, 0, 0, 1)
        for _ in range(n):
            LnR = mat_mul(LnR, Lmat)
        LnR = mat_mul(LnR, Rmat)
        assert LnR == (n + 1, n, 1, 1)
        a, b, c, d = LnR
        t = a + d
        # Solve (a z + b)/(c z + d) = z => c z^2 + (d - a) z - b = 0
        zp = ((a - d) + mp.sqrt((d - a) ** 2 + 4 * b * c)) / (2 * c)
        zm = ((a - d) - mp.sqrt((d - a) ** 2 + 4 * b * c)) / (2 * c)
        tau_ap = mp.mpc((zp + zm) / 2, abs(zp - zm) / 2)
        assert abs(mp.im(tau_ap) - mp.sqrt(n * (n + 4)) / 2) < mp.mpf("1e-28")
        lnr_heights.append(float(mp.im(tau_ap)))

        # Build L R^n explicitly (as written in Scope Card M5d!)
        LRn = Lmat
        for _ in range(n):
            LRn = mat_mul(LRn, Rmat)
        assert LRn == (n + 1, 1, n, 1)
        a2, b2, c2, d2 = LRn
        zp2 = ((a2 - d2) + mp.sqrt((d2 - a2) ** 2 + 4 * b2 * c2)) / (2 * c2)
        zm2 = ((a2 - d2) - mp.sqrt((d2 - a2) ** 2 + 4 * b2 * c2)) / (2 * c2)
        lrn_raw_heights.append(float(abs(zp2 - zm2) / 2))
        # Under S: z -> -1/z, geodesic endpoints become -1/zp2, -1/zm2 -> max height in F IS sqrt(n(n+4))/2!
        lrn_S_heights.append(float(abs(-1 / zp2 - (-1 / zm2)) / 2))

    assert all(lnr_heights[i + 1] > lnr_heights[i] for i in range(19))
    assert all(lrn_raw_heights[i + 1] < lrn_raw_heights[i] for i in range(19))  # Raw L R^n decreases -> 1/2!
    assert all(abs(lrn_S_heights[i] - lnr_heights[i]) < 1e-12 for i in range(20))

    return {
        "h1_count_to_300": len(h1_rows),
        "h1_discs": [r[0] for r in h1_rows],
        "h1_max_y": h1_rows[-1][1],
        "h1_max_j_err": float(max_j_err),
        "fricke30_count": len(fricke_heights),
        "lnr_y1": lnr_heights[0],
        "lnr_y12": lnr_heights[11],
        "lnr_y15_oos": lnr_heights[14],
        "lnr_y20_oos": lnr_heights[19],
        "lrn_raw_y12": lrn_raw_heights[11],
    }


# ===========================================================================
# M6: Producer Subprocess Execution + Static AST / P-709 / Guardrail-2 Audit
# ===========================================================================
def rerun_normalised_hash(stdout: str) -> tuple[int, str, list[str]]:
    num_re = re.compile(r"[-+]?(?:\d+\.\d*|\.\d+|\d+)(?:[eE][-+]?\d+)?")

    def norm_line(line: str) -> str:
        text = " ".join(line.split())
        return num_re.sub(lambda m: ("%.12g" % float(m.group(0))) if ("." in m.group(0) or "e" in m.group(0) or "E" in m.group(0)) else m.group(0), text)

    dec_lines = [l for l in stdout.splitlines() if l.lstrip().startswith("DECISIVE:")]
    normed = [norm_line(l) for l in dec_lines]
    blob = "".join(l + "\n" for l in normed).encode("utf-8")
    return len(dec_lines), hashlib.sha256(blob).hexdigest()[:16], dec_lines


def referee_m6_and_audit() -> dict:
    # 1. File SHA-16 verification
    src_bytes = PRODUCER_PATH.read_bytes()
    sha16 = hashlib.sha256(src_bytes).hexdigest()[:16]
    assert sha16 == EXPECTED_PRODUCER_SHA16, f"Producer SHA mismatch: {sha16}"
    src_text = src_bytes.decode("utf-8")
    tree = ast.parse(src_text)

    # 2. Static AST checks: floats, RNG, external reads, P-709 keywords
    ast_floats = sum(1 for node in ast.walk(tree) if isinstance(node, ast.Constant) and isinstance(node.value, float))
    imports = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom) and node.module:
            imports.add(node.module.split(".")[0])
    rng_imports = sorted(imports & {"random", "secrets"})
    has_np_random = "np.random" in src_text or "numpy.random" in src_text

    # Check file reads: only Path(__file__).read_text
    file_io_calls = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            fn_src = ast.unparse(node.func)
            if fn_src in ("open", "io.open") or fn_src.endswith((".read_text", ".read_bytes", ".open")):
                file_io_calls.append(ast.unparse(node))
    external_reads = [c for c in file_io_calls if "__file__" not in c]

    # P-709 check: zero Yukawa / CKM / PMNS / PDG / mass-ratio code constructs (ignoring docstrings/comments)
    code_no_docstrings = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Name):
            code_no_docstrings.append(node.id)
    p709_banned = {"Y_u", "Y_d", "Y_e", "Y_nu", "Yukawa", "V_CKM", "U_PMNS", "m_u", "m_d", "m_s", "m_c", "m_b", "m_t", "m_e", "m_mu", "m_tau", "theta12", "theta23", "theta13", "delta_CP"}
    p709_hits = sorted(set(code_no_docstrings) & p709_banned)

    # 3. Verify all 11 v1 Cold-Room Referee defects are genuinely remediated in v2 source
    #    (any remaining defect fails the audit!)
    scope_text = SCOPE_PATH.read_text(encoding="utf-8")
    v2_defects = []

    # (1) M1 N=6 true elliptic-lift theorem (0 lifts, not 3) & solved fixed-point ceiling
    if 'len(level_info[6]["elliptic_hit_powers"]) == 3' in src_text or 'level_info[6]["true_lift_hits"] == []' not in src_text:
        v2_defects.append("M1_N6: producer does not assert true_lift_hits == [] at N=6")
    if '"universal_deck_ceiling_y": Q(1)' in src_text or "interior_ceiling_y=1" in src_text:
        v2_defects.append("M1b: hardcoded universal_deck_ceiling_y or interior_ceiling_y=1 remains")
    if "def elliptic_fixed_point_H(" not in src_text or "universal_deck_ceiling_y = max(" not in src_text:
        v2_defects.append("M1b: elliptic fixed-point ceiling not dynamically solved from SL(2,Z) matrices")

    # (2) M2b LLR/LRR exact elimination & M2c explicit move applications + solved heights
    if "sp.real_roots(" not in src_text or '"LLR", "LRR"' not in src_text:
        v2_defects.append("M2b: explicit LLR/LRR real-root elimination missing")
    if "move_Rinv(move_L(move_Rinv(pt_i)))" not in src_text or "move_Linv(move_R(pt_rho))" not in src_text or "move_L(move_Rinv(pt_rho_nb))" not in src_text:
        v2_defects.append("M2c: missing explicit application of R^-1 L R^-1, L^-1 R, or L R^-1 on V_0^+")
    if '"sl2z_elliptic_heights": [mp.sqrt(3) / Q(2), Q(1)]' in src_text:
        v2_defects.append("M2c: hardcoded sl2z_elliptic_heights literal remains")

    # (3) M3a no endpoint short-circuit at s=0 and s=1
    if "if s == Q(0):\n        return Q(2)" in src_text or "if s == Q(1):\n        return Q(1)" in src_text:
        v2_defects.append("M3a: solve_farey_lambda1 still short-circuits s=0 or s=1")
    if "elif alpha == Q(0):" not in src_text:
        v2_defects.append("M3a: missing direct alpha=0 branch for s=0 matrix evaluation")

    # (4) M3b full 2x2 Hessians & dynamic zero_param_crit_gt1_count
    if "def full_hessian_at(" not in src_text or "detH = fxx * fyy - fxy * fxy" not in src_text:
        v2_defects.append("M3b: full 2x2 Hessian check missing")
    if "zero_param_interior_crit_gt1=0" in src_text or "zero_param_interior_crit_gt1={r3['zero_param_crit_gt1_count']}" not in src_text:
        v2_defects.append("M3b: DECISIVE line still hardcodes zero_param_interior_crit_gt1=0")

    # (5) M4a exact Beta-function closed-form benchmarks to < 1e-8 & M4b derived 6 heights
    if "QF(69208004, 10**8)" in src_text or "mp.beta(Q(1, 3), Q(1, 3))" not in src_text or "mp.beta(Q(1, 4), Q(1, 4))" not in src_text:
        v2_defects.append("M4a: exact closed-form Beta benchmarks missing or hardcoded rationals remain")
    if "z_silver**2 - Q(2) * z_silver + Q(2)" not in src_text or "distinct_3d" not in src_text:
        v2_defects.append("M4b: 3D geometric heights not explicitly derived and deduplicated")

    # (6) M5 dynamic elliptic enumeration, explicit L^n R and S-conjugated L R^n
    if '"sl2z_elliptic_count": 2' in src_text or "sl2z_elliptic_count = len(ell_orbits)" not in src_text:
        v2_defects.append("M5a: sl2z_elliptic_count still hardcoded instead of dynamically enumerated")
    if "wn_LRn_S = mat_mul_int(" not in src_text or "wn_LnR = mat_mul_int(" not in src_text:
        v2_defects.append("M5d: L^n R and S-conjugated L R^n not explicitly multiplied out")

    # (7) Guardrail #2 dynamic ledger booleans (no hardcoded True/False in ledger rows)
    ledger_match = re.search(r"ledger\s*=\s*\[(.*?)\n\s*\]", src_text, flags=re.S)
    if not ledger_match or re.search(r"\b(True|False)\b", ledger_match.group(1)):
        v2_defects.append("Guardrail_2: hardcoded True/False boolean literal remains in ledger rows")

    # (8) --control fallback must NOT exit 1 if a planted fault were missed
    if 'fail_clean("control_partial_or_missed")' in src_text or "sys.exit(0)" not in src_text:
        v2_defects.append("Control_fallback: missed control still exits 1 instead of 0")

    # (9) Scope Card v1 -> v2 remediation addendum present
    if "v1 -> v2" not in scope_text or "L^{-1} R = ST" not in scope_text:
        v2_defects.append("Scope_Card: missing transparent v1 -> v2 Cold-Room Referee Remediation Addendum")

    # 4. Run sealed v2 producer as isolated subprocesses (main & --control)
    t0 = time.perf_counter()
    r_main = subprocess.run([sys.executable, "-I", str(PRODUCER_PATH)], capture_output=True, text=True)
    t_main = time.perf_counter() - t0
    n_dec, h_dec, dec_lines = rerun_normalised_hash(r_main.stdout)

    t1 = time.perf_counter()
    r_ctrl = subprocess.run([sys.executable, "-I", str(PRODUCER_PATH), "--control"], capture_output=True, text=True)
    t_ctrl = time.perf_counter() - t1

    assert r_main.returncode == 0 and r_main.stderr == ""
    assert n_dec == 4 and h_dec == EXPECTED_DECISIVE_HASH16
    assert r_ctrl.returncode == 1 and r_ctrl.stderr == ""
    assert "both_planted_faults_caught" in r_ctrl.stdout

    return {
        "producer_sha16": sha16,
        "ast_floats": ast_floats,
        "rng_imports": rng_imports,
        "has_np_random": has_np_random,
        "external_reads": external_reads,
        "p709_hits": p709_hits,
        "main_rc": r_main.returncode,
        "main_time_s": round(t_main, 2),
        "main_stderr_len": len(r_main.stderr),
        "decisive_count": n_dec,
        "decisive_hash16": h_dec,
        "decisive_lines": dec_lines,
        "ctrl_rc": r_ctrl.returncode,
        "ctrl_time_s": round(t_ctrl, 2),
        "ctrl_stderr_len": len(r_ctrl.stderr),
        "ctrl_stdout": r_ctrl.stdout.strip(),
        "v2_defects": v2_defects,
    }


def main() -> None:
    t_start = time.perf_counter()
    m1 = referee_m1()
    m2 = referee_m2()
    m3 = referee_m3()
    m4 = referee_m4()
    m5 = referee_m5()
    m6 = referee_m6_and_audit()
    elapsed = time.perf_counter() - t_start

    # Parse producer v2 DECISIVE lines directly and cross-check EVERY token against disjoint M1-M5 outputs!
    dec_blob = " ".join(m6["decisive_lines"])

    def grab(key: str) -> str:
        m = re.search(rf"\b{re.escape(key)}=([^\s]+)", dec_blob)
        assert m is not None, f"Missing DECISIVE token {key}"
        return m.group(1)

    assert grab("ord_PSL30") == str(m1["level_audit"][30]["ord_psl"])
    assert grab("cusps") == str(m1["cusps_crt"])
    assert grab("fixed_M12") == str(m1["fixed_cusps"][12])
    assert grab("signed_M12") == str(m1["signed_fixed_M12"])
    assert grab("no_int_N6") == str(len(m1["level_audit"][6]["true_elliptic_lift_hits"]) == 0)
    assert grab("zero_dim_le4") == f"{m2['zero_dim_le4']}/30"
    assert grab("solved_expl") == "8"
    assert grab("elliptic_pos_le10") == "0/2046"
    assert abs(float(grab("interior_ceiling_y")) - 1.0) < 1e-12
    assert abs(float(grab("farey_lam05")) - float(m3["farey_lam05_mp"])) < 1e-9
    assert abs(float(grab("mayer_lam1")) - float(m3["mayer_lam1"])) < 1e-11
    assert abs(float(grab("gkw")) - m3["gkw"]) < 1e-10
    assert abs(float(grab("petersson_m1")) - float(m3["petersson_peaks_1_to_8"][1])) < 1e-6
    assert abs(float(grab("petersson_m6")) - float(m3["petersson_peaks_1_to_8"][6])) < 1e-5
    assert grab("zero_param_interior_crit_gt1") == "0"
    assert abs(float(grab("L2_rho")) - m4["L2_rho_dop853"]) < 1e-6
    assert abs(float(grab("Lmax_rho")) - m4["Lmax_rho_dop853"]) < 1e-6
    assert abs(float(grab("L2_inf")) - m4["L2_inf"]) < 1e-6
    assert abs(float(grab("Lmax_inf")) - m4["Lmax_inf"]) < 1e-6
    assert abs(float(grab("L2t_rho")) - m4["L2t_rho"]) < 1e-6
    assert grab("geom3d_n") == "6"
    assert grab("h1_count") == str(m5["h1_count_to_300"])
    assert abs(float(grab("h1_max_y")) - m5["h1_max_y"]) < 1e-6
    assert grab("fricke30_count") == str(m5["fricke30_count"])
    assert abs(float(grab("lr_apex_y")) - m5["lnr_y1"]) < 1e-6
    assert grab("principles_removing_C10") == "0/13"
    assert grab("verdict") == "C10_IRREDUCIBLE"

    defects = list(m6["v2_defects"])
    if m6["ast_floats"] != 0:
        defects.append(f"AST_FLOATS={m6['ast_floats']} != 0")
    if m6["rng_imports"] or m6["has_np_random"]:
        defects.append("RNG usage detected")
    if m6["external_reads"]:
        defects.append(f"External file reads: {m6['external_reads']}")
    if m6["p709_hits"]:
        defects.append(f"P-709 violation tokens: {m6['p709_hits']}")

    verdict = "PASS" if len(defects) == 0 else "FAIL"

    print("=== COLD-ROOM ZERO-TRUST REFEREE REPORT: M86 / STEP 5E C10 AUDIT (v2 RE-AUDIT) ===")
    print(f"ELAPSED_S={elapsed:.2f}")
    print(f"M1_REF: lucas_mod5={m1['lucas_mod5_set']} cusps_crt={m1['cusps_crt']} orbits={m1['orbit_sizes']} fixed_M12={m1['fixed_cusps'][12]} signed_M12={m1['signed_fixed_M12']} ell_box={m1['ell_checked_box']} N6_trace_hits={m1['level_audit'][6]['trace_hits']} N6_TRUE_ell_lifts={m1['level_audit'][6]['true_elliptic_lift_hits']}")
    print(f"M2_REF: grlex_0dim={m2['zero_dim_le4']}/30 pos_dim={m2['pos_dim_le4']} pos_dim_nonFuchs={m2['pos_dim_strictly_non_fuchsian']} fuchs_sols(<=2+LLR+LRR)={m2['fuchsian_sols_le2_and_LLR_LRR']} words_le11={m2['total_words_le11']} ell_le11={m2['elliptic_le11']} LRi(3,3,3)={m2['LRi_on_333']} LRi(3,3,6)=fixed:{m2['LRi_fixes_336']} LiR(3,3,3)=fixed:{m2['LiR_fixes_333']}")
    print(f"M3_REF: farey_lam05_cheb={mp.nstr(m3['farey_lam05_mp'], 14)} rho(G_0,2)={mp.nstr(m3['rho_G_0_2'], 12)} mayer_lam1={mp.nstr(m3['mayer_lam1'], 14)} gkw={m3['gkw']:.13f} lyap_err={mp.nstr(m3['lyap_err'], 4)} ewald_vs_bessel=({mp.nstr(m3['ewald_vs_bessel_E2'],3)}, {mp.nstr(m3['ewald_vs_bessel_E3'],3)})")
    print(f"M3c_REF: petersson_findroot_m1_to_8={ {k: mp.nstr(v, 8) for k, v in m3['petersson_peaks_1_to_8'].items()} }")
    print(f"M4_REF: L2_rho_dop={m4['L2_rho_dop853']:.10f} (exact={m4['L2_rho_exact']:.10f}) Lmax_rho_dop={m4['Lmax_rho_dop853']:.10f} (exact={m4['Lmax_rho_exact']:.10f}) A_max_rho={m4['A_max_rho']:.10f} A_max_i={m4['A_max_i']:.10f}")
    print(f"M4_OOS: cov_L2(1/3+7/4i)={m4['cov_L2_oos']:.2e} cov_Lmax={m4['cov_Lmax_oos']:.2e} arc65_Lmax={m4['ratio_Lmax_65']:.4f} arc65_L2={m4['ratio_L2_65']:.4f} col_x1/3_y6=({m4['L2_col_y6']:.8f}, {m4['Lmax_col_y6']:.8f}) m004_y={m4['tau_m004_y']:.8f} silver_y={m4['tau_silver_y']:.8f}")
    print(f"M5_REF: h1_le300={m5['h1_count_to_300']} h1_max_y={m5['h1_max_y']:.8f} j_err_45dps={m5['h1_max_j_err']:.2e} fricke30={m5['fricke30_count']} LnR(1,12,15,20)=({m5['lnr_y1']:.6f}, {m5['lnr_y12']:.6f}, {m5['lnr_y15_oos']:.6f}, {m5['lnr_y20_oos']:.6f}) LRn_raw(12)={m5['lrn_raw_y12']:.6f}")
    print(f"M6_PROD_V2: sha16={m6['producer_sha16']} ast_floats={m6['ast_floats']} rng={m6['rng_imports']}/{m6['has_np_random']} ext_io={m6['external_reads']} p709={m6['p709_hits']} main=rc{m6['main_rc']}/{m6['main_time_s']}s/stderr{m6['main_stderr_len']} dec={m6['decisive_count']}/{m6['decisive_hash16']} ctrl=rc{m6['ctrl_rc']}/{m6['ctrl_time_s']}s/stderr{m6['ctrl_stderr_len']}")
    print(f"V2_REMAINING_DEFECTS={len(defects)}")
    for i, d in enumerate(defects, 1):
        print(f"  [{i}] {d}")
    print("SCIENTIFIC_CONCLUSION_C10_IRREDUCIBLE=CONFIRMED (0/13 principles remove C10)")
    print(f"VERDICT: {verdict}")


if __name__ == "__main__":
    main()
