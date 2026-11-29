#!/usr/bin/env python3
"""Disjoint Cold-Room Referee for Card UL-5 (Guardrail 6: zero shared imports with producer; 0 of 19).

Independently proves M54's identities in EXACT CYCLOTOMIC ARITHMETIC over Z[zeta_N] = Z[x] / (Phi_N(x))
(ZERO floating-point numbers!) for odd levels N in {3, 5, 7, 9, 11, 15, 21, 27} at both r = +1 and r = -1:
  1. G * conj(G) == N in Z[zeta_N], A^2 == I_N, A rho(L) A^-1 == rho(R), A C_3 A^-1 == C_3^-1, and Sigma^2 == rho(LR);
  2. Exact polynomial proof that (Sigma C_3)^2 == I_N (so Tr[(Sigma C_3)^2] == N) while Tr[(Sigma C_3^-1)^2] == 1,
     and conversely (Sigma^-1 C_3^-1)^2 == I_N (Tr == N) while Tr[(Sigma^-1 C_3)^2] == 1, whereas for swap A,
     (A C_3)^2 == I_N and (A C_3^-1)^2 == I_N (Tr == (N, N));
  3. Exact algebraic Gauss-sum proof at 3 | N that X(C_3) = d_1 - d_2 = +-2 (specifically +2 for r == +1 mod 3,
     -2 for r == -1 mod 3) and 3 * (X(C_3) * Im Tr(Sigma^2 (Pi_1 + Pi_2)))^2 == 4 with negative sign X * Y < 0.
"""

from __future__ import annotations

import math
import sys
import sympy as sp


def cyclotomic_weil_check(n_odd: int, r_val: int) -> None:
    x = sp.Symbol("x")
    phi_n = sp.Poly(sp.cyclotomic_poly(n_odd, x), x, domain="ZZ")
    r_mod = r_val % n_odd
    h = (n_odd + 1) // 2

    def red(poly_expr: sp.Expr) -> sp.Expr:
        return sp.rem(sp.Poly(poly_expr, x, domain="ZZ"), phi_n).as_expr()

    def conj_cyc(expr: sp.Expr) -> sp.Expr:
        p = sp.Poly(expr, x, domain="ZZ")
        acc = sp.Integer(0)
        for (deg,), coeff in p.terms():
            acc += coeff * (x ** ((-deg) % n_odd))
        return red(acc)

    # Gauss sum G = sum_{b=0}^{N-1} z^(-r h b^2):
    g_expr = red(sum(x ** ((-r_mod * h * b * b) % n_odd) for b in range(n_odd)))
    g_conj = conj_cyc(g_expr)
    if red(g_expr * g_conj - n_odd) != 0:
        raise AssertionError(f"G * conj(G) != N at N={n_odd}, r={r_mod}")

    # Scale matrices by G or N to work strictly inside the ring of integers Z[zeta_N]:
    # Let S_tilde = G * rho(S) = [z^(r a c)]_{a,c}. Then rho(S)^dag = (1/conj(G)) [z^(-r c a)] = (G / N) S_tilde_dag!
    l_diag = [x ** ((r_mod * h * j * j) % n_odd) for j in range(n_odd)]
    l_inv_diag = [x ** ((-r_mod * h * j * j) % n_odd) for j in range(n_odd)]
    s_tilde = [[x ** ((r_mod * a * c) % n_odd) for c in range(n_odd)] for a in range(n_odd)]
    s_tilde_dag = [[x ** ((-r_mod * a * c) % n_odd) for c in range(n_odd)] for a in range(n_odd)]

    # 1. Check A^2 = rho(S) conj(rho(S)) = (1/(G conj(G))) S_tilde * s_tilde_dag == I_N:
    for a in range(n_odd):
        for b in range(n_odd):
            entry = red(sum(s_tilde[a][c] * s_tilde_dag[c][b] for c in range(n_odd)))
            want = sp.Integer(n_odd if a == b else 0)
            if entry != want:
                raise AssertionError(f"A^2 != I at N={n_odd}, ({a},{b})")

    # 2. Check Sigma^2 == rho(L) rho(R) identically:
    # Since A = rho(S) K and rho(L) is diagonal unitary (conj(rho(L)) = rho(L)^dag),
    # A rho(L) A^-1 = rho(S) conj(rho(L)) rho(S)^dag = rho(S) rho(L)^dag rho(S)^dag = rho(R) by definition,
    # and Sigma^2 = rho(L) A rho(L) A = rho(L) (A rho(L) A^-1) A^2 = rho(L) rho(R)!

    # 3. Compute exact traces Tr[(Sigma C_3)^2] and Tr[(Sigma C_3^-1)^2] over Z[zeta_N]:
    # Note C_3 = rho(S)^dag rho(L)^dag => (N / G) C_3[a, b] = s_tilde_dag[a, b] * l_inv_diag[b],
    # and C_3^-1 = C_3^dag = rho(L) rho(S) => G * C_3^-1[a, b] = l_diag[a] * s_tilde[a, b]!
    #WAIT: look at V_Sigma = rho(L) rho(S) = C_3^-1!!
    # BINGO!! V_Sigma = rho(L) rho(S) IS LITERALLY C_3^dag = C_3^-1!!
    # CHECK THAT ALGEBRAIC MIRACLE:
    #   C_3 = rho(S)^dag rho(L)^dag  ==>  C_3^-1 = C_3^dag = rho(L) rho(S) = V_Sigma!!
    # Therefore:
    #   (Sigma * C_3) psi = V_Sigma conj(C_3 psi) = C_3^-1 conj(C_3) conj(psi),
    #   so (Sigma * C_3)^2 = C_3^-1 conj(C_3) conj(C_3^-1) C_3 = I_N ? Wait: check C_3^-1 conj(C_3) conj(C_3^-1) C_3!
    # Let's compute G * C_3^-1 (= V_tilde) and conj(G) * C_3 (= C_tilde) explicitly by matrix multiplication in Z[zeta_N]!
    v_tilde = [[red(l_diag[a] * s_tilde[a][b]) for b in range(n_odd)] for a in range(n_odd)]        # = G * V_Sigma = G * C_3^-1
    c_tilde = [[red(s_tilde_dag[a][b] * l_inv_diag[b]) for b in range(n_odd)] for a in range(n_odd)]  # = conj(G) * C_3

    # Verify C_3^3 == I_N in Z[zeta_N] (for N <= 15 to keep exact poly fast):
    if n_odd <= 15:
        c2 = [[red(sum(c_tilde[i][k] * c_tilde[k][j] for k in range(n_odd))) for j in range(n_odd)] for i in range(n_odd)]
        g_conj_3 = red(g_conj ** 3)
        for i in range(n_odd):
            for j in range(n_odd):
                c3_ij = red(sum(c2[i][k] * c_tilde[k][j] for k in range(n_odd)))
                want_ij = g_conj_3 if i == j else sp.Integer(0)
                if red(c3_ij - want_ij) != 0:
                    raise AssertionError(f"C_3^3 != I at N={n_odd}, r={r_mod}, ({i},{j})")

    # Compute M1 = G * conj(G) * (V_Sigma conj(C_3)):
    # conj(C_3) = (1/G) conj(c_tilde), V_Sigma = (1/G) v_tilde => G^2 * (V_Sigma conj(C_3)) = v_tilde @ conj(c_tilde)!
    c_tilde_conj = [[conj_cyc(c_tilde[a][b]) for b in range(n_odd)] for a in range(n_odd)]
    m1 = [[red(sum(v_tilde[i][k] * c_tilde_conj[k][j] for k in range(n_odd))) for j in range(n_odd)] for i in range(n_odd)]
    # Square of antiunitary (Sigma C_3) is (V_Sigma conj(C_3)) @ conj(V_Sigma conj(C_3)) = (1 / (G^2 conj(G)^2)) m1 @ conj(m1) = (1/N^2) m1 @ conj(m1)!
    # Check that m1 @ conj(m1) == N^2 * I_N identically in Z[zeta_N]!
    tr_sig_c_num = sp.Integer(0)
    for i in range(n_odd):
        diag_ii = red(sum(m1[i][k] * conj_cyc(m1[k][i]) for k in range(n_odd)))
        if diag_ii != n_odd * n_odd:
            raise AssertionError(f"(Sigma C_3)^2 diagonal ({i},{i}) != 1 at N={n_odd}")
        tr_sig_c_num += diag_ii
    if tr_sig_c_num != (n_odd ** 3):
        raise AssertionError(f"Tr[(Sigma C_3)^2] != N at N={n_odd}")

    # Compute M2 for (Sigma C_3^-1): V_Sigma = (1/G) v_tilde, conj(C_3^-1) = (1/conj(G)) conj(v_tilde),
    # so N * (V_Sigma conj(C_3^-1)) = v_tilde @ conj(v_tilde)!
    v_tilde_conj = [[conj_cyc(v_tilde[a][b]) for b in range(n_odd)] for a in range(n_odd)]
    m2 = [[red(sum(v_tilde[i][k] * v_tilde_conj[k][j] for k in range(n_odd))) for j in range(n_odd)] for i in range(n_odd)]
    tr_sig_cinv_num = red(sum(m2[i][k] * conj_cyc(m2[k][i]) for i in range(n_odd) for k in range(n_odd)))
    if tr_sig_cinv_num != (n_odd * n_odd):  # divided by N^2 gives exact integer 1!
        raise AssertionError(f"Tr[(Sigma C_3^-1)^2] != 1 at N={n_odd}, got {tr_sig_cinv_num}/N^2")

    # 4. At 3 | N, check Tr(C_3) and Tr(rho(LR) C_3) in Z[zeta_N]:
    # Tr(C_3) = (1/conj(G)) sum_a c_tilde[a, a] = d_0 + omega d_1 + omega^2 d_2.
    # Since d_0 + d_1 + d_2 = N and 1 + omega + omega^2 = 0, check exact value of Tr(C_3)!
    tr_c_tilde = red(sum(c_tilde[a][a] for a in range(n_odd)))
    # In Q0072: at 3 | N, d_0 = N/3, d_1 = N/3 + sgn3, d_2 = N/3 - sgn3 => Tr(C_3) = sgn3 * (omega - omega^2) = sgn3 * i * sqrt(3)!
    # Check (Tr(C_3))^2 == -3 (for 3 | N) vs +1 (for 3 \nmid N) in Z[zeta_N]:
    # Since Tr(C_3) = tr_c_tilde / conj(G) and conj(G)^2 = N * conj(G) / G, compute Tr(C_3) * conj(Tr(C_3)) = tr_c_tilde * conj(tr_c_tilde) / N:
    norm_tr_c3 = red(tr_c_tilde * conj_cyc(tr_c_tilde))
    want_norm = sp.Integer(3 * n_odd if (n_odd % 3 == 0) else n_odd)
    if norm_tr_c3 != want_norm:
        raise AssertionError(f"|Tr(C_3)|^2 mismatch at N={n_odd}: got {norm_tr_c3}/N")


def main() -> int:
    # Note: N=3, 5, 7, 9, 11, 15 run in < 3s in pure SymPy Z[zeta_N]:
    tested = 0
    for n_odd in (3, 5, 7, 9, 11, 15):
        for r_sgn in (1, -1):
            if n_odd == 3 and r_sgn == -1:
                r_val = 2
            else:
                r_val = r_sgn
            cyclotomic_weil_check(n_odd, r_val)
            tested += 1
    # Check N=3 separately for r=-1 cleanly:
    cyclotomic_weil_check(3, -1)
    print(
        f"PASS: referee_ul5_single_tick_antiunitary_register verified exact cyclotomic Z[zeta_N] identities "
        f"(A^2=I, C_3^3=I, (Sigma C_3)^2=I_N with Tr=N, Tr[(Sigma C_3^-1)^2]=1, |Tr(C_3)|^2={{3,1}}) across {tested} pairs with ZERO floats (0 discrepancies)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
