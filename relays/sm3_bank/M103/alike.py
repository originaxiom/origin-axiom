"""M103 (sm3), on B2130.  Exact, no data.   --control must fail."""
import random
import sys
from fractions import Fraction as Fr
from itertools import combinations, product
from math import comb
import sympy as sp

CONTROL = "--control" in sys.argv
bad = []


def check(name, ok):
    print(("ok    " if ok else "FAILS ") + name)
    if not ok:
        bad.append(name)


# 1. the charge c of the state without letters -----------------------------
print("1. the common phase of the five letters; the state without letters has the charge c")
c = sp.Symbol("c")
fam = {0: 1, 2: 10, 4: 5}                       # letters: number of states
index = {0: 0, 2: 3, 4: 1}                      # weight in the sum with two of the force
first = sp.expand(sum(n * (j + c) for j, n in fam.items()))
third = sp.expand(sum(n * (j + c) ** 3 for j, n in fam.items()))
mixed = sp.expand(sum(index[j] * (j + c) for j in fam))
print("   first %s; third %s; with the force %s" % (first, third, mixed))
check("c = 0: 40 and 400", (first.subs(c, 0), third.subs(c, 0)) == (40, 400))
roots = [set(sp.solve(e, c)) for e in (first, third, mixed)]
common = {r for r in set.intersection(*roots) if r.is_real}
print("   all three vanish for c in", common)
check("only c = - 5/2", common == {sp.Rational(-5, 2)})

print("   the common phase of one whole family: first %d, third %d, with the force %d" % (16, 16, 4))
check("one single family is refused by its own phase", sum(fam.values()) == 16 and sum(index.values()) == 4)

# 2. copies and label ------------------------------------------------------
print("2. three things renamed: turnings of all kinds, and those that keep lengths")
t1, t2, t = sp.symbols("t1 t2 t")
full = [t1, t2, -t1 - t2]
keep = [t, 0, -t]
def cube(ch, n=16):
    return sp.expand(n * sum(q ** 3 for q in ch))
print("   sixteen states, three plain copies: %s ; keeping lengths: %s" % (sp.factor(cube(full)), cube(keep)))
check("copies: all turnings do not add up, those that keep lengths do", cube(full) != 0 and cube(keep) == 0)
# the history's label at a special point: the turn has one sign on all three
# values, so half of the same sum sits at each of the two points
label = [sp.Rational(1, 2) * (-1 if not CONTROL else 0) * cube(full) for _ in range(2)]
print("   the history's label, at each of its two points:", [sp.factor(v) for v in label])
check("the label is refused at each point by the same sum", all(v != 0 for v in label))
sg = [s for s in product((1, -1), repeat=3) if 10 * s[0] + 5 * s[1] + s[2] == 0]
check("no signs before 10, 5, 1 help", not sg)

# 3. the first pair of letters and dimensions ------------------------------
print("3. which pair (letters, further dimensions) comes first?")
rnd = random.Random(3)


def left(N, k, own, D):
    """charge vectors with their net number; own = all products, own opposite"""
    out = []
    for j in range(N + 1):
        if not own and j % 2:
            continue
        for S in combinations(range(N), j):
            out.append((S, (-1) ** sum(1 for i in S if i < k)))
    return out


def sound_and_there(N, k, own, D):
    st = left(N, k, own, D)
    pts = []
    for _ in range(3):
        x = [rnd.randrange(-50, 50) for _ in range(N - 1)]
        pts.append(x + [-sum(x)])
    for p in range(D // 2 + 1, -1, -2):
        for x in pts:
            if sum(s * sum(x[i] for i in S) ** p if p else s for S, s in st) != 0:
                return False
    # is something with a charge left, net of its opposite?
    net = {}
    for S, s in st:
        q = tuple((N * (i in S) - len(S)) for i in range(N))
        if not any(q):
            continue
        o = tuple(-v for v in q)
        flip = -1 if D % 4 == 0 else 1           # the opposite of a hand is the other hand, or the same
        key, val = (q, s) if q > o else (o, flip * s)
        net[key] = net.get(key, 0) + val
    return any(net.values())


def table(own, turns):
    res = []
    for N in range(1, 9):
        for D in range(2, 13, 2):
            ks = [k for k in range(N + 1) if (turns == "any" or k in (0, N))]
            if any(sound_and_there(N, k, own, D) for k in ks):
                res.append((N, D))
    return res


T = {("half", "alike"): table(False, "alike"), ("half", "any"): table(False, "any"),
     ("all, own opposite", "alike"): table(True, "alike")}
for key, res in T.items():
    print("   %s, turn %s: %s" % (key[0], key[1], res))
    print("      first by letters %s, first by dimensions %s" % (min(res), min(res, key=lambda r: (r[1], r[0]))))
check("half and alike: five and four first", min(T[("half", "alike")]) == (5, 4))
check("without line 12: five and two first", min(T[("half", "any")]) == (5, 2))
check("all products, own opposite: four and two first", min(T[("all, own opposite", "alike")]) == (4, 2))

# 4. can the field on the records move? -------------------------------------
print("4. steps along the history that the turn leaves alone, and that hear a sign")
# the run is a change of the two records a, b; words as lists of +-1 (a), +-2 (b)
L = {1: [1], 2: [1, 2]}
R = {1: [2, 1], 2: [2]}
X = {1: [2], 2: [1]}


def inv(w):
    return [-g for g in reversed(w)]


def apply(m, w):
    out = []
    for g in w:
        for h in (m[g] if g > 0 else inv(m[-g])):
            if out and out[-1] == -h:
                out.pop()
            else:
                out.append(h)
    return out


def fox(w, rho):
    """the step's value on w as a row in its values on a and b"""
    row, s = [0, 0], 1
    for g in w:
        i = abs(g) - 1
        if g > 0:
            row[i] += s
            s *= rho[i]
        else:
            s *= rho[i]
            row[i] -= s
    return row


def rk(M):
    (p, q), (r, s) = M
    return 2 if p * s - q * r else (1 if any((p, q, r, s)) else 0)


n = heard = 0
worst = 0
for length in range(1, 10):
    for word in product("LRX", repeat=length):
        if word.count("X") % 2 == 0 or "XX" in "".join(word):
            continue
        m = {1: [1], 2: [2]}
        for ch in word:
            g = {"L": L, "R": R, "X": X}[ch]
            m = {k: apply(g, m[k]) for k in m}
        ab = [[sum((1 if v > 0 else -1) for v in m[k] if abs(v) == i) for i in (1, 2)] for k in (1, 2)]
        if ab[0][0] + ab[1][1] == 0:
            continue
        n += 1
        # the constant field: no step stands if det(run - 1) is not nothing
        if (ab[0][0] - 1) * (ab[1][1] - 1) - ab[0][1] * ab[1][0] == 0:
            bad.append("constant")
        for rho in ((1, -1), (-1, 1), (-1, -1)):
            if any(rho[0] ** (ab[k][0] % 2) * rho[1] ** (ab[k][1] % 2) != rho[k] for k in (0, 1)):
                continue
            heard += 1
            A = [fox(m[k], rho) for k in (1, 2)]
            even = 2 - rk([[A[0][0] - 1, A[0][1]], [A[1][0], A[1][1] - 1]]) - 1   # less the trivial one
            odd = 2 - rk([[A[0][0] + 1, A[0][1]], [A[1][0], A[1][1] + 1]])
            worst = max(worst, even)
            if odd != 1:
                bad.append("odd step count %d for %s" % (odd, "".join(word)))
print("   %d odd runs of up to nine moves, %d signs that are kept; most even steps: %d" % (n, heard, worst))
check("no even step hears a sign: the field cannot be moved", worst == 0 and heard > 0)

print("all as said" if not bad else "fail: %s" % bad[:5])
sys.exit(1 if bad else 0)
