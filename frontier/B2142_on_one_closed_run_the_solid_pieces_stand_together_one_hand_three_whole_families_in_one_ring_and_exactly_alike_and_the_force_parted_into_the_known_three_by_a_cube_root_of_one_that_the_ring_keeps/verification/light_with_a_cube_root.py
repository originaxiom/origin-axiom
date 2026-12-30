"""P-1000: what is light on a closed odd history, for every phase that it keeps, by Fox's rule.  Exact modulo a prime that has the roots.  No length, no data."""
import itertools, sympy as sp
P = 1000000 // 12 * 12 + 1
while not sp.isprime(P): P += 12
g = sp.primitive_root(P); root = lambda n, k: pow(int(g), (P - 1) // n * (k % n), P)
def inv(w): return [-x for x in reversed(w)]
def red(w):
    o = []
    for x in w:
        if o and o[-1] == -x: o.pop()
        else: o.append(x)
    return o
STEP = {"L": ([1], [1, 2]), "P": ([2], [1])}                                      # add: b -> ab ; exchange: a <-> b
def sub(w, im): return red([y for x in w for y in (im[x - 1] if x > 0 else inv(im[-x - 1]))])
def run(word):
    im = ([1], [2])
    for c in word: im = tuple(sub(w, im) for w in STEP[c])                         # im after one more letter
    return im
def fox(w, x):
    """z(w) as a row in z(a), z(b), with z(uv) = z(u) + x(u) z(v)"""
    row, here = [0, 0], 1
    for y in w:
        i = abs(y) - 1
        if y > 0: row[i] = (row[i] + here) % P; here = here * x[i] % P
        else: here = here * pow(x[i], -1, P) % P; row[i] = (row[i] - here) % P
    return row, here
def null(M):
    M = [list(r) for r in M]; piv = []; r = 0; n = len(M[0])
    for c in range(n):
        k = next((k for k in range(r, len(M)) if M[k][c] % P), None)
        if k is None: continue
        M[r], M[k] = M[k], M[r]; iv = pow(M[r][c], -1, P); M[r] = [v * iv % P for v in M[r]]
        for j in range(len(M)):
            if j != r and M[j][c]: f = M[j][c]; M[j] = [(u - f * v) % P for u, v in zip(M[j], M[r])]
        piv.append(c); r += 1
    return n - r
def solutions(H, x, sign):
    """how many solutions the turn keeps (sign +1) or turns over (-1).  A solution z on a, b with z(T a T) = sign z(a): the row of H(a) is sign times z(a).  T T = 1 then follows from it"""
    J = [fox(w, x) for w in H]; assert [v for _, v in J] == list(x), "the run does not keep this phase"
    return null([[(J[i][0][j] - (sign if i == j else 0)) % P for j in (0, 1)] for i in (0, 1)])
def light(H, x):
    """(places, steps, faces, bodies) that the turn keeps"""
    if x == (1, 1): 
        return (1, solutions(H, x, 1), solutions(H, x, -1), 0)
    xi = tuple(pow(v, -1, P) for v in x); return (0, solutions(H, x, 1) - 1, solutions(H, xi, -1), 0)
if __name__ == "__main__":
    signs = {"+-": (1, P - 1), "-+": (P - 1, 1), "--": (P - 1, P - 1)}
    for word, name in (("LP" * 3, "the tick three times (control)"), ("LLLP" * 3, "add add add exchange, three times")):
        H = run(word); A = [[sum(1 if y == i + 1 else -1 if y == -i - 1 else 0 for y in w) for w in H] for i in (0, 1)]; print(name, "| ways round go as", A, "| trace", A[0][0] + A[1][1])
        def keeps(x): return all(fox(w, x)[1] == v for w, v in zip(H, x))
        cubes = [(root(3, i), root(3, j)) for i in range(3) for j in range(3) if (i, j) != (0, 0) and keeps((root(3, i), root(3, j)))]; ring = run(word[:len(word) // 3]); own = [c for c in cubes if all(fox(w, c)[1] == v for w, v in zip(ring, c))]
        print("   cube roots kept by the run:", len(cubes), "| kept by its third part, the ring:", len(own)); print("   no phase:", light(H, (1, 1)))
        for n, s in signs.items(): print("   sign", n, "alone:", light(H, s), "| the ring takes it to", next(m for m, t in signs.items() if tuple(fox(w, s)[1] for w in ring) == t))
        for c in own:
            print("   the cube root alone (a part of the force that is no force any more; steps are things without spin):", light(H, c))
            for n, s in signs.items(): x = tuple(u * v % P for u, v in zip(s, c)); print("   sign", n, "with the cube root:", light(H, x))
        for c in [c for c in cubes if c not in own][:2]: print("   another cube root, which the ring moves:", light(H, c))
