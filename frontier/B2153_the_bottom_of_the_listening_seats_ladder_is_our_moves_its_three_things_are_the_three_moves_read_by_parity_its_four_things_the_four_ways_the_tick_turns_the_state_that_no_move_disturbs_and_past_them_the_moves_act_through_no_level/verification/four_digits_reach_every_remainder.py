"""sm2's reading of the physical seat's page (M117; relays/sm2_M117_six/ANSWER.md @ 487291f00) says that six plays no part in it:
the proof uses only that four digits reach every matrix of determinant one modulo six, AND THAT IS SO MODULO EVERY NUMBER.
Made again here by main's own code, for every n from 2 to 16: the products A_a A_b A_c A_d of four digits 1..n, A_a = ((a, 1), (1, 0)),
are counted, and beside them the matrices of determinant one modulo n (their number is n^3 times the product of (1 - 1/p^2) over the primes in n).
python3 four_digits_reach_every_remainder.py [plant]     the plant allows three digits and the matrices of determinant minus one, and must fail for some n"""
import itertools, sys
def primes(n): return [p for p in range(2, n + 1) if n % p == 0 and all(p % q for q in range(2, p))]
def count(n):
    c = n ** 3
    for p in primes(n): c = c * (p * p - 1) // (p * p)
    return c
def reached(n, k):
    got = set()
    for ds in itertools.product(range(1, n + 1), repeat=k):
        a, b, c, d = 1, 0, 0, 1
        for x in ds: a, b, c, d = (a * x + b) % n, a, (c * x + d) % n, c       # (a b; c d) times (x 1; 1 0)
        got.add((a, b, c, d))
    return got
if __name__ == "__main__":
    k = 3 if "plant" in sys.argv else 4; ok = True
    for n in range(2, 17):
        got = reached(n, k); det = 1 if k % 2 == 0 else n - 1; good = all((a * d - b * c) % n == det for a, b, c, d in got); full = len(got) == count(n)
        print("modulo %2d: %5d different products of %d digits; matrices of that determinant: %5d; all are reached: %s" % (n, len(got), k, count(n), full and good)); ok &= full and good
    print("four digits reach every matrix of determinant one, modulo every n from 2 to 16" if ok else "NOT SO"); sys.exit(0 if ok else 1)
