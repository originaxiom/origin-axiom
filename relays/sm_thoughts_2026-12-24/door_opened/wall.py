"""The wall of B2061, looked at once more. Exact, data-free. python3 wall.py"""
import itertools, random
from fractions import Fraction as F
from math import gcd
s = lambda x: 0 if x % 1 in (0, F(1, 2)) else 1 if x % 1 < F(1, 2) else -1                  # the hand of a state whose T is e(x), on a run that leaves the cube unturned
Y = {"Q": 1, "u": -4, "d": 2, "e": 6, "L": -3}                                              # 6Y
MULT = {"Q": 6, "u": 3, "d": 3, "e": 1, "L": 2}

# 1. what is consistent: the five net numbers are equal
def anomalies(n): return (2 * n["Q"] - n["u"] - n["d"], 2 * n["Q"] - 4 * n["u"] + 2 * n["d"], 3 * n["Q"] - 3 * n["L"], sum(MULT[k] * Y[k] * n[k] for k in Y), sum(MULT[k] * Y[k] ** 3 * n[k] for k in Y))
sol = [n for n in itertools.product(range(-2, 3), repeat=5) if not any(anomalies(dict(zip(Y, n))))]
print("1. consistent net numbers of Q, u, d, e, L with entries up to 2:", sol); assert all(len(set(n)) == 1 for n in sol)

# 2. the wall in one line: L once is Q three times, mirrored; e once is d three times
net = lambda copies, r: {k: sum(sg * s(y * r * t) for t, sg in copies) for k, y in Y.items()}
rnd = random.Random(901); same = 0
for _ in range(20000):
    copies = [(F(rnd.randrange(240), 240), rnd.choice((1, -1))) for _ in range(rnd.randint(1, 9))]; a, b = net(copies, 1), net(copies, 3); assert a["L"] == -b["Q"] and a["e"] == b["d"]
    if len(set(a.values())) == 1 and len(set(b.values())) == 1: same += 1; assert set(a.values()) == {0}
print("2. 20000 random collections: L(1) = -Q(3) and e(1) = d(3) always;", same, "were consistent on the run and on the run done three times, and all of those stood empty on both")

# 3. a turn T that also uses the charge that tells the ten, the five-bar and the neutral state apart (X = 1, -3, 5 up to sign): which turns are whole on every repetition?
def angles(q, w): return {"Q": q, "u": -4 * q - w, "d": 2 * q + w, "e": 6 * q + w, "L": -3 * q, "nu": -w}       # q = T on Q, w = minus T on nu
good = set()
for N in range(1, 49):
    for i in range(N):
        for j in range(N):
            if gcd(gcd(i, j), N) > 1: continue
            a = angles(F(i, N), F(j, N)); five = [a[k] for k in Y]
            if s(five[0]) == 0: continue
            if all(len({s(r * x) for x in five}) == 1 for r in range(1, 2 * N, 2)): good.add(tuple(str(x % 1) for x in a.values()))
print("3. turns of order up to 48 that give one whole generation on a run and are consistent on all its odd repetitions (T on Q, u, d, e, L, nu):", sorted(good))

# 4. one quarter turn laid over all the unturned runs: characters f of the lattice (three odd or three even coordinates) into Z/4, odd on odd runs
a, b, c = (1, 1, -1), (1, -1, 1), (-1, 1, 1); D = (1, 1, 1); fs = [dict(zip("abcD", (x, y, z, (x + y + z) % 4))) for x in (1, 3) for y in (1, 3) for z in (1, 3)]; ring = lambda f: {"a": f["b"], "b": f["c"], "c": f["a"], "D": f["D"]}
kept = [f for f in fs if ring(f) == f]; ends = lambda f: tuple(sorted(((f["a"] + f["b"]) % 4, (f["b"] + f["c"]) % 4, (f["a"] + f["c"]) % 4)))
print("4. characters:", len(fs), "| kept by the tick:", kept, "| the others fall in rings of three:", (len(fs) - len(kept)) // 3)
print("   phase (in quarter turns) at the three ends of the surface: kept", {ends(f) for f in kept}, "| the others", {ends(f) for f in fs if f not in kept})
print("   hands on the four shortest runs a, b, c, D: kept", [["+-"[f[k] == 3] for k in "abcD"] for f in kept], "| one tick may carry f(tick) with 3 f(tick) = f(D):", [[t for t in range(4) if 3 * t % 4 == f["D"]] for f in kept])
# 5. the quarter turn on any run: B2053's rule at t = 1/4 for each turn of the cube
S = lambda t, b_: s(t + b_) + s(t - b_); print("5. S at a quarter turn, by the turn the run gives the cube:", {n: S(F(1, 4), x) for n, x in (("nothing", F(0)), ("a quarter", F(1, 8)), ("a third", F(1, 6)), ("a half", F(1, 4)))})
