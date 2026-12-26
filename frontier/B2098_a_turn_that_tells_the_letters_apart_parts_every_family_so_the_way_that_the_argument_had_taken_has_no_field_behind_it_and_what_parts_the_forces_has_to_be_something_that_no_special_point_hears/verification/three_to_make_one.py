"""The SM seat's thought (THREE_TO_MAKE_ONE, 2026-12-26), made again by main with its own program.  Exact.
The single tick closed flat has an axis of order three.  A plain field, the history's own spin beside and nothing more, comes there in three kinds, by the third w^j that the turn done twice gives it besides.  Let the turn done three times take every letter over and done twice give each letter a third.
1. What stands of a plain field of kind j: which products of letters?   2. With n0, n1, n2 of the three kinds, when do all sums vanish?  For the 60 ways that leave three letters alike and two alike, all numbers up to six, and by ranks for all.   3. The same for the other ways.
4. Why three: matter's pairs of letters from two kinds.   python3 three_to_make_one.py"""
import itertools
from fractions import Fraction as F
G = {1: [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]}
def constants(j):
    """forms on the flat tick that are the same everywhere, for a field that gets w^j from a third of a turn: by degree.  The rotations are the twelve of a tetrahedron; degree one and two are their threefold representation, which holds none that is alone"""
    return [1 if j % 3 == 0 else 0, 0, 0, 1 if j % 3 == 0 else 0]
def stands(third, j):
    """the products of five letters that are left of a plain field of kind j, as fields of one hand: the even ones (the odd ones are their opposites, or are left with the other hand)"""
    return [s for k in range(0, 6, 2) for s in itertools.combinations(range(5), k) if constants(sum(third[i] for i in s) + j)[0]]
def sums(products, x): q = [sum(x[i] for i in s) for s in products]; return sum(q), sum(v**3 for v in q)
X = [(3, -7, 11, 2, -9), (1, 4, -6, 13, -12), (5, 5, -3, -8, 1), (2, -1, 7, -10, 2), (9, -4, -4, 6, -7)]
def rank(rows):
    rows, r = [list(map(F, x)) for x in rows], 0
    for c in range(len(rows[0])):
        p = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if p is None: continue
        rows[r], rows[p] = rows[p], rows[r]; v = rows[r][c]; rows[r] = [x/v for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c]: f = rows[i][c]; rows[i] = [a - f*b for a, b in zip(rows[i], rows[r])]
        r += 1
    return r
def conditions(third):
    """linear conditions on (n0, n1, n2): the cubes and the plain sums for charges at random; returns the rank, and whether (1, 1, 1) is a solution"""
    parts = [stands(third, j) for j in range(3)]; rows = [[sums(p, x)[d] for p in parts] for x in X for d in (0, 1)]; return rank(rows), all(sum(r) == 0 for r in rows)
def names(third):
    a, b = max(set(third), key=third.count), min(set(third), key=third.count); col = [i for i in range(5) if third[i] == a]; out = []
    for j in range(3):
        c = [(sum(i in col for i in s), sum(i not in col for i in s)) for s in stands(third, j)]; out.append(sorted({{(0, 0): 'n', (2, 0): 'u', (1, 1): 'Q', (0, 2): 'e', (2, 2): 'd', (3, 1): 'L'}[x] for x in c}))
    return out
if __name__ == '__main__':
    ways = list(itertools.product(range(3), repeat=5)); sm = [w for w in ways if sorted(w.count(v) for v in set(w)) == [2, 3]]
    print('ways that leave three alike and two alike:', len(sm), '; what stands of a plain field of the three kinds:', sorted({str(names(w)) for w in sm}))
    print('the sums vanish for (n0, n1, n2) on a line, and it is (1, 1, 1), for', sum(conditions(w) == (2, True) for w in sm), 'of them')
    other = {}
    for w in ways:
        if w not in sm: key = tuple(sorted((w.count(v) for v in set(w)), reverse=True)); other.setdefault(key, set()).add(conditions(w))
    print('the other ways, by how many letters are alike: (rank of the conditions, (1, 1, 1) allowed):', {k: sorted(v) for k, v in other.items()})
    print('two letters from two kinds, by thirds 2a, a + b, 2b: all different just if a and b differ:', all((len({2*a % 3, (a + b) % 3, 2*b % 3}) == 3) == (a != b) for a in range(3) for b in range(3)))
