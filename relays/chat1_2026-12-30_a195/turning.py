#!/usr/bin/env python3
"""M200: L F, a round sphere times a line, turned over by x: (p,t)->(-p,-t) and T: (p,t)->(half-turn of p, c-t). Exact; nothing measured.
(1) Which motions of the round sphere times a line go with x and T? Expected: turns about T's axis, one parameter; no shift of the line.
    Beside it: three flat ticks (T takes a shift to its opposite): none.
(2) The leftover turning as a force in the four: 7-dim. metric  flat4 + L^2(d th^2 + sin^2 th (d ph + A)^2) + dz^2, a field through the
    sphere with potential n cos th (d ph + A), a constant fitted. Expected: at rest n^2 = L^2/kap^2; to first order in A every equation of
    Einstein and of the field holds if and only if A runs with the speed of light (no mass); strength g^2 = 3 kap4^2/(2 L^2) = 12 pi G/L^2.
(3) The families' charges by the fixed-point formula: at each special point T times a turn by a gives
    (trace on spin)(trace on own spin)(trace on direction)/|det(1-g)|. Expected in sum 1 + 2 cos a up to the hand's sign.
(4) All light ones and not only the net: on a round sphere a field with n quanta has |n| light ones, a multiplet of the turnings (Riemann-Roch);
    T is a half-turn times something that goes with all turnings. Control: the same on the tick (round 3-sphere): four and one (B2076).
(5) Tables: families with charges 0, +1, -1 (each of the sixteen states alike), one doublet of charge q. Rank, and which entries stand."""
import sympy as sp, itertools
print("(1)")
I = sp.eye(3); half = sp.diag(-1, -1, 1); a1, a2, a3, sh = sp.symbols('a1 a2 a3 shift')
K = sp.Matrix([[0, -a3, a2], [a3, 0, -a1], [-a2, a1, 0]])
sol = sp.solve(list(half*K*half - K) + [-sh - sh], [a1, a2, a3, sh], dict=True)[0]                 # x = -1 goes with every turn; both turn the line round
print("    sphere times line: free is", {str(v) for v in (a1, a2, a3, sh)} - {str(v) for v in sol}, "| turned off:", {str(k) for k in sol})
v = sp.symbols('v1:4'); print("    three flat ticks: shifts left:", sp.solve([-c - c for c in v], v))
print("(2)")
t, x1, x2, x3, th, ph, z = X = sp.symbols('t x1 x2 x3 theta phi z'); Lr, kap, e = sp.symbols('L kappa e', positive=True); a = sp.Function('a')(t, x2); R7 = range(7)
n = Lr/kap; e5 = [0, 1, 0, 0, 0, 0, 0]; one = sp.Matrix([[0, e*a, 0, 0, 0, 1, 0]])                  # d ph + A, A = e a(t,x2) dx1
g = sp.diag(-1, 1, 1, 1, Lr**2, 0, 1) + Lr**2*sp.sin(th)**2*one.T*one
lin = lambda q: sp.simplify(sp.series(sp.expand(q), e, 0, 2).removeO())
gi = g.inv().applyfunc(sp.simplify)
G = [[[sum(gi[i, d]*(sp.diff(g[d, j], X[k]) + sp.diff(g[d, k], X[j]) - sp.diff(g[j, k], X[d])) for d in R7)/2 for k in R7] for j in R7] for i in R7]
G = [[[sp.simplify(q) for q in r] for r in s] for s in G]
ric = lambda j, k: sum(sp.diff(G[i][j][k], X[i]) - sp.diff(G[i][j][i], X[k]) + sum(G[i][i][l]*G[l][j][k] - G[i][k][l]*G[l][j][i] for l in R7) for i in R7)
P = [n*sp.cos(th)*one[i] for i in R7]; Fd = sp.Matrix(7, 7, lambda i, j: sp.diff(P[j], X[i]) - sp.diff(P[i], X[j]))
Fu = (gi*Fd*gi.T).applyfunc(sp.simplify); F2 = sp.simplify(sum(Fd[i, j]*Fu[i, j] for i in R7 for j in R7)); FF = Fd*gi*Fd.T
lam = sp.symbols('lam'); res = {}
E = lambda i, j: lin(ric(i, j) - kap**2*(FF[i, j] - g[i, j]*F2/10) - lam*g[i, j])
l0 = sp.solve(E(0, 0).subs(e, 0), lam)[0]
for i in R7:
    for j in range(i, 7):
        q = sp.simplify(E(i, j).subs(lam, l0))
        if q != 0: res[(str(X[i]), str(X[j]))] = sp.factor(q)
print("    left of Einstein's equations to first order:", res)
rg = Lr**2*sp.sin(th); print("    left of the field's own:", {str(X[j]): sp.factor(lin(sum(sp.diff(rg*Fu[i, j], X[i]) for i in R7)/rg)) for j in R7 if lin(sum(sp.diff(rg*Fu[i, j], X[i]) for i in R7)/rg) != 0})
w = lambda q: sp.integrate(q*sp.sin(th), (th, 0, sp.pi))/2
inv = w(Lr**2*sp.sin(th)**2/(2*kap**2)) + w(n**2*sp.cos(th)**2); print("    1/g^2 over the volume:", sp.simplify(inv), "-> g^2 = ", sp.simplify(1/inv), " with kappa for kappa4; 8 pi G in its place:", sp.simplify(1/inv).subs(kap, sp.sqrt(8*sp.pi*sp.Symbol('G'))))
print("(3)")
al = sp.symbols('alpha', real=True); turn = sp.Matrix([[sp.cos(al), -sp.sin(al), 0], [sp.sin(al), sp.cos(al), 0], [0, 0, 1]]); g3 = -turn   # T at a pole: half-turn across, line turned round = -1; beside it a turn by al
spin = 2*sp.cos(al/2); one_pt = spin*spin*g3.trace()/(I - g3).det()
print("    T is -1 at its places:", half*sp.diag(1, 1, -1) == -I, "| one point:", sp.simplify(one_pt), "| two points:", sp.simplify(2*one_pt + (1 + 2*sp.cos(al))) == 0, "(two points = -(1 + 2 cos alpha))")
print("(4)")
def light(label): return sorted(abs(s + q) for s in (1, -1) for q in label)
print("    quanta seen by spin x own spin x direction (0, +2, -2):", light((0, 2, -2)), "-> multiplets of that many; x joins +n and -n:", light((0, 2, -2))[::2])
q = sp.symbols('q'); tri = -(-1/q + 1 - q)                                             # half-turn on the three: -1, +1, -1; sign fixed by the +-1 charges in (3)
rest = sp.simplify(1 + q + 1/q - tri); print("    net 1 + q + 1/q less what the three give:", rest, "-> the two single ones are of the one hand, both of charge 0")
print("    so of the one hand: +1, -1, 0, 0; of the other: 0")
print("    control, the tick: vector of the 3-sphere (three turned over, one not) and a single one: net", sp.simplify((1 + q + 1/q) - 1 + 1), "-> four and one")
print("(5)")
ch = (0, 1, -1); rnd = iter(sp.primerange(2, 200))
for h in (0, 1, 2, 3):
    for name, sgn in (("u", 1), ("d, e", -1)):
        M = sp.Matrix(3, 3, lambda i, j: next(rnd) if ch[i] + ch[j] + sgn*h == 0 else 0)
        print(f"    doublet of charge {h}, table {name}: entries (family of Q, family of the single one):", [(ch[i], ch[j]) for i in range(3) for j in range(3) if M[i, j] != 0], "rank", M.rank())
