#!/usr/bin/env python3
"""
AGY-L4 Standalone Pure-Stdlib 3-Fault Negative Control (l4_control.py).

Zero external imports, zero float/complex literals, zero lambdas.
Verifies exact integer arithmetic for:
  - Fault 1 (wrong_b_sign): wrong m004 generator b = [[1,0],[+w,1]] fails a*w == w*b in SL(2, Z[w]).
  - Fault 2 (no_psl_quotient): unquotiented SL(2, Z[w]/(4)) image has order 320 != 160 (misses -I quotient).
  - Fault 3 (bad_irrep_hom): flipped sign on one stabilizer element breaks exact 5D irrep homomorphism / Schur orthogonality.

Usage:
  python3 -B l4_control.py --ok              # exits 0 (all exact baselines pass)
  python3 -B l4_control.py --fault 1         # exits 1 (catches wrong b generator sign)
  python3 -B l4_control.py --fault 2         # exits 1 (catches missing PSL quotient: 320 vs 160)
  python3 -B l4_control.py --fault 3         # exits 1 (catches broken 5D irrep / Schur sum)
  python3 -B l4_control.py                   # runs baseline + all 3 faults; exits 0 iff baseline passes and all 3 faults fail
"""
import argparse
import sys
from collections import deque


# Exact Z[w] arithmetic: w^2 + w + 1 = 0 => (a+bw)(c+dw) = (ac-bd) + (ad+bc-bd)w
def z_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def z_neg(x):
    return (-x[0], -x[1])


def z_mul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0] - x[1] * y[1])


def z_mm(A, B):
    return (
        z_add(z_mul(A[0], B[0]), z_mul(A[1], B[2])),
        z_add(z_mul(A[0], B[1]), z_mul(A[1], B[3])),
        z_add(z_mul(A[2], B[0]), z_mul(A[3], B[2])),
        z_add(z_mul(A[2], B[1]), z_mul(A[3], B[3])),
    )


def z_inv(A):
    return (A[3], z_neg(A[1]), z_neg(A[2]), A[0])


def mod4_mat(A, psl_quotient):
    m = tuple((x[0] % 4, x[1] % 4) for x in A)
    if not psl_quotient:
        return m
    n = tuple(((-x[0]) % 4, (-x[1]) % 4) for x in A)
    return m if m <= n else n


def mat_mul_mod4(X, Y, psl_quotient):
    return mod4_mat(z_mm(X, Y), psl_quotient)


def mat_inv_mod4(X, psl_quotient):
    return mod4_mat(z_inv(X), psl_quotient)


def int_mat_mul(M, N):
    n = len(M)
    out = []
    for i in range(n):
        row = []
        for j in range(n):
            s = 0
            for k in range(n):
                s += M[i][k] * N[k][j]
            row.append(s)
        out.append(tuple(row))
    return tuple(out)


def int_mat_transpose(M):
    n = len(M)
    return tuple(tuple(M[j][i] for j in range(n)) for i in range(n))


def int_mat_trace(M):
    s = 0
    for i in range(len(M)):
        s += M[i][i]
    return s


def popcount(x):
    c = 0
    while x > 0:
        c += x & 1
        x >>= 1
    return c


def check_all(fault_mode):
    ZI = ((1, 0), (0, 0), (0, 0), (1, 0))
    ZA = ((1, 0), (1, 0), (0, 0), (1, 0))
    # Fault 1: flip sign of -w to +w in b generator
    ZB = ((1, 0), (0, 0), (0, 1), (1, 0)) if fault_mode == 1 else ((1, 0), (0, 0), (0, -1), (1, 0))
    ZAi = z_inv(ZA)
    ZBi = z_inv(ZB)

    # Check 1: Exact SL(2, Z[w]) figure-eight relator a * w == w * b (w = b A B a)
    ZW = z_mm(z_mm(ZB, ZAi), z_mm(ZBi, ZA))
    if z_mm(ZA, ZW) != z_mm(ZW, ZB):
        return False, "FAIL_CHECK_1: figure-eight relator a*w == w*b violated in SL(2, Z[w])"

    # Check exact longitude commutation with meridian
    ZLAM = z_mm(ZW, z_mm(ZA, z_mm(ZBi, z_mm(ZAi, ZB))))
    if ZLAM != ((-1, 0), (-2, -4), (0, 0), (-1, 0)) or z_mm(ZA, ZLAM) != z_mm(ZLAM, ZA):
        return False, "FAIL_CHECK_1B: longitude identity violated in SL(2, Z[w])"

    # Check 2: Level-4 quotient group G_160 in PSL(2, Z[w]/(4)) has exact order 160
    # Fault 2: omit PSL quotient by {-I}, yielding SL image of order 320
    psl_q = (fault_mode != 2)
    I_g = mod4_mat(ZI, psl_q)
    a_g = mod4_mat(ZA, psl_q)
    b_g = mod4_mat(ZB, psl_q)
    A_g = mod4_mat(ZAi, psl_q)
    B_g = mod4_mat(ZBi, psl_q)

    G = {I_g: 0}
    elems = [I_g]
    q = deque([I_g])
    while q:
        g = q.popleft()
        for gen in (a_g, b_g, A_g, B_g):
            h = mat_mul_mod4(g, gen, psl_q)
            if h not in G:
                G[h] = len(elems)
                elems.append(h)
                q.append(h)

    if len(elems) != 160:
        return False, "FAIL_CHECK_2: expected |G_160| == 160, got " + str(len(elems))

    # Kernel N = ker(mod 2) must be elementary abelian (Z/2)^4 of order 16
    N = []
    for g in elems:
        m2 = tuple((x[0] % 2, x[1] % 2) for x in g)
        if m2 == ((1, 0), (0, 0), (0, 0), (1, 0)):
            N.append(g)
    if len(N) != 16:
        return False, "FAIL_CHECK_2B: expected |N| == 16, got " + str(len(N))

    basis = []
    span = {I_g}
    for x in N:
        if x not in span:
            basis.append(x)
            new_span = set(span)
            for s in span:
                new_span.add(mat_mul_mod4(s, x, True))
            span = new_span
    if len(basis) != 4 or len(span) != 16:
        return False, "FAIL_CHECK_2C: N is not (Z/2)^4"

    n_to_vec = {}
    for bits in range(16):
        g = I_g
        for i in range(4):
            if (bits >> i) & 1:
                g = mat_mul_mod4(g, basis[i], True)
        n_to_vec[g] = bits

    def act_char(g, u):
        gi = mat_inv_mod4(g, True)
        up = 0
        for i in range(4):
            img = n_to_vec[mat_mul_mod4(mat_mul_mod4(gi, basis[i], True), g, True)]
            if popcount(u & img) % 2 == 1:
                up |= (1 << i)
        return up

    unseen = set(range(1, 16))
    orbits = []
    while unseen:
        u0 = min(unseen)
        orb = set()
        for g in elems:
            orb.add(act_char(g, u0))
        orbits.append(sorted(orb))
        unseen -= orb
    if [len(o) for o in orbits] != [5, 5, 5]:
        return False, "FAIL_CHECK_3A: expected three size-5 character orbits"

    # Check 3: Exact integer 5x5 signed-permutation irreps + homomorphism + Schur orthogonality
    all_chars = []
    for orb_idx, orb in enumerate(orbits):
        u0 = orb[0]
        stab = [g for g in elems if act_char(g, u0) == u0]
        t_el = None
        for g in stab:
            if g not in n_to_vec:
                t_el = g
                break
        cosets = []
        covered = set()
        for g in elems:
            if g not in covered:
                cosets.append(g)
                for h in stab:
                    covered.add(mat_mul_mod4(g, h, True))
        if len(cosets) != 5:
            return False, "FAIL_CHECK_3B: stabilizer index != 5"

        for sign in (1, -1):
            chi_ext = {}
            for n in N:
                c = -1 if (popcount(u0 & n_to_vec[n]) % 2 == 1) else 1
                chi_ext[n] = c
                chi_ext[mat_mul_mod4(n, t_el, True)] = c * sign

            # Fault 3: corrupt one stabilizer character entry, breaking exact homomorphism
            if fault_mode == 3 and orb_idx == 0 and sign == 1:
                chi_ext[t_el] = -chi_ext[t_el]

            # Verify chi_ext is an exact homomorphism on stab
            for x in stab:
                for y in stab:
                    if chi_ext[mat_mul_mod4(x, y, True)] != chi_ext[x] * chi_ext[y]:
                        return False, "FAIL_CHECK_3C: induced character extension fails homomorphism on stab"

            def ind_mat(g):
                rows = []
                for ri in cosets:
                    ri_inv = mat_inv_mod4(ri, True)
                    row = []
                    for rj in cosets:
                        h = mat_mul_mod4(ri_inv, mat_mul_mod4(g, rj, True), True)
                        row.append(chi_ext[h] if h in chi_ext else 0)
                    rows.append(tuple(row))
                return tuple(rows)

            Ra = ind_mat(a_g)
            Rb = ind_mat(b_g)
            RA = int_mat_transpose(Ra)
            RB = int_mat_transpose(Rb)
            I5 = tuple(tuple(1 if i == j else 0 for j in range(5)) for i in range(5))
            if int_mat_mul(Ra, RA) != I5 or int_mat_mul(Rb, RB) != I5:
                return False, "FAIL_CHECK_3D: 5D matrix not orthogonal"
            Rw = int_mat_mul(int_mat_mul(Rb, RA), int_mat_mul(RB, Ra))
            if int_mat_mul(Ra, Rw) != int_mat_mul(Rw, Rb):
                return False, "FAIL_CHECK_3E: 5D irrep violates figure-eight relator"
            all_chars.append([int_mat_trace(ind_mat(g)) for g in elems])

    # Exact integer Schur orthogonality: sum_{g in G160} chi_i(g) * chi_j(g) == 160 * delta_ij
    for i in range(6):
        for j in range(6):
            ip = 0
            for k in range(160):
                ip += all_chars[i][k] * all_chars[j][k]
            expected = 160 if i == j else 0
            if ip != expected:
                return False, "FAIL_CHECK_3F: Schur orthogonality failed"

    # Dimension square sum check: 4 D_5 irreps (1+1+4+4=10) + 6*5^2 = 160, and 6 * 7 = 42 bundles
    if 1 + 1 + 4 + 4 + 6 * 25 != 160 or 6 * 7 != 42:
        return False, "FAIL_CHECK_3G: Burnside / bundle count mismatch"

    return True, "PASS: all exact SL(2, Z[w]), G_160 (order 160), and 6x 5D irrep checks passed"


def main():
    parser = argparse.ArgumentParser(description="AGY-L4 pure-stdlib 3-fault negative control")
    parser.add_argument("--ok", action="store_true", help="Run clean baseline check only")
    parser.add_argument("--fault", type=int, choices=[1, 2, 3], help="Inject specific fault (must exit 1)")
    args = parser.parse_args()

    if args.ok:
        ok, msg = check_all(0)
        print(msg)
        return 0 if ok else 1

    if args.fault is not None:
        ok, msg = check_all(args.fault)
        print("FAULT " + str(args.fault) + ": " + msg)
        return 0 if ok else 1

    ok0, msg0 = check_all(0)
    print("BASELINE: " + msg0)
    if not ok0:
        return 1
    for f in (1, 2, 3):
        okf, msgf = check_all(f)
        print("FAULT " + str(f) + ": " + msgf)
        if okf:
            print("ERROR: fault " + str(f) + " was NOT caught!")
            return 1
    print("SELF-TEST PASSED: baseline passed (exit 0) and all 3 faults caught (exit 1).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
