"""Producer check. Strings in chronological order, not matrix order."""
from collections import Counter, deque
from itertools import product
import sys

I = (1, 0, 0, 1)
D, E = "RLLLL", "LRRRR"
Y, Z = "LLLLL", "RRRRR"


def need(test, message):
    if not test:
        sys.exit("FAIL: " + message)


def mul(g, h, m):
    a, b, c, d = g
    e, f, j, k = h
    return ((a*e+b*j) % m, (a*f+b*k) % m, (c*e+d*j) % m, (c*f+d*k) % m)


def inv(g, m):
    a, b, c, d = g
    return d, -b % m, -c % m, a


def walk(word, m, check_return=False):
    a, b, c, d = I
    for step, ch in enumerate(word, 1):
        if ch == "L":
            a, b = (a+c) % m, (b+d) % m
        else:
            need(ch == "R", "letter")
            c, d = (c+a) % m, (d+b) % m
        if check_return:
            hit = (a % 5 in (1, 4) and c % 5 == 0)
            need(hit == (step == len(word)), "wrong cut")
    return a, b, c, d


def lower_words(m):
    out, todo = {I: ""}, deque([I])
    letters = [(walk(w, m), w) for w in ("R", Y)]
    while todo:
        g = todo.popleft()
        for h, word in letters:
            k = mul(h, g, m)
            if k not in out:
                out[k] = out[g]+word
                todo.append(k)
    return out


def generated(pair, m):
    out, todo = {I}, [I]
    while todo:
        g = todo.pop()
        for h in pair:
            k = mul(h, g, m)
            if k not in out:
                out.add(k)
                todo.append(k)
    return len(out)


def digit(g):
    a, b, c, d = g
    need((a % 5, c % 5, d % 5) == (1, 0, 1), "outside upper group")
    return b % 5, (c//5) % 5


def det(p, q):
    return (p[0]*q[1]-p[1]*q[0]) % 5


def probe(m, plant):
    lower = lower_words(m)
    images = set()
    for word in lower.values():
        g = walk(D+word+E, m, True)
        digit(g)
        images.add(g)
    size = (m//5)**2*m
    need(len(images) == len(lower) == size, "incomplete first returns")

    # E+D itself visits the horizontal mark. Use an equal lower
    # matrix with a different spelling that never leaves the safe loops.
    s = walk(E+D, m)
    prefix, suffix = lower[s], lower[inv(s, m)]
    z_inv = "R"*(m-5)
    long_run = m*(len(prefix+suffix+z_inv)//m+4)
    x = "R"*m+"L"*long_run+"R"
    cases = []
    for inner, outer in ((Z, Y), (Y, Z)):
        b1 = D+x+prefix+inner+z_inv+suffix+E
        b2 = D+outer+E
        word = b1+b2
        pair = (walk(b1, m, True), walk(b2, m, True))
        total = walk(word, m)
        need(total == mul(pair[1], pair[0], m), "order")
        need(word not in (word+word)[1:-1], "imprimitive")
        need(total[1] % 5 != 0, "lost unique projective direction")
        cases.append((word, (len(b1), len(b2)), pair, total))
    w, lengths, a, t = cases[0]
    v, other_lengths, b, s = cases[1]
    need(lengths == other_lengths and Counter(w) == Counter(v) and t == s,
         "unmatched histories")
    need(w not in v+v and w.translate(str.maketrans("LR", "RL")) not in v+v,
         "same cyclic state")
    if plant:
        a, b = (I, t), (I, s)
    need(det(*map(digit, a)) != 0 and det(*map(digit, b)) == 0,
         "total loses independence")
    if m == 25:
        need(generated(a, m) == size and generated(b, m) < size, "subgroup test")
    return size, lengths, t


def rows():
    pts = list(product(range(5), repeat=2))
    exact = {tuple(det(p, q) for q in pts) for p in pts}
    binary = {tuple(bool(x) for x in row) for row in exact}
    need((len(binary), len(exact)) == (7, 25), "continuation classes")


if __name__ == "__main__":
    need(sys.argv[1:] in ([], ["--total-only"]), "unknown argument")
    rows()
    small = probe(25, bool(sys.argv[1:]))
    large = probe(125, False)
    print(f"DECISIVE: first returns at 25 and 125 cover {small[0]} and {large[0]} elements")
    print(f"DECISIVE: at 25 matched lengths and matrix {small[1:]} opposite ranks")
    print(f"DECISIVE: at 125 matched lengths and matrix {large[1:]} opposite ranks")
    print("DECISIVE: exact early-state minima 7 for independence, 25 for determinant")
