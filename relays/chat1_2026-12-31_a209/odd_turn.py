"""A209, E6 and E7. The odd turn on half spins of all eleven directions. T takes the three of the history to their opposite
and does to the four a unit q from the side that goes with every turning of the three. Matrices, no choice hidden: eleven
gammas of size 32; one mirror done twice is +1 (kind A, the one the books want) or -1 (kind B)."""
import numpy as np
from functools import reduce
X, Y, Z, I = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex), np.eye(2, dtype=complex)
kr = lambda *a: reduce(np.kron, a)
G = []
for k in range(5):
    G += [kr(*([Z]*k+[X]+[I]*(4-k))), kr(*([Z]*k+[Y]+[I]*(4-k)))]
G.append(kr(Z, Z, Z, Z, Z)); one = np.eye(32)          # G[0..2] history, G[3..6] the four, G[7..10] our world (time apart, no matter here)
assert all(np.allclose(G[a]@G[b]+G[b]@G[a], 2*(a == b)*one) for a in range(11) for b in range(11))
B = lambda a, b: G[a]@G[b]/2                            # generator of a turning in the plane a b
sd = [[B(3, 4)+B(5, 6), B(3, 5)-B(4, 6), B(3, 6)+B(4, 5)], [B(3, 4)-B(5, 6), B(3, 5)+B(4, 6), B(3, 6)-B(4, 5)]]   # two commuting threes
print('the two threes on the four commute:', all(np.allclose(a@b, b@a) for a in sd[0] for b in sd[1]))
chi = G[3]@G[4]@G[5]@G[6]; P = [(one+chi)/2, (one-chi)/2]
print('the second three moves only one half of the half spins:', [round(float(np.abs(sd[1][0]@p).max()), 3) for p in P])
def ex(M, t): w, v = np.linalg.eigh(1j*M); return v@np.diag(np.exp(-1j*t*w))@v.conj().T
R = G[0]@G[1]@G[2]
def vec(U):                                             # what U does to the eleven directions
    return np.array([[np.trace(G[a]@U@G[b]@np.linalg.inv(U)).real/32 for b in range(11)] for a in range(11)])
hist = [B(0, 1), B(1, 2), B(2, 0)]
for kind, c in (('A: one mirror twice is +1', 1), ('B: one mirror twice is -1', 1j)):
    print(kind)
    for m in (1, 2, 3, 4, 5, 6, 8, 10, 12, 20):          # q = a turning by a full round / m
        T = c**3*R@ex(sd[1][0], 2*np.pi/m/1); V = vec(T)
        ok = all(np.allclose(T@(h+s), (h+s)@T) for h, s in zip(hist, [sd[0][0], sd[0][0], sd[0][0]])) if False else np.allclose(T@sd[0][1], sd[0][1]@T)
        k = 1; W, S = V@V, T@T
        while not np.allclose(W, np.eye(11)): W = W@V@V; S = S@T@T; k += 1
        print(f'   q of order {m:2d}: T done {2*k:2d} times is nothing on the directions; on the half spins it is then {round(float(S[0, 0].real)):+d}'
              f'  {"goes" if np.allclose(S, one) else "does not go"};  the turn done twice on the two halves: {np.round(np.trace(T@T@P[0])/16, 3)}, {np.round(np.trace(T@T@P[1])/16, 3)}')
