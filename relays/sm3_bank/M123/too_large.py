"""M123: is the no of the rhythm too large?  sm3, data-free.  --control: the turn forbids nothing."""
import sys, itertools, math
import numpy as np
from scipy.optimize import minimize
CONTROL = '--control' in sys.argv
bad = []
def say(n, ok):
    print(('ok   ' if ok else 'FAIL ') + n)
    if not ok: bad.append(n)
rs = np.random.default_rng(123)

print('0. can a space that turns by its own curving be folded?')
def folds(n, L):
    """is there an R with det -1 that keeps the lengths and takes the curving tensor to itself? n -> det(R) R n R^T"""
    S = [np.diag(d) for d in itertools.product((1, -1), repeat=3)]
    P = [np.eye(3)[list(q)] for q in itertools.permutations(range(3))]
    m = np.diag([n[i]*L[i]**2 for i in range(3)])/np.prod(L)
    return any(np.linalg.det(s@p) < 0 and np.allclose(np.linalg.det(s@p)*(s@p)@m@(s@p).T, m) for s in S for p in P)
say('the round kind: never', not any(folds((1, 1, 1), 10**rs.uniform(-1, 1, 3)) for _ in range(200)) and not folds((1, 1, 1), (1, 1, 1)))
say('the flat kind: always', all(folds((0, 0, 0), 10**rs.uniform(-1, 1, 3)) for _ in range(50)))

print('1. the turn on a spin in seven directions')
s = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]; I = np.eye(2)
k = np.kron
g4 = [k(s[0], I)] + [k(1j*s[1], x) for x in s]; g5 = 1j*g4[0]@g4[1]@g4[2]@g4[3]
G = [k(g, I) for g in g4] + [k(1j*g5, x) for x in s]                 # ours 0..3, the room 4..6
eta = np.diag([1]+[-1]*6)
say('seven right matrices', all(np.allclose(G[a]@G[b]+G[b]@G[a], 2*eta[a, b]*np.eye(8)) for a in range(7) for b in range(7)))
rows = []                                                            # G0 Ga kept for ours, turned for the room
for a in range(1, 7):
    A = G[0]@G[a]; sg = 1 if a < 4 else -1
    rows.append(k(A, np.eye(8)) - sg*k(np.eye(8), A.T))              # A P - sg P A = 0
_, sv, V = np.linalg.svd(np.vstack(rows)); null = V[np.sum(sv > 1e-9):]
T = null[0].reshape(8, 8); T = T/np.sqrt((T@T)[0, 0]); H = k(g5, I)
say('the turn is the hand and nothing else (one solution, up to a number)', len(null) == 1 and (np.allclose(T, H) or np.allclose(T, -H)))

print('2. quiet ways to begin: p with sum 1 and sum of squares 1, ours 0 1 2, the room 3 4 5')
odd = lambda *i: sum(x > 2 for x in i) % 2 == 1
def walls(point):
    W = []
    for a in range(6):
        if not (point and odd(a)): W.append(('force along', (a,), 0, {a: 1}))
    for a, b in itertools.combinations(range(6), 2):
        if not (point and odd(a, b)): W.append(('force round', (a, b), 1, {a: -1, b: -1}))
    for a in range(6):
        for b, c in itertools.combinations([x for x in range(6) if x != a], 2):
            if not (point and odd(a, b, c)): W.append(('gravity', (a, b, c), 1, {a: 1, b: -1, c: -1}))
    return W
def mat(W):
    A = np.zeros((len(W), 6)); c = np.zeros(len(W))
    for i, (_, _, k0, d) in enumerate(W):
        c[i] = k0
        for j, v in d.items(): A[i, j] = v
    return A, c
def draw(n):
    x = rs.normal(size=(n, 6)); x -= x.mean(1, keepdims=True); x /= np.linalg.norm(x, axis=1, keepdims=True)
    return 1/6 + x*math.sqrt(1-1/6)
def best(W, tries=60):
    A, c = mat(W); b = (-9, None)
    for _ in range(tries):
        x0 = np.append(draw(1)[0], -1)
        r = minimize(lambda z: -z[6], x0, method='SLSQP', constraints=[{'type': 'eq', 'fun': lambda z: z[:6].sum()-1}, {'type': 'eq', 'fun': lambda z: (z[:6]**2).sum()-1},
             {'type': 'ineq', 'fun': lambda z: A@z[:6]+c-z[6]}], options={'maxiter': 300, 'ftol': 1e-13})
        if r.success and r.x[6] > b[0]: b = (r.x[6], r.x[:6])
    return b
D = draw(2000000)
def share(W):
    A, c = mat(W); ok = np.ones(len(D), bool)
    for i in range(len(c)): ok &= D@A[i]+c[i] > 0
    return ok
we, wp = walls(False), walls(not CONTROL)
be, bp = best(we), best(wp)
print('   everywhere: %d walls, best least margin %.6f' % (len(we), be[0])); print('   at a point: %d walls, best least margin %.6f at' % (len(wp), bp[0]), np.round(bp[1], 4))
qe, qp = share(we), share(wp)
print('   share of quiet ways: everywhere %.6f, at a point %.6f' % (qe.mean(), qp.mean()))
if qp.any():
    q = D[qp]; print('   at a point: ours all grow in', round((q[:, :3] > 0).all(1).mean(), 4), '; how many of the room shrink (0..3):', [round(((q[:, 3:] < 0).sum(1) == m).mean(), 3) for m in range(4)],
          '; the volume of the room shrinks in', round((q[:, 3:].sum(1) < 0).mean(), 3))
nof = [w for w in walls(True) if w[0] == 'gravity']; print('   at a point, gravity alone: quiet', round(share(nof).mean(), 5), '; everywhere, gravity alone:', round(share([w for w in we if w[0] == 'gravity']).mean(), 6))
for nm, keep in (('gravity and the force along', ('gravity', 'force along')), ('gravity and the force round', ('gravity', 'force round')), ('the force alone, along and round', ('force along', 'force round'))):
    w = [v for v in walls(True) if v[0] in keep]; o = share(w); q = D[o]
    print('   at a point,', nm + ': quiet %.6f' % o.mean(), '' if not o.any() else '; of the room shrink (0..3): ' + str([round(float(((q[:, 3:] < 0).sum(1) == m).mean()), 3) for m in range(4)]))
ours2 = lambda v: v[0] == 'force round' and max(v[1]) < 3
room2 = lambda v: v[0] == 'force round' and min(v[1]) > 2
for nm, drop in (('without a force round between two of ours', ours2), ('without a force round between two of the room', room2)):
    w = [v for v in walls(True) if not drop(v)]; o = share(w); q = D[o]
    print('   at a point,', nm + ': quiet %.6f' % o.mean(), '' if not o.any() else '; ours all grow in %.3f; of the room shrink (0..3): ' % (q[:, :3] > 0).all(1).mean() + str([round(float(((q[:, 3:] < 0).sum(1) == m).mean()), 3) for m in range(4)]), 'best least margin %.4f' % best(w)[0])
w = [v for v in we if not ours2(v)]; print('   everywhere, without a force round between two of ours: quiet', share(w).mean(), 'best least margin %.4f' % best(w)[0])
say('at a point: none is quiet either (I had left it open)', be[0] < 1e-6 and bp[0] < 1e-6 and not qp.any())
say('everywhere: none is quiet (control: agy-002 and B2137 have it so)', be[0] < 1e-6 and not qe.any())
say('the turn makes a difference at a point', len(wp) < len(we))

print('3. a surplus by kinds on the round space divided by the eight')
def spin(j):
    d = int(2*j+1); m = [j-i for i in range(d)]; Jp = np.zeros((d, d), complex)
    for i in range(1, d): Jp[i-1, i] = math.sqrt(j*(j+1)-m[i]*(m[i]+1))
    return [(Jp+Jp.conj().T)/2, (Jp-Jp.conj().T)/2j, np.diag(m).astype(complex)]
def cross(j2, L):
    a, b, c = L; J = spin(j2/2); M = sum(k(J[i], s[i])/L[i] for i in range(3)) + (a*a+b*b+c*c)/(4*a*b*c)*np.eye(2*(j2+1))
    N = sum(k(J[i], s[i]) for i in range(3)) + .75*np.eye(2*(j2+1))
    return int((np.linalg.eigvalsh(M) > 0).sum()-(np.linalg.eigvalsh(N) > 0).sum())
def mult(j2):
    """in the step j: how often the plain one and each sign of the eight; by characters, counted out"""
    if j2 % 2: return (0, 0, 0, 0)
    j = j2//2; chi = [2*j+1] + [(-1)**j]*3                              # one, and a half-turn about each axis
    return tuple((chi[0]+sum(e*x for e, x in zip(eps, chi[1:])))//4 for eps in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)))
def kinds(L):
    out = np.zeros(4, int); whole = 0; j2 = still = 0
    while still < 6:
        d = cross(j2, L); out += d*np.array(mult(j2)); whole += d*(j2+1); still = 0 if d else still+1; j2 += 1
    return out.tolist(), whole
for x in (4.5, 6, 8.1, 11, 16.1): o, w = kinds((x, 1, 1)); print(f'   long {x}: plain {o[0]}, with a sign {o[1:]}; undivided {w}')
say('foretold: long 6: none of the plain, two of each with a sign', kinds((6, 1, 1))[0] == [0, 2, 2, 2])

print('4. three force fields that go round in the flat folded room; ours alike')
x = rs.normal(size=(400000, 4)); w = np.array([3, 1, 1, 1.]); x -= (x@w)[:, None]/w.sum(); x /= np.sqrt((x*x)@w)[:, None]; p = 1/6 + x*math.sqrt(5/6)
Sm = p[:, 1:].sum(1); q = (p[:, 1:].min(1) > Sm-1); qq = p[q]
print('   quiet: %.3f of all ways; ours grow in %.4f of them; of the room shrink (0..3):' % (q.mean(), (qq[:, 0] > 0).mean()), [round(float(((qq[:, 1:] < 0).sum(1) == m).mean()), 3) for m in range(4)])
say('foretold: in every quiet way ours grow', bool((qq[:, 0] > 0).all()))
print('DECISIVE: a room that turns by its curving cannot be folded; at the points one hand only; no quiet way there; the kinds differ by few' if not bad else 'NOT AS FORETOLD')
sys.exit(1 if bad else 0)
