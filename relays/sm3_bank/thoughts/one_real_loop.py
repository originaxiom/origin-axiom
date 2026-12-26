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
# ------------------------------------------------ 4. after the hostile reading (the SM seat, M125): what is narrower, and what comes out otherwise here
print("4. After the hostile reading")
kinds_of_term = {"none": np.eye(8), "one": None, "two": None, "three": on(g5, I2)}
for nm, make in (("one", lambda c: G3[c]), ("two", lambda c: on(np.eye(4), sig[c]))):
    v = []
    for c in range(3):
        m, L = make(c), loop(make(c), w)
        x = np.trace(L @ np.linalg.inv(m)) / 8
        assert np.allclose(L, x * m)
        v.append(x.real / t)
    kinds_of_term[nm] = v
print("   by kind of term, over t: one step %s, two steps %s" % tuple(np.round(kinds_of_term[k], 6) for k in ("one", "two")))
say("one step gives 0, +12, -12 and two steps 0, -20, +20", np.allclose(kinds_of_term["one"], [0, 12, -12]) and np.allclose(kinds_of_term["two"], [0, -20, 20]))
say("no step and three steps give nothing", np.allclose(loop(np.eye(8), w), 0) and np.allclose(loop(on(g5, I2), w), 0))
say("one and two steps as 5 to 3 give nothing on the light waves", all(np.allclose(loop(5 * G3[c] + 3 * on(np.eye(4), sig[c]), w) @ on((np.eye(4) + g5) / 2, I2), 0) for c in range(3)) and not np.allclose(loop(G3[1], w), 0))


def fixed(gens):
    e, V = np.linalg.eigh(sum(x.conj().T @ x for x in gens))
    return V[:, e < 1e-8].T.conj().reshape(-1, 12, 12, 3)[:, :, :, 0]


E12 = np.eye(12)
both = lambda x: on(x, E12, I3) + on(E12, x, I3)
sp, ow, lb = [on(s / 2, I2, I3) for s in sig], [on(I2, s / 2, I3) for s in sig], [on(I2, I2, x) for x in one]
do = [on(E12, E12, x) for x in one]
cases = {"label and own spin by themselves": [g for k in range(3) for g in (both(sp[k]), both(ow[k]), both(lb[k]) + do[k])],
         "the same, the doublet on a step of space": [g for k in range(3) for g in (both(sp[k]) + do[k], both(ow[k]), both(lb[k]))],
         "own spin with space, label by itself": [g for k in range(3) for g in (both(sp[k]) + both(ow[k]) + do[k], both(lb[k]))],
         "all joined": [both(sp[k]) + both(ow[k]) + both(lb[k]) + do[k] for k in range(3)]}
moved = {}
for nm, gens in cases.items():
    L = fixed(gens)
    T = np.tensordot(cn(len(L)), L, 1)
    a, b = table(T), table(dress(T, 0.01))
    moved[nm] = abs(b - a).max()
    print("   %s: %d terms; the table moves by %.1e; before the loop\n      %s" % (nm, len(L), moved[nm], str(np.round(abs(a), 3)).replace("\n", "\n      ")))
mv = list(moved.values())
say("the loop does nothing if neither is heard, and something if one is", max(mv[:2]) < 1e-12 and min(mv[2:]) > 1e-5)

# the arrow: anything added to both tables, and the loop at unlike lengths
Tu, Td = sym(np.tensordot(cn(len(LJ)), LJ, 1), 1), np.tensordot(cn(len(LJ)), LJ, 1)
Xu, Xd = (cn((3, 3)) for _ in range(2))
a = [arrow(table(Tu) + e * Xu, table(Td) + e * Xd) for e in (1e-4, 2e-4)]
p1 = np.log2(a[1] / a[0])
keep = numc.copy()
a = []
unlike = (np.array([0.3, -1.4, 0.8]), np.array([0.7, -0.5, 1.9]))
for e in (1e-4, 2e-4):
    M = []
    for T, n in zip((Tu, Td), unlike):
        numc[:] = n
        M.append(table(dress(T, e)))
    a.append(arrow(*M))
numc[:] = keep
p2 = np.log2(a[1] / a[0])
say("the arrow begins with the second power, whatever is added and for unlike lengths", abs(p1 - 2) < 0.02 and abs(p2 - 2) < 0.02, "powers %.3f and %.3f" % (p1, p2))

# the doublet's own turning: its field is a form H_N that moves by d and d*, so S has H*_N (d_M A_N - d_N A_M) H_M once
G7 = G4 + G3
Pfull = heard(w, 1)


def turning(c, comps):
    """leg + leg of the heard part K_c K_j, by letters T_H.T_H; the wave goes round by the mirror k, which turns its direction k"""
    tot = np.zeros((8, 8), dtype=complex)
    for k, P in enumerate(Pfull):
        r = [1] * 4 + [-1 if a == k else 1 for a in range(3)]
        tot += P[c] * sum(r[N] * G7[N] @ G3[c] @ G7[N] for N in comps)
    x = np.trace(tot @ G3[c]) / 8
    assert np.allclose(tot, x * G3[c])
    return x.real / t


# signs: with S = psi* G.D psi + H*(-D^2)H + H*_N F_MN H_M + psi* H psi and antihermitian letters T1 = T2 + T3, by -i K-slash / K^2 for matter:
#   between the legs:  -(correction) = + T1.T2  G^P K G_c K G^P / K^6
#   turning, two legs: -(correction) = -(T1.T3 - T2.T3) K_c G^N K G^N / K^6 = -T3.T3 (...)
# the same rules for the part of the wave along its motion: check that the three legs add up to minus a half of the squares
T1, T2, T3 = [rng.normal(size=4) for _ in range(3)]
T1 = T2 + T3
along_motion = -T1 @ T2 - T1 @ T3 + T2 @ T3
say("the signs: the part along the motion adds up to minus a half of the three squares", abs(along_motion + (T1 @ T1 + T2 @ T2 + T3 @ T3) / 2) < 1e-12)
heavy = {"doublet": 12 / 5 - 3 / 4 - 3 / 5 / 4, "Q": 18 / 5 - 4 / 3 - 3 / 4 - 3 / 5 / 36, "L": 12 / 5 - 3 / 4 - 3 / 5 / 4}
say("the heavy waves do the same to Q, L and the doublet, three halves", np.allclose(list(heavy.values()), 1.5))
rows = {}
for nm, comps in (("three components", range(4, 7)), ("all seven", range(7))):
    tr = [turning(c, comps) for c in range(3)]
    # hermitian letters, T.T = -t.t: in the units of (letters times loop) the turning adds + 3/2 of it, the same for d, u and e
    add = [1.5 * x for x in tr]
    rows[nm] = [round(float(weight[q] * kinds_of_term["one"][1] + add[1]), 6) for q in "due"]
    print("   the doublet a form with %s: its turning gives %s on two legs, over t and the letters; next step for d, u, e: %s" % (nm, np.round(tr, 6), rows[nm]))
print("   the loop alone: %s" % [round(float(weight[q] * kinds_of_term["one"][1]), 6) for q in "due"])
say("three components as the report has it, seven otherwise, equal steps in both", np.allclose(rows["three components"], [-9, -15, -21]) and np.allclose(rows["all seven"], [3, -3, -9]))
print("ALL:", ok)
sys.exit(0 if ok else 1)
