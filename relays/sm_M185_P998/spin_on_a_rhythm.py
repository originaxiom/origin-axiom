"""What does something with a spin do on gravity's rhythm?  Einstein's law and the spin's law together, by number; then every short closed history.   python3 spin_on_a_rhythm.py"""
import itertools
import numpy as np
from scipy.integrate import solve_ivp
s = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
def spinJ(j):
    m = np.arange(j, -j - 1, -1); p = np.diag(np.sqrt(j * (j + 1) - m[1:] * (m[1:] + 1)), 1); return [(p + p.T) / 2 + 0j, (p - p.T) / 2j, np.diag(m) + 0j]
def D(a, j):                                                                                                                             # the spin's law on the closed space with three lengths a, waves of size j
    J = spinJ(j); return sum(np.kron(s[i], J[i]) / a[i] for i in range(3)) + sum(x * x for x in a) / (4 * a[0] * a[1] * a[2]) * np.eye(2 * int(2 * j + 1))
print("0. known answers: round space, radius 2: steps times radius", sorted({round(float(e) * 2, 6) for j in (0, .5, 1) for e in np.linalg.eigvalsh(D((1, 1, 1), j))}), "(books: 3/2, 5/2, 7/2 ... of either sign)")
print("   stretched to 4 a wave without a step:", round(float(min(abs(np.linalg.eigvalsh(D((1, 1, 4.), .5))))), 9), "(Hitchin 1974: at 4)")
def rhs(t, y): e = np.exp(y[:3]); return np.concatenate([y[3:6], [(e[1] - e[2])**2 - e[0]**2, (e[2] - e[0])**2 - e[1]**2, (e[0] - e[1])**2 - e[2]**2], [e.sum() / 4]])
def history(u, turns, deep=-60.):
    p = np.array([-u, 1 + u, u * (1 + u)]) / (1 + u + u * u); y = np.concatenate([[deep, 1.35 * deep, 1.8 * deep], -2 * p, [0.]]); out = []
    def go(y, stop, most):
        stop.terminal = True; v = np.abs(y[3:6]).max(); r = solve_ivp(rhs, (0, most), y, method="DOP853", rtol=1e-11, atol=1e-13, events=stop, max_step=.15 / v, first_step=1e-3 / v); return r.y[:, -1]
    for _ in range(turns):
        g = int(np.argmax(y[3:6])); v = y[3 + g]; at = lambda t, z, g=g: z[3 + g]; at.direction = -1; y = go(y, at, 3 * -y[g] / v)                 # to the middle of the turn
        y = go(y, lambda t, z: 1., 12 / v); h = int(np.argmax(y[3:6])); half = .5 * y[h]; to = lambda t, z, h=h, half=half: z[h] - half; to.direction = 1; y = go(y, to, 3 * -y[h] / y[3 + h])   # past it, and half way to the next
        out.append((h, y[6] / (np.pi / 4), float(np.exp(y[:3]).sum())))
    return out
print("1. phase, in eighths of a whole turn, half way after each turn of gravity (two unlike hands: the same with minus)")
for u in (1.6180339887, 2.7, 3.3027756377, 1.23): print("   start u = %-7.4f %s" % (u, "  ".join("%.6f" % b for _, b, _ in history(u, 5))))
# 2. the two hands: turning all motions round (spin and turning to their opposites, i to - i) leaves the law alone
rng = np.random.default_rng(5); worst = 0; eq = True
for j in (0, .5, 1, 1.5):
    J = spinJ(j); K = None; m = np.arange(j, -j - 1, -1); flip = np.array([[(-1.0)**round(j - x) if abs(x + z) < 1e-9 else 0 for z in m] for x in m]); th = np.kron(1j * s[1], flip)
    A = B = np.eye(2 * len(m)) + 0j
    for _ in range(12):                                                                                                                 # any path of shapes whatever
        d = D(np.exp(rng.normal(size=3)), j); worst = max(worst, np.abs(th @ d.conj() @ np.linalg.inv(th) - d).max()); w, V = np.linalg.eigh(d); t = rng.random(); A = V @ np.diag(np.exp(1j * w * t)) @ V.conj().T @ A; B = V @ np.diag(np.exp(-1j * w * t)) @ V.conj().T @ B
    eq &= np.allclose(np.sort(np.angle(np.linalg.eigvals(A))), np.sort(-np.angle(np.linalg.eigvals(B)))) and np.allclose(th @ A.conj() @ np.linalg.inv(th), B)
print("2. the law is left alone by it: off by %.0e; the change of the one hand is the mirror picture of the other's on any path: %s" % (worst, eq))
# 3. every closed history: adds between exchanges; the names of the three directions go with the word modulo 2
def lifts(perm):                                                                                                                          # turnings of space that take the directions so, up to signs of ways; all their lifts to the spin
    out = []
    for sg in itertools.product((1, -1), repeat=3):
        R = np.zeros((3, 3));
        for i in range(3): R[perm[i], i] = sg[i]
        if np.linalg.det(R) > 0:
            th = np.arccos(np.clip((np.trace(R) - 1) / 2, -1, 1))
            ax = np.array([R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1]]) if 1e-6 < th < np.pi - 1e-6 else (np.zeros(3) if th < 1e-6 else (lambda w, V: V[:, np.argmax(w)])(*np.linalg.eigh(R)))
            n = ax / np.linalg.norm(ax) if th > 1e-6 else ax; U = np.cos(th / 2) * np.eye(2) - 1j * np.sin(th / 2) * sum(q * z for q, z in zip(n, s)); out += [(R, U), (R, -U)]
    return out
forms = [(0, 1), (1, 0), (1, 1)]
def names(ks):                                                                                                                           # where each of the three signs that two records can carry goes
    m = np.eye(2, dtype=int)
    for k in ks: m = np.array([[k % 2, 1], [1, 0]]) @ m % 2
    return tuple(forms.index(tuple(int(q) for q in (np.array(f) @ m) % 2)) for f in forms)
back = lambda M: int(np.sum(abs(np.linalg.eigvals(M) - 1) < 1e-7)); kind = lambda p: {3: "as they were", 1: "two exchanged", 0: "round in a ring"}[sum(p[i] == i for i in range(3))]
def comes(ks, label):
    n = sum(ks); r = {}
    for hand in (1, -1): r[hand] = max(back(np.exp(1j * hand * np.pi * n / 4) * (np.kron(U, R) if label else U)) for R, U in lifts(names(ks)))
    return r[1], r[-1]
def parts(n):
    if n == 0: yield ()
    for k in range(1, n + 1):
        for rest in parts(n - k): yield (k,) + rest
seen = set(); rows = {}; bad = 0
for n in range(1, 11):
    for ks in parts(n):
        l = len(ks)
        if min(ks[i:] + ks[:i] for i in range(l)) != ks: continue
        a, b = comes(ks, 0), comes(ks, 1); bad += a[0] != a[1] or b[0] != b[1]; rows.setdefault(("odd" if l % 2 else "even", kind(names(ks)), n % 4), set()).add((a, b)); seen.add(ks)
print("3. %d closed histories with up to ten adds; a hand alone comes back on %d of them" % (len(seen), bad)); print("   exchanges, names, adds modulo 4 : waves that come back (one hand, other hand), without a label | with a direction carried along")
for key in sorted(rows): print("   %-5s %-16s %d : %s" % (*key, sorted(rows[key])))
for nm, ks in (("one tick", (1,)), ("three ticks", (1, 1, 1)), ("L F", (2,)), ("the tick done twice", (1, 1))): print("   %-20s adds %d, names %-15s back without a label %s, with a direction %s" % (nm, sum(ks), kind(names(ks)), comes(ks, 0), comes(ks, 1)))
# 4. a direction that gravity itself moves goes by the turns of the table: squares of the two records
def sym2(ks):
    m = np.eye(2)
    for k in ks: m = np.array([[k, 1], [1, 0.]]) @ m
    (p, q), (r_, t) = m; return np.array([[p * p, 2 * p * q, q * q], [p * r_, p * t + q * r_, q * t], [r_ * r_, 2 * r_ * t, t * t]])
print("4. a direction moved by gravity itself, sizes after one round:", {str(ks): [round(float(x), 3) for x in sorted(abs(np.linalg.eigvals(sym2(ks))))] for ks in ((1,), (2,), (1, 1, 1), (3,))})
