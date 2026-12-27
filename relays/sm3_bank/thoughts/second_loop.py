"""How far the second loop moves r = 1/2 (EXPECT_SECOND_LOOP).  Standard library; no measured number.
python3 second_loop.py [--control]      the control leaves the families out of the running"""
import sys
from fractions import Fraction as F
from math import pi

CONTROL = "--control" in sys.argv[1:]
H = F(1, 2)
# one family, one hand: colours, weak dimension, hypercharge
FAMILY = [(3, 2, F(1, 6)), (3, 1, F(-2, 3)), (3, 1, F(1, 3)), (1, 2, F(-1, 2)), (1, 1, F(1))]
CG = (F(0), F(2), F(3))


def tables(n):
    b = [F(-11, 3)*c for c in CG]
    bb = [[F(-34, 3)*CG[i]**2 if i == j else F(0) for j in range(3)] for i in range(3)]
    for c, w, y in FAMILY:
        C = (F(3, 5)*y*y, F(3, 4)*(w == 2), F(4, 3)*(c == 3))
        T = (F(3, 5)*c*w*y*y, H*c*(w == 2), H*w*(c == 3))
        for i in range(3):
            b[i] += n*F(2, 3)*T[i]
            for j in range(3):
                bb[i][j] += n*2*T[i]*C[j]
            bb[i][i] += n*F(10, 3)*T[i]*CG[i]
    return b, bb


def ratio(b):
    return (b[1]-b[2])/(b[0]-b[1])


def run(g, L, b, bb, steps=4000):
    """inverse strengths, a distance L (a logarithm) below the one size"""
    bf, bbf = [float(x) for x in b], [[float(x) for x in r] for r in bb]
    y = [1/g]*3
    slope = lambda y: [bf[i]/(2*pi) + sum(bbf[i][j]/y[j] for j in range(3))/(8*pi*pi) for i in range(3)]
    h = L/steps
    for _ in range(steps):
        k1 = slope(y)
        k2 = slope([a+h/2*k for a, k in zip(y, k1)])
        k3 = slope([a+h/2*k for a, k in zip(y, k2)])
        k4 = slope([a+h*k for a, k in zip(y, k3)])
        y = [a+h/6*(p+2*q+2*r+s) for a, p, q, r, s in zip(y, k1, k2, k3, k4)]
    return (y[1]-y[2])/(y[0]-y[1])


def main():
    b, bb = tables(0 if CONTROL else 3)
    S = [sum(r) for r in bb]
    r = ratio(b)
    k = ((S[1]-S[2]) - r*(S[0]-S[1]))/(b[0]-b[1])
    print("first order", *map(str, b), "  sums of second order", *map(str, S))
    print(f"r = {r} + ({k}) g/(4 pi) = {float(r)} + {float(k)/(4*pi):.4f} g")
    print("change of definition along", str((CG[0]-CG[1])/12), str((CG[1]-CG[2])/12), "over pi: ratio", (CG[1]-CG[2])/(CG[0]-CG[1]))
    ok = r == H and k == F(282, 55)
    for d in (1000, 100, 50, 25):
        row = [(run(1/d, L, b, bb)-.5)*d for L in (5, 10, 20, 30)]
        print(f"g = 1/{d}: (r - 1/2)/g at distances 5, 10, 20, 30:", *(f"{x:.4f}" for x in row))
        if d == 1000:
            ok &= all(abs(x/(float(k)/(4*pi))-1) < .1 for x in row)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
