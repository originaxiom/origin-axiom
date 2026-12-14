"""Producer corroboration. Matrix arithmetic and phase exponents only."""
import itertools
import sys
from collections import deque

I = (1, 0, 0, 1)
u = (1, 1, 0, 1)
v = (1, 0, 5, 1)
triples = list(itertools.product(range(5), repeat=3))


def require(condition, message):
    if not condition:
        sys.exit("FAIL: " + message)


def pi(g):
    a, b, c, d = g
    require(a % 5 == d % 5 == 1 and c % 5 == 0, "outside U")
    return b % 5, c // 5 % 5, (a - 1) // 5 % 5


def h(p, q):
    x, y, z = p
    r, s, t = q
    return (x+r) % 5, (y+s) % 5, (z+t+x*s) % 5


def exchange(p):
    x, y, z = p
    # v^y u^x c^z -> (u c)^y v^(-x) c^z
    return y, -x % 5, (z+y-x*y) % 5


def shear(p):
    x, y, z = p
    # v^y -> (u^-1 v)^y
    return (x-y) % 5, y, (z-y*(y+1)//2) % 5


def matrix_check(m, keep):
    def mul(g, j):
        a, b, c, d = g
        e, f, r, s = j
        return ((a*e+b*r) % m, (a*f+b*s) % m,
                (c*e+d*r) % m, (c*f+d*s) % m)

    def inv(g):
        a, b, c, d = g
        return d, -b % m, -c % m, a

    images = (inv(v), mul(inv(v), mul(u, v)))
    old = new = I
    for _ in range(m//5):
        old = mul(v, old)
        new = mul(images[1], new)
    require(old == I, "original relation")
    if keep:
        require(new == I, "exchange fails before reduction")
    require(new != I, "missing obstruction")

    # One representative per endpoint. Every extra edge is a relation.
    lift = {I: I}
    todo = deque([I])
    defects = set()
    while todo:
        g = todo.popleft()
        for a, b in zip((u, v), images):
            j, k = mul(a, g), mul(b, lift[g])
            require(pi(j) == h(pi(a), pi(g)), "projection")
            require(pi(k) == exchange(pi(j)), "wrong substituted image")
            if j in lift:
                defects.add(mul(k, inv(lift[j])))
            else:
                lift[j] = k
                todo.append(j)
    require(len(lift) == m*(m//5)**2, "generation")
    require(set(map(pi, lift)) == set(triples), "onto")
    kernel = {g for g in lift if pi(g) == (0, 0, 0)}
    require(defects <= kernel, "surviving relation defect")

    # Build the normal closure of substituted relations without using pi.
    normal = {I}
    work = deque(sorted(defects))
    while work:
        g = work.popleft()
        if g in normal:
            continue
        work.extend(mul(a, mul(g, inv(a))) for a in (u, v))
        # Close under multiplication by every member added so far.
        for a in normal:
            for t in (mul(a, g), mul(g, a)):
                if t not in normal:
                    work.append(t)
        work.append(mul(g, g))
        normal.add(g)
    require(normal == kernel, "different normal closure")
    print(f"DECISIVE: m={m} endpoints={len(lift)} defects normally generate kernel={len(normal)}")


def w(p, q):
    a, b, z = p
    c, d, t = q
    return (a+c) % 5, (b+d) % 5, (z+t+b*c) % 5


def inverse(p):
    a, b, z = p
    return -a % 5, -b % 5, (a*b-z) % 5


def fourier(p):
    a, b, z = p
    return -b % 5, a, (z-a*b) % 5


def diagonal(p):
    a, b, z = p
    return a, (b-a) % 5, (z+2*a*a) % 5


def embed(p, k):
    x, y, z = p
    return k*y % 5, k*x % 5, k*k*(z+2*x+3*y) % 5


def phases():
    for p in triples:
        a, b, z = p
        c, d, t = fourier(p)
        for i, j in itertools.product(range(5), repeat=2):
            # Entries of F W and W' F, dropping their common prefactor.
            left = z+b*j+i*(j+a)
            right = t+d*(i-c)+(i-c)*j
            require((left-right) % 5 == 0, "Fourier kernel")
        c, d, t = diagonal(p)
        for j in range(5):
            require(c == a and (z+b*j+2*(j+a)**2-t-d*j-2*j*j) % 5 == 0,
                    "diagonal kernel")
    solutions = set()
    for p, q in itertools.product(triples, repeat=2):
        if w(p, q) == w(q, p):
            continue
        if (fourier(p) == inverse(q) and fourier(q) == w(inverse(q), w(p, q))
                and diagonal(p) == p and diagonal(q) == w(inverse(p), q)):
            solutions.add((p, q))
    wanted = {(embed((1, 0, 0), k), embed((0, 1, 0), k)) for k in range(1, 5)}
    require(solutions == wanted, "phase assignments")
    require(((0, 1, 0), (1, 0, 0)) not in solutions, "bare phases")
    print(f"DECISIVE: Weyl pairs=15625 exact noncommuting solutions={len(solutions)} bare pair rejected")
    for k in range(1, 5):
        f = {p: embed(p, k) for p in triples}
        require(set(f.values()) == set(triples), "bijection")
        for p in triples:
            require(f[exchange(p)] == fourier(f[p]) and f[shear(p)] == diagonal(f[p]),
                    "transport")
            for q in triples:
                require(f[h(p, q)] == w(f[p], f[q]), "product")
    print("DECISIVE: 4 bijections intertwine both gates and all 15625 products each")


if __name__ == "__main__":
    require(sys.argv[1:] in ([], ["--keep-full"]), "arguments")
    for modulus in (25, 125):
        matrix_check(modulus, len(sys.argv) > 1)
    phases()
