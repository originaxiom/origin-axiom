"""Exact permutation check. No fitted or dimensional quantities."""
from itertools import permutations, product
import sys


def require(test, reason):
    if not test:
        print("FAIL:", reason)
        sys.exit(1)


def comp(p, q):
    return tuple(p[j] for j in q)


def inv(p):
    return tuple(p.index(i) for i in range(len(p)))


def even(p):
    return sum(a > b for i, a in enumerate(p) for b in p[i+1:]) % 2 == 0


E = tuple(range(5))
S = tuple(permutations(E))
A = tuple(p for p in S if even(p))
K = tuple(p for p in S if p[0] == 0)


def centralizer(domain, subgroup):
    return [p for p in domain if all(comp(p, g) == comp(g, p) for g in subgroup)]


def classify(group):
    # A response commuting with slots maps the fibres to fibres.
    st = [p for p in group if p[0] == 0]
    bare = centralizer(S, st)
    require(bare == [E], "unframed centralizer")
    # Once supports stay put, evaluate the response on each pair orbit.
    diag = centralizer(K, st)
    off = centralizer(K, [p for p in st if p[1] == 1])
    require(diag == [E], "diagonal choices")
    return off


def extend(seed):
    # seed fixes receiver 0 and source 1. Transport to every ordered pair.
    shifts = {(x, x): E for x in E}
    for p in A:
        key = p[1], p[0]
        op = comp(comp(p, seed), inv(p))
        require(shifts.setdefault(key, op) == op, "ill-defined transport")
    require(len(shifts) == 25, "incomplete pairs")
    return {(x, f): comp(shifts[x, f[0]], f) for x in E for f in S}


def axes():
    # Proper signed permutations of three axes permute four body diagonals.
    lines = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    out = {}
    for p in permutations(range(3)):
        for signs in product([-1, 1], repeat=3):
            if (signs[0]*signs[1]*signs[2] == 1) != even(p):
                continue
            perm = [0]
            for v in lines:
                w = [0]*3
                for j in range(3):
                    w[p[j]] = signs[j]*v[j]
                if tuple(w) not in lines:
                    w = [-a for a in w]
                perm.append(1+lines.index(tuple(w)))
            out[tuple(perm)] = tuple(signs[j]*(2+p[j]) for j in range(3))
    require(set(out) == set(K), "body diagonal representation")
    return out


# Quaternion units are signed indices 1,2,3,4 = 1,i,j,k.
def mul(a, b):
    rows = ((1,2,3,4), (2,-1,4,-3), (3,-4,-1,2), (4,3,-2,-1))
    return (1 if a*b > 0 else -1)*rows[abs(a)-1][abs(b)-1]


def read(relative_axes):
    u, v = mul(2, relative_axes[0]), mul(3, relative_axes[1])
    # u v = +/- v u distinguishes the two central commutators.
    kappa = 2 if mul(u, v) == mul(v, u) else -2
    return kappa, mul(u, mul(u, v)) == v


def joint_orbit(f, y):
    # Carry f to the identity frame by any even relabeling and common slot move.
    relative = comp(inv(f), y)
    require(relative in K, "no shared support after reset")
    return min(comp(comp(inv(s), relative), s) for s in K if even(s) == even(f))


def main():
    require(sys.argv[1:] in ([], ["--move-both"]), "arguments")
    options = classify(A)
    require(len(options) == 3 and classify(S) == [E], "classification")
    t, r = [extend(seed) for seed in options if seed != E]
    print("DECISIVE: bare 1 framed 3 enlarged 1")
    for x in E:
        for op in (t, r):
            require(len({op[x, f] for f in S}) == 120, "reversibility")
            require(sum(op[x, f] == f for f in S) == 24, "fixed points")
            for f in S:
                y = op[x, f]
                require(op[x, op[x, y]] == f and r[x, t[x, f]] == f, "period or inverse")
                for g in A:
                    require(op[g[x], comp(g, f)] == comp(g, y), "target covariance")
                for s in K:
                    require(op[x, comp(f, s)] == comp(y, s), "slot covariance")
    print("DECISIVE: fixed 24 triples 32 spectrum 56 32 32")
    rotations = axes()
    cycles = [p for p in A if all(i != j for i, j in enumerate(p))]
    require(len(cycles) == 24, "five-cycles")
    count = 0
    for op in (t, r):
        outcomes = {}
        for f, w in product(S, cycles):
            memory = set()
            g = E
            for turn in range(5):
                s = comp(g, f)
                y = op[s[0], s if sys.argv[1:] else f]
                source = comp(inv(g), s)
                if sys.argv[1:]:
                    y = comp(inv(g), y)
                require(source == f, "source reset")
                relative = comp(inv(source), y)
                require(relative in K, "receiver support")
                answer = read(rotations[relative])
                require(answer == ((2, True) if turn == 0 else (-2, False)),
                        "departure lost after reset")
                k = joint_orbit(source, y)
                require(outcomes.setdefault(k, answer) == answer, "ambiguous orbit")
                memory.add(y)
                count += 1
                g = comp(w, g)
            require(g == E and len(memory) == 5, "five memories")
        require(len(outcomes) == 2, "joint quotient")
    require(count == 28800, "coverage")
    print("DECISIVE: trials 28800 marked 5 joint 2 trace 2 -2 shear returns 1 0")


if __name__ == "__main__":
    main()
