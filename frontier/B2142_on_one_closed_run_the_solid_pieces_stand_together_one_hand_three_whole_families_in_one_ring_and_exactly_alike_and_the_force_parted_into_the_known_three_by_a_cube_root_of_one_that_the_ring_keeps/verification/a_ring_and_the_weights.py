"""P-1001: does a ring that sends the first to the second, the second to the third and the third to the first make the three weigh the same?
Exact, in whole numbers x + y w with w a cube root of one; no data, no length, and no size is said of anything.  What is asked is only: alike or unlike."""
import itertools
def add(a, b): return (a[0] + b[0], a[1] + b[1])
def mul(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0] - a[1] * b[1])          # w w = - 1 - w
def bar(a): return (a[0] - a[1], - a[1])                                                          # w goes to w w
def norm(a): return a[0] ** 2 - a[0] * a[1] + a[1] ** 2
O, I, W = (0, 0), (1, 0), (0, 1); W2 = mul(W, W); ROOT = (I, W, W2)
def times(A, B): return tuple(tuple(add(add(mul(A[i][0], B[0][j]), mul(A[i][1], B[1][j])), mul(A[i][2], B[2][j])) for j in range(3)) for i in range(3))
RING = tuple(tuple(I if i == (j + 1) % 3 else O for j in range(3)) for i in range(3)); BACK = tuple(zip(*RING))
kept_by_ring = lambda M: times(times(RING, M), BACK) == M
def kept_by_signs(M): return all(M[i][j] == O for i in range(3) for j in range(3) if i != j)        # each of the three signs kept by itself
def round_table(a, b, c): return tuple(tuple((a, b, c)[(i - j) % 3] for j in range(3)) for i in range(3))
def values(a, b, c):
    """the three values of a table that the ring keeps, one for each cube root, and their squares; the columns (1, r, r r) are the same for every such table"""
    v = [add(add(a, mul(b, r)), mul(c, mul(r, r))) for r in ROOT]; return v, [norm(x) for x in v]
def sorted_by_the_roots(a, b, c):
    M = round_table(a, b, c); ok = True
    for r, x in zip((I, W2, W), values(a, b, c)[0]):                                                # the column (1, r, r r), with r turned the other way for this order of the entries
        col = (I, r, mul(r, r)); ok &= all(add(add(mul(M[i][0], col[0]), mul(M[i][1], col[1])), mul(M[i][2], col[2])) == mul(x, col[i]) for i in range(3))
    return ok
def at_a_point(along, there, back):
    """a wave's slope at a point that the ring leaves where it is and turns by a third: its parts along the axis and turning the one way and the other; the ring's three waves have there (along, there r^s, back r^-s).
    The table of what a term makes there that hears no direction: the sum over the three directions of one wave with the opposite of the other."""
    part = [(mul(along, I), mul(there, ROOT[s]), mul(back, ROOT[-s % 3])) for s in range(3)]
    return tuple(tuple(add(add(mul(p[0], bar(q[0])), mul(p[1], bar(q[1]))), mul(p[2], bar(q[2]))) for q in part) for p in part)
if __name__ == "__main__":
    few = [(x, y) for x in range(-1, 2) for y in range(-1, 2)]; T = list(itertools.product(few, repeat=3))
    print("1. tables that the ring keeps, of small whole numbers:", len(T), "; all kept:", all(kept_by_ring(round_table(*t)) for t in T))
    n = [len(set(values(*t)[1])) for t in T]; print("   the three weights are all alike in", n.count(1), ", two alike in", n.count(2), ", all unlike in", n.count(3))
    print("   sorted by the same three columns, so that no family turns into another:", all(sorted_by_the_roots(*t) for t in T))
    S = [t for t in T if kept_by_signs(round_table(*t))]; print("2. if each sign is kept by itself as well:", len(S), "tables, and the three alike in", sum(len(set(values(*t)[1])) == 1 for t in S))
    R = [t for t in T if all(x[1] == 0 for x in t)]; print("3. tables of plain numbers, which do not know which way round the ring goes:", len(R), "; all three unlike in", sum(len(set(values(*t)[1])) == 3 for t in R))
    P = list(itertools.product(few, repeat=3)); tab = {p: at_a_point(*p) for p in P}; val = lambda M: values(M[0][0], M[1][0], M[2][0])[1]
    print("4. at a point that the ring leaves where it is: kept by the ring in", sum(kept_by_ring(M) for M in tab.values()), "of", len(P))
    real = [p for p in P if p[0][1] == 0 and p[2] == bar(p[1])]; print("   a wave that is its own mirror number (the kinds that hear no root):", len(real), "; all three unlike in", sum(len(set(val(tab[p]))) == 3 for p in real), ", two alike in", sum(len(set(val(tab[p]))) == 2 for p in real))
    print("   any wave (the kinds that hear the root):", len(P), "; all three unlike in", sum(len(set(val(tab[p]))) == 3 for p in P))
    print("5. what goes three times to come back leaves each of two points where it is:", all(q == (0, 1) for q in itertools.permutations(range(2)) if q[q[q[0]]] == 0))
