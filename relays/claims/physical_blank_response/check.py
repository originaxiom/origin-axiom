"""Finite controls for the prepared response dichotomy, standard library only."""
from itertools import permutations, product
import sys


def need(ok, message):
    if not ok:
        sys.exit("FAIL: " + message)


def compose(p, q):
    return tuple(p[x] for x in q)


def inverse(p):
    out = [None]*len(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def cyclic(n):
    return [tuple((a+b) % n for b in range(n)) for a in range(n)]


def all_c5():
    identity = tuple(range(5))
    for p in permutations(identity):
        rows = [identity]
        for _ in range(4):
            rows.append(compose(p, rows[-1]))
        if compose(p, rows[-1]) == identity:
            yield rows


def all_s3():
    # Normal form r^i s^j, indexed i+3j. s r s = inverse(r).
    identity = tuple(range(6))
    perms = list(permutations(identity))
    invol = [s for s in perms if compose(s, s) == identity]
    for r in perms:
        rr = compose(r, r)
        if compose(rr, r) != identity:
            continue
        for s in invol:
            if compose(s, compose(r, s)) == rr:
                yield [identity, r, rr, s, compose(r, s), compose(rr, s)]


def s3_table():
    return [tuple((a % 3 + (-1)**(a//3)*(b % 3)) % 3 +
                  3*((a//3 + b//3) % 2) for b in range(6)) for a in range(6)]


def action_law(table, a):
    return a[0] == tuple(range(len(a))) and all(
        compose(a[v], a[w]) == a[table[v][w]] for v, w in product(range(len(a)), repeat=2))


def observations(a):
    undo = [inverse(row) for row in a]

    def run(word, u, v):
        for letter in reversed(word):
            if letter == "A":
                u = a[v][u]
            else:
                v = undo[u][v]
        return u, v

    values = range(len(a))
    braid = all(run("ABA", u, v) == run("BAB", u, v)
                for u, v in product(values, repeat=2))
    lost = {u for u in values if len({0, *run("ABAB", u, 0)}) == 3}
    central = [run("ABAABA", u, 0) for u in values]
    return braid, lost, central


def census(table, candidates):
    total = braided = regular = inactive = active = 0
    seen = set()
    for a in candidates:
        need(action_law(table, a) and tuple(a) not in seen, "generator enumeration")
        seen.add(tuple(a))
        total += 1
        braid, lost, central = observations(a)
        if not braid:
            continue
        braided += 1
        orbit = {row[0] for row in a}
        stabilizer = {v for v, row in enumerate(a) if row[0] == 0}
        need(set(range(len(a))) - (orbit | stabilizer) <= lost, "missing collision loss")
        if len(orbit) == len(a):
            regular += 1
            need(central == [(row.index(0), 0) for row in table], "central inversion")
        if not lost:
            if len(orbit) == 1:
                inactive += 1
                need(central == [(i, 0) for i in range(len(a))], "inactive input moved")
            else:
                active += 1
                need(a == table, "surviving nonstandard active response")
    need(inactive >= 1 and active == 1 and regular >= 1, "missing controls")
    return total, braided, regular, inactive, active


def alternatives(plant):
    plus = cyclic(5)
    opposite = [plus[-v] for v in range(5)]
    braid, lost, central = observations(opposite)
    need(action_law(plus, opposite) and braid, "inverse right translations")
    if plant:
        need(not lost, "inverse response loses a coincidence")
    need(lost == {1, 2, 3, 4} and central == [(-u % 5, 0) for u in range(5)],
         "inverse control not distinguished")
    twice = [plus[2*v % 5] for v in range(5)]
    braid, lost, _ = observations(twice)
    need(action_law(plus, twice) and not braid and not lost, "missing braid control")
    # Exchange 1 and 4. This relabeling preserves negation, not addition.
    p = (0, 4, 2, 3, 1)
    relabeled = [tuple(p[(p[v]+p[u]) % 5] for u in range(5)) for v in range(5)]
    braid, lost, _ = observations(relabeled)
    need(not action_law(plus, relabeled) and braid and not lost, "composition control")
    group = [tuple((u+v) % 5 + 5*((u//5+v//5) % 5) for u in range(25)) for v in range(25)]
    projection = [group[v % 5] for v in range(25)]
    braid, lost, _ = observations(projection)
    need(action_law(group, projection) and braid and len(lost) == 16, "partial response")


def upper_at_25():
    matrices = [(a, b, c, (1+b*c)*pow(a, -1, 25) % 25)
                for a, b, c in product(range(1, 25, 5), range(25), range(0, 25, 5))]
    index = {g: i for i, g in enumerate(matrices)}
    need(len(index) == 625 and index[(1, 0, 0, 1)] == 0, "carrier")
    table = [tuple(index[((a*e+b*g) % 25, (a*f+b*h) % 25,
                          (c*e+d*g) % 25, (c*f+d*h) % 25)]
                   for e, f, g, h in matrices) for a, b, c, d in matrices]
    l, r5 = index[(1, 1, 0, 1)], index[(1, 0, 5, 1)]
    need(table[l][r5] != table[r5][l], "accidentally commuting")
    braid, lost, central = observations(table)
    need(braid and not lost and central == [(row.index(0), 0) for row in table], "active lift")


if __name__ == "__main__":
    need(sys.argv[1:] in ([], ["--accept-inverse"]), "unknown argument")
    alternatives(bool(sys.argv[1:]))
    five = census(cyclic(5), all_c5())
    six = census(s3_table(), all_s3())
    need(five[0] == 25 and five[-2:] == (1, 1), "C5 totals")
    upper_at_25()
    print("DECISIVE: counts = actions, braid, transitive braid, blank-fixed survivors, active survivors")
    print(f"DECISIVE: C5 {five}, S3 {six}")
    print("DECISIVE: controls separated, projected response fails on 16/25 inputs")
    print("DECISIVE: upper preimage at 25 active braid 390625/390625, prepared checks 625/625")
