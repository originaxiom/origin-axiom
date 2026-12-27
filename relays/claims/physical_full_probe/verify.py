"""Independent finite controls on the circular crossings. No external dependencies."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
import sys


def need(value, why, *context):
    if not value:
        print("FAILED:", why, *context)
        raise SystemExit(1)


def backwards(w):
    return w[::-1].translate(str.maketrans('lr', 'rl'))


def rotate(w, j):
    return w[j:] + w[:j]


def canonical(w):
    return min(rotate(w, i) for i in range(len(w)))


@lru_cache(None)
def turns(w):
    # Height by height from a boundary, without a list of neighbours.
    k = (w+w).find('rl') + 1
    v = rotate(w, k)
    sizes = Counter()
    a = 0
    for j in range(1, len(v)+1):
        if j == len(v) or v[j-1] != v[j]:
            sizes[j-a] += 1
            a = j
    return tuple(sum(t for n, t in sizes.items() if n >= h)
                 for h in range(1, max(sizes)+1))


@lru_cache(None)
def sandwiches(w, limit):
    # Enumerate all a W b with a != b, allowing arbitrary wraps.
    v = w*(limit//len(w)+3)
    out = Counter()
    for i in range(len(w)):
        for h in range(limit):
            if v[i] != v[i+h+1]:
                out[(v[i], v[i+1:i+h+1], v[i+h+1])] += 1
    return out


def patterns(x, y):
    m = len(x)+len(y)
    right = sandwiches(y, m)
    total = mono = 0
    for (a, v, b), times in sandwiches(x, m).items():
        t = times*right[b, v, a]
        total += t
        if not ('l' in v and 'r' in v):
            mono += t
    return total, mono


@lru_cache(None)
def axes(w):
    out = []
    for i in range(len(w)):
        a, b, c, d = 1, 0, 0, 1
        for letter in rotate(w, i):
            if letter == 'l':
                b, d = a+b, c+d
            else:
                a, c = a+b, c+d
        need(a*d-b*c == 1 and a+d > 2, "hyperbolic determinant", w)
        # c z^2+(d-a) z-b. Keep the gap preceding this frame.
        out.append((w[i-1], c, d-a, -b))
    return out


def geometry(x, y):
    total = 0
    for left, a, b, c in axes(x):
        for other, u, v, w in axes(y):
            if left == other:
                continue
            # Reduce u z^2 + v z + w mod a z^2 + b z + c.
            # Its signs at the two roots differ iff the product is negative.
            s, t = a*v-u*b, a*w-u*c
            total += (c*s*s - b*s*t + a*t*t < 0)
    return total


def folded(digits, j):
    digits = digits[j:]+digits[:j]
    doubled = len(digits) % 2
    w = ''.join('lr'[i%2]*n for i, n in enumerate(digits*(1+doubled)))
    return (w, w.translate(str.maketrans('lr', 'rl'))) if not doubled else (w,)


def main(drop):
    rings = sorted({canonical(''.join(r)) for n in range(2, 9)
                    for r in product('lr', repeat=n) if len(set(r)) == 2})
    equal_profiles = defaultdict(set)
    nlower = nupper = count = 0
    for x, y in product(rings, repeat=2):
        rx, ry = turns(x), turns(y)
        k = sum(u*v for u, v in zip(rx, ry))
        lo, hi = 2*k-rx[0]*ry[0], 2*k
        total = mono = 0
        for z in (y, backwards(y)):
            by_words, single = patterns(x, z)
            need(by_words == geometry(x, z), "word and axes disagree", x, z)
            total += by_words
            mono += single
            if drop:
                break
        need(mono == lo and lo <= total <= hi, "profile interval", x, y, mono, total, lo, hi)
        need(geometry(y, x) + geometry(y, backwards(x)) == total, "symmetry")
        if len(x) <= 4:
            need(geometry(x+x, y) + geometry(x+x, backwards(y)) == 2*total, "double")
        equal_profiles[rx, ry].add(total)
        count += 1
        nlower += total == lo
        nupper += total == hi
    distinct = sum(len(t) > 1 for t in equal_profiles.values())
    need(nlower > 0 and distinct > 0, "profile is only a bound")
    print("DECISIVE: ordered pairs and lower and upper equalities", count, nlower, nupper)
    print("DECISIVE: profile pairs with different contact totals", distinct)
    signs = Counter()
    for n in range(1, 6):
        for d in product((1, 2, 3), repeat=n):
            base = folded(d, 0)
            signs[sum(d)%2, n%2] += 1
            for j in range(n):
                reps = folded(d, j)
                need(sorted(map(canonical, reps)) == sorted(map(canonical, base)), "seam", d)
                for v in reps:
                    need(sum(turns(v)) == sum(d)*(1+n%2), "folded length")
                    need(turns(v)[0] == n*(1+n%2), "folded runs")
    need(len(signs) == 4, "sign coverage")
    print("DECISIVE: four parity classes in lexicographic order",
          *(signs[p] for p in sorted(signs)))


if __name__ == '__main__':
    need(sys.argv[1:] in ([], ['--forward-only']), "bad argument")
    main(bool(sys.argv[1:]))
