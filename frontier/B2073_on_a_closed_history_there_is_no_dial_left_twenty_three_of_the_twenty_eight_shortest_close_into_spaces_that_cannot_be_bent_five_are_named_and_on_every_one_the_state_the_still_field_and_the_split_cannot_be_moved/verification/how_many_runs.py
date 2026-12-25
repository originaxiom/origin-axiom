"""How fast do the histories with a hand multiply? Cyclic words of adds with an odd number of swaps, two swaps never together, up to rotation; with a hand unless the run turns the cube by a half. Main's own count, for sm3's M35, question 4.
The cube is turned as the run moves i, j, k with their signs (L: a -> a, b -> a b, that is i -> i, j -> k, k -> -j; P: i <-> j, k -> -k). No data."""
import itertools, math
I3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1)); mul = lambda A, B: tuple(tuple(sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)) for i in range(3))
Lm = ((1, 0, 0), (0, 0, -1), (0, 1, 0)); Pm = ((0, 1, 0), (1, 0, 0), (0, 0, -1))        # columns: where i, j, k go; both of determinant 1
def order(M):
    k, X = 1, M
    while X != I3: X = mul(X, M); k += 1
    return k
def runs(total):
    """compositions of `total` into an odd number of parts, up to rotation, by their least rotation"""
    for m in range(1, total + 1, 2):
        for cut in itertools.combinations(range(1, total), m - 1):
            c = (0,) + cut + (total,); a = tuple(c[i + 1] - c[i] for i in range(m))
            if all(a <= a[i:] + a[:i] for i in range(1, m)): yield a
def turn(a):
    M = I3
    for x in a:
        for _ in range(x % 4): M = mul(M, Lm)
        M = mul(M, Pm)
    return M
if __name__ == '__main__':
    n = h = 0; third = 0
    for N in range(1, 17):
        for a in runs(N):
            M = turn(a); n += 1; tr = sum(M[i][i] for i in range(3)); hand = tr != -1; h += hand; third += (tr == 0)
        if N in (4, 8, 12, 16): print('up to %2d adds: %5d odd runs, %5d with a hand (%d of them turn the cube by a third); in yes-or-no choices %.1f' % (N, n, h, third, math.log2(h)))
