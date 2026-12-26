"""B2121, section 6: on the two records three who have done three things do have a way round. Main's own code; the number is Rademacher's (1956), what three say is Meyer's cocycle (1973), both from memory. Data-free.
For an act M of determinant one: Phi by the sum of Dedekind, Psi = Phi - 3 sign(c (a + d)), which belongs to the ring."""
import collections, itertools, random
from fractions import Fraction as Q
from math import floor


def mul(a, b): return (a[0]*b[0] + a[1]*b[2], a[0]*b[1] + a[1]*b[3], a[2]*b[0] + a[3]*b[2], a[2]*b[1] + a[3]*b[3])


ADD = {'l': (1, 1, 0, 1), 'r': (1, 0, 1, 1), 'L': (1, -1, 0, 1), 'R': (1, 0, -1, 1)}; I = (1, 0, 0, 1)          # a great letter is the add undone
inv, swap, tr, sg = (lambda m: (m[3], -m[1], -m[2], m[0])), (lambda m: (m[3], m[2], m[1], m[0])), (lambda m: m[0] + m[3]), (lambda x: (x > 0) - (x < 0))


def word(w):
    m = I
    for c in w: m = mul(m, ADD[c])
    return m


def Psi(m):
    a, b, c, d = m
    if c == 0: phi = Q(b, d)
    else: saw = lambda x: Q(0) if x.denominator == 1 else x - floor(x) - Q(1, 2); phi = Q(a + d, c) - 12 * sg(c) * sum(saw(Q(i, abs(c))) * saw(Q(d * i, abs(c))) for i in range(1, abs(c)))
    v = phi - 3 * sg(c * (a + d)); assert v.denominator == 1; return int(v)


def round_three(g, h, k): return [mul(inv(g), h), mul(inv(h), k), mul(inv(k), g)]


if __name__ == "__main__":
    W = [''.join(w) for n in range(2, 7) for w in itertools.product('lr', repeat=n) if 'l' in w and 'r' in w]
    print("a ring of l and r: the number is how many l less how many r:", all(Psi(word(w)) == w.count('l') - w.count('r') for w in W))
    random.seed(9); C = collections.Counter(); bad = 0
    for _ in range(24000):
        g, h, k = (word(''.join(random.choice('lrLR') for _ in range(random.randint(0, 9)))) for _ in range(3)); D = round_three(g, h, k); s = sum(map(Psi, D)); all3 = all(abs(tr(d)) > 2 for d in D); C[("all three stretch" if all3 else "not all three do"), s] += 1
        bad += sum(Psi(inv(d)) for d in D) != -s; bad += all3 and sum(map(Psi, round_three(swap(g), swap(h), swap(k)))) != -s
    for kind in ("all three stretch", "not all three do"): print("three at chance, their differences added up, %s: %s" % (kind, {k[1]: v for k, v in sorted(C.items()) if k[0] == kind}))
    print("the other way round, and after an exchange of the records, it is not the opposite in %d cases" % bad)
    g, h, k = I, word('lrl'), word('rlrr'); print("nothing, l r l and r l r r: the differences count %s, together %d" % ([Psi(d) for d in round_three(g, h, k)], sum(map(Psi, round_three(g, h, k)))))
    q = word('lRl'); print("l, then r undone, then l: %s, a quarter turn; twice %s, a half turn; four times %s" % (q, mul(q, q), mul(mul(q, q), mul(q, q))))
