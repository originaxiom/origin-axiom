#!/usr/bin/env python3
"""M117: is six special? Every matrix of determinant one modulo n as a product of four digits, for every n up to 16. python3 any_remainder.py"""
def mul(A, B, n): return tuple((A[2*i]*B[j] + A[2*i+1]*B[2+j]) % n for i in (0, 1) for j in (0, 1))
for n in range(2, 17):
    two = {mul((a, 1, 1, 0), (b, 1, 1, 0), n) for a in range(1, n+1) for b in range(1, n+1)}
    four = {mul(A, B, n) for A in two for B in two}
    size = sum((a*d - b*c) % n == 1 for a in range(n) for b in range(n) for c in range(n) for d in range(n))
    print(f"n = {n:2d}: {len(four)} of {size}", "all" if len(four) == size else "NOT ALL", f"  bound exp(-{8*n+12} k M)/(2 * {n}^4)")
