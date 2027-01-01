"""M75 step 4, exact cross-check after seeing SM3's report. No other seat's code run."""
from itertools import product, combinations
from collections import Counter, defaultdict
from functools import lru_cache
from math import isqrt, floor, ceil
from match import act, need, compare, move, mul, proj, det, E


def cycles(n,remaining):
    if n==0:
        yield ()
        return
    for a in range(1,remaining-n+2):
        for t in cycles(n-1,remaining-a):
            yield (a,)+t


def first(w):
    return min(w[i:]+w[:i] for i in range(len(w)))


@lru_cache(None)
def stab(point):
    # A fixed point has |c z+d|=1. Recover a,b from the two coordinates.
    x,y=point
    out=set()
    for c in range(isqrt(floor(1/y))+1):
        for d in range(ceil(-c*x-1),floor(-c*x+1)+1):
            if (c*x+d)**2+c*c*y!=1:continue
            for k in (1,-1):
                a=c*x+k*(c*x+d)
                b=c*(x*x-k*y)+d*x-a*x
                if a!=int(a) or b!=int(b):continue
                t=(int(a),int(b),c,d)
                need(det(t)==k and move(t,point)==point,'fix')
                out.add(proj(t))
    return out


@lru_cache(None)
def fx(g,n):
    a,b,c,d=g
    return [(i,j) for i,j in product(range(n),repeat=2)
            if (i or j) and ((a-1)*i+c*j)%n==0 and (b*i+(d-1)*j)%n==0]


def shared(g,h,t,n):
    a,b,c,d=t
    return sum(((a*i+c*j)%n,(b*i+d*j)%n) in fx(h,n) for i,j in fx(g,n))


def run():
    pool=[w for n in (1,3,5) for w in cycles(n,6)
          if w==first(w) and all(w!=w[i:]+w[:i] for i in range(1,n))]
    pairs=unlike=ambiguous=0
    sizes=Counter()
    for u,v in combinations(pool,2):
        if u==first(v[::-1]):continue
        pairs+=1
        g,h=act(u),act(v)
        geo,_=compare(u,v)
        groups=defaultdict(set)
        for t,pq in geo.items():groups[pq].add(t)
        for (p,q),ts in groups.items():
            ref=min(ts)
            need(ts=={proj(mul(k,ref)) for k in stab(p)}==
                 {proj(mul(ref,k)) for k in stab(q)},('orbit',u,v,p,q))
            sizes[len(ts)]+=1
            ambiguous+=any(len({shared(g,h,t,n) for t in ts})>1 for n in (2,3,5))
        unlike+=any(len({shared(g,h,t,n) for t in geo})>1 for n in (2,3,5))
    print('words, pairs, time pairs, placements, varying pairs',len(pool),pairs,
          sum(sizes.values()),sum(i*j for i,j in sizes.items()),unlike)
    print('placements per time pair',sorted(sizes.items()))
    print('time pairs with varying shared counts within the same pair of positions',ambiguous)
    need((len(pool),pairs,unlike,sizes)==(13,77,37,{1:1268,2:72,4:55}),'published totals')
    print('PASS full projective orbits, exact windows and counts')


if __name__=='__main__':
    run()
