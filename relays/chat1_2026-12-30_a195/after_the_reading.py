#!/usr/bin/env python3
"""M200, after the cold reading of A195's draft: four of its points made again by my own hand (its programs were not opened).
(1) The strength: what the lengths give to 1/g^2 and what the sphere's field gives. Expected: the same each; without the field 24 pi G/L^2.
(2) Sort by sort: own spin x direction = 1/2 + 3/2. Expected of the two points: 1 and 2 cos a.
(3) The neutral light waves, as even forms with a direction, written as 2x2 matrices (spin x own spin) with a direction e:
    1 e_z, vol e_z, dt^(th_i e_i), dt^(eps_ij th_i e_j); x: z -> -z and the sphere turned over; r: a mirror through the axis.
    Which go with x without the sign on the records (u, d, e) and which with it (Q, L), and how r takes them.
(4) What joins them at a place: a doublet without a direction (nothing between them), and one on the step along the line (sigma_z between)."""
import sympy as sp
a, th = sp.symbols('alpha theta', real=True); L, k = sp.symbols('L kappa', positive=True); I = sp.I
av = lambda q: sp.integrate(q*sp.sin(th), (th, 0, sp.pi))/2
A, B = sp.simplify(av(L**2*sp.sin(th)**2/(2*k**2))), sp.simplify(av(L**2/k**2*sp.cos(th)**2))
print("(1) lengths:", A, " field:", B, "| g^2 with both:", 1/(A+B), " with the lengths alone:", 1/A)
chi = lambda j: sum(sp.exp(I*m*a) for m in [sp.Rational(2*j, 1)/2 - n for n in range(int(2*j)+1)]); h = sp.Rational(1, 2); det = 8*sp.cos(a/2)**2
for j in (h, 3*h): print("(2) sort", j, ": two points:", sp.simplify(sp.simplify((2*chi(h)*chi(j)/det).rewrite(sp.cos)) - {h: 1, 3*h: 2*sp.cos(a)}[j]) == 0, "=", {h: "1", 3*h: "2 cos alpha"}[j])
# even forms with a direction: basis of forms 1, th1^th2, dt^th1, dt^th2; directions e1, e2, ez
W = {"1 e_z": {("1", "z"): 1}, "vol e_z": {("12", "z"): 1}, "dt^(th_i e_i)": {("t1", "1"): 1, ("t2", "2"): 1}, "dt^(eps th_i e_j)": {("t1", "2"): 1, ("t2", "1"): -1}}
def act(w, s1, s2, sz):
    s = {"1": s1, "2": s2, "z": sz, "t": sz}; f = lambda form: 1 if form == "1" else s[form[0]]*s[form[1]]
    out = {(p, q): c*f(p)*s[q] for (p, q), c in w.items()}
    return 1 if out == w else (-1 if out == {kk: -c for kk, c in w.items()} else None)
# x at a place p of the axis takes p to -p; in frames carried round, one direction across is kept, one turned over, the line turned over
for n, w in W.items(): print("(3)", n.ljust(18), "x:", act(w, 1, -1, -1), " T:", act(w, -1, -1, -1), " r:", act(w, 1, -1, 1))
s1, s2, s3 = [sp.Matrix(m) for m in ([[0, 1], [1, 0]], [[0, -I], [I, 0]], [[1, 0], [0, -1]])]; one = sp.eye(2); M = {"1": one, "12": s3, "t1": s2, "t2": -s1}   # *(dt^th1) = th2, *(dt^th2) = -th1
eps = sp.Matrix([[0, 1], [-1, 0]]); til = lambda m: eps*m.T*eps.inv()
def join(u, v, step): return sp.simplify(sum(c*d*(til(M[p])*step*M[q]).trace() for (p, e), c in u.items() for (q, f), d in v.items() if e == f))
ude = ["vol e_z", "dt^(eps th_i e_j)"]; QL = ["1 e_z", "dt^(th_i e_i)"]
print("(4) without a direction:", [[join(W[q], W[u], one) for u in ude] for q in QL], "| on the step along the line:", [[join(W[q], W[u], s3) for u in ude] for q in QL])
