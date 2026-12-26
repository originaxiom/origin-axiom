"""K14 (c). The rule on letters that anticommute: which rows of k different ones read the same both ways, and what the rule writes when each letter put is a new one. Exact. No data.    python3 anticommuting.py [planted]"""
import sys
PLANT = len(sys.argv) > 1
def backwards(k):
    """the sign by which the row k, ..., 2, 1 is the row 1, 2, ..., k: exchanges of neighbours, counted"""
    r, n = list(range(k, 0, -1)), 0
    while r != sorted(r):
        for i in range(k - 1):
            if r[i] > r[i + 1]: r[i], r[i + 1] = r[i + 1], r[i]; n += 1
    return (-1)**n if not PLANT else (-1)**(n + k)
same = [k for k in range(18) if backwards(k) == 1]; print('rows that read the same both ways: %s letters' % same)
k, stops = 0, [0]
while k < 17:
    k += 1
    while backwards(k) != 1: k += 1
    stops.append(k)
print('the rule, one letter put and mended by the fewest new ones, stands at %s' % stops)
def dims(N): return 'endless' if N % 2 == 0 or N == 1 else [4*j for j in range(1, (N - 3)//2 + 1)]
print('and by B2082, theorem 1, the further dimensions for so many letters of charge: %s' % ', '.join('%d: %s' % (N, dims(N)) for N in stops if N))
ok = same == [0, 1, 4, 5, 8, 9, 12, 13, 16, 17]; print('DECISIVE: 0 and 1 more than a multiple of four, without end; five is among them and is not singled out: %s' % ('yes' if ok else 'NO')); sys.exit(0 if ok else 1)
