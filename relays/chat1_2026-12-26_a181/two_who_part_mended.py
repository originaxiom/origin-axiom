"""Card CHAT1_WR2, the add l written as b -> ba (the first script had b -> ab, which does not fit the exchange).  Exact where it can be (sympy / fractions), numbers elsewhere."""
import itertools, random
from fractions import Fraction as Q
import numpy as np, sympy as sp
I = 1j; one = np.eye(2)
qi = np.array([[I, 0], [0, -I]]); qj = np.array([[0, 1], [-1, 0]]); qk = qi@qj      # a, b, ab at the common point
s = np.array([0, 1, -1, 0])/np.sqrt(2)                                               # the opposite pair
rng = np.random.default_rng(181); rnd = random.Random(181)
def rand_sl2():
    m = rng.normal(size=(2, 2)) + I*rng.normal(size=(2, 2)); return m/np.sqrt(np.linalg.det(m)+0j)

print("1. share of the opposite pair = tr(g^-1 h)/2, any g, h of determinant 1")
eps = np.array([0, 1, -1, 0])                     # the form that picks the pair out, with no lengths used
worst = 0
for _ in range(2000):
    g, h, u, v = (rand_sl2() for _ in range(4))
    share = lambda x, y: eps @ (np.kron(x, y) @ s) / (eps @ s)
    t = np.trace(np.linalg.inv(g)@h)/2
    worst = max(worst, abs(share(g, h)-t), abs(share(g@u, h@u)-t), abs(share(v@g, v@h)-t), abs(share(h, g)-t))
print("   worst error, with a shared past, a shared future, and the two exchanged:", f"{worst:.1e}")

print("2. the 24 turns.  h acts on the common point by the matrix U with U a U^-1 = h(a), U b U^-1 = h(b)")
def implement(ha, hb):
    # solve U qi = ha U, U qj = hb U
    A = np.vstack([np.kron(one, qi.T) - np.kron(ha, one), np.kron(one, qj.T) - np.kron(hb, one)])
    w = np.linalg.svd(A); U = w[2][-1].conj().reshape(2, 2); assert w[1][-1] < 1e-9 < w[1][-2]
    return U/np.sqrt(np.linalg.det(U)+0j)
def act(word):
    a, b = qi, qj                                   # images of a and b after the word, first letter innermost
    for c in word:
        if c == 'l': f = (lambda A, B: (A, B@A))        # b -> ba, so that the exchange carries l into r (the reader's correction)
        elif c == 'r': f = (lambda A, B: (A@B, B))
        else: f = (lambda A, B: (B, A))
        a, b = f(a, b)
    return a, b
axes = [qi, qj, qk]
def rot(U): return np.array([[(-np.trace(p@U@q@np.linalg.inv(U))/2).real for q in axes] for p in axes]).round(6)
turns = {}
for n in range(0, 7):
    for w in itertools.product('lrp', repeat=n):
        w = ''.join(w); U = implement(*act(w)); R = rot(U); key = tuple(R.astype(int).ravel())
        p = abs(np.vdot(s, np.kron(one, U)@s))**2
        assert abs(p-(1+np.trace(R))/4) < 1e-9 and abs(np.linalg.det(R)-1) < 1e-9
        turns.setdefault(key, (w, round(p, 9)))
print("   turns reached:", len(turns)); tab = {}
for k, (w, p) in turns.items(): tab.setdefault(p, []).append(w)
for p in sorted(tab, reverse=True): print(f"   chance {p}: {len(tab[p])} turns, trace of the turn {4*p-1:.0f}, shortest words {tab[p][:4]}")
print("   mean over the 24:", sum(p for w, p in turns.values())/len(turns))

print("3. nothing is lost: for each question to the one, one to the other that is always answered the opposite way")
bad = 0
for k, (w, p) in turns.items():
    U = implement(*act(w)); st = np.kron(one, U)@s; R = rot(U)
    C = np.array([[np.vdot(st, np.kron(-I*x, -I*y)@st).real for y in axes] for x in axes]).round(9)
    bad += not (np.allclose(np.abs(C).sum(0), 1) and np.allclose(np.abs(C).sum(1), 1) and np.allclose(C, -R.T))
print("   turns where this fails:", bad)

print("4. each adds l or r as it likes, n times: the chance to be still opposite, exact")
Rl = sp.Matrix(3, 3, [round(x) for x in rot(implement(*act('l'))).ravel()]); Rr = sp.Matrix(3, 3, [round(x) for x in rot(implement(*act('r'))).ravel()])
M = (Rl+Rr)/2; P = sp.eye(3); prev = None; out = []
for n in range(0, 13):
    p = (1+(P*P.T).trace())/4; out.append(p); P = P*M
print("  ", [str(x) for x in out]); print("   above 1/4, each over the one before:", [str(sp.nsimplify((out[i+1]-sp.Rational(1, 4))/(out[i]-sp.Rational(1, 4)))) for i in range(12)])
print("   numbers of M:", M.eigenvals())

print("6. three, four, five parts: the numbers of the pairs")
def pairs(gs): return np.array([[np.trace(np.linalg.inv(x)@y)/2 for y in gs] for x in gs])
D = lambda gs: np.array([[g[0, 0], g[0, 1], g[1, 0], g[1, 1]] for g in gs])
for n in (3, 4, 5, 6):
    r = [np.linalg.matrix_rank(pairs([rand_sl2() for _ in range(n)]), tol=1e-7) for _ in range(20)]; print(f"   {n} parts: rank of the table of pairs {sorted(set(r))}")
adj = lambda g: np.array([[g[1, 1], -g[0, 1]], [-g[1, 0], g[0, 0]]])
gs = [rand_sl2() for _ in range(4)]; ms = [adj(g) for g in gs]       # g -> g^-1 keeps det; it mirrors the four directions
gm = [m for m in ms]
print("   mirror (g -> its inverse): pairs kept", np.allclose(pairs(gs), pairs(gm)), end='; ')
A = [np.linalg.inv(gs[0])@g for g in gs[1:]]; B = [np.linalg.inv(gm[0])@g for g in gm[1:]]
print("three parts the same up to a common change:", np.allclose([np.trace(A[0]), np.trace(A[1]), np.trace(np.linalg.inv(A[0])@A[1])], [np.trace(B[0]), np.trace(B[1]), np.trace(np.linalg.inv(B[0])@B[1])]), end='; ')
print("four parts: trace of the three in order", np.round(np.trace(A[0]@A[1]@A[2]), 6), "and mirrored", np.round(np.trace(B[0]@B[1]@B[2]), 6))
