"""1. The counting law on a run repeated k times, k odd: S(X^k at phase k t) = sum over j of S(X at phase t + j/k), for every lift X at the common point; exact, on a grid that avoids the walls.
2. A generation: one copy on three ticks, the ring of three on three ticks, and the same ring on the tick's own space, by B2053's rule and B2056's charges."""
from fractions import Fraction as Q
def sg(x): x%=1; return 0 if x in (0,Q(1,2)) else (1 if x<Q(1,2) else -1)
def S(t,b): return sg(t+b)+sg(t-b)                                    # B2053: X = e(t) U, tr U = 2 cos 2 pi b
n=bad=0
for b in (Q(0),Q(1,8),Q(1,6),Q(1,4),Q(1,3),Q(3,8),Q(1,2)):
    for k in (1,3,5,7,9):
        for i in range(840): t=Q(2*i+1,1680*11); n+=1; bad+=S(k*t,k*b)!=sum(S(t+Q(j,k),b) for j in range(k))
print("the law:",n,"cases,",bad,"broken")
Y={"Q":(1,6),"u":(-4,3),"d":(2,3),"e":(6,1),"L":(-3,2)}               # 6Y, states
for phi in (Q(1,5),Q(9,50),Q(11,50)):
    D={p:S(y*phi,Q(0)) for p,(y,_) in Y.items()}                      # one copy on three ticks: V = e(6Y phi), U = 1 (the other sign turns every hand)
    T={p:sum(S((y*phi+j)/Q(3),Q(1,3)) for j in range(3)) for p,(y,_) in Y.items()}      # the ring on the tick's own space: the cube roots of V, U a third of a turn with U^3 = 1
    print("phi =",phi,"| one copy, three ticks:",D,"| ring, three ticks:",{p:3*v for p,v in D.items()},"| ring, one tick:",T)
    N={p:sum(S(y*phi+Q(j,3),Q(0)) for j in range(3)) for p,(y,_) in Y.items()}; print("   nine ticks, one copy, as main has it:",{p:S(3*y*phi,Q(0)) for p,(y,_) in Y.items()},"= the three copies on three ticks with phases moved by j/3:",N)
