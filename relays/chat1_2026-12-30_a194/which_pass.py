#!/usr/bin/env python3
"""M199, third check. B2134 with Wylie's theorem: a history can stand still (any lengths, any weights, nothing below nothing) only if its ways
round are those of a closed space nowhere curved below nothing; those have a commuting part of finite index (Cheeger-Gromoll).
B2080's list of closed odd histories with no axis, by ticks and adds: so which are left?
One tick with m adds, T T = nothing: T x T = y, T y T = x y^(m+1), so x = x y^(m+1): two pieces of order m+1 side by side, joined freely.
Expected: left are m = 0 (nothing) and m = 1 (two of order two: a line's own motions), not m >= 2: two things in it that never commute.
Shown with matrices: for m >= 2 a and b = c a c^-1 of order m+1 up to sign, far apart; (ab), (ba^-1)... make a free pair by ping-pong; here
only the plain witness: the traces of [g,h]^k grow without end for g = ab, h = a^-1 b^-1 ... and for m = 1 every commutator of shifts is 1.
Traces and sign: the trace of L^m F is m + 1, so a sign on the records with nothing heard needs m + 1 even."""
import sympy as sp
L = sp.Matrix([[1, 1], [0, 1]]); F = sp.Matrix([[1, 1], [1, 0]])
print("traces of L^m F, m = 0..4:", [(L**m*F).trace() for m in range(5)], "| of L^m F F F:", [(L**m*F**3).trace() for m in range(4)])
for m in (1, 2, 3, 4):
    n = m + 1; c, s = sp.cos(sp.pi/n), sp.sin(sp.pi/n); lam = 5; D = sp.diag(lam, sp.Rational(1, lam))
    a = sp.Matrix([[c, s], [-s, c]]); b = D*a*D.inv(); N = lambda M: sp.Matrix(M).evalf(30)
    a, b = N(a), N(b); p = a*b; q = b*a; k = p*q*p.inv()*q.inv()
    P = lambda M: float(abs(M.trace()))
    print(f"m = {m}: order of a up to sign {n}: {(a**n)[0,0]:.0f} | size of the trace of the commutator of ab and ba: {P(k):.3f}", "(2 = they commute)" if abs(P(k)-2) < 1e-9 else "(they do not)")
