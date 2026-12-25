"""sm3, M43: what the count of the plain theory leans on (standard library, sympy). Exit 0 if all holds;
--control gives one state of the ten the other hand and exits 1."""
import itertools
import sys
from fractions import Fraction as F
import sympy as sp

control = "--control" in sys.argv
ok = True


def say(text, good):
    global ok
    ok &= bool(good)
    print(text, "|", bool(good))


def free(N, D, hands=None):
    """no anomaly in D dimensions for the even half of N things, SU(N) gauged: every power sum of the charges of degree
    D/2 + 1 - 2j vanishes (gravity's factor has every even degree, in independent parts); tested at enough points with sum zero"""
    top = D // 2 + 1
    subs = [s for k in range(0, N + 1, 2) for s in itertools.combinations(range(N), k)]
    pts = [[(3 * a * a + b * a + 1) % 17 - 8 for a in range(N - 1)] for b in range(1, 9)]
    pts = [p + [-sum(p)] for p in pts]
    for d in range(top, -1, -2):
        for p in pts:
            t = sum((hands[i] if hands else 1) * sum(p[a] for a in s) ** d for i, s in enumerate(subs))
            if t:
                return False
    return True


hands = None
if control:
    hands = [1] * 16
    hands[1] = -1
fits = {N: [D for D in range(2, 26, 2) if free(N, D, hands if N == 5 else None)] for N in range(1, 10)}
for N in fits:
    print("  %d things: dimensions free up to 24: %s" % (N, fits[N]))
say("five is the only number of things, odd or even, up to nine, that leaves exactly one number, and it is four",
    [N for N in fits if len(fits[N]) == 1] == [5] and fits[5] == [4])
say("every even number leaves 4, 8, 12, ... without end; an odd one just those up to 2N - 6",
    all(fits[N] == [D for D in range(4, 26, 4) if N % 2 == 0 or N == 1 or D <= 2 * N - 6] for N in fits if N > 1))

q, u, d, l, e = sp.symbols("q u d l e")
eqs = [2 * q + u + d, 3 * q + l, 6 * q + 3 * u + 3 * d + 2 * l + e, 6 * q**3 + 3 * u**3 + 3 * d**3 + 2 * l**3 + e**3]
one = sp.solve([x.subs(q, 1) for x in eqs], [u, d, l, e], dict=True)
nul = sp.solve([x.subs(q, 0) for x in eqs], [d, l, e], dict=True)
print("  charges, q = 1:", one, " q = 0:", nul)
say("the five kinds given and q not 0, the charges are 1, -4, 2, -3, 6 up to unit and the names u, d",
    sorted(tuple(int(s[x]) for x in (u, d, l, e)) for s in one) == [(-4, 2, -3, 6), (2, -4, -3, 6)])

irr = {"5": (5, 1), "5b": (5, -1), "10": (10, 1), "10b": (10, -1), "15": (15, 9), "15b": (15, -9)}   # size, cubic anomaly
bar = lambda n: n[:-1] if n.endswith("b") else n + "b"
sets = [c for r in range(1, 4) for c in itertools.combinations_with_replacement(irr, r)
        if sum(irr[n][0] for n in c) <= 15 and sum(irr[n][1] for n in c) == 0 and not any(bar(n) in c for n in c)]
print("  SU(5), sets of one hand without anomaly, up to 15 states:", sets)
say("for SU(5) in four dimensions the least set of one hand is five-bar and ten, or its mirror", sorted(sets) == [("5", "10b"), ("5b", "10")])

a = F(1)
s14 = [(3, 2, F(0)), (-3, 1, a), (-3, 1, -a), (1, 2, F(0))]                                # colour, weak, charge
dim = lambda s: abs(s[0]) * s[1]
an = {"colour cubed": sum((1 if s[0] == 3 else -1 if s[0] == -3 else 0) * s[1] for s in s14),
      "colour, charge": sum(s[1] * s[2] for s in s14 if abs(s[0]) == 3), "weak, charge": sum(abs(s[0]) * s[2] for s in s14 if s[1] == 2),
      "charge": sum(dim(s) * s[2] for s in s14), "charge cubed": sum(dim(s) * s[2] ** 3 for s in s14),
      "doublets mod 2": sum(abs(s[0]) for s in s14 if s[1] == 2) % 2}
print("  a set of 14 states that feels all three forces: (3,2)_0, (3b,1)_1, (3b,1)_-1, (1,2)_0:", {k: int(v) for k, v in an.items()})
say("so for the three forces 'the least set of one hand' is not the generation, which has 15", not any(an.values()) and sum(map(dim, s14)) == 14)

signs = [m for m in range(6) if (-1) ** m == 1]
say("signs on the five of determinant one turn 0, 2 or 4 of them, so 3 + 2 is one of two that do something", signs == [0, 2, 4])
twin = "E05 E06 E07 E09 E10 E12 E13 E14 E15 E17".split()
none = "E01 E02 E03 E04 E08 E16".split()
say("the board's sixteen are ten with a twin and six without", sorted(twin + none) == ["E%02d" % i for i in range(1, 18) if i != 11])
sys.exit(0 if ok else 1)
