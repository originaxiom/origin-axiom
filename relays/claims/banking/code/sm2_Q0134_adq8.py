"""sm2 (fam1-v1-unset-05): recomputation of Q0134 from the card's definitions alone (exact sympy, standard library).
Run: python3 relays/claims/banking/code/sm2_Q0134_adq8.py [--control]
Control: the monodromy phi(b) = b a in place of b a b (and its Fox Jacobian accordingly)."""
import sys, itertools
import sympy as sp
CTRL = '--control' in sys.argv
ok = {}
I = sp.I; I2 = sp.eye(2)
QI = sp.Matrix([[0, -I], [-I, 0]]); QJ = sp.Matrix([[0, -1], [1, 0]]); QK = QI * QJ
basis = [QI, QJ, QK]
rho = {'a': QI, 'b': QJ}
def word(w, r):
    M = sp.eye(2)
    for ch in w: M = M * (r[ch.lower()] if ch.islower() else r[ch.lower()].inv())
    return sp.simplify(M)
rc = word('abAB', rho)
def Ad(M):
    Mi = M.inv()
    return sp.Matrix(3, 3, lambda k, j: sp.simplify(-sp.Rational(1, 2) * (basis[k] * M * basis[j] * Mi).trace()))
Aa, Ab, Ac = Ad(rho['a']), Ad(rho['b']), Ad(rc); E3 = sp.eye(3)
d0 = sp.Matrix.vstack(Aa - E3, Ab - E3)
B1 = d0.rank(); H0 = 3 - B1; H1F2 = 6 - B1
Rb = (E3 - Aa * Ab * Aa.inv()).row_join(Aa - Ac)
rR = Rb.rank(); H1Z2 = (6 - rR) - B1
ann = (Rb * d0).is_zero_matrix
# H^1_par: cocycles with u(c) in im(Ad_c - I), modulo B^1
Imc = (Ac - E3)
H1par = (6 - Rb.rank()) - B1 if Imc.rank() == 0 else None
# u(1) lines
d0u = sp.Matrix([[0], [0]]); Rbu = sp.Matrix([[0, 0]])
H1u = 2 - d0u.rank(); rRu = Rbu.rank()
print('DECISIVE: rho(c) = %s; dim H^0, H^1(Z^2), H^1(F_2), H^1_par = %s; R_bdry annihilates B^1: %s, rank on ad Q_8 %d; on u(1): dim H^1(F_2) %d, R_bdry rank %d'
      % (rc.tolist(), (H0, H1Z2, H1F2, H1par), ann, rR, H1u, rRu))
ok['cohomology'] = rc == -I2 and (H0, H1Z2, H1F2, H1par) == (0, 0, 3, 0) and ann and rR == 3 and (H1u, rRu) == (2, 0)
# kappa
s1, s2, s3 = sp.symbols('s1 s2 s3', real=True)
ex = lambda t, Q: sp.cos(t) * I2 + sp.sin(t) * Q
A = rho['a'] * ex(s1, QI) * ex(s3, QK); Bm = rho['b'] * ex(s2, QJ)
kap = sp.simplify((A * Bm * A.inv() * Bm.inv()).trace())
z = {s1: 0, s2: 0, s3: 0}
grad = [sp.simplify(sp.diff(kap, v).subs(z)) for v in (s1, s2, s3)]
Hs = sp.Matrix(3, 3, lambda i, j: sp.simplify(sp.diff(kap, (s1, s2, s3)[i], (s1, s2, s3)[j]).subs(z)))
print('DECISIVE: kappa(0) = %s, grad kappa(0) = %s, Hessian %s, positive definite: %s' % (sp.simplify(kap.subs(z)), grad, Hs.tolist(), Hs.is_positive_definite))
ok['kappa'] = sp.simplify(kap.subs(z)) == -2 and grad == [0, 0, 0] and Hs == sp.diag(8, 8, 8)
# monodromy phi(a) = ab, phi(b) = bab
phi = {'a': 'ab', 'b': 'ba' if CTRL else 'bab'}
Fphi = sp.Matrix(sp.BlockMatrix([[E3, Aa], [Ab, E3 + Ab * Aa]])) if not CTRL else sp.Matrix(sp.BlockMatrix([[E3, Aa], [Ab, E3]]))
Ap = {x: Ad(word(phi[x], rho)) for x in 'ab'}
Ps = []
for perm in itertools.permutations(range(3)):
    for sg in itertools.product((1, -1), repeat=3):
        P = sp.zeros(3, 3)
        for i, j in enumerate(perm): P[i, j] = sg[i]
        if P.det() == 1 and all(sp.simplify(P * Ap[x] * P.T - Ad(rho[x])) == sp.zeros(3, 3) for x in 'ab'): Ps.append(P)
# SU(2) lifts: g with Ad(g) = P; check g rho(phi(x)) g^-1 = +rho(x)
def su2_of(P):
    w, x_, y_, zz = sp.symbols('w x y z', real=True)
    g = w * I2 + x_ * QI + y_ * QJ + zz * QK
    eqs = list(Ad(g) - P) + [w ** 2 + x_ ** 2 + y_ ** 2 + zz ** 2 - 1]
    sol = sp.solve(eqs, [w, x_, y_, zz], dict=True)
    return [g.subs(s_) for s_ in sol]
lifts = 0; res = []
for P in Ps:
    gs = su2_of(P)
    pos = any(all(sp.simplify(g * word(phi[x], rho) * g.inv() - rho[x]) == sp.zeros(2, 2) for x in 'ab') for g in gs)
    lifts += pos
    Z = sp.diag(P, P) * Fphi
    # Phi_{H^1} from R_bdry Z = Phi R_bdry (R_bdry has rank 3, so Phi is unique)
    Ph = sp.Matrix(3, 3, sp.symbols('p0:9'))
    sol = sp.solve(list(Rb * Z - Ph * Rb), list(Ph), dict=True)
    Phm = Ph.subs(sol[0]) if sol else None
    t = sp.symbols('t')
    cp = sp.factor(Phm.charpoly(t).as_expr()) if Phm is not None and not Phm.free_symbols else None
    kd = 3 - (Phm - E3).rank() if Phm is not None and not Phm.free_symbols else None
    res.append((str(cp), kd, len(sol) == 1 and Phm is not None and not Phm.free_symbols))
print('DECISIVE: SO(3) conjugators P (signed permutations, det 1, P Ad(rho(phi(x))) P^T = Ad(rho(x))): %d; lifting to SU(2) with the exact signs: %d; for each P (charpoly of Phi_{H^1}, dim ker(phi^* - I), Phi unique): %s'
      % (len(Ps), lifts, res))
t = sp.symbols('t')
ok['monodromy'] = len(Ps) == 4 and lifts == 1 and all(r[0] == str(sp.factor(t ** 3 - 1)) and r[1] == 1 and r[2] for r in res)
print('RESULT:', ', '.join('%s %s' % (k_, 'holds' if v else 'fails') for k_, v in ok.items()))
sys.exit(0 if all(ok.values()) else 1)
