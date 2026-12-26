"""B2123, section 4: the web seat's two numbers and its three shares (A184), by main's own count. A record written out in letters: l puts the second behind the first, r the first behind the second. No data."""
import collections, math, random


def write(w, a="a", b="b"):
    for x in w: a, b = (a + b, b) if x == 'l' else (a, b + a)
    return a, b


def ring(a, b):                                                     # a closed row of a first and b second letters, as evenly as can be
    n = a + b; return ''.join('a' if (i + 1) * a // n > i * a // n else 'b' for i in range(n))


def shares(r, n): c = collections.Counter((r + r)[i:i + n] for i in range(len(r))); return sorted(set(c.values())), len(c)


def write_counts(w):                                                # what share of the first letter the first record has, and what share of all the letters written the first record has
    a, b = (1, 0), (0, 1)
    for x in w: a, b = ((a[0] + b[0], a[1] + b[1]), b) if x == 'l' else (a, (a[0] + b[0], a[1] + b[1]))
    return a[0] / sum(a), sum(a) / (sum(a) + sum(b))


if __name__ == "__main__":
    tried = three = bad = 0
    for N in range(2, 61):
        for a in range(1, N):
            if math.gcd(a, N) > 1: continue
            r = ring(a, N - a)
            for n in range(1, N):
                v, k = shares(r, n); tried += 1; three += len(v) == 3; bad += len(v) > 3 or (len(v) == 3 and v[2] != v[0] + v[1]) or k != n + 1
    print("all closed rows of up to 60 letters and all lengths of a piece: %d cases, %d with three shares, %d against the rule" % (tried, three, bad))
    print("a control, a row that no history writes, a a b b b b b a b: the pieces of two letters have the shares", shares("aabbbbbab", 2)[0], "out of 9, and 1 + 2 is not 4")
    random.seed(11)
    for k in (4, 8, 12):
        f = l = 0.0
        for _ in range(300):
            head, tail = [''.join(random.choice('lr') for _ in range(k)) for _ in range(2)]; x, y = [''.join(random.choice('lr') for _ in range(24)) for _ in range(2)]
            f = max(f, abs(write_counts(head + x)[0] - write_counts(head + y)[0])); l = max(l, abs(write_counts(x + tail)[1] - write_counts(y + tail)[1]))
        print("the same first %2d steps: what the records are made of differs by %.4f at most; the same last %2d: the share of the first in the length by %.4f at most" % (k, f, k, l))
