"""Finite positive-word controls. Letters listed chronologically."""
from itertools import product, combinations
import sys

I, L, R = (1, 0, 0, 1), (1, 1, 0, 1), (1, 0, 1, 1)
letters = {"L": L, "R": R}


def need(ok, msg):
    if not ok:
        sys.exit("FAIL: " + msg)


def mul(a, b):
    i, j, k, l = a
    r, s, t, u = b
    return ((i*r+j*t) % 25, (i*s+j*u) % 25, (k*r+l*t) % 25, (k*s+l*u) % 25)


def inv(a):
    i, j, k, l = a
    return (l, -j % 25, -k % 25, i)


def neg(a):
    return tuple(-v % 25 for v in a)


def vec(a, p):
    i, j, k, l = a
    x, y = p
    return ((i*x+j*y) % 5, (k*x+l*y) % 5)


def mark(p):
    return min(p, tuple(-v % 5 for v in p))


points = sorted({mark(p) for p in product(range(5), repeat=2) if p != (0, 0)})
bases = {p: next((p[0], b, p[1], d) for b, d in product(range(25), repeat=2)
                 if (p[0]*d-p[1]*b) % 25 == 1) for p in points}


def path(moves):
    g = I
    for a in moves:
        g = mul(a, g)
    return g


def adapted(g, p):
    if vec(g, p) != p:
        g = neg(g)
    need(vec(g, p) == p, "open return")
    h = bases[p]
    return mul(inv(h), mul(g, h))


def digit(g):
    a, b, c, d = g
    need(a % 5 == d % 5 == 1 and c % 5 == 0, "wrong basis")
    return b % 5, (c//5) % 5


def independent(blocks):
    return any((x*t-y*s) % 5 for (x, y), (s, t) in combinations(map(digit, blocks), 2))


def generated(blocks):
    seen, todo = {I}, [I]
    while todo:
        x = todo.pop()
        for h in blocks:
            y = mul(h, x)
            if y not in seen:
                seen.add(y)
                todo.append(y)
    return len(seen)


def orbits(moves, frames=None, require_phase=False):
    n = len(moves)
    frames = frames or [I]*n
    unseen = set(product(range(n), points))
    data = []
    while unseen:
        s = min(unseen)
        i, p = s
        trace, groups = [], {}
        while (i, p) in unseen:
            unseen.remove((i, p))
            original = mark(vec(inv(frames[i]), p))
            key = (original, i if require_phase else None)
            groups.setdefault(key, []).append(len(trace))
            trace.append(i)
            p = mark(vec(moves[i], p))
            i = (i+1) % n
        need((i, p) == s and len(trace) % n == 0, "cycle")
        found = []
        for (p, _), times in groups.items():
            if len(times) < 2:
                continue
            blocks, lengths = [], []
            for a, b in zip(times, times[1:]+[times[0]+len(trace)]):
                block = path(moves[trace[j % len(trace)]] for j in range(a, b))
                h = mul(inv(frames[trace[b % len(trace)]]), mul(block, frames[trace[a]]))
                blocks.append(adapted(h, p))
                lengths.append(b-a)
            if independent(blocks):
                found.append((p, sorted(lengths), blocks))
        data.append((len(trace)//n, found))
    return data


def profile(data):
    return sorted((k, sorted(lengths for _, lengths, _ in found)) for k, found in data)


def golden(plant):
    expected = [(1, []), (1, []), (5, [[1, 9], [1, 9]]), (5, [[1, 9], [1, 9]])]
    for moves in ([L, R], [R, L]):
        result = orbits(moves, require_phase=plant)
        need(profile(result) == expected, "lost the two long circuits")
        for _, found in result:
            for p, _, blocks in found:
                need(0 in p and generated(blocks) == 625, "golden subgroup")
        need(all(not found for _, found in orbits(moves, require_phase=True)), "phase control")
        frames = [I, inv(moves[0])]
        collapsed = [I, path(moves)]
        need(all(not found for _, found in orbits(collapsed)), "untransported frame")
        need(orbits(collapsed, frames) == result, "transported comparison")


def primitive_words(n):
    for raw in product("LR", repeat=n):
        w = "".join(raw)
        rotations = {w[i:]+w[:i] for i in range(n)}
        if len(rotations) != n or len(set(w)) != 2:
            continue
        if w == min(rotations | {v.translate(str.maketrans("LR", "RL")) for v in rotations}):
            yield w


def census():
    total = qualifying = 0
    short = []
    for n in range(2, 13):
        for word in primitive_words(n):
            total += 1
            moves = [letters[a] for a in word]
            a, b, c, d = (v % 5 for v in path(moves))
            repeated = (a+d) % 5 in (2, 3) and not (b == c == 0 and a == d)
            if n > 6 and not repeated:
                continue
            data = orbits(moves)
            if n <= 6 and any(k == 1 and found for k, found in data):
                short.append(word)
            if repeated:
                qualifying += 1
                need(sorted(k for k, _ in data) == [1, 1, 5, 5], "wrong periods")
                need(all(found for k, found in data if k == 5), "long circuit missing")
    need(total == 379 and qualifying > 0, "primitive census")
    need(short and all(len(w) == 6 for w in short), "shortest witness")
    need("LLLLLR" in short and "LLLRLR" in short, "missing expected classes")
    return total, qualifying, short


if __name__ == "__main__":
    need(sys.argv[1:] in ([], ["--require-phase"]), "unknown argument")
    golden(bool(sys.argv[1:]))
    total, qualifying, short = census()
    print("DECISIVE: golden periods 1,1,5,5; both long lifts have two independent 1+9 pairs")
    print("DECISIVE: golden groups at 25 order 625; phase control loses both; transported frames agree")
    print(f"DECISIVE: shortest one-circuit classes through length six {short}")
    print(f"DECISIVE: primitive unsigned classes {total}, repeated nonscalar {qualifying}, long lifts passed {2*qualifying}")
