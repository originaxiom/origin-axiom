"""The finite steps of the physical seat's page SIX.md (relays/physical_assembly/SIX.md @ 7b9bd9d54), made again by main with its own code.
Not the estimates: those want a reader of their own.   A digit a acts by A_a = ((a, 1), (1, 0)).   Checked, exactly:
 1. modulo two the invertible matrices are 1 + 3 + 2 by how many of the three non-zero rows they fix (3, 1, 0);
 2. modulo three, of the 24 matrices of determinant -1, twelve fix a non-zero row, each exactly two rows, and they are those of trace nought; twelve fix none;
 3. all six classes (rows fixed modulo two: none, one, three) x (a row fixed modulo three: no, yes) occur among odd products of digits, and from which length on;
 4. every matrix of determinant one modulo six is a product of FOUR digits 1..6 (six for nought).
python3 six_finite_steps.py [plant]     the plant allows two digits only in step 4, and must fail"""
import itertools, sys
def mul(x, y, n): return tuple(tuple(sum(x[i][k] * y[k][j] for k in range(2)) % n for j in range(2)) for i in range(2))
def det(m, n): return (m[0][0] * m[1][1] - m[0][1] * m[1][0]) % n
def mats(n): return [((a, b), (c, d)) for a, b, c, d in itertools.product(range(n), repeat=4)]
def rows_fixed(m, n): return sum(1 for v in itertools.product(range(n), repeat=2) if any(v) and tuple(sum(v[i] * m[i][j] for i in range(2)) % n for j in range(2)) == v)
A = lambda a, n: ((a % n, 1), (1, 0))
if __name__ == "__main__":
    ok = True
    two = sorted(rows_fixed(m, 2) for m in mats(2) if det(m, 2)); print("modulo 2: rows fixed by the six invertible matrices:", two); ok &= two == [0, 0, 1, 1, 1, 3]
    minus = [m for m in mats(3) if det(m, 3) == 2]; fix = [rows_fixed(m, 3) for m in minus]; tr0 = [(m[0][0] + m[1][1]) % 3 == 0 for m in minus]
    print("modulo 3: %d matrices of determinant -1; %d fix a row, each %s rows; %d fix none; a row is fixed just when the trace is nought: %s" % (len(minus), sum(1 for f in fix if f), sorted(set(f for f in fix if f)), fix.count(0), all((f > 0) == t for f, t in zip(fix, tr0))))
    ok &= len(minus) == 24 and sum(1 for f in fix if f) == 12 and set(f for f in fix if f) == {2} and all((f > 0) == t for f, t in zip(fix, tr0))
    seen = {}
    for length in (1, 3, 5):
        for ds in itertools.product(range(1, 7), repeat=length):
            m = ((1, 0), (0, 1))
            for d in ds: m = mul(m, A(d, 6), 6)
            cls = (rows_fixed(tuple(tuple(x % 2 for x in r) for r in m), 2), rows_fixed(tuple(tuple(x % 3 for x in r) for r in m), 3) > 0); seen.setdefault(cls, length)
    print("the six classes among odd runs of digits, and the least length at which each is met:", sorted(seen.items())); ok &= len(seen) == 6
    k = 2 if "plant" in sys.argv else 4; got = set()
    for ds in itertools.product(range(1, 7), repeat=k):
        m = ((1, 0), (0, 1))
        for d in ds: m = mul(m, A(d, 6), 6)
        got.add(m)
    one = {m for m in mats(6) if det(m, 6) == 1}
    print("products of %d digits modulo 6: %d different matrices; the matrices of determinant one: %d; all of them are met: %s" % (k, len(got), len(one), one <= got)); ok &= one <= got and len(one) == 144
    print("the finite steps of the page hold" if ok else "NOT SO"); sys.exit(0 if ok else 1)
