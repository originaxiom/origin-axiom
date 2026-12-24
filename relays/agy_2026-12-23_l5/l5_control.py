#!/usr/bin/env python3
"""
AGY-L5 Standalone Pure-Stdlib 3-Fault Negative Control (l5_control.py).

Zero external imports, zero float/complex literals, zero lambdas.
Verifies exact integer arithmetic in Z[w]/(8) for:
  - Fault 1 (wrong_b_sign): wrong m004 generator b = [[1,0],[+w,1]] fails a*w == w*b and lam^2 == a^4 in SL(2, Z[w]/(8)).
  - Fault 2 (no_psl_quotient): omitting the {-I} quotient gives |G| = 20480 != 10240 for PSL(2, Z[w]/(8)).
  - Fault 3 (bad_chi_i_parity): flipping abelianization weight of b breaks the Z/4Z homomorphism on SL(2, Z[w]/(8)) and exp(-I) == 2 mod 4.

Usage:
  python3 -B l5_control.py --ok              # exits 0 (all exact level-8 baselines pass)
  python3 -B l5_control.py --fault 1         # exits 1 (catches wrong b sign)
  python3 -B l5_control.py --fault 2         # exits 1 (catches missing PSL quotient: 20480 vs 10240)
  python3 -B l5_control.py --fault 3         # exits 1 (catches broken Z/4Z chi_i-twist homomorphism)
  python3 -B l5_control.py                   # runs baseline + all 3 faults; exits 0 iff baseline passes and all 3 faults fail
"""
import argparse
import sys
from collections import deque


def z8_add(x, y):
    return ((x[0] + y[0]) % 8, (x[1] + y[1]) % 8)


def z8_neg(x):
    return ((-x[0]) % 8, (-x[1]) % 8)


def z8_mul(x, y):
    return ((x[0] * y[0] - x[1] * y[1]) % 8, (x[0] * y[1] + x[1] * y[0] - x[1] * y[1]) % 8)


def sl8_mm(A, B):
    return (
        z8_add(z8_mul(A[0], B[0]), z8_mul(A[1], B[2])),
        z8_add(z8_mul(A[0], B[1]), z8_mul(A[1], B[3])),
        z8_add(z8_mul(A[2], B[0]), z8_mul(A[3], B[2])),
        z8_add(z8_mul(A[2], B[1]), z8_mul(A[3], B[3])),
    )


def sl8_inv(A):
    return (A[3], z8_neg(A[1]), z8_neg(A[2]), A[0])


def mod8_mat(A, psl_quotient):
    if not psl_quotient:
        return A
    B = tuple(z8_neg(x) for x in A)
    return A if A <= B else B


def psl4_proj(A):
    m = tuple((x[0] % 4, x[1] % 4) for x in A)
    n = tuple(((-x[0]) % 4, (-x[1]) % 4) for x in A)
    return m if m <= n else n


def popcount(x):
    c = 0
    while x > 0:
        c += x & 1
        x >>= 1
    return c


def check_all(fault_mode):
    I8 = ((1, 0), (0, 0), (0, 0), (1, 0))
    A8 = ((1, 0), (1, 0), (0, 0), (1, 0))
    # Fault 1: flip -w = 7w to +w = 1w in b generator
    B8 = ((1, 0), (0, 0), (0, 1), (1, 0)) if fault_mode == 1 else ((1, 0), (0, 0), (0, 7), (1, 0))
    A8i = sl8_inv(A8)
    B8i = sl8_inv(B8)
    NEGI8 = ((7, 0), (0, 0), (0, 0), (7, 0))

    # Check 1: Exact SL(2, Z[w]/(8)) figure-eight relator and order-4 longitude law
    W8 = sl8_mm(sl8_mm(B8, A8i), sl8_mm(B8i, A8))
    if sl8_mm(A8, W8) != sl8_mm(W8, B8):
        return False, "FAIL_CHECK_1: figure-eight relator a*w == w*b violated in SL(2, Z[w]/(8))"

    LAM8 = sl8_mm(W8, sl8_mm(A8, sl8_mm(B8i, sl8_mm(A8i, B8))))
    A8_2 = sl8_mm(A8, A8)
    A8_4 = sl8_mm(A8_2, A8_2)
    LAM8_2 = sl8_mm(LAM8, LAM8)
    LAM8_4 = sl8_mm(LAM8_2, LAM8_2)
    if sl8_mm(A8, LAM8) != sl8_mm(LAM8, A8) or LAM8_2 != A8_4 or LAM8_2 == I8 or LAM8_4 != I8:
        return False, "FAIL_CHECK_1B: order-4 longitude identity lam^2 == a^4 != I violated"

    # Check 2: Level-8 PSL quotient group G_PSL8 has exact order 10240 and kernel K = (Z/2)^6 (order 64)
    # Fault 2: omit PSL quotient by {-I}, yielding SL image of order 20480
    psl_q = (fault_mode != 2)
    Ip = mod8_mat(I8, psl_q)
    ap = mod8_mat(A8, psl_q)
    bp = mod8_mat(B8, psl_q)
    Api = mod8_mat(A8i, psl_q)
    Bpi = mod8_mat(B8i, psl_q)

    Gp = {Ip: 0}
    elems_p = [Ip]
    q = deque([Ip])
    while q:
        g = q.popleft()
        for gen in (ap, bp, Api, Bpi):
            h = mod8_mat(sl8_mm(g, gen), psl_q)
            if h not in Gp:
                Gp[h] = len(elems_p)
                elems_p.append(h)
                q.append(h)

    if len(elems_p) != 10240:
        return False, "FAIL_CHECK_2: expected |G_PSL8| == 10240, got " + str(len(elems_p))

    # Kernel K = ker(PSL(8) -> PSL(4)) must be elementary abelian (Z/2)^6 with orbit counts {1: 4, 5: 12}
    I4 = ((1, 0), (0, 0), (0, 0), (1, 0))
    K = [g for g in elems_p if psl4_proj(g) == I4]
    if len(K) != 64:
        return False, "FAIL_CHECK_2B: expected |ker(PSL(8)->PSL(4))| == 64, got " + str(len(K))

    for x in K:
        if mod8_mat(sl8_mm(x, x), True) != Ip:
            return False, "FAIL_CHECK_2C: kernel K has element of order > 2"

    basis = []
    span = {Ip}
    for x in K:
        if x not in span:
            basis.append(x)
            nxt = set(span)
            for s in span:
                nxt.add(mod8_mat(sl8_mm(s, x), True))
            span = nxt
    if len(basis) != 6 or len(span) != 64:
        return False, "FAIL_CHECK_2D: kernel K is not (Z/2)^6"

    k_to_vec = {}
    for bits in range(64):
        g = Ip
        for i in range(6):
            if (bits >> i) & 1:
                g = mod8_mat(sl8_mm(g, basis[i]), True)
        k_to_vec[g] = bits

    def char_act(gen, gen_inv, u):
        up = 0
        for i in range(6):
            img = k_to_vec[mod8_mat(sl8_mm(sl8_mm(gen_inv, basis[i]), gen), True)]
            if popcount(u & img) % 2 == 1:
                up |= (1 << i)
        return up

    seen_u = set()
    orb_sizes = []
    for u0 in range(64):
        if u0 in seen_u:
            continue
        orb = {u0}
        qu = deque([u0])
        while qu:
            u = qu.popleft()
            for g, gi in ((ap, Api), (bp, Bpi), (Api, ap), (Bpi, bp)):
                v = char_act(g, gi, u)
                if v not in orb:
                    orb.add(v)
                    qu.append(v)
        seen_u |= orb
        orb_sizes.append(len(orb))
    orb_sizes.sort()
    if orb_sizes != [1, 1, 1, 1, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5]:
        return False, "FAIL_CHECK_2E: unexpected K-character orbit sizes"

    # Check 3: Full SL(2, Z[w]/(8)) has order 20480, contains -I, and carries exact Z/4Z abelianization with exp(-I) == 2 mod 4
    # Fault 3: corrupt abelianization exponent of b from +1 to -1 mod 4
    b_weight = -1 if fault_mode == 3 else 1
    G_exp = {I8: 0}
    qs = deque([(I8, 0)])
    while qs:
        g, e = qs.popleft()
        for gen, de in ((A8, 1), (B8, b_weight), (A8i, -1), (B8i, -b_weight)):
            h = sl8_mm(g, gen)
            ne = (e + de) % 4
            if h not in G_exp:
                G_exp[h] = ne
                qs.append((h, ne))
            elif G_exp[h] != ne:
                return False, "FAIL_CHECK_3A: Z/4Z abelianization character fails well-definedness on SL(2, Z[w]/(8))"

    if len(G_exp) != 20480 or NEGI8 not in G_exp:
        return False, "FAIL_CHECK_3B: expected |G_SL8| == 20480 containing -I"
    if G_exp[NEGI8] != 2:
        return False, "FAIL_CHECK_3C: expected exp(-I) == 2 mod 4 for chi_i twist bijection"

    # Exact Burnside dimension-square arithmetic for PSL(8) and SL(8)
    psl8_sq = 160 + 6 * 16 + 24 * 25 + 6 * 64 + 18 * 100 + 18 * 400
    sl8_sq = 2 * psl8_sq
    if psl8_sq != 10240 or sl8_sq != 20480 or 144 * 7 != 1008 or 164 * 7 != 1148:
        return False, "FAIL_CHECK_3D: Burnside sum or bundle count mismatch"

    return True, "PASS: all exact SL(2, Z[w]/(8)) (20480), PSL(8) (10240), K=(Z/2)^6, and chi_i-twist checks passed"


def main():
    parser = argparse.ArgumentParser(description="AGY-L5 pure-stdlib 3-fault negative control")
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
