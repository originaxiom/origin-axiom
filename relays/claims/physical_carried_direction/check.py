"""Finite producer controls. An upper-case string is a matrix product."""
from collections import Counter, deque
from itertools import product
import sys

I = (1, 0, 0, 1)
L, R = (1, 1, 0, 1), (1, 0, 1, 1)
M = {"L": L, "R": R, "l": (1, -1, 0, 1), "r": (1, 0, -1, 1)}


def check(ok, msg):
    if not ok:
        sys.exit("FAIL: " + msg)


def mul(g, h, m=5):
    a, b, c, d = g
    e, f, j, k = h
    return ((a*e+b*j) % m, (a*f+b*k) % m, (c*e+d*j) % m, (c*f+d*k) % m)


def power(g, n, m):
    x = I
    while n:
        if n % 2:
            x = mul(x, g, m)
        g = mul(g, g, m)
        n //= 2
    return x


def matrix(word, m):
    g = I
    for a in word:
        g = mul(g, M[a], m)
    return g


def words(m):
    found, todo = {I: ""}, deque([I])
    while todo:
        g = todo.popleft()
        for a in "LR":
            h = mul(g, M[a], m)
            if h not in found:
                found[h] = found[g]+a
                todo.append(h)
    return found


def vec(g, v, m):
    a, b, c, d = g
    x, y = v
    return ((a*x+b*y) % m, (c*x+d*y) % m)


def line(g, p):
    x, y = vec(g, p, 5)
    return (1, y*pow(x, -1, 5) % 5) if x else (0, 1)


def support(m):
    t, = [a for a in range(2, m, 5) if (a*a+1) % m == 0]
    i, j = (t, 0, 0, -t), (0, 1, -1, 0)
    return frozenset(tuple(s*v % m for v in g)
                     for g in (i, j, mul(i, j, m)) for s in (1, -1))


def move(g, q, m=5):
    a, b, c, d = g
    return frozenset(mul(mul(g, h, m), (d, -b, -c, a), m) for h in q)


def pattern(t):
    x, y, z = t
    return x == y, y == z, x == z


def scalar_return(g, m):
    h = I
    for a in range(1, m+1):
        h = mul(g, h, m)
        for s in (1, -1):
            if h == (s % m, 0, 0, s % m):
                return a, s
    sys.exit("FAIL: scalar return beyond predicted bound")


def at_five(plant):
    group = words(5)
    xs = sorted({move(g, support(5)) for g in group}, key=sorted)
    ps = [(1, a) for a in range(5)] + [(0, 1)]
    check((len(group), len(xs)) == (120, 5), "coarse size")
    d = {(p, x, move(g, x)): g for p in ps for x in xs for g in group if vec(g, p, 5) == p}
    check(len(d) == 150, "missing transporter")
    own = {a: next(p for p in ps if line(g, p) == p) for a, g in M.items()}

    def run(word, t, p=None, fixed=None):
        x, y, z = t
        for a in reversed(word):
            first = a in "Ll"
            q = fixed[0 if first else 1] if fixed else (p if p else own[a])
            v = z if first else y
            g = d[q, v, x] if a.islower() else d[q, x, v]
            if first:
                y = move(g, y)
            else:
                z = move(g, z)
            if not fixed:
                x, y, z = (move(M[a], h) for h in (x, y, z))
                if p:
                    p = line(M[a], p)
        return (x, y, z), p

    triples = list(product(xs, repeat=3))
    lhs, rhs = "LrL", "rLr"
    good = {(p, q) for p, q in product(ps, repeat=2) if all(
        run(lhs, t, fixed=(p, q)) == run(rhs, t, fixed=(p, q)) for t in triples)}
    check(good == {(p, p) for p in ps}, "fixed charts")
    bad = visible = 0
    for t in triples:
        for p in ps+[None]:
            for a in M:
                check(run(a+a.swapcase(), t, p) == (t, p), "inverse")
            a, b = run(lhs, t, p), run(rhs, t, p)
            if p:
                check(a == b, "carried braid")
            else:
                bad += a != b
                visible += pattern(a[0]) != pattern(b[0])
    check(bad > 0, "reset control did not discriminate")
    if plant and bad:
        sys.exit("FAIL: letter reset violates the braid")

    histogram, signs = Counter(), Counter()
    for g, word in group.items():
        fixed = [p for p in ps if line(g, p) == p]
        histogram[len(fixed)] += 1
        if len(fixed) != 1:
            continue
        p, = fixed
        s = 1 if vec(g, p, 5) == p else -1
        check(vec(g, p, 5) == tuple(s*a % 5 for a in p), "wrong eigenvalue")
        signs[s] += 1
        for x in xs:
            y = move(g, x)
            t = (x, y, x)
            for j in range(1, 6):
                t, q = run(word, t, p)
                check(q == p and (t[0] == x) == (j == 5), "reference period")
            check(t[2] == x and (t[1] == y) == (s == 1), "return")
            check((move(g, t[1]) == x) == (s == -1), "source probe")
    check(histogram == {0: 40, 1: 48, 2: 30, 6: 2} and signs == {1: 24, -1: 24}, "types")
    golden = matrix("LR", 5)
    vectors = {(a, b) for a, b in product(range(5), repeat=2) if (a, b) != (0, 0)}
    check({p for p in vectors if vec(golden, p, 5) == tuple(-v % 5 for v in p)}
          == {(1, 2), (2, 4), (3, 1), (4, 3)}, "golden twins")
    outcomes = Counter()
    varied = 0
    for g, word in group.items():
        steps, sign = scalar_return(g, 5)
        outcomes[sign] += 1
        # Precompute a single circuit by updating the actual subgroups.
        circuit = {(t, p): run(word, t, p) for t in triples for p in ps}
        for x, y in product(xs, repeat=2):
            if x == y:
                continue
            outputs = set()
            for p in ps:
                state = ((x, y, x), p)
                for _ in range(steps):
                    state = circuit[state]
                (ref, source, memory), q = state
                check((ref, memory, q) == (x, x, p), "incomplete return")
                check((source == y) == (sign == 1), "wrong sign response")
                check(source == move(d[p, y, x], x) if sign < 0 else source == y,
                      "wrong relative output")
                outputs.add(source)
            varied += len(outputs) > 1
    check(outcomes == {1: 45, -1: 75} and varied > 0, "sign count or variation")
    return bad, visible, varied


def noncommuting():
    # The direction is the upper line. Work in its co-moving coordinates.
    x = support(25)
    u, v = L, power(R, 5, 25)
    initial = move(u, x, 25)
    word = "LrL"*4
    check(matrix(word, 25) == I, "twist matrix")
    for a in reversed(word):
        if a == "L":
            u = mul(v, u, 25)
        else:
            b, c, d, e = u
            v = mul((e, -c, -d, b), v, 25)
    check(move(u, x, 25) != initial, "lost noncommuting witness")


def at_depth(word, m, s):
    # Independent cyclic check. Store both differences as actual matrices.
    w, x = matrix(word, m), support(m)
    g = tuple(s*a % m for a in w)
    y = move(w, x, m)
    check(len({move(power(w, a, m), x, m) for a in range(m)}) == m, "short orbit")
    u, v = g, I
    for _ in range(m):
        for a in reversed(word):
            if a == "L":
                u = mul(v, u, m)
            else:
                v = mul(u, v, m)
    check(v == I and (move(u, x, m) == y) == (s == 1), "deep response")
    check((move(w, move(u, x, m), m) == x) == (s == -1), "deep probe")
    # Rebase at the last letter, including the register coefficients.
    last = M[word[-1]]
    rotated = matrix(word[-1]+word[:-1], m)
    check(mul(rotated, last, m) == mul(last, w, m), "rotation")
    init = vec(last, (1, 0), m)
    check(vec(power(rotated, m, m), init, m) == vec(last, (s, 0), m), "transported cut")


def main():
    check(sys.argv[1:] in ([], ["--reset-at-letter"]), "unknown argument")
    bad, visible, varied = at_five(bool(sys.argv[1:]))
    noncommuting()
    total = 0
    lifts = words(25)
    check(len(lifts) == 15000, "lift size")
    for g in lifts:
        a, b, c, d = (v % 5 for v in g)
        period, sign = scalar_return((a, b, c, d), 5)
        period2, sign2 = scalar_return(g, 25)
        check(period2 in (period, 5*period) and sign2 == sign, "scalar lift")
        if (a+d) % 5 not in (2, 3) or (b == c == 0 and a == d):
            continue
        s = 1 if (a+d) % 5 == 2 else -1
        scalar = (s % 25, 0, 0, s % 25)
        check(power(g, 25, 25) == scalar and power(g, 5, 25) != scalar, "lift period")
        total += 1
    check(total == 6000, "lift count")
    for m in (25, 125):
        at_depth("LR", m, -1)
        at_depth("LRRRRR", m, 1)
    print("DECISIVE: fixed charts 6/36 pass, carried braid 750/750, all inverse checks pass")
    print(f"DECISIVE: reset braid failures {bad}/125, equality patterns differ {visible}/125")
    print("DECISIVE: fixed lines 0:40 1:48 2:30 6:2, signed return probes 240/240")
    print("DECISIVE: lifts 6000/6000, LR negative and LR^5 positive at 25 and 125")
    print(f"DECISIVE: 45 positive 75 negative, 14400/14400 equality probes, varied outputs {varied}/2400")
    print("DECISIVE: scalar lift signs 15000/15000, noncommuting identity-word source moved")


if __name__ == "__main__":
    main()
