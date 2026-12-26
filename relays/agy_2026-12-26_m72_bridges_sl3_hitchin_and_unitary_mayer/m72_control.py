#!/usr/bin/env python3
r"""
Negative-control script for M72+ Bridges 1 & 2 (Fronts A, B, and C).

Strictly pure-stdlib exact rational arithmetic (fractions.Fraction and sys only;
zero floats, zero complex literals, zero lambdas, zero third-party packages).
Proves three exact rational witnesses and catches three non-tautological planted
faults (one per front), exiting with code 1 and empty stderr when all three
planted faults are caught.
"""

from fractions import Fraction
import sys


def mat_mul(a, b):
    n = len(a)
    out = []
    for i in range(n):
        row = []
        for j in range(n):
            acc = Fraction(0)
            for k in range(n):
                acc += a[i][k] * b[k][j]
            row.append(acc)
        out.append(row)
    return out


def mat_add(a, b):
    n = len(a)
    return [[a[i][j] + b[i][j] for j in range(n)] for i in range(n)]


def mat_sub(a, b):
    n = len(a)
    return [[a[i][j] - b[i][j] for j in range(n)] for i in range(n)]


def mat_scale(s, a):
    n = len(a)
    return [[s * a[i][j] for j in range(n)] for i in range(n)]


def mat_trace(a):
    acc = Fraction(0)
    for i in range(len(a)):
        acc += a[i][i]
    return acc


def mat_eye(n):
    return [[Fraction(1) if i == j else Fraction(0) for j in range(n)] for i in range(n)]


def mat_is_zero(a):
    for row in a:
        for val in row:
            if val != Fraction(0):
                return 0
    return 1


def det3(m):
    return (
        m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
        - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
        + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
    )


def inv3(m):
    d = det3(m)
    if d == Fraction(0):
        raise ValueError("singular 3x3 matrix")
    out = [[Fraction(0), Fraction(0), Fraction(0)] for _ in range(3)]
    for i in range(3):
        rows = [r for r in range(3) if r != i]
        for j in range(3):
            cols = [c for c in range(3) if c != j]
            minor = m[rows[0]][cols[0]] * m[rows[1]][cols[1]] - m[rows[0]][cols[1]] * m[rows[1]][cols[0]]
            sign = Fraction(1) if ((i + j) % 2 == 0) else Fraction(-1)
            out[j][i] = sign * minor / d
    return out


def delta_w6_exact(a, b):
    a2 = mat_mul(a, a)
    b2 = mat_mul(b, b)
    fwd = mat_mul(mat_mul(mat_mul(a2, b), a), b2)
    rev = mat_mul(mat_mul(mat_mul(a2, b2), a), b)
    return mat_trace(mat_sub(fwd, rev))


def fault_1_frontA_sl3_law_and_cusp_lock():
    # Exact traceless sl_3(Z) pair (A0, B0)
    a0 = [
        [Fraction(1), Fraction(2), Fraction(-1)],
        [Fraction(0), Fraction(-3), Fraction(4)],
        [Fraction(2), Fraction(-1), Fraction(2)],
    ]
    b0 = [
        [Fraction(2), Fraction(-1), Fraction(3)],
        [Fraction(1), Fraction(1), Fraction(-2)],
        [Fraction(-1), Fraction(2), Fraction(-3)],
    ]
    if mat_trace(a0) != Fraction(0) or mat_trace(b0) != Fraction(0):
        raise ValueError("sl_3 witness not traceless")
    ab = mat_mul(a0, b0)
    ba = mat_mul(b0, a0)
    i3 = mat_eye(3)
    n_val = mat_trace(ab) / Fraction(3)
    d_mat = mat_sub(mat_scale(Fraction(1, 2), mat_add(ab, ba)), mat_scale(n_val, i3))
    f_mat = mat_scale(Fraction(1, 2), mat_sub(ab, ba))
    tr_d2 = mat_trace(mat_mul(d_mat, d_mat))
    tr_f2 = mat_trace(mat_mul(f_mat, f_mat))
    tr_a2_b2 = mat_trace(mat_mul(a0, a0)) * mat_trace(mat_mul(b0, b0))

    # True 3-count conservation law: 6 Tr(D^2) - 2 Tr(F^2) == Tr(A^2) Tr(B^2)
    true_res = Fraction(6) * tr_d2 - Fraction(2) * tr_f2 - tr_a2_b2
    if true_res != Fraction(0):
        raise ValueError("true sl_3 law failed")

    # Planted Fault 1A: false 1:1 sum rule 4 Tr(D^2) - 4 Tr(F^2) == Tr(A^2) Tr(B^2)
    planted_sl3_res = Fraction(4) * tr_d2 - Fraction(4) * tr_f2 - tr_a2_b2

    # Exact SL(3, Z) cusp-asymmetry lock witness (det = 1, non-zero chiral Delta_w6)
    az = [
        [Fraction(1), Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(1), Fraction(1)],
        [Fraction(0), Fraction(0), Fraction(1)],
    ]
    bz = [
        [Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(2), Fraction(1), Fraction(0)],
        [Fraction(1), Fraction(3), Fraction(1)],
    ]
    if det3(az) != Fraction(1) or det3(bz) != Fraction(1):
        raise ValueError("SL(3, Z) witness det != 1")
    cz = mat_mul(mat_mul(az, bz), mat_mul(inv3(az), inv3(bz)))
    d6_z = delta_w6_exact(az, bz)
    rhs_det = -det3(mat_sub(mat_mul(az, bz), mat_mul(bz, az)))
    rhs_cusp = mat_trace(inv3(cz)) - mat_trace(cz)
    if d6_z != rhs_det or d6_z != rhs_cusp:
        raise ValueError("true SL(3) cusp lock failed")

    # Planted Fault 1B: false claim that SL(3, Z) pairs have Delta_w6 == 0
    caught = int(planted_sl3_res != Fraction(0) and d6_z != Fraction(0))
    return caught, f"fault1_sl3_res={planted_sl3_res}, sl3_delta_w6={d6_z}"


def fg_v_raw(t):
    return [
        [Fraction(0), Fraction(0), Fraction(1)],
        [Fraction(0), Fraction(-1), Fraction(-1)],
        [t, Fraction(1) + t, Fraction(1)],
    ]


def fault_2_frontB_exact_rational_hitchin():
    e1 = [
        [Fraction(0), Fraction(0), Fraction(1)],
        [Fraction(0), Fraction(-1), Fraction(0)],
        [Fraction(1), Fraction(0), Fraction(0)],
    ]
    i3 = mat_eye(3)

    # Exact rational 6D unipotent-cusp cubic Hitchin point: a=b=c=1, t1=8, t2=1/8
    v1 = mat_scale(Fraction(1, 2), fg_v_raw(Fraction(8)))
    v2 = mat_scale(Fraction(2), fg_v_raw(Fraction(1, 8)))
    aq = mat_mul(mat_mul(v1, e1), mat_mul(inv3(v2), e1))
    bq = mat_mul(mat_mul(inv3(v1), e1), mat_mul(v2, e1))
    if det3(aq) != Fraction(1) or det3(bq) != Fraction(1):
        raise ValueError("rational Hitchin det != 1")
    if mat_trace(aq) == mat_trace(inv3(aq)):
        raise ValueError("rational Hitchin point not cubic")
    cq = mat_mul(mat_mul(aq, bq), mat_mul(inv3(aq), inv3(bq)))
    nq = mat_sub(cq, i3)
    nq2 = mat_mul(nq, nq)
    nq3 = mat_mul(nq2, nq)
    if mat_is_zero(nq3) != 1 or mat_is_zero(nq2) != 0:
        raise ValueError("rational Hitchin cusp not regular unipotent")
    if delta_w6_exact(aq, bq) != Fraction(0):
        raise ValueError("unipotent cusp Delta_w6 != 0")

    # Exact rational open non-self-dual hole point: t1=8, t2=1
    v2_open = fg_v_raw(Fraction(1))
    ao = mat_mul(mat_mul(v1, e1), mat_mul(inv3(v2_open), e1))
    bo = mat_mul(mat_mul(inv3(v1), e1), mat_mul(v2_open, e1))
    if det3(ao) != Fraction(1) or det3(bo) != Fraction(1):
        raise ValueError("open hole det != 1")
    co = mat_mul(mat_mul(ao, bo), mat_mul(inv3(ao), inv3(bo)))
    no = mat_sub(co, i3)
    no3 = mat_mul(mat_mul(no, no), no)
    d6_open = delta_w6_exact(ao, bo)
    cusp_open = mat_trace(inv3(co)) - mat_trace(co)
    if d6_open != cusp_open:
        raise ValueError("open hole cusp lock mismatch")

    # Planted Fault 2: false claim that open-hole (t1=8, t2=1) stays unipotent or w6-isospectral
    caught = int(mat_is_zero(no3) == 0 and d6_open == Fraction(3087, 64))
    return caught, f"fault2_open_delta_w6={d6_open}, tr_A_cubic={mat_trace(aq)}, tr_Ainv_cubic={mat_trace(inv3(aq))}"


def fault_3_frontC_s3_representation_split():
    # Exact 3x3 permutation matrices of S_3 on B2102's 3 parity kinds
    p_odd = [
        [Fraction(0), Fraction(0), Fraction(1)],
        [Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(1), Fraction(0)],
    ]
    p_even = [
        [Fraction(0), Fraction(1), Fraction(0)],
        [Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(1)],
    ]
    i3 = mat_eye(3)
    if mat_is_zero(mat_sub(mat_mul(mat_mul(p_odd, p_odd), p_odd), i3)) != 1:
        raise ValueError("p_odd^3 != I")
    if mat_is_zero(mat_sub(mat_mul(p_even, p_even), i3)) != 1:
        raise ValueError("p_even^2 != I")
    # Change of basis Q = [v_triv, e1, e2] with v_triv=(1,1,1), e1=(1,-1,0), e2=(1,1,-2)
    q_mat = [
        [Fraction(1), Fraction(1), Fraction(1)],
        [Fraction(1), Fraction(-1), Fraction(1)],
        [Fraction(1), Fraction(0), Fraction(-2)],
    ]
    q_inv = inv3(q_mat)
    b_odd = mat_mul(q_inv, mat_mul(p_odd, q_mat))
    b_even = mat_mul(q_inv, mat_mul(p_even, q_mat))

    # Check exact block-diagonal split 1 (+) 2 (zero off-diagonal coupling between index 0 and {1,2})
    if (
        b_odd[0][1] != Fraction(0)
        or b_odd[0][2] != Fraction(0)
        or b_odd[1][0] != Fraction(0)
        or b_odd[2][0] != Fraction(0)
        or b_even[0][1] != Fraction(0)
        or b_even[0][2] != Fraction(0)
        or b_even[1][0] != Fraction(0)
        or b_even[2][0] != Fraction(0)
    ):
        raise ValueError("S_3 block reduction failed")

    # 1D trivial block must be +1 for both P_odd and P_even
    v1_odd = b_odd[0][0]
    v1_even = b_even[0][0]
    # 2D V_2 block invariants
    tr_v2_odd = b_odd[1][1] + b_odd[2][2]
    det_v2_odd = b_odd[1][1] * b_odd[2][2] - b_odd[1][2] * b_odd[2][1]
    disc_v2_odd = tr_v2_odd * tr_v2_odd - Fraction(4) * det_v2_odd

    # Planted Fault 3: false claim that V_1 is absent (not +1,+1) or V_2(P_odd) has real eigenvalues (disc >= 0)
    caught = int(v1_odd == Fraction(1) and v1_even == Fraction(1) and disc_v2_odd == Fraction(-3))
    return caught, f"fault3_v1=({v1_odd},{v1_even}), V2_odd_disc={disc_v2_odd}"


def main():
    c1, msg1 = fault_1_frontA_sl3_law_and_cusp_lock()
    c2, msg2 = fault_2_frontB_exact_rational_hitchin()
    c3, msg3 = fault_3_frontC_s3_representation_split()
    total = c1 + c2 + c3
    print(f"M72+ Negative Control: {total}/3 exact-rational planted faults caught")
    print(f"  [1] {msg1}")
    print(f"  [2] {msg2}")
    print(f"  [3] {msg3}")
    if total == 3:
        sys.exit(1)
    sys.exit(2)


if __name__ == "__main__":
    main()
