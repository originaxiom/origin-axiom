"""sm2 (fam1-v1-unset-05): recomputation of Q0076 from the card's definitions alone. numpy and the standard library.
Run: python3 relays/claims/banking/code/sm2_Q0076_hand.py [--control]
Levels: every odd multiple of 3 from 9 to 243 (40 levels, a superset of the card's) and every level prime to 3 from 7 to 43 (13).
Control: every tick is read with C (C3) instead of the rotation it picks, so RL and (LR)^-1 must fail."""
import sys, itertools
import numpy as np
CTRL = '--control' in sys.argv
ok = {}
# ---------- GL(2, Z) ----------
M = lambda *r: np.array(r, dtype=np.int64)
L = M([1, 1], [0, 1]); R = M([1, 0], [1, 1]); C = M([0, -1], [1, -1]); P = M([0, 1], [1, 0]); I2 = np.eye(2, dtype=np.int64)
def inv(A):
    d = int(round(np.linalg.det(A))); a, b, c, e = A.ravel()
    return (M([e, -b], [-c, a]) * d)   # for det +-1: inverse = adj / det = adj * det
Ci = inv(C)
assert (C @ C @ C == I2).all() and (Ci == C @ C).all()
def rot3(A): return int(np.trace(A)) == -1 and int(round(np.linalg.det(A))) == 1
def sense(A): return int(np.sign(A[1, 0]))
mirror = P @ R; sigma = L @ P; LR = L @ R; RL = R @ L
g = inv(L) @ R @ R
gram = {
    'mirror rule P o R squared == LR': (mirror @ mirror == LR).all(),
    'sigma = L o P squared == LR': (sigma @ sigma == LR).all(),
    'P LR P == RL': (P @ LR @ P == RL).all(),
    'P C P == C^-1': (P @ C @ P == Ci).all(),
    'g == [[-1,-1],[2,1]]': (g == M([-1, -1], [2, 1])).all(),
    'g order 4 (g^2 = -I)': (g @ g == -I2).all(),
    'g LR g^-1 == (LR)^-1': (g @ LR @ inv(g) == inv(LR)).all(),
    'traces of P o R and its inverse': (int(np.trace(mirror)), int(np.trace(inv(mirror)))) == (1, -1),
}
gCg = g @ C @ inv(g)
gram['g C g^-1 rotation of order 3, sense of C, not in {C, C^-1}'] = (rot3(gCg) and sense(gCg) == sense(C)
                                                                      and not (gCg == C).all() and not (gCg == Ci).all())
def pick(T, cands):
    return [n for n, K in cands if rot3(T @ K) and sense(T @ K) == sense(K)]
picks = {'LR': pick(LR, [('C', C), ('C^-1', Ci)]), '(LR)^-1': pick(inv(LR), [('C', C), ('C^-1', Ci)]),
         'RL': pick(RL, [('C', C), ('C^-1', Ci)]), '(LR)^-1 with gCg^-1': pick(inv(LR), [('gCg^-1', gCg)])}
gram['picks LR -> C, (LR)^-1 -> C^-1, RL -> C^-1'] = picks['LR'] == ['C'] and picks['(LR)^-1'] == ['C^-1'] and picks['RL'] == ['C^-1']
print('DECISIVE: GL(2,Z): %s' % {k: bool(v) for k, v in gram.items()})
print('DECISIVE: GL(2,Z): g C g^-1 = %s; picks %s' % (gCg.tolist(), picks))
ok['GL2Z'] = all(gram.values()) and picks['(LR)^-1 with gCg^-1'] == ['gCg^-1']
# ---------- the register ----------
w = np.exp(2j * np.pi / 3); s3 = 2 / np.sqrt(3)
def register(N, r):
    z = np.exp(2j * np.pi / N); h = (N + 1) // 2; j = np.arange(N)
    G = np.sum(z ** ((-r * h * j * j) % N))
    rL = np.diag(z ** ((r * h * j * j) % N))
    rS = z ** ((r * np.outer(j, j)) % N) / G
    rR = rS @ rL.conj().T @ rS.conj().T
    C3 = rS.conj().T @ rL.conj().T
    return rL, rS, rR, C3
def fmt(v):
    v = float(v); return '%.6f' % (0.0 if abs(v) < 5e-7 else v)
def XY(T, K):
    K2 = K @ K; E = np.eye(len(K))
    Pi = {q: (E + w ** (-q) * K + w ** (-2 * q) * K2) / 3 for q in (1, 2)}
    X = (np.trace(Pi[1]) - np.trace(Pi[2]))
    Y = np.trace(T @ (Pi[1] + Pi[2])).imag
    return X, Y
lev3 = list(range(9, 244, 6)); levp = [n for n in range(7, 44, 2) if n % 3]
bad = []; unit_bad = []; rows = []
for N in lev3 + levp:
    for r in (1, -1):
        rL, rS, rR, C3 = register(N, r)
        E = np.eye(N)
        if not (np.allclose(rS @ rS.conj().T, E) and np.allclose(C3 @ C3 @ C3, E)):
            unit_bad.append((N, r)); continue
        C3i = C3.conj().T
        F = rL @ rR; Fi = np.linalg.inv(F); Sw = rR @ rL
        picked = {'LR': (F, C3, C3i), '(LR)^-1': (Fi, C3i, C3), 'RL': (Sw, C3i, C3)}
        row = []
        for name, (T, Kp, Ko) in picked.items():
            if CTRL: Kp, Ko = C3, C3i
            Xp, Yp = XY(T, Kp); Xo, Yo = XY(T, Ko)
            if N % 3 == 0:
                good = (abs(Xp.imag) < 1e-9 and abs(abs(Xp) - 2) < 1e-9 and abs(Xp * Yp - (-s3)) < 1e-9 and abs(Xo * Yo - s3) < 1e-9)
            else:
                good = abs(Xp) < 1e-9 and abs(Yp) < 1e-9 and abs(Xo) < 1e-9 and abs(Yo) < 1e-9
            row.append((name, int(round(Xp.real)), fmt((Xp * Yp).real / s3)))
            if not good: bad.append((N, r, name, complex(Xp), float(Yp)))
        X_LR = row[0][1]
        rows.append((N, r, X_LR))
        if N in (9, 27, 81):
            rg = rL.conj().T @ rR @ rR
            Kg = rg @ C3 @ np.linalg.inv(rg)
            if CTRL: Kg = C3
            Xg, Yg = XY(Fi, Kg)
            if not abs(Xg * Yg - (-s3)) < 1e-9: bad.append((N, r, 'reversed with gCg^-1', complex(Xg), float(Yg)))
            row.append(('(LR)^-1 with g C g^-1', int(round(Xg.real)), fmt((Xg * Yg).real / s3)))
        if N in (9, 15, 27, 81, 243, 7, 43):
            print('DECISIVE: N = %d, r = %+d: (tick, X with the picked rotation, X Y in units of 2/sqrt 3): %s' % (N, r, row))
flip = all(dict(((n, r), x) for n, r, x in rows)[(n, 1)] == -dict(((n, r), x) for n, r, x in rows)[(n, -1)] != 0 for n in lev3)
print('DECISIVE: %d levels divisible by 3 and %d prime to 3, r = +-1: registers not unitary or C3^3 != I: %s; X with C flips with r at every level divisible by 3: %s; failures: %d%s'
      % (len(lev3), len(levp), unit_bad, flip, len(bad), (' first %s' % bad[:3]) if bad else ''))
ok['register'] = not bad and not unit_bad and flip
print('RESULT:', ', '.join('%s %s' % (k, 'holds' if v else 'fails') for k, v in ok.items()))
sys.exit(0 if all(ok.values()) else 1)
