"""M68. Exact rational one-exchange controls. No spectrum of a physical vacuum."""
from fractions import Fraction as F
from itertools import combinations, product
import sys


def require(ok, label):
    if not ok:
        raise SystemExit("FAIL: " + label)


def act(s, a, b):
    # E_ab on exterior square or dual defining representation or trivial.
    if len(s) == 1 and s[0] == a:
        return (b,), -1
    if len(s) == 2 and b in s:
        t = tuple(a if j == b else j for j in s)
        if t[0] != t[1]:
            return tuple(sorted(t)), 1 if t[0] < t[1] else -1
    return (), 0


def exchange(z, flip):
    basis = list(combinations(range(5),2)) + [(i,) for i in range(5)] + [()]
    charge = {2: 2, 1: -1, 0: 0}
    M = {}
    for p, q in product(basis,repeat=2):
        v = (p,q)
        M[v] = {v:F(charge[len(p)]*charge[len(q)],5)}
        for a,b in product(range(5), repeat=2):
            r,x = act(p,a,b)
            s,y = act(q,b,a)
            if x*y:
                w = F(1) if (a<3)==(b<3) else (-z if flip else z)
                M[v][r,s] = M[v].get((r,s),0)-w*x*y
    require(all(M[u].get(v,0)==e for v,row in M.items() for u,e in row.items()),"symmetry")
    return M


def bound(M, keys, limit):
    # Rational PSD elimination on limit I - M, optional zero pivots.
    A = {v: {u:-x for u,x in M[v].items() if x} for v in keys}
    for v in keys:
        A[v][v] = A[v].get(v,0)+limit
        require(all(u in A for u in A[v]),"invariant subspace")
    for v in keys:
        row = A.pop(v)
        d = row.pop(v)
        require(d>=0 and (d or not any(row.values())),"spectral upper bound")
        for u,x in row.items():
            A[u].pop(v,None)
            if x:
                for w,y in row.items():
                    A[u][w] = A[u].get(w,0)-x*y/d


def check(z,flip):
    M = exchange(z,flip)
    D,T,other = [],[],[]
    for p,q in M:
        if len(set(p+q)) == 4:
            (D if sum(x<3 for x in p+q)==3 else T).append((p,q))
        else:
            other.append((p,q))
    require((len(D),len(T),len(other))==(12,18,226),"block sizes")
    bound(M,other,F(13,5)+z)
    for block in (D,T):
        vec={}
        for p,q in block:
            a=p+q
            sign=(-1)**sum(x>y for i,x in enumerate(a) for y in a[i+1:])
            # ratio ue/QQ = 4z/(1+sqrt(1+8z^2))
            vec[p,q] = sign*(1 if block is D or sum(x<3 for x in p)==1 else 4*z/(1+root))
        lam = F(14,5)+2*z if block is D else F(9,5)+root
        for v in block:
            require(sum(c*vec[u] for u,c in M[v].items() if c)==lam*vec[v],"pair eigenvector")
        bound(M,block,lam)


mode = sys.argv[1:]
require(mode in ([],["--flip"],["--density-only"],["--full-rank"]), "arguments")
# Rational points on r^2 - 8 z^2 = 1 via r=1+h z.
for h in [0,F(1,2),1,F(3,2),2]:
    z = F(2*h,8-h*h)
    root = 1+h*z
    require(root*root==1+8*z*z and 0<=z<=1,"parametrization")
    check(z,mode==["--flip"])
print("Five exact 256-state tests including both endpoints agree")
# Unit-normalized Q=(1,i)/sqrt(2), u=conjugate Q. Gaussian integer numerator.
norm = F(1+1,2)
self_dot = F(1-1,2)
require(norm==1 and (self_dot!=0 if mode==["--density-only"] else self_dot==0),"density alone implies strict exchange")
print("Equal clouds, zero transpose contraction")
# Map X -> X + diag(2,1) X diag(2,1). Its exact matrix units.
entries = [1+a*b for a,b in product((2,1),repeat=2)]
require(entries==[5,3,3,2],"matrix operator")
require(entries.count(max(entries))==1 and mode!=["--full-rank"],"positive map must have full rank maximizer")
print("Simple top eigenspace is spanned by the rank-one matrix E11")
