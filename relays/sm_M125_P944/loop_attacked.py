"""M125, hostile: sm3's one real loop round three ticks (ONE_REAL_LOOP.md, a666305d9), gone through with a program of my own. Own matrices, own light waves, own laws; the sum over the ways by the turn-over functions of heat and not by adding up a square. No data. python3 loop_attacked.py [--control]   (the control takes the sign off the force's waves: exit 1)"""
import itertools
import sys
from functools import reduce
from math import gamma, pi
import numpy as np
rng = np.random.default_rng(138); kr = lambda *m: reduce(np.kron, m); I2 = np.eye(2, dtype=complex); s = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]; eps = np.array([[0, 1], [-1, 0]], complex)
w4 = [kr(s[0], I2), kr(s[1], s[0]), kr(s[1], s[1]), kr(s[1], s[2])]; w5 = reduce(np.matmul, w4); G = [kr(g, I2) for g in w4] + [kr(w5, x) for x in s]
assert all(np.allclose(G[i] @ G[j] + G[j] @ G[i], 2 * (i == j) * np.eye(8)) for i in range(7) for j in range(7))
# ---- 1a. the sum over the ways round by a mirror across k that slides by half a step along l; m is the third direction; lengths L
def ways(Ll, Lm, N=40):
    """integral over s of the sum over plane waves of (their part along l, along m) squared, with the sign of the slide: small s by images, large s by waves"""
    x, wt = np.polynomial.legendre.leggauss(160); out = np.zeros(2); n = np.arange(-N, N + 1); s0 = Ll * Lm / (4 * pi)
    for a, b, big in ((0, s0, False), (s0, 60 * s0, True)):
        if big: u = np.exp((x + 1) / 2 * np.log(b / a)) * a; du = wt / 2 * np.log(b / a) * u
        else: u = b * np.exp(-6 * (1 - x) / 2); du = wt / 2 * 6 * u                                      # below that what is left is less than e^(-1000)
        for t, d in zip(u, du):
            if big: pl, pm = 2 * pi * n / Ll, 2 * pi * n / Lm; sg = (-1.) ** n; A, B = np.sum(sg * np.exp(-t * pl ** 2)), np.sum(np.exp(-t * pm ** 2)); A2, B2 = np.sum(sg * pl ** 2 * np.exp(-t * pl ** 2)), np.sum(pm ** 2 * np.exp(-t * pm ** 2))
            else:
                vl, vm = (n + .5) * Ll, n * Lm; c = 1 / np.sqrt(4 * pi * t); A, B = Ll * c * np.sum(np.exp(-vl ** 2 / 4 / t)), Lm * c * np.sum(np.exp(-vm ** 2 / 4 / t)); A2, B2 = Ll * c * np.sum((1 / (2 * t) - vl ** 2 / (4 * t * t)) * np.exp(-vl ** 2 / 4 / t)), Lm * c * np.sum((1 / (2 * t) - vm ** 2 / (4 * t * t)) * np.exp(-vm ** 2 / 4 / t))
            out += d * np.array([A2 * B, A * B2])
    return out
a, b = ways(1, 1); t = gamma(.25) ** 4 / (4 * pi); unit = (b - a) / (2 * t)
print("1. the ways round by one mirror, alike lengths: beside the slide less along it, over twice Gamma(1/4)^4/(4 pi): %.8f; it has to be 1/(4 pi) = %.8f" % (unit, 1 / (4 * pi)))
a2, b2 = ways(1, 1.4), ways(1.4, 1); print("   with unlike lengths the two mirrors give other numbers: %.4f and %.4f, against %.4f" % ((a2[1] - a2[0]) / (2 * t) * 4 * pi, (b2[1] - b2[0]) / (2 * t) * 4 * pi, 1))
SIGN = [1, 1, 1] if "--control" in sys.argv[1:] else [1, -1, -1]; good = []
def tensor(way=1):
    P = np.zeros((3, 3))
    for k in range(3): P[k, (k + way) % 3], P[k, (k - way) % 3] = -t, t
    return P
def loop(F, sign=SIGN, way=1):
    """the part that hears the steps apart, for a term F of the law between the two legs, in seven dimensions; the mirror acts on the force's own wave"""
    out = np.zeros((8, 8), complex)
    for k, P in enumerate(tensor(way)):
        inner = sum(P[i] * G[4 + i] @ F @ G[4 + i] for i in range(3)); out += sign[k] * sum((-1 if M == 4 + k else 1) * G[M] @ inner @ G[M] for M in range(7))
    return out
KIND = {"no step": [np.eye(8)] * 3, "one step": G[4:], "two steps": [1j * G[4 + (c + 1) % 3] @ G[4 + (c + 2) % 3] for c in range(3)], "three steps": [G[4] @ G[5] @ G[6]] * 3}
num = {}
for name, F in KIND.items():
    row = []
    for X in F: L = loop(X); c = np.trace(L @ X.conj().T) / 8; assert np.allclose(L, c * X); row.append(c.real / t)
    num[name] = row
print("   what the loop does to a term of the law, over t, for the axis, the next step, the one before:"); [print("      %-12s %s" % (k, " ".join("%+.0f" % (x + 0.) for x in v))) for k, v in num.items()]
def no_slide(F): return sum(SIGN[k] * sum((-1 if M == 4 + k else 1) * G[M] @ sum(g @ F @ g for g in G) @ G[M] for M in range(7)) for k in range(3))
print("   and what does not hear the slide (up to its own common factor): " + "; ".join("%s %s" % (k, " ".join("%+.0f" % (np.trace(no_slide(X) @ X.conj().T).real / 8) for X in KIND[k])) for k in ("no step", "one step", "two steps")))
print("   the same without a sign on the force's waves:", all(np.allclose(loop(X, [1, 1, 1]), 0) for F in KIND.values() for X in F), "nothing | with space turned over the other way: the opposite", all(np.allclose(loop(X, way=-1), -loop(X)) for F in KIND.values() for X in F))
hand = 1j * G[4] @ G[5] @ G[6]; P = (np.eye(8) + hand) / 2; good += [abs(unit * 4 * pi - 1) < 1e-7, np.allclose(num["one step"], [0, 12, -12]), np.allclose(num["two steps"], [0, -20, 20]), np.allclose(num["no step"], 0)]
print("   on the light waves of one hand one step and two steps are the same, up to a sign:", all(np.allclose(P @ x @ P, z * P @ y @ P) for (x, y), z in zip(zip(KIND["one step"], KIND["two steps"]), [np.trace(P @ x @ P @ (P @ y @ P).conj().T) / np.trace(P @ y @ P @ (P @ y @ P).conj().T) for x, y in zip(KIND["one step"], KIND["two steps"])])))
# ---- 1b, 3. the other ways to write the force's wave, the legs, the doublet's own
p = rng.normal(size=7); ps = sum(x * g for x, g in zip(p, G)); p2 = p @ p; S = ps / p2
print("2. written otherwise, the wave has a part along its own motion; what it adds, for any term F: F and nothing else:", all(np.allclose(ps @ S @ F @ S @ ps, F) for F in sum(KIND.values(), [])))
k4 = np.concatenate([rng.normal(size=4), np.zeros(3)]); ks = sum(x * g for x, g in zip(k4, G)); acc = 0
for sg in itertools.product((1, -1), repeat=7): q = p * np.array(sg); qs = sum(x * g for x, g in zip(q, G)); acc = acc + (ks / p2 - 2 * (q @ k4) * qs / p2 ** 2)
q4 = p[:4]; acc /= 128; legs = [sum((-1 if M == 4 + k else 1) * G[M] @ acc @ G[M] for M in range(7)) for k in range(3)]; print("   on a leg: does it do anything to the history's spin, that is to a family?", any(np.linalg.norm(L @ kr(np.eye(4), x) - kr(np.eye(4), x) @ L) > 1e-9 for L in legs for x in s))
print("   the doublet gives off the wave as a number does: %s | " % ("nothing" if abs(sum(SIGN[k] * sum((-1 if i == k else 1) * tensor()[k, i] for i in range(3)) for k in range(3))) < 1e-9 else "something"), end="")
def moment(V, A=0):
    """a doublet that sits on a step may feel the force through its turning as well (a number kappa of its own); the light one lies on the step A, inside the loop it may lie on any; V[n] is the law's term for step n, own spin beside"""
    out = np.zeros((16, 16), complex); g = [kr(x, I2) for x in G]
    for k, P_ in enumerate(tensor()):
        r = [-1 if i == k else 1 for i in range(3)]
        for n in range(3): out += SIGN[k] * (P_[A] * r[n] * g[4 + n] @ g[4 + A] @ V[n] - P_[n] * r[A] * g[4 + A] @ g[4 + n] @ V[n])
    return out
lev = np.array([[[(i - j) * (j - k) * (k - i) / 2 for k in range(3)] for j in range(3)] for i in range(3)])
V = [sum(lev[m, c, n] * kr(G[4 + c], s[n]) for c in range(3) for n in range(3)) for m in range(3)]; M0 = moment(V); share = [np.trace(M0 @ kr(G[4 + c], s[n]).conj().T).real / 16 / t / lev[0, c, n] for c, n in ((1, 2), (2, 1))]
print("through its turning, if it sits on a step and the law joins space with the own spin: %+.0f and %+.0f for the next step and the one before, times a number of its own" % tuple(share))
# ---- 3. letters
def generators():
    out = []
    for i in range(5):
        for j in range(i):
            for z in (1, -1j): M = np.zeros((5, 5), complex); M[i, j] = z / 2; M[j, i] = np.conj(z) / 2; out.append((M, (i > 2) != (j > 2)))
    for n in range(1, 5): M = np.diag([1.] * n + [-n] + [0] * (4 - n)).astype(complex); out.append((M / np.sqrt(2 * np.trace(M @ M).real), False))
    return out
T5 = generators(); prs = list(itertools.combinations(range(5), 2)); ten = lambda M: np.array([[M[a, c] * (b == d) - M[a, d] * (b == c) + M[b, d] * (a == c) - M[b, c] * (a == d) for c, d in prs] for a, b in prs]); bar = lambda M: -M.conj()
def perm(q): return 0 if len(set(q)) < len(q) else (-1) ** sum(q[i] > q[j] for i in range(len(q)) for j in range(i + 1, len(q)))
tt = np.array([[perm(A + B + (3,)) for B in prs] for A in prs], complex); tf = np.array([[(A[1] == 3) * (A[0] == j) - (A[0] == 3) * (A[1] == j) for j in range(5)] for A in prs], complex)
def between(Lam, R1, R2, i, j, sel): X = sum(R1(M).T @ Lam @ R2(M) for M, h in T5 if h in sel); return (X[i, j] / Lam[i, j]).real
Qw, Qu, uc, ec = prs.index((0, 4)), prs.index((0, 3)), prs.index((1, 2)), prs.index((3, 4)); leg = lambda R, i: sum((R(M) @ R(M))[i, i] for M, h in T5 if h).real; one = lambda M: M
print("3. the twelve that carry the sign, between the legs: d %.4f  u %.4f  e %.4f | on the leg that is no doublet: d %.3f  u %.3f  e %.3f | on Q %.3f, L %.3f, the doublet %.3f" % (between(tf, ten, bar, Qu, 0, [True]), between(tt, ten, ten, Qw, uc, [True]), between(tf, ten, bar, ec, 4, [True]), leg(bar, 0), leg(ten, uc), leg(ten, ec), leg(ten, Qw), leg(bar, 4), leg(one, 3)))

# ---- 4. the families: own light waves, own laws
I3 = np.eye(3); half = [kr(1j * s[m], 1j * s[m], np.diag([1. if i == m else -1. for i in range(3)])) for m in range(3)]
def waves(sg):
    u, d, v = np.linalg.svd(np.eye(12) - (np.eye(12) + sum(sg[m] * half[m] for m in range(3))) / 4); W = v[np.sum(d > 1e-9):].conj(); return np.array([W[np.argmax(np.linalg.norm(W @ np.diag(np.tile(I3[i], 4)), axis=1))] * 0 + (lambda M: M / np.linalg.norm(M))((W.conj() @ np.diag(np.tile(I3[i], 4)) @ W.T)[:, 0] @ W if np.linalg.norm((W.conj() @ np.diag(np.tile(I3[i], 4)) @ W.T)[:, 0]) > 1e-6 else np.linalg.svd(W.conj() @ np.diag(np.tile(I3[i], 4)) @ W.T)[2][0].conj() @ W) for i in range(3)])
U, Q = waves([1, 1, 1]), waves([1, -1, -1]); spin = [x / 2 for x in s]; vec = [-1j * lev[a] for a in range(3)]
E12 = np.eye(12); on = lambda a, b, c: kr(a, b, c)
def laws(groups):
    """forms on (history's spin, own spin, direction) twice, with the doublet's direction, that no turn of the given groups changes; each group says what it turns: S, O, D and the doublet V"""
    rows = []
    for g in groups:
        for m in range(3): x = ("S" in g) * on(spin[m], I2, I3) + ("O" in g) * on(I2, spin[m], I3) + ("D" in g) * on(I2, I2, vec[m]); rows.append(kr(x.T, E12, I3) + kr(E12, x.T, I3) + ("V" in g) * kr(E12, E12, vec[m].T))
    w, v = np.linalg.eigh(sum(r.conj().T @ r for r in rows)); return v[:, w < 1e-8].T.reshape(-1, 12, 12, 3)[..., 0]
def part(T, c): X = np.linalg.solve(eps, np.eye(2)); Y = np.einsum("ab,bxcy->axcy", X, T.reshape(2, 6, 2, 6)); return np.einsum("ab,xy->axby", eps @ s[c], np.einsum("ab,bxay->xy", s[c], Y) / 2).reshape(12, 12)
def dress(T, x, e): return T + e * sum(x[c] * part(T, c) for c in range(3))
tab = lambda T: Q @ T @ U.T; sv = lambda M: np.linalg.svd(M, compute_uv=False); cn = lambda n: rng.normal(size=n) + 1j * rng.normal(size=n); arrow = lambda a, b: abs(np.linalg.det(a @ a.conj().T @ b @ b.conj().T - b @ b.conj().T @ a @ a.conj().T))
LEVEL = (("the label by itself, the doublet with a direction beside", ("S", "ODV")), ("the label by itself, the doublet on a step", ("SV", "OD")), ("the own spin joined with space, the direction by itself, the doublet on a step", ("SOV", "D")), ("all joined", ("SODV",)))
print("4. the families, by what the law may join; with the loop (0, -1, +1) at a hundredth:")
KEEP = {}
for name, g in LEVEL:
    L = laws(g); T = np.tensordot(cn(len(L)), L, 1); m0, m1 = tab(T), tab(dress(T, (0, -1, 1), .01)); d0, d1 = sv(m0), sv(m1); off = lambda M: np.abs(M - np.diag(np.diag(M))).max() / np.abs(M).max(); KEEP[name] = L
    print("   %-78s ways %2d | masses %s -> %s | mixes: %s, with the loop %s" % (name, len(L), np.round(d0 / d0[0], 4), np.round(d1 / d0[0], 4), off(m0) > 1e-9, off(m1) > 1e-9))
L = KEEP["all joined"]
print("5. the arrow, a law that joins all, u by a doublet of the five; by which power of the loop it begins:")
for word, xu, xd in (("alike lengths, as sm3 has it", (0, -1, 1), (0, -1, 1)), ("unlike lengths, numbers by chance", rng.normal(size=3), None), ("numbers by chance, others for u than for d", rng.normal(size=3), rng.normal(size=3))):
    xd = xu if xd is None else xd; Tu = np.tensordot(cn(len(L)), L, 1); Tu = Tu + Tu.T; Td = np.tensordot(cn(len(L)), L, 1); j = [arrow(tab(dress(Tu, xu, e)), tab(dress(Td, xd, e))) for e in (0, 1e-3, 2e-3)]; print("   %-46s nothing without it: %s; power %.3f" % (word, j[0] < 1e-9 * j[2] or j[0] < 1e-9, np.log2(j[2] / j[1])))
A = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)); B = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)); bl = lambda a, M: np.block([[np.array([[a]]), np.zeros((1, 2))], [np.zeros((2, 1)), M]]); dU, dD = cn((3, 3)), cn((3, 3)); mu, md = bl(1.3, A), bl(.7j, B); j = [arrow(mu + e * dU, md + e * dD) for e in (1e-4, 2e-4)]; print("   any two tables in which the same one family stands alone, and anything beside: power %.3f" % np.log2(j[1] / j[0]))
r1 = np.outer(cn(3), cn(3)); md = cn((3, 3)); j = [arrow(r1 + e * dU, md + e * dD) for e in (1e-4, 2e-4)]; print("   a curved history, one u-kind alone at first, and anything beside: power %.3f" % np.log2(j[1] / j[0]))
# ---- 6. all of the force's loops together, for a doublet on a step whose own motion is d and d* (as every form's on this line): then its turning counts once (kappa = 1)
print("6. the doublet's turning beside, for a law that joins space with the own spin; a loop between two of the three (leg, leg, doublet) comes with the product of what the twelve do to the two:")
W = {"d": (between(tf, ten, bar, Qu, 0, [True]), 1.5, 1.0), "u": (between(tt, ten, ten, Qw, uc, [True]), 1.5, 2.0), "e": (between(tf, ten, bar, ec, 4, [True]), 3.0, 1.5)}                    # between the legs; on the first leg (Q, Q, e) and on the second (d, u, L)
def law_on(kind): return [sum(lev[m, c, n] * kr(KIND[kind][c], s[n]) for c in range(3) for n in range(3)) for m in range(3)]
def other_leg(V, A=0):
    out = np.zeros((16, 16), complex); g = [kr(x, I2) for x in G]
    for k, P_ in enumerate(tensor()):
        r = [-1 if i == k else 1 for i in range(3)]
        for n in range(3): out += SIGN[k] * (P_[A] * r[n] * V[n] @ g[4 + A] @ g[4 + n] - P_[n] * r[A] * V[n] @ g[4 + n] @ g[4 + A])
    return out
for kind in ("one step", "two steps"):
    V = law_on(kind); parts = lambda M: np.array([np.trace(M @ kr(KIND[kind][c], s[n]).conj().T).real / 16 / t / lev[0, c, n] for c, n in ((1, 2), (2, 1))]); m1, m2 = parts(moment(V)), parts(other_leg(V)); between_legs = np.array(num[kind][1:]); inside = np.linalg.norm(moment(V) - sum(parts(moment(V))[i] * t * lev[0, c, n] * kr(KIND[kind][c], s[n]) for i, (c, n) in enumerate(((1, 2), (2, 1))))) / t
    row = {}
    for k, (w12, c1, c2) in W.items(): w1, w2 = (c2 - c1 - 1.5) / 2, (c1 - c2 - 1.5) / 2; row[k] = [(w12 * between_legs - kap * (w1 * m1 + w2 * m2))[0] for kap in (0, 1, 2)]
    print("   %-10s the turning gives %+.0f, %+.0f on the first leg and %+.0f, %+.0f on the second (beside it something of another kind: %.0f) | next step, d u e: without it %s; counted once %s; counted twice %s" % (kind, *m1, *m2, inside, *(" ".join("%+.1f" % row[k][i] for k in "due") for i in range(3))))

# ---- 7. the doublet's own field going round, for a law that keeps the label by itself: there the force's loop does nothing, but the doublet carries the direction
def label_laws():
    """forms on the label (own spin, direction) twice with the doublet's direction, turned together"""
    rows = []
    for m in range(3): x = kr(spin[m], I3) + kr(I2, vec[m]); rows.append(kr(x.T, np.eye(6), I3) + kr(np.eye(6), x.T, I3) + kr(np.eye(6), np.eye(6), vec[m].T))
    w, v = np.linalg.eigh(sum(r.conj().T @ r for r in rows)); return v[:, w < 1e-8].T.reshape(-1, 6, 6, 3)
LL = label_laws(); print("7. the doublet's own field round the history, on the legs, for a law that keeps the label by itself (%d ways); does the third family get in? the test is whether the one that is alone without the loop stays alone in both tables:" % len(LL))
for word, L3 in (("alike lengths", np.ones(3)), ("unlike lengths", rng.uniform(.5, 1.5, 3))):
    cu, cd = cn(len(LL)), cn(len(LL)); Ku = np.tensordot(cu, LL, 1); Ku = Ku - Ku.transpose(1, 0, 2); Kd = np.tensordot(cd, LL, 1)
    weigh = np.array([sum(SIGN[k] * L3[k] * (-1 if n == k else 1) for k in range(3)) for n in range(3)]); leg_ = lambda K, side: sum(weigh[n] * (K[:, :, n].conj() @ K[:, :, n].T if side == 0 else K[:, :, n].conj().T @ K[:, :, n]) for n in range(3))
    def tabs(e): f = lambda K: kr(eps, K[:, :, 0] + e * ((leg_(Ku, 0) + leg_(Kd, 0)).T @ K[:, :, 0] + K[:, :, 0] @ leg_(K, 1))); return tab(f(Ku)), tab(f(Kd))
    alone = np.linalg.svd(tabs(0)[0])[0][:, -1]                                          # the Q of the u-kind that has no mass without the loop
    let_in = lambda e: sum(np.linalg.norm(h @ alone - alone * (alone.conj() @ h @ alone)) / np.linalg.norm(h) for h in [m @ m.conj().T for m in tabs(e)]); j = [let_in(e) for e in (0, 1e-3, 2e-3)]; z = [arrow(*tabs(e)) for e in (4e-3, 8e-3)]; size = np.linalg.norm(tabs(0)[0]) ** 6 * np.linalg.norm(tabs(0)[1]) ** 6
    print("   %-15s alone without it: %s; with it %s | the arrow: %s" % (word, j[0] < 1e-12, "it stays alone" if j[2] < 1e-12 else "it is let in, at the power %.2f of the loop" % np.log2(j[2] / j[1]), "none" if z[1] < 1e-20 * size else "at the power %.2f, one more than for other laws, since two u-kinds are alike at first" % np.log2(z[1] / z[0]))); good.append((j[2] < 1e-12) == (word == "alike lengths"))
print("ALL:", all(good)); sys.exit(0 if all(good) else 1)
