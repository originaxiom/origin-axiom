"""B2135: three ticks done twice and closed, any three lengths (here each is 1).  Exact, in halves and whole numbers; no data.
1. which shifts by half a length take the history, its turn and its signs to themselves, and which of them keep each of the two special points
2. the waves fall into sorts under those that keep the points; light ones are all of the plain sort; the lowest wave of each sort for every kind of field
3. what a term at the points joins, with nothing put in about whether it tells letters or directions apart
4. how many things last, at least.   python3 what_lasts.py"""
import itertools
from fractions import Fraction as Q
H = Q(1, 2)
A = ((1, -1, -1), (H, H, Q(0))); B = ((-1, 1, -1), (Q(0), H, H)); T = ((-1, -1, -1), (Q(0),) * 3)
mul = lambda g, h: (tuple(x * y for x, y in zip(g[0], h[0])), tuple((x * v + u) % 1 for x, v, u in zip(g[0], h[1], g[1])))
ONE = ((1, 1, 1), (Q(0),) * 3)
G = {ONE: (0, 0, 0)}; todo = [ONE]                      # each motion with its word: (sign of A, sign of B, turned over or not)
while todo:
    g = todo.pop()
    for h, w in ((A, (1, 0, 0)), (B, (0, 1, 0)), (T, (0, 0, 1))):
        k = mul(g, h); v = tuple((x + y) % 2 for x, y in zip(G[g], w))
        if k in G: assert G[k] == v
        else: G[k] = v; todo.append(k)
do = lambda g, p: tuple((x * a + t) % 1 for x, a, t in zip(g[0], p, g[1]))
HALVES = list(itertools.product((Q(0), H), repeat=3))
conj = lambda s, g: mul(mul(((1, 1, 1), s), g), ((1, 1, 1), tuple(-x % 1 for x in s)))
KEEP = [s for s in HALVES if all(conj(s, g) in G and G[conj(s, g)] == G[g] for g in G)]
POINTS = sorted({frozenset(do(g, p) for g in G) for p in HALVES}, key=lambda o: min(o))
move = lambda s, o: frozenset(tuple((a + b) % 1 for a, b in zip(p, s)) for p in o)
STILL = [s for s in KEEP if all(move(s, o) == o for o in POINTS)]
sort = lambda k: tuple(int(2 * sum(a * b for a, b in zip(s, k))) % 2 for s in STILL)          # odd or even under each that keeps the points


def waves(sign, step, turned, top=2):
    """the waves of a field: its sign on the records (two bits), the step it points along (or None), how the turn takes it (0 like one, 1 over).
    A wave is the sum over all motions of the moved exponential; each is a table {k: number with phases in quarters}."""
    out = {}
    for k in itertools.product(range(-top, top + 1), repeat=3):
        f = {}
        for g, w in G.items():
            c = (-1) ** (w[0] * sign[0] + w[1] * sign[1] + w[2] * turned) * (g[0][step] if step is not None else 1)
            q = tuple(a * b for a, b in zip(g[0], k)); ph = -sum(a * t for a, t in zip(q, g[1])) % 1; assert ph in (0, H)
            f[q] = f.get(q, 0) + c * (1 if ph == 0 else -1)
        f = {q: v for q, v in f.items() if v}
        if f: out[min(f)] = f
    return out
size = lambda k: sum(x * x for x in k)
at = lambda f, p: sum(v * (1 if sum(a * b for a, b in zip(q, p)) % 1 == 0 else -1) for q, v in f.items())      # at a point of halves: exact

if __name__ == "__main__":
    print("motions:", len(G), "| special points:", len(POINTS), "| shifts by half that keep the history, its turn and its signs:", len(KEEP))
    print("of these keep each of the two points:", len(STILL), [tuple(str(x) for x in s) for s in STILL], "| the others change them over:", all(move(s, POINTS[0]) == POINTS[1] for s in KEEP if s not in STILL))
    names = {(0, 0, 0, 0): "plain"}
    kinds = [("sign %d%d, %s, the turn %s" % (s[0], s[1], "no step" if d is None else "along step %d" % (d + 1), "leaves it" if o == 0 else "takes it over"), s, d, o)
             for s in ((0, 0), (1, 0), (0, 1), (1, 1)) for d in (None, 0, 1, 2) for o in (0, 1)]
    lights = set(); low = {}
    for nm, s, d, o in kinds:
        W = waves(s, d, o)
        for k, f in W.items():
            assert len({sort(q) for q in f}) == 1                                                # every wave has one sort
            if k == (0, 0, 0): lights.add(sort(k))
            low.setdefault(sort(k), {}).setdefault(nm, []).append(size(k))
    print("sorts of waves:", len(low), "| light ones are all of the plain sort:", lights == {(0,) * len(STILL)})
    for t in sorted(low): print("   sort", t, "| kinds of field that have it: %d of %d | lowest (square of the number of whole waves, all lengths alike): %d, had by %d kinds" % (len(low[t]), len(kinds), min(min(v) for v in low[t].values()) if any(t) else 0, sum(min(v) == min(min(u) for u in low[t].values()) for v in low[t].values())))
    # 3. A term at the points.  A field's value at the place g p is its value at p with the signs that g has on it (its letters' sign, its step's sign).
    # A term may join any two kinds that the motion which stays at p leaves together, and is carried to the other places by the motions themselves.
    # So it is four times the product at p, whether or not the two kinds carry the same signs: nothing is put in about that.
    U = tuple(H for _ in range(3)); one_u = lambda k: sum(k) % 2
    count = {}
    for (nm, s, d, o), (nm2, s2, d2, o2) in itertools.combinations_with_replacement(kinds, 2):
        W, V = waves(s, d, o, 1), waves(s2, d2, o2, 1); what = ("letters told apart" if s != s2 else "letters alike") + ", " + ("directions told apart" if d != d2 else "directions alike")
        for f in W.values():
            for h in V.values():
                kf, kh = next(iter(f)), next(iter(h)); c = count.setdefault(what, [0, 0, 0, 0]); there = [at(f, min(o)) * at(h, min(o)) for o in POINTS]
                c[0] += there[0] != 0; c[1] += there[0] != 0 and sort(kf) != sort(kh); c[2] += there[0] != 0 and one_u(kf) != one_u(kh)
                q = tuple((a + b) % 1 for a, b in zip(min(POINTS[0]), U)); c[3] += there[0] + at(f, q) * at(h, q) != 0 and one_u(kf) != one_u(kh)
    print("a term at one point: pairs of waves joined | of unlike sorts | unlike under the shift by half of all three | the same with the like term at the other point")
    for w in sorted(count): print("   %-46s %4d | %4d | %4d | %4d" % (w, *count[w]))
    three = [t for t in low if any(t)]; add = lambda a, b: tuple((x + y) % 2 for x, y in zip(a, b))
    print("three sorts that are not plain:", len(three) == 3, "| any two make the third:", all(add(a, b) == c for a, b, c in itertools.permutations(three)), "| the lowest of each is one whole wave along one step:", sorted(tuple(int(sort(k) == t) for k in ((1, 0, 0), (0, 1, 0), (0, 0, 1))) for t in three))
    # 4. how many last at least: as many as there are shifts that make all that are kept (nothing can go over into lighter ones whose sorts do not make up its own)
    for nm, keep in (("the points alike", [U]), ("no direction told at them", STILL), ("both", KEEP)):
        span = {HALVES[0]}
        for s in keep: span |= {tuple((a + b) % 1 for a, b in zip(s, t)) for t in span}
        print("   %-28s shifts kept, with none: %d | things that last, at least: %d" % (nm, len(span), len(span).bit_length() - 1))
