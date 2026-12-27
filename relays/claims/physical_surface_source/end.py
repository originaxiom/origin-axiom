"""Algebra and inequality controls for the open surface. No spectral data."""
from fractions import Fraction as F
from itertools import product
import sys


def require(test, why):
    if not test:
        print("FAILED:", why)
        raise SystemExit(1)


def mul(a, b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2))
                 for i in range(2))


def signs(a):
    det = a[0][0]*a[1][1] - a[0][1]*a[1][0]
    v = ((1, 0), (0, 1), (1, 1))
    p = [v.index(tuple(sum(x*y for x, y in zip(row, col, strict=True)) % 2
                       for row in a)) for col in v]
    order = (-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:])
    return (1, det, order, order*det)


def walls(wrong):
    add = ((1, 1), (0, 1))
    swap = ((0, 1), (1, 0))
    zero = ((-1, 0), (0, 1))
    half = mul(add, zero)
    modes = []
    for s, e, left, right, arc in zip(*map(signs, (add, swap, zero, half, swap)), strict=True):
        if wrong:
            right = left
        require((left, right, arc) == (s*e, e, e), "mirror from elementary matrices")
        # At x=0, choose cos for + and sin for -. At 1/2 use integer multiples
        # of pi/2 in the value (-) or derivative (+) boundary test.
        freqs = [n for n in range(33) if (n > 0 or left == 1)
                 and ((n % 2 == 0) == (left == right))]
        modes.append(freqs)
    require([x[0] for x in modes] == [0, 2, 1, 1], "first transverse frequencies")
    require(sorted(modes[1]+modes[2]) == list(range(1, 33)), "missing strip modes")
    print("DECISIVE: lowest transverse frequency in units of pi", *(m[0] for m in modes))


def stability():
    # Width 1/2, transverse norm squared 1/4 (before normalization).
    # Squared kernel integral in the free y coordinate is 1/(4 omega^3).
    sup_phi_sq = 1/F(1, 4)
    hyp_weight = 1/F(3, 4)
    zeta_upper = 1 + F(1, 8) + F(1, 2*2**2)
    row_sq = hyp_weight*sup_phi_sq*F(1, 4)*zeta_upper/3**3
    require(row_sq == F(5, 81), "strip coefficient")
    # For w=e^(2u) up to W the unscreened row grows by at most W.
    W = F(2)
    qmax = 4*W*row_sq
    C = 2*W
    require(W*qmax < W-1 and 2*qmax < 1, "upper barrier and strict stability")
    require(2*W*qmax > W-1, "extra copies should lose this certificate")
    # Derivative comparison is multiaffine on this box.
    bounds = [(C-2*w+2*w*q+w*der)/C
              for w, q, der in product((1, W), (0, qmax), (0, 2*qmax))]
    require(min(bounds) >= 0 and max(bounds) == F(161, 162), "contraction")
    print("DECISIVE: joint row square and source bounds", row_sq, qmax)
    print("DECISIVE: positive iteration norm at most", max(bounds))


def radial():
    # Width L=4n in log height, sine frequencies j*pi/L for j<=n.
    # Discard one dimension for the global mean. Test spectral mass of
    # f(lambda)=4/(lambda*(lambda+2)), bounding pi above by 4.
    for n in [2, 7, 32, 128]:
        L = 4*n
        cutoff = max(F(1, 4) + F(4*j, L)**2 for j in range(1, n+1))
        mass = 4*(n-1)/(cutoff*(cutoff+2))
        require(mass == (n-1)*F(64, 65) and mass >= F(L, 9), "radial mass")
    print("DECISIVE: per retained radial dimension at least", F(64, 65))


if __name__ == "__main__":
    require(sys.argv[1:] in ([], ["--wrong-mirror"]), "unexpected argument")
    walls(bool(sys.argv[1:]))
    stability()
    radial()
