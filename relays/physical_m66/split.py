"""Use python3 -S split.py. Expect all three blocks. --flat-fiber must fail.
B rank b, P rank p, mixed curvature on B mu. Only the local jets.
"""
import sys
from fractions import Fraction as F
from check import product, add, ricci


def split(b, p, mu, flat):
    q, n = b+p, b+p+3
    g = [[{} for _ in range(n)] for _ in range(n)]
    w = {():1, **{(i,i): -mu if i < 3+b else -1 for i in range(3,n)}}
    for i in range(3):
        g[i][i] = product(w, {():1} if not i else {():1,(0,):2,(0,0):2})
    for i in range(3,n):
        g[i][i] = {():1}
        if not flat:
            for j in range(3,n):
                if i == j:
                    continue
                g[i][i][j,j] = -F(1,3)
                g[i][j][min(i,j),max(i,j)] = F(1,3)
    # Test nonzero connection curvature in a frame with omega=0 at the point.
    for i in (3,3+b):
        g[1][i] = g[i][1] = {(0,i+1): -5}
        g[1][i+1] = g[i+1][1] = {(0,i): 5}
    R = ricci(g,[1]*n)
    diag = [p+b*mu-2]*3+[q-1+3*mu]*b+[q+2]*p
    for i in range(n):
        for j in range(n):
            want = diag[i] if i == j else 0
            if R[i][j] != want:
                raise SystemExit(f"FAIL: split Ricci[{i},{j}] = {R[i][j]}, expected {want}")
    print("b, p, mu, Ricci(T,B,P):",b,p,mu,diag[0],diag[3],diag[-1])


if __name__ == "__main__":
    if sys.argv[1:] not in ([],["--flat-fiber"]):
        raise SystemExit("unexpected arguments")
    for b,p in [(2,6),(3,6)]:
        for mu in (-1,0):
            split(b,p,mu,len(sys.argv)>1)
