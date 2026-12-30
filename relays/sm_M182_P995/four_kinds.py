"""M182: what every field on the list has at a place, under the eight motions of three ticks folded by the turn.  Exact small matrices.   python3 four_kinds.py"""
import itertools
import numpy as np
s = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]; I2 = np.eye(2); k = lambda *m: m[0] if len(m) == 1 else np.kron(m[0], k(*m[1:])); eps = 1j * s[1]
# seven gammas on eight, the six of space squaring to + 1: four directions times two
g4 = [1j * k(s[0], I2), k(s[1], s[0]), k(s[1], s[1]), k(s[1], s[2])]; g5 = k(s[2], I2); G = [k(g, I2) for g in g4] + [k(g5, a) for a in s]; one8 = np.eye(8)
assert all(np.allclose(G[a] @ G[b] + G[b] @ G[a], 2 * (a == b) * (-1 if a == 0 else 1) * one8) for a in range(7) for b in range(7)); full = np.linalg.multi_dot(G); assert np.allclose(full, full[0, 0] * one8)
V = {"1": np.eye(3)}; V.update({"half-turn %d" % (a + 1): np.diag([1. if b == a else -1. for b in range(3)]) for a in range(3)}); V.update({("point" if n == "1" else n.replace("half-turn", "mirror")): -m for n, m in list(V.items())})
turn7 = G[4] @ G[5] @ G[6]; spin7 = {}; own = {}
for n, m in V.items():
    a = int(n[-1]) - 1 if n[-1].isdigit() and n != "1" else None; r7 = one8 if a is None else G[4 + (a + 1) % 3] @ G[4 + (a + 2) % 3]; o = I2 if a is None else 1j * s[a]
    spin7[n] = (turn7 if n.startswith(("point", "mirror")) else one8) @ r7; own[n] = o
sign = lambda n: 1 if n in ("1", "point", "half-turn 1", "mirror 1") else -1                                                             # the sign on the records: heard by two of the three half-turns
P = np.diag([1, 1, 1, -1, -1.]); tr24 = lambda p: np.trace(p) ** 2 - 1
def even_products(p): d = np.diag(p); return (np.prod(1 + d) + np.prod(1 - d)) / 2
names = list(V); tV = {n: np.trace(V[n]) for n in names}; sym = lambda m: (np.trace(m) ** 2 + np.trace(m @ m)) / 2; L = {n: (P if sign(n) < 0 else np.eye(5)) for n in names}
force = {n: tr24(L[n]) * (2 + tV[n]) for n in names}; grav = {n: 2 + 2 * tV[n] + sym(V[n]) for n in names}
matter = {n: (np.trace(spin7[n]) * np.trace(own[n]) * tV[n] * even_products(L[n])).real for n in names}                                    # real states: 8 complex on seven spin, half of them move, times two for the opposite: 8 x 2 x 3 x 16
print("%-12s %8s %8s %8s %10s" % ("motion", "force", "gravity", "matter", "sum"))
for n in names: print("%-12s %8.0f %8.0f %8.0f %10.0f" % (n + (" -" if sign(n) < 0 else ""), force[n], grav[n], matter[n], force[n] + grav[n] - matter[n]))
print("matter's trace is nought away from the whole ways:", all(abs(matter[n]) < 1e-12 for n in names if n != "1"), "; also without the own spin:", all(abs(np.trace(spin7[n])) < 1e-12 for n in names if n != "1"))
# how often each of the eight ways of taking signs is there, and the light ones
sgn = {n: (int(round(V[n][0, 0])), int(round(V[n][1, 1])), int(round(V[n][2, 2]))) for n in names}
chars = {c: {n: np.prod([sgn[n][i] for i in range(3) if c[i]]) for n in names} for c in itertools.product((0, 1), repeat=3)}
often = lambda f: {c: int(round(sum(chars[c][n] * f[n] for n in names) / 8)) for c in chars}
print("light states that gather: force %d, gravity %d; that exclude (one of one hand for each of matter's three times sixteen, with its opposite): %d" % (often(force)[0, 0, 0], often(grav)[0, 0, 0], 2 * 3 * 16))
def least(f, piece, name):
    best = None
    for total in range(0, 8):
        for add in itertools.combinations_with_replacement(list(chars), total):
            t = {n: f[n] + sum(piece(n) * chars[c][n] for c in add) for n in names}
            if all(abs(t[n]) < 1e-9 for n in names if n != "1"): best = (total, add, t["1"]); break
        if best: break
    print("least that has to stand beside %s: %s" % (name, best)); return best
least(force, lambda n: tr24(L[n]), "the force, in fields of 24 without a spin")
o = often(grav); print("gravity: each way of taking signs is there", sorted(o.values()), "times; to fill all up to the light ones' %d: %d more states" % (max(o.values()), 8 * max(o.values()) - sum(o.values())))
both = {c: often(force)[c] + o[c] for c in chars}; print("force and gravity together: light %d, so at the least 8 x %d = %d that gather; matter is 768 = 8 x %d; still wanting: %d light states" % (both[0, 0, 0], both[0, 0, 0], 8 * both[0, 0, 0], 768 // 8, 768 // 8 - both[0, 0, 0]))
print("the force's own ways with the sign on n of five letters:", {n: int(round(tr24(np.diag([-1.] * n + [1.] * (5 - n))))) for n in range(6)})
# the pair-maker: spin in seven times own spin, its own opposite
B = None
for w in itertools.product(range(4), repeat=3):
    t = k(*[(I2, *s)[i] for i in w])
    for q in (1, -1):
        if all(np.allclose(t @ g.conj() @ np.linalg.inv(t), q * g) for g in G): B, qq = t, q
print("the seven gammas go with their opposites by %+d, and opposite twice is %+.0f: spin in seven is its own opposite only in pairs" % (qq, (B @ B.conj())[0, 0].real)); C = np.kron(B, eps)
keeps = lambda M: np.allclose(C @ M.conj() @ np.linalg.inv(C), M)
print("the turn alone keeps the pair-maker its own opposite: %s, times i: %s; done twice: %+.0f" % (keeps(np.kron(turn7, I2)), keeps(1j * np.kron(turn7, I2)), (turn7 @ turn7)[0, 0].real))
rng = np.random.default_rng(3); worst = 9
for _ in range(20000):
    v = rng.normal(size=3); v /= np.linalg.norm(v); u = 1j * sum(a * b for a, b in zip(v, s)); T = np.kron(turn7, u)                      # every lift that is + 1 when done twice and keeps it its own opposite
    worst = min(worst, sum(np.linalg.norm(T @ S - S @ T) for S in (np.kron(spin7["half-turn %d" % (a + 1)], own["half-turn %d" % (a + 1)]) for a in range(3))))
u = 1j * s[2]; T = np.kron(turn7, u); print("a lift that is + 1 done twice: %s, keeps it: %s; the least by which any such fails to go with the half-turns: %.2f (nought is wanted)" % (np.allclose(T @ T, np.eye(16)), keeps(T), worst))
two = [np.kron(spin7["half-turn %d" % (a + 1)], own["half-turn %d" % (a + 1)]) for a in (0, 2)]; print("the same with two half-turns only, as on L F: %.2f" % min(sum(np.linalg.norm(np.kron(turn7, 1j * (np.cos(t) * np.sin(p) * s[0] + np.sin(t) * np.sin(p) * s[1] + np.cos(p) * s[2])) @ S - S @ np.kron(turn7, 1j * (np.cos(t) * np.sin(p) * s[0] + np.sin(t) * np.sin(p) * s[1] + np.cos(p) * s[2]))) for S in two) for t in np.linspace(0, 6.3, 64) for p in np.linspace(0, 3.15, 64)))
o2 = np.kron(np.eye(2), np.array([[0, 1], [-1, 0]])); T2 = np.kron(turn7, o2); C2 = np.kron(C, np.eye(2)); print("with two pair-makers a lift is there: done twice + 1 %s, keeps them %s, goes with the half-turns %s" % (np.allclose(T2 @ T2, np.eye(32)), np.allclose(C2 @ T2.conj() @ np.linalg.inv(C2), T2), all(np.allclose(T2 @ np.kron(S, np.eye(2)), np.kron(S, np.eye(2)) @ T2) for S in (np.kron(spin7["half-turn %d" % (a + 1)], own["half-turn %d" % (a + 1)]) for a in range(3)))))
