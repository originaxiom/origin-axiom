"""What the moves do at the common point, as a group: L, R and the swap P act on A -> i, B -> j by elements of the binary octahedral
group up to sign. Which group they generate, its level in the modular group, and which pair of theta constants moves the same way."""
import numpy as np, common_point as cp
u = {g: cp.lift(g) for g in "LRP"}
def key(U):                                              # up to sign
    v = np.round(U.ravel(), 6) + 0.0; k = next(x for x in v if abs(x) > 1e-6); s = 1 if (k.real, k.imag) > (0, 0) else -1; return tuple(np.round(s * v, 5) + 0.0)
G = {key(np.eye(2)): np.eye(2)}; todo = list(G.values())
while todo:
    x = todo.pop()
    for g in u.values():
        y = x @ g
        if key(y) not in G: G[key(y)] = y; todo.append(y)
print("the moves generate %d elements up to sign (the cube's 24 rotations: S4)" % len(G))
# composition: is psi -> U a homomorphism (up to sign) for the order in which moves are composed?
rng = np.random.default_rng(0); bad = 0
for _ in range(400):
    a = "".join(rng.choice(list("LRP"), 4)); b = "".join(rng.choice(list("LRP"), 5)); bad += key(cp.lift(a + b)) not in (key(cp.lift(a) @ cp.lift(b)), key(cp.lift(b) @ cp.lift(a)))
o = sum(key(cp.lift(a + b)) == key(cp.lift(a) @ cp.lift(b)) for a, b in (("L", "R"), ("L", "P"), ("R", "P"), ("LL", "RP")))
print("lifts multiply: %d of 400 fail; order kept on %d of 4" % (bad, o))
M = {"L": np.array([[1, 1], [0, 1]]), "R": np.array([[1, 0], [1, 1]]), "P": np.array([[0, 1], [1, 0]])}
def kernel_level():
    """the least n such that a word trivial modulo n acts trivially (tested on the group generated modulo n)"""
    for n in range(2, 9):
        seen, todo, ok = {}, [(np.eye(2, dtype=int), np.eye(2))], True
        seen[tuple(np.eye(2, dtype=int).ravel())] = key(np.eye(2))
        while todo and ok:
            m, x = todo.pop()
            for g in "LRP":
                m2 = (m @ M[g]) % n; y = x @ u[g]; k = tuple(m2.ravel())
                if k not in seen: seen[k] = key(y); todo.append((m2, y))
                elif seen[k] != key(y): ok = False; break
        if ok: return n, len(seen)
    return None
print("level of the action on the pair modulo sign:", kernel_level())
print("orders of L, R, P up to sign:", [next(n for n in range(1, 25) if key(np.linalg.matrix_power(u[g], n)) == key(np.eye(2))) for g in "LRP"], "; |traces|:", [round(abs(np.trace(u[g])), 4) for g in "LRP"])
# the theta pair (theta3(2 tau), theta2(2 tau)): tau -> tau + 1 is diag(1, i), tau -> -1/tau is (1, 1; 1, -1)/sqrt2 up to a factor
T, S = np.diag([1, 1j]), np.array([[1, 1], [1, -1]]) / np.sqrt(2); nz = lambda X: X / np.sqrt(np.linalg.det(X).astype(complex))
rel = lambda t, s: (round(abs(np.trace(nz(t))), 5), round(abs(np.trace(nz(s))), 5), round(abs(np.trace(nz(t @ s))), 5))
s0 = np.linalg.inv(u["L"]) @ u["R"] @ np.linalg.inv(u["L"])
print("|traces| of (T, S, TS): the theta pair", rel(T, S), "; the common point with L, and the turn of the square made of L and R", rel(u["L"], s0), rel(np.linalg.inv(u["L"]), s0))
