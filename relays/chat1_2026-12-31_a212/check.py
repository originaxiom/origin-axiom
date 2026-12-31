# A212, after the cold reading: its main points made again by a program of my own. Written and pushed before its run.
import sympy as sp, numpy as np, itertools
# 1. sources with a second lot of ways out (B, planes bent the other way, -c') beside P (planes c), fibres round of curving kap; K any, k = 3
a, b, d, c, e, kap = sp.symbols("a b d c e kappa", positive=True); k, nP, nB = 3, 2, 2; q = nP+nB; n = k+q
X = sp.symbols('x1:4'); Y = sp.symbols('y1:5'); Z = X+Y; S = [[0, a, b], [a, 0, d], [b, d, 0]]; r2 = sum(y*y for y in Y)
gK = sp.Matrix(k, k, lambda i, j: 1-sum(S[i][l]*X[l]**2 for l in range(k) if l != i)/3 if i == j else S[i][j]*X[i]*X[j]/3)
w = 1-c*(Y[0]**2+Y[1]**2)+e*(Y[2]**2+Y[3]**2)
fib = sp.Matrix(q, q, lambda i, j: (1-kap*r2/3 if i == j else 0)+kap*Y[i]*Y[j]/3)        # round fibre to second order
g = sp.diag(gK*w, fib); O = {z: 0 for z in Z}; d2 = lambda i, j, u, v: sp.diff(g[i, j], Z[u], Z[v]).subs(O)
assert g.subs(O) == sp.eye(n) and all(sp.diff(g[i, j], z).subs(O) == 0 for i in range(n) for j in range(n) for z in Z)
R = lambda i, j, l, m: (d2(j, l, i, m)+d2(i, m, j, l)-d2(i, l, j, m)-d2(j, m, i, l))/2
Rc = sp.Matrix(n, n, lambda j, l: sum(R(i, j, i, l) for i in range(n)))
s = 1 if sp.expand(Rc[3, 3]).coeff(kap) > 0 else -1                                       # sign fixed by the round fibre alone
print('1 sources: along K', [sp.expand(s*Rc[i, i]) for i in range(3)], ' P', sp.expand(s*Rc[3, 3]), ' B', sp.expand(s*Rc[5, 5]), ' mixed nothing', Rc.is_diagonal())
# 2. one direction only: the gap of a strong twist on a closed curve of length 2 pi (waves e^(inx), twist t constant + anything is the same up to a turn)
print('2 closed curve: largest gap over all twists', max(min((m+t)**2 for m in range(-9, 10)) for t in np.linspace(0, 5, 2001)))
# 3. counts of an odd closed space of three with b1 = 1: rationally, and what a circle has
b1 = 1; print('3 odd, b1 = 1: counts', (1, b1, b1-1, 0), ' circle', (1, 1, 0, 0), ' three-sphere', (1, 0, 0, 1), ' mod 2 with b1 = 1:', (1, 1, 1, 1), 'sum', 4)
# 4. a turn that leaves nothing across alone, nor any of its powers short of the whole: which real eigenvalues can it have?
for N in range(2, 13):
    th = [2*np.pi*j/N for j in range(N)]; ok = [j for j in range(N) if all((j*m) % N for m in range(1, N))]     # allowed angles
    real = [j for j in ok if 2*j % N == 0]; print(f'4 order {N}: allowed angles {len(ok)}, among them real (a mirror) {len(real)}', end='; ')
print()
# 5. the size: Ric does not hear it, and the energy of size l^2 is nothing
l, V, R0, m = sp.symbols('l V R0 m', positive=True); print('5 energy at size l:', sp.simplify(l**m*V*(-R0/l**2+R0/l**2)/2))
