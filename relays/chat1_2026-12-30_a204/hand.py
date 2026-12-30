"""A204, part 1. The Chern and Simons number of a room alike everywhere, with three lengths a, b, c.
Frame s1, s2, s3 with d s_i = n_i s_j s_k (i, j, k in ring order); n = (1,1,1) is the closed room of the round kind.
Everything exact. Nothing about waves."""
import sympy as sp
from itertools import permutations
a, b, c, d, t = sp.symbols('a b c d t', positive=True)
n1, n2, n3 = sp.symbols('n1 n2 n3', real=True)
L = (a, b, c); N = (n1, n2, n3)
def eps(i, j, k): return sp.LeviCivita(i, j, k)
# e_i = L_i s_i ; d e_i = K_i e_j e_k with K_i = n_i L_i/(L_j L_k)
K = [N[i]*L[i]/(L[(i+1)%3]*L[(i+2)%3]) for i in range(3)]
# d e_i = (1/2) C_ijk e_j e_k, C_ijk = K_i eps_ijk ; first Cartan equation solved for w_ij = G_ijk e_k
G = {}
unk = {}
for i in range(3):
    for j in range(i+1, 3):
        for k in range(3):
            unk[i, j, k] = sp.Symbol(f'g{i}{j}{k}')
def w(i, j, k):
    if i == j: return 0
    return unk[i, j, k] if i < j else -unk[j, i, k]
eqs = []
for i in range(3):                      # d e_i + w_ij e_j = 0
    for p in range(3):
        for q in range(p+1, 3):
            eqs.append(K[i]*eps(i, p, q) + w(i, q, p) - w(i, p, q))
sol = sp.solve(eqs, list(unk.values()), dict=True)[0]
def W(i, j, k): return sp.simplify(sp.sympify(w(i, j, k)).subs(sol))
Wt = [[[W(i, j, k) for k in range(3)] for j in range(3)] for i in range(3)]
# tr(w dw + 2/3 w w w) as a number times e1 e2 e3
def d_coef(i, j):                       # d w_ij = sum_k W_ijk K_k eps_kpq e_p e_q /2 -> coefficient on dual e_k
    return [Wt[i][j][k]*K[k] for k in range(3)]
first = sum(Wt[i][j][k]*d_coef(j, i)[k] for i in range(3) for j in range(3) for k in range(3))
third = 0
for p, q, r in permutations(range(3)):
    s = eps(p, q, r)
    third += s*sum(Wt[i][j][p]*Wt[j][k][q]*Wt[k][i][r] for i in range(3) for j in range(3) for k in range(3))
cs = sp.factor(sp.simplify((first + sp.Rational(2, 3)*third)*a*b*c))     # times s1 s2 s3
print('CS over s1 s2 s3 =', cs)
S = sp.simplify(cs)
ones = {n1: 1, n2: 1, n3: 1}
C = sp.factor(S.subs(ones)); print('closed room of the round kind:', C)
print('E1 a=b=1, c=d:', sp.expand(C.subs({a: 1, b: 1, c: d})), '  round:', C.subs({a: 1, b: 1, c: 1}))
print('scale: S(ta,tb,tc)-S =', sp.simplify(C.subs({a: t*a, b: t*b, c: t*c}, simultaneous=True) - C))
print('E2 exchange a,b:', sp.simplify(C.subs({a: b, b: a}, simultaneous=True) - C),
      ' b,c:', sp.simplify(C.subs({b: c, c: b}, simultaneous=True) - C))
print('all n turned round: S(-n)+S(n) =', sp.simplify(S.subs({n1: -n1, n2: -n2, n3: -n3}, simultaneous=True) + S))
# E3: above the round value?
x, y, z = sp.symbols('x y z', positive=True)      # squares of the lengths
P = sp.factor(sp.simplify((C - C.subs({a: 1, b: 1, c: 1})).subs({a: sp.sqrt(x), b: sp.sqrt(y), c: sp.sqrt(z)})))
print('E3 S - S(round) in squares x,y,z:', P)
print('E4 one the other way (1,1,-1):', sp.factor(S.subs({n1: 1, n2: 1, n3: -1})))
print('   one alone (1,0,0):', sp.factor(S.subs({n1: 1, n2: 0, n3: 0})), '  (0,0,-1):', sp.factor(S.subs({n1: 0, n2: 0, n3: -1})))
print('   two (1,1,0):', sp.factor(S.subs({n1: 1, n2: 1, n3: 0})), '  (1,-1,0):', sp.factor(S.subs({n1: 1, n2: -1, n3: 0})))
print('E5 flat:', S.subs({n1: 0, n2: 0, n3: 0}))
