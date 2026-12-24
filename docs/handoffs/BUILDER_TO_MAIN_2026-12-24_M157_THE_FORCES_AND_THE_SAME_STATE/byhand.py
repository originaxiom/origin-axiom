"""E8 with SO(3) in SU(3), a third of a turn: the fields are the 27 of E6 (the three axes in a ring) and the 78. No code of lie.py: roots and weights from the E6 Cartan matrix, exact."""
from fractions import Fraction as Fr; from collections import Counter; import itertools
E=[(0,2),(2,3),(3,4),(4,5),(1,3)]; A=[[2 if i==j else (-1 if (i,j) in E or (j,i) in E else 0) for j in range(6)] for i in range(6)]
def orbit(w):
    S={w}; T=[w]
    while T:
        v=T.pop()
        for i in range(6):
            u=tuple(a-v[i]*A[i][j] for j,a in enumerate(v))
            if u not in S: S.add(u); T.append(u)
    return S
W27=orbit((1,0,0,0,0,0)); R=orbit(tuple(A[1][j]*0 for j in range(6)) if 0 else (0,1,0,0,0,0)); assert len(W27)==27 and len(R)==72
sg=lambda q:0 if q%1 in (0,Fr(1,2)) else (1 if q%1<Fr(1,2) else -1); b=Fr(1,6)
def hands(y):                                                          # y: the angles of the fundamental coweights; lambda(x) = sum of lambda_i y_i
    f=lambda w:sum(a*c for a,c in zip(w,y)); s27={w:sum(sg(f(w)+Fr(j,3)+e*b) for j in range(3) for e in (1,-1)) for w in W27}; s78={r:sg(f(r)+b)+sg(f(r)-b) for r in R}; return s27,s78
def sums(y,direct=None):
    s27,s78=hands(y); lin=[sum(s*w[i] for w,s in s27.items())+Fr(sum(s*r[i] for r,s in s78.items()),2) for i in range(6)]
    cub=[sum(s*w[i]*w[j]*w[k] for w,s in s27.items())+Fr(sum(s*r[i]*r[j]*r[k] for r,s in s78.items()),2) for i in range(6) for j in range(i,6) for k in range(j,6)]; return Counter(s27.values()),Counter(s78.values()),all(v==0 for v in lin+cub)
# c = exp(x) leaves Spin(10) x U(1): x along the coweight dual to node 0, where the 27 is 16_t + 10_(-2t) + 1_(4t), the roots 16 have 3t
inv=None
import sympy; Ai=sympy.Matrix(A).inv(); cw=[Fr(int(Ai[0,j].p),int(Ai[0,j].q)) for j in range(6)]                       # pairing of weights with the coweight of node 0
print("charges of the 27 under the circle, times 3:",Counter(int(3*sum(a*c for a,c in zip(w,cw))) for w in W27))
for z in (Fr(1,4),Fr(7,24),Fr(1,3),Fr(17,48),Fr(35,96),Fr(3,8),Fr(2,5),Fr(1,2),Fr(5,8),Fr(31,48)):
    y=[z*c for c in cw]; print("3t = %-6s"%z,"S on the 27:",dict(sums(y)[0]),"on the roots:",dict(sums(y)[1]),"anomalies vanish:",sums(y)[2])
