"""K3, the second computation: a reason for the table, found after the numbers, and its check. Exact; no data.
Not part of the claim (which is the eleven runs of at most 6 adds); a statement by hand, compared here with the
computed dimensions on every odd run of at most 10 adds.

The statement (by hand; the bundle sequence of the open space and the four lifts of the loop l).
Let N be the kernel of F2 -> (Z/2)^2. The cover of the fibre that belongs to N is a torus with four points taken out.
Its first homology with real coefficients is that of the closed torus (dimension 2; a, b act trivially and T by the
matrix of psi, which has no root of unity as an eigenvalue when its trace is not 0) plus the classes of the four
lifts of l, whose sum is 0. Call the second part P: it has a basis e_chi, one for each sign chi != 1 of a, b;
a, b act on e_chi by chi, and T e_chi = - e_chi', chi' the sign with chi' o psi = chi (minus: psi(l) = l^-1).
Then for every real representation W of Gamma(run) of finite image on which a^2 and b^2 and [a, b] act trivially:
    dim H^1(Gamma(run); W)    = dim W^Gamma + dim Hom_Gamma(P, W)                       (the open run),
and H^1(Gamma(run, n); W) is the part of it that vanishes on T^(2n); the first term never does. For the bundles of
this package on a run with a hand nothing else is lost:
    dim H^1(Gamma(run, n); W) = dim Hom_Gamma(P, W)                                     (the closed run).
For W = V this is the number of directions the run's turn keeps; for W = S it is the multiplicity of -1 in C, which
is 0 on a run with a hand and 2 on a half turn.

The check: dim Hom_Gamma(P, W) is the corank of the linear system  W(g) X = X P(g), g = a, b, T, for a matrix X.
It is compared with the dimensions from decisive.py's route 1 (and route 2 up to 8 adds).

    python3 formula_check.py > formula_check_out.txt
"""
import pathlib
import sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decisive as d      # noqa: E402

MAX = 10
SIGNS = ((0, 1), (1, 0), (1, 1))


def value(pq, w):
    r = 1
    for g in w:
        r *= (-1) ** pq[abs(g) - 1]
    return r


def peripheral(G):
    """the matrices of a, b, T on P in the basis e_chi, chi = (0,1), (1,0), (1,1)"""
    A = tuple(tuple(value(SIGNS[i], (1,)) if i == j else 0 for j in range(3)) for i in range(3))
    B = tuple(tuple(value(SIGNS[i], (2,)) if i == j else 0 for j in range(3)) for i in range(3))
    target = []
    for chi in SIGNS:                 # chi' with chi' o psi = chi
        target.append(next(k for k, c in enumerate(SIGNS)
                           if value(c, G.psi[0]) == value(chi, (1,)) and value(c, G.psi[1]) == value(chi, (2,))))
    T = tuple(tuple(-1 if target[j] == i else 0 for j in range(3)) for i in range(3))
    return {1: A, 2: B, 3: T}


def hom(P, W):
    """dim of the X with W(g) X = X P(g) for g = a, b, T"""
    dw = len(W[1])
    rows = []
    for g in (1, 2, 3):
        for i in range(dw):
            for j in range(3):
                row = [0] * (dw * 3)
                for k in range(dw):
                    row[k * 3 + j] += W[g][i][k]
                for k in range(3):
                    row[i * 3 + k] -= P[g][k][j]
                rows.append(row)
    return dw * 3 - d.rank(rows)


def main():
    print("dim H^1 against the statement by hand, on every odd run of at most %d adds, one of each cyclic class." % MAX)
    ok = True
    count = {}
    for run in d.runs(MAX):
        both = len(run) <= 8
        for closing in (False, True):
            G = d.Run(run, closing)
            if closing and G.n is None:
                continue
            P = peripheral(G)
            p_ok = all(G.is_representation(P))
            bundles = G.bundles()
            chars = {k: G.character(b) for k, b in bundles.items()}
            h1 = G.by_induction(chars)[0]
            routes = (h1 == G.by_module(chars)[0]) if both else True
            want = {k: hom(P, b) + (0 if closing else G.h0(b)) for k, b in bundles.items()}
            key = (len(run), "closed" if closing else "open  ", G.turn)
            c = count.setdefault(key, [0, 0, 0, True])
            c[0] += 1
            c[1] += len(h1)
            c[2] += sum(1 for k in h1 if h1[k] == want[k])
            c[3] = c[3] and p_ok and routes
            ok = ok and p_ok and routes and h1 == want
    print("adds  group   the cube turned by   runs  dimensions  equal to the statement  P a representation, routes agree")
    for key in sorted(count):
        c = count[key]
        print("%4d  %s  %-18s %5d %11d %23d  %s" % (key[0], key[1], key[2], c[0], c[1], c[2], c[3]))
    tot = [sum(c[i] for c in count.values()) for i in range(3)]
    print("in all: %d groups, %d dimensions, %d equal to the statement: %s" % (tot[0], tot[1], tot[2], ok))
    hand = [r for r in d.runs(MAX) if d.Run(r).n is not None]
    s_zero = all(hom(peripheral(d.Run(r)), d.Run(r).bundles()["S"]) == 0 for r in hand)
    print("on the %d runs with a hand of at most %d adds, dim Hom(P, S) = 0 on every one: %s" % (len(hand), MAX, s_zero))
    return 0 if ok and s_zero else 1


if __name__ == "__main__":
    sys.exit(main())
