#!/usr/bin/env python3
"""M122: the two branches followed by my own means, 80 digits. python3 own.py"""
from decimal import Decimal as D, getcontext
getcontext().prec = 80
mul = lambda A, B: (A[0]*B[0]+A[1]*B[2], A[0]*B[1]+A[1]*B[3], A[2]*B[0]+A[3]*B[2], A[2]*B[1]+A[3]*B[3])
det = lambda A: A[0]*A[3]-A[1]*A[2]; inv = lambda A: tuple(det(A)*x for x in (A[3], -A[1], -A[2], A[0]))          # determinant 1 or - 1
G, H, X, T0, T1 = (3,1,1,0), (9,4,7,3), (6,1,1,0), (2,-1,1,0), (3,1,1,0); f = lambda M, x, r: M[2]*r + (M[3]-M[0])*x - M[1]   # r = x x + y y
def meet(A, B):                                            # where the two circles meet: from both equations, x and r
    d = A[2]*(B[3]-B[0]) - B[2]*(A[3]-A[0]); return (D(A[2]*B[1] - B[2]*A[1])/D(d), D(A[1]*(B[3]-B[0]) - B[1]*(A[3]-A[0]))/D(d)) if d else None
def rows(A, B, n=3): return sum(all((v[0]*M[k]+v[1]*M[2+k]-v[k]) % n == 0 for M in (A, B) for k in (0, 1)) for v in [(a, b) for a in range(n) for b in range(n)] if v != (0, 0))
print("limit: meet on both", [tuple(map(str, meet(G, mul(mul(T, H), inv(T))))) for T in (T0, T1)], " shared fixed rows modulo 3:", [rows(G, mul(mul(T, H), inv(T))) for T in (T0, T1)])
P = (1,0,0,1); last = None
for j in range(0, 9):
    B = mul(mul(P, X), P); xs = []
    for T in (T0, T1):
        C = mul(mul(T, B), inv(T)); m = meet(G, C); ok = m is not None and m[1] - m[0]**2 > 0; xs.append(m[0] - D("2.5") if ok else None); r = rows(G, C)
        xs.append(r)
    d0, r0, d1, r1 = xs; q5 = 5*f(B, D("-0.2"), D("0.4"))
    print(f"j = {j}: f(B_j, q) = {q5/5:+.1f}  first branch off the mirror by {d0:+.3e}, rows {r0};  second {d1:+.3e}, rows {r1}" + (f";  shrinks by {last/d0:+.2f}" if last else "") if d0 is not None and d1 is not None else f"j = {j}: a branch does not meet", ); last = d0; P = mul(P, H)
lam = 6 + D(37).sqrt(); print("minus the square of the greater root of H:", f"{-lam*lam:.2f}")
print("\nthe one line, in whole numbers: B_j = e_j t_j H + (something) 1 - (- 1)^j adj X, with H^j = e_j H + e' 1, t_j = trace of H^j X; so f(B_j, .) = e_j t_j f(H, .) + (- 1)^j f(X, .)")
P = (1,0,0,1); e0, e1 = 0, 1; ok = True                    # H H = 12 H + 1, so e_j = 0, 1, 12, 145 ...
for j in range(0, 41):
    B = mul(mul(P, X), P); t = sum(mul(P, X)[k] for k in (0, 3)); g = lambda M: (M[2], M[3]-M[0], M[1])
    ok &= P[2] == 7*e0 and all(b == e0*t*h + (-1)**j*x for b, h, x in zip(g(B), g(H), g(X))); 
    if j in (1, 2, 3): print(f"   j = {j}: e_j t_j = {e0*t}")
    P = mul(P, H); e0, e1 = e1, 12*e1 + e0
print("   exact for j = 0 to 40:", ok)
