"""Three ticks, all lengths alike: one wave of the force goes round once by a mirror with a slide, between the two legs of matter. Nothing or not? Own code.
python3 relays/sm3_bank/thoughts/one_real_loop.py [--control]   (the control lets the waves of the force carry no sign: exit 1)"""
import itertools, sys
from math import gamma, pi
import numpy as np

CONTROL = "--control" in sys.argv[1:]
rng = np.random.default_rng(12)
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""))


sig = [np.array(m, dtype=complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
I2, I3 = np.eye(2), np.eye(3)
eps = np.array([[0, 1], [-1, 0]], dtype=complex)


def on(*ops):
    M = np.ones((1, 1))
    for o in ops:
        M = np.kron(M, o)
    return M


# ------------------------------------------------ 1. the ways round by a mirror
# propagators together: integral of e^(i p v) K_i K_j / K^6 over seven directions = C (d_ij / |v|^3 - 3 v_i v_j / |v|^5)
# mirror across k, slide by a half along l, the third direction m; across the mirror every distance u once: integrals of 1/|v|^3, v_l^2/|v|^5, u^2/|v|^5
R = 400
X, Y = np.meshgrid(np.arange(-R, R) + 0.5, np.arange(-R, R + 1), indexing="ij")
r2 = X ** 2 + Y ** 2
inside = r2 < (R - 1) ** 2
along = (2 / r2 - 4 * X ** 2 / r2 ** 2)[inside].sum()
beside = (2 / r2 - 4 * Y ** 2 / r2 ** 2)[inside].sum()
exact = gamma(0.25) ** 4 / (4 * pi)
print("1. one mirror: along the slide %.4f, beside it %.4f, across it 0; Gamma(1/4)^4/(4 pi) = %.4f" % (along, beside, exact))
say("the sum has a closed form and is not nothing", abs(beside - exact) < 2e-2 and abs(along + exact) < 2e-2)
t = exact


def heard(w, way):
    """P^(k): what the mirror across k gives to the three steps, with the weight of the sign"""
    out = []
    for k in range(3):
        P = np.zeros(3)
        P[(k + way) % 3], P[(k - way) % 3] = -t, t
        out.append(w[k] * P)
    return out


w = np.array([1.0, 1.0, 1.0]) if CONTROL else np.array([1.0, -1.0, -1.0])

# ------------------------------------------------ 2. the force's seven directions, by the full matrices
g4 = [on(sig[0], s) for s in sig] + [on(sig[1], I2)]
g5 = on(sig[2], I2)
G4 = [on(x, I2) for x in g4]
G3 = [on(g5, s) for s in sig]
say("seven steps that anticommute", all(np.allclose(a @ b + b @ a, 2 * (i == j) * np.eye(8)) for i, a in enumerate(G4 + G3) for j, b in enumerate(G4 + G3)))


def loop(m, w, way=1):
    """what the loop makes of the matrix m between the two legs (the part that hears the steps apart)"""
    tot = np.zeros((8, 8), dtype=complex)
    for k, P in enumerate(heard(w, way)):
        inner = sum(P[i] * G3[i] @ m @ G3[i] for i in range(3))
        r = [-1 if a == k else 1 for a in range(3)]   # the mirror on the force's own wave
        tot += sum(G @ inner @ G for G in G4) + sum(r[a] * G3[a] @ inner @ G3[a] for a in range(3))
    return tot


num = []
for c in range(3):
    m = on(np.eye(4), sig[c])
    L = loop(m, w)
    x = np.trace(L @ m) / 8
    num.append(x.real)
    say("direction %d: a number times itself" % (c + 1), np.allclose(L, x * m))
print("2. the numbers for the three directions: %s, over t: %s" % (np.round(num, 3), np.round(np.array(num) / t, 6)))
say("they are 0, -20 t, +20 t", np.allclose(num, [0, -20 * t, 20 * t]))
say("the other way of turning space over gives the opposite", np.allclose([(np.trace(loop(on(np.eye(4), s), w, -1) @ on(np.eye(4), s)) / 8).real for s in sig], [0, 20 * t, -20 * t]))
say("where the space spins join to nothing it does nothing", np.allclose(loop(np.eye(8), w), 0))
# the doublet gives off the wave: Gamma^M R K_M K-slash, summed; a number for all families alike
leg = sum(sum((-1 if a == k else 1) * P[a] for a in range(3)) for k, P in enumerate(heard(w, 1)))
say("when the doublet gives off the wave the steps are heard alike", abs(leg) < 1e-9)

# the letters: the ten, the five-bar and the doublet are together nothing, so T_Q . T_d = (C_H - C_Q - C_d)/2, for the whole force and for the part without the sign
casimir = {"10": 18 / 5, "5": 12 / 5}
#        the two reps, then for each leg: colour, weak, charge Y; the doublet of the 5 has no colour
kinds = {"d": ("10", "5", 4 / 3, 3 / 4, 1 / 6, 0, 1 / 3), "u": ("10", "10", 4 / 3, 3 / 4, 1 / 6, 0, -2 / 3), "e": ("5", "10", 0, 3 / 4, -1 / 2, 0, 1.0)}
weight = {}
for nm, (A, B, col, wk1, y1, wk2, y2) in kinds.items():
    full = (12 / 5 - casimir[A] - casimir[B]) / 2
    known = -col + (3 / 4 - wk1 - wk2) / 2 + 3 / 5 * y1 * y2
    weight[nm] = full - known
print("   by letters, the waves that carry the sign, with a doublet of the 5:", {k: round(v, 10) for k, v in weight.items()})
say("they weigh d, u and e as 1, 2 and 3 halves", np.allclose([weight[k] for k in "due"], [-0.5, -1, -1.5]))

# ------------------------------------------------ 3. the tables of the families
one = [np.array([[-1j * ((a - b) * (b - c) * (c - a) / 2) for c in range(3)] for b in range(3)]) for a in range(3)]
turn = [on(s / 2, I2, I3) + on(I2, s / 2, I3) + on(I2, I2, x) for s, x in zip(sig, one)]
expm = lambda A: (lambda e, V: V @ np.diag(np.exp(-1j * e)) @ V.conj().T)(*np.linalg.eigh(A))
half = [expm(pi * A) for A in turn]
D = [on(I2, I2, np.diag(I3[i])) for i in range(3)]


def waves(axis):
    M = np.vstack([g - (1 if axis is None or k == axis else -1) * np.eye(12) for k, g in enumerate(half)])
    s, vt = np.linalg.svd(M)[1:]
    W = vt[(s > 1e-9).sum():].conj()
    return np.array([np.linalg.svd(W.conj() @ d @ W.T)[2][0].conj() @ W for d in D])


U, Q = waves(None), waves(0)


def laws(apart):
    A = [on(s / 2, I2, I3) + on(I2, s / 2, I3) for s in sig]
    B = [on(I2, I2, x) for x in one]
    E, gens = np.eye(12), []
    for k in range(3):
        a = on(A[k], E, I3) + on(E, A[k], I3) + on(E, E, one[k])
        b = on(B[k], E, I3) + on(E, B[k], I3)
        gens += [a, b] if apart else [a + b]
    e, V = np.linalg.eigh(sum(x.conj().T @ x for x in gens))
    return V[:, e < 1e-8].T.conj().reshape(-1, 12, 12, 3)[:, :, :, 0]


S = [on(s, I2, I3) for s in sig]
Se = [on(eps @ s @ np.linalg.inv(eps), I2, I3) for s in sig]
numc = np.array(num) / 20 / t                         # 0, -1, +1


def dress(T, e):
    """the law with the loop beside it: the part of the space spins along c times 1 + e P_c"""
    # on the space spins T = eps (t0 + sum t_c s_c); s_i s_c s_i = s_c for i = c and -s_c else, so four flips pick the part along c
    out = T.copy()
    flip = lambda M, i: Se[i] @ M @ S[i]
    for c in range(3):
        part = (T + flip(T, c) - flip(T, (c + 1) % 3) - flip(T, (c + 2) % 3)) / 4
        out = out + e * numc[c] * part
    return out


table = lambda T: np.einsum("ax,xy,by->ab", Q, T, U)
sv = lambda M: np.linalg.svd(M, compute_uv=False)
arrow = lambda a, b: abs(np.linalg.det(a @ a.conj().T @ b @ b.conj().T - b @ b.conj().T @ a @ a.conj().T))
print("3. The families")
cn = lambda n: rng.normal(size=n) + 1j * rng.normal(size=n)
LA, LJ = laws(True), laws(False)
Ta = np.tensordot(cn(len(LA)), LA, 1)
m0, m1 = table(Ta), table(dress(Ta, 0.01))
print("   a law that does not hear the direction, d: masses by direction %s; with the loop at a hundredth %s" % (np.round(abs(np.diag(m0)), 5), np.round(abs(np.diag(m1)), 5)))
up = abs(np.diag(m1)) / abs(np.diag(m0)) - 1
say("it still mixes nothing", abs(m1 - np.diag(np.diag(m1))).max() < 1e-9)
say("but the two beside the axis are parted, one up and one down by the same share", abs(up[1] + up[2]) < 1e-3 and abs(up[1] - up[2]) > 1e-3 and abs(up[0]) < 1e-9, str(np.round(up, 5)))
Td = np.tensordot(cn(len(LJ)), LJ, 1)
sym = lambda T, s: T + s * T.T
for nm, s in (("5", 1), ("45", -1)):
    Tu = sym(np.tensordot(cn(len(LJ)), LJ, 1), s)
    es = [0.0, 1e-3, 2e-3]
    js = [arrow(table(dress(Tu, e)), table(dress(Td, e))) for e in es]
    print("   a law that hears it, u by a doublet of the %s: the arrow's number at 0, 1 and 2 thousandths: %.2e %.2e %.2e" % ((nm,) + tuple(js)))
    grow = np.log2(js[2] / js[1]) if js[1] > 0 and js[2] > 0 else 0
    print("     it grows with the power %.2f of the loop" % grow)
    say("   no arrow without the loop, and one of the second order with it (%s)" % nm, js[0] < 1e-9 and js[1] > 1e-9 and abs(grow - 2) < 0.05)
    es = (1e-3, 2e-3)
    H = [abs(np.linalg.svd(table(dress(Tu, e)))[0].conj().T @ np.linalg.svd(table(dress(Td, e)))[0]) for e in es]
    H0 = abs(np.linalg.svd(table(Tu))[0].conj().T @ np.linalg.svd(table(Td))[0])
    new = [(a, b) for a in range(3) for b in range(3) if H0[a, b] < 1e-9]
    say("   the mixing with the third family is of the first order", all(abs(H[1][q] / H[0][q] - 2) < 0.05 for q in new) and len(new) == 4)
print("ALL:", ok)
sys.exit(0 if ok else 1)
