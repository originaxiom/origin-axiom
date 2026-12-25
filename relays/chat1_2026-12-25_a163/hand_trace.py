# own check of the two-line proof: T l T^-1 = l^-1 on V; the second special point has T l in place of T, and spin turns by -1 round l.
# net hand ~ sum over odd m of c_m [ tr V(T)^m + (-1)^m tr V(T l)^m ]; claim: only the part of V where l = -1 counts, with weight 2.
import cmath, random
from math import pi
random.seed(1)
def mm(A,B): return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B))] for i in range(len(A))]
def tr(A): return sum(A[i][i] for i in range(len(A)))
def blk(bs):
    n=sum(len(b) for b in bs); M=[[0]*n for _ in range(n)]; o=0
    for b in bs:
        for i in range(len(b)):
            for j in range(len(b)): M[o+i][o+j]=b[i][j]
        o+=len(b)
    return M
bad=0
for _ in range(400):
    Ts=[];Ls=[];want={1:0,3:0,5:0}
    for _ in range(random.randint(1,4)):
        k=random.choice("+-p")
        if k in "+-":
            t=cmath.exp(2j*pi*random.randint(0,11)/12); s=1 if k=="+" else -1
            Ts.append([[t]]);Ls.append([[s]])
            if s==-1:
                for m in want: want[m]+=2*t**m
        else:
            mu=cmath.exp(1j*random.uniform(.2,3)); x,y=[cmath.exp(1j*random.uniform(0,6)) for _ in "xy"]
            Ts.append([[0,x],[y,0]]);Ls.append([[mu,0],[0,1/mu]])
    T,l=blk(Ts),blk(Ls); Tl=mm(T,l)
    for m in want:
        A,B=T,Tl
        for _ in range(m-1): A,B=mm(A,T),mm(B,Tl)
        bad+=abs(tr(A)-tr(B)-want[m])>1e-9
print("400 random V, odd powers 1, 3, 5: mismatches", bad)
