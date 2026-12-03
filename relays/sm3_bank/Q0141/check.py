"""sm3 (fam1-v1-unset-06): banking recomputation for Q0141 (the order-30 pairs' |a|-fibers, their T-orbits, and the
Galois group of Q(zeta_30)^+ acting on J_12).

Standard library, the card's definitions as written.
Plain run: DECISIVE line, exit 0. --control takes the Galois group as all of (Z/30Z)^x (no +-1 identification), which is
not cyclic; exit 1.
"""
import sys
from math import gcd

N = 30
J12 = [1, 2, 3, 4, 6, 7, 8, 9, 11, 12, 13, 14]


def canon(v):
    return min(v, ((-v[0]) % N, (-v[1]) % N))


def T(v):
    return canon((v[0], (v[1] - v[0]) % N))


def orbit_count(S):
    S = set(S)
    inv = all(T(p) in S for p in S)
    left, n = set(S), 0
    while left:
        p = left.pop()
        q = T(p)
        while q != p:
            left.discard(q)
            q = T(q)
        n += 1
    return inv, n


def main(control):
    pts = [(a, b) for a in range(N) for b in range(N) if gcd(gcd(a, b), N) == 1]
    pairs = sorted({canon(v) for v in pts})
    fib = lambda j: [p for p in pairs if p[0] == j]
    five, non = [fib(j) for j in J12], [fib(j) for j in (0, 5, 10, 15)]
    o5, on = [orbit_count(f) for f in five], [orbit_count(f) for f in non]
    if control:
        G = [u for u in range(1, N) if gcd(u, N) == 1]
        mul = lambda u, v: u * v % N
    else:
        G = [u for u in range(1, N // 2 + 1) if gcd(u, N) == 1]
        mul = lambda u, v: min(u * v % N, (-u * v) % N)

    def order(u):
        k, x = 1, u
        while x != 1:
            x, k = mul(x, u), k + 1
        return k
    orders = {u: order(u) for u in G}
    gens = [u for u in G if orders[u] == len(G)]
    cyclic4 = len(G) == 4 and bool(gens)
    act = lambda u, j: min(u * j % N, (-u * j) % N)
    orbs = sorted({tuple(sorted({act(u, j) for u in G})) for j in J12})
    sizes = [sorted({len(fib(j)) for j in o}) for o in orbs]
    print("DECISIVE: points %d, pairs %d, five-part %d, others %d; J_12 fiber sizes %s (sorted %s), all T-invariant %s, T-orbits "
          "%s total %d; j = 0, 5, 10, 15 sizes %s, all T-invariant %s, T-orbits %s total %d; Galois group %s, orders %s, cyclic of "
          "order 4 %s, generators %s; Galois orbits on J_12 %s with fiber sizes %s"
          % (len(pts), len(pairs), sum(map(len, five)), sum(map(len, non)), [len(f) for f in five],
             sorted((len(f) for f in five), reverse=True), all(i for i, _ in o5), [n for _, n in o5], sum(n for _, n in o5),
             [len(f) for f in non], all(i for i, _ in on), [n for _, n in on], sum(n for _, n in on), G, orders, cyclic4,
             gens, orbs, sizes))
    return cyclic4


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
