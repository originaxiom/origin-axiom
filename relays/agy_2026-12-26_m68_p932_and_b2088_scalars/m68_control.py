#!/usr/bin/env python3
"""
Standalone Pure-Stdlib Negative Control (M68 — P-932 & B2088 Scalars / MC / W_3 Filter).

Imports strictly Python stdlib (fractions, sys). Zero third-party packages,
zero AST float/complex/lambda. Catches 3 of 3 planted mathematical faults and exits 1
with 0 stderr bytes under both `python3 -W error::SyntaxWarning -B` and `python3 -I -B`.
"""

from fractions import Fraction
import sys


def zk_z2_normal_form(word, k):
    """Exact normal form in free product Z_k * Z_2 = <x, T | x^k = 1, T^2 = 1>."""
    st = []
    for sym, exp in word:
        if sym == "x":
            e = exp % k
            if e == 0:
                continue
            if st and st[-1][0] == "x":
                ne = (st[-1][1] + e) % k
                st.pop()
                if ne:
                    st.append(("x", ne))
            else:
                st.append(("x", e))
        else:
            e = exp % 2
            if e == 0:
                continue
            if st and st[-1][0] == "T":
                st.pop()
            else:
                st.append(("T", 1))
    return tuple(st)


def grassmann_wedge(m1, m2):
    if m1 & m2:
        return 0, 0
    inv = 0
    for i in range(5):
        if (m1 >> i) & 1:
            inv += bin(m2 & ((1 << i) - 1)).count("1")
    return (-1 if (inv & 1) else 1), (m1 | m2)


def exact_superbracket(d1, d2):
    out = {}
    for (m1, a1), v1 in d1.items():
        p1 = (bin(m1).count("1") - 1) & 1
        for (m2, a2), v2 in d2.items():
            p2 = (bin(m2).count("1") - 1) & 1
            if (m2 >> a1) & 1:
                sd = -1 if (bin(m2 & ((1 << a1) - 1)).count("1") & 1) else 1
                sw, mw = grassmann_wedge(m1, m2 ^ (1 << a1))
                if sw:
                    out[(mw, a2)] = out.get((mw, a2), Fraction(0)) + v1 * v2 * sd * sw
            if (m1 >> a2) & 1:
                sd = -1 if (bin(m1 & ((1 << a2) - 1)).count("1") & 1) else 1
                sw, mw = grassmann_wedge(m2, m1 ^ (1 << a2))
                if sw:
                    sgn = -(-1 if (p1 & p2) else 1)
                    out[(mw, a1)] = out.get((mw, a1), Fraction(0)) + v1 * v2 * sgn * sd * sw
    return {k: v for k, v in out.items() if v != 0}


def fault_1_planted_llf_nonconjugate():
    """Planted Fault 1: falsely claims T and [x, y] T are non-conjugate on single-syllable
    LLF (k = 3). Caught because alpha_{LLF}(x) = y x^3, alpha_{LLF}(y) = x gives
    (x y) alpha_{LLF}((x y)^-1) T = x y x^-4 y^-1 T, which reduces modulo x^3 = 1
    in Gamma_{LLF} = Z_3 * Z_2 (y = T x T) to [x, y] T (and fails mod x^4 = 1)."""
    k = 3
    y_tok = [("T", 1), ("x", 1), ("T", 1)]
    y_inv = [("T", 1), ("x", -1), ("T", 1)]
    lhs = [("x", 1)] + y_tok + [("x", -(k + 1))] + y_inv + [("T", 1)]
    rhs = [("x", 1)] + y_tok + [("x", -1)] + y_inv + [("T", 1)]
    nf_l = zk_z2_normal_form(lhs, k)
    nf_r = zk_z2_normal_form(rhs, k)
    nf_l_kp1 = zk_z2_normal_form(lhs, k + 1)
    nf_r_kp1 = zk_z2_normal_form(rhs, k + 1)
    planted_claim_nonconjugate = 1
    actual_nonconjugate = 0 if (nf_l == nf_r and nf_l_kp1 != nf_r_kp1) else 1
    if planted_claim_nonconjugate != actual_nonconjugate:
        print(f"FAULT 1 CAUGHT: LLF (k=3) has (xy)T(xy)^-1 == [x,y]T == {nf_l} mod x^3=1 (fails mod x^4=1); conjugate.")
        return 1
    return 0


def fault_2_planted_mc_h5bar_h45_zero():
    """Planted Fault 2: falsely claims neutral Higgs VEVs H_5bar and H_45 in B2088 Reading B
    satisfy {H_5bar, H_45} = 0. Caught by exact rational superbracket giving diag(-1,-1,-1,3,0) = 3 Q_em."""
    H_5bar = {(0, 4): Fraction(1)}
    H_45 = {
        ((1 << 0) | (1 << 4), 0): Fraction(1),
        ((1 << 1) | (1 << 4), 1): Fraction(1),
        ((1 << 2) | (1 << 4), 2): Fraction(1),
        ((1 << 3) | (1 << 4), 3): Fraction(-3),
    }
    br = exact_superbracket(H_5bar, H_45)
    diag = [br.get((1 << i, i), Fraction(0)) for i in range(5)]
    planted_claim_zero = [Fraction(0)] * 5
    if diag != planted_claim_zero:
        print(f"FAULT 2 CAUGHT: {{H_5bar, H_45}} = diag{[int(x) for x in diag]} = 3*Q_em != 0.")
        return 1
    return 0


def fault_3_planted_color_triplet_survives_w3():
    """Planted Fault 3: falsely claims a color-triplet scalar (3, 1) from 5 survives
    in H^0 under W_3 = diag(w, w, w, 1, 1). Caught by evaluating W_3 directly on the
    explicit weight vector e_0 = (1, 0, 0, 0, 0) of the fundamental 5."""
    w3_diag_exp = (1, 1, 1, 0, 0)  # exponents of exp(2*pi*i / 3) in W_3
    triplet_weight = (1, 0, 0, 0, 0)  # first color state of (3, 1)_{-1/3} in 5
    w3_phase = sum(a * b for a, b in zip(w3_diag_exp, triplet_weight)) % 3
    planted_claim_h0_light = 1
    actual_h0_light = 1 if w3_phase == 0 else 0
    if planted_claim_h0_light != actual_h0_light:
        print(f"FAULT 3 CAUGHT: color triplet weight {triplet_weight} has W_3 phase = {w3_phase} != 0 mod 3 (lifted to KK mass).")
        return 1
    return 0


def main():
    caught = (
        fault_1_planted_llf_nonconjugate()
        + fault_2_planted_mc_h5bar_h45_zero()
        + fault_3_planted_color_triplet_survives_w3()
    )
    print(f"Control summary: {caught}/3 planted faults caught.")
    return 1 if caught == 3 else 0


if __name__ == "__main__":
    sys.exit(main())
