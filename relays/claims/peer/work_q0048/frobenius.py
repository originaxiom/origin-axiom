"""Exact orbit census in F5[s]/(s²-3); refine by Frobenius and mark swap."""
import sys
from itertools import product


def main():
    field=range(25)
    add=[[((a%5+b%5)%5)+5*((a//5+b//5)%5) for b in field] for a in field]
    neg=[(-a)%5+5*((-(a//5))%5) for a in field]
    mul=[[((a%5*(b%5)+3*(a//5)*(b//5))%5)+5*((a%5*(b//5)+b%5*(a//5))%5)
          for b in field] for a in field]
    def minus(a,b): return add[a][neg[b]]
    def level(v):
        x,y,z=v
        return minus(add[add[mul[x][x]][mul[y][y]]][mul[z][z]],mul[mul[x][y]][z])
    remaining=set(product(field,repeat=3))
    sizes=[]
    while remaining:
        seed=min(remaining)
        queue=[seed]
        remaining.remove(seed)
        for x,y,z in queue:
            for v in ((x,z,minus(mul[x][z],y)),(z,y,minus(mul[y][z],x))):
                if v in remaining:
                    remaining.remove(v)
                    queue.append(v)
        orbit=set(queue)
        if any((y,x,z) not in orbit or level((x,y,z))!=level(seed) for x,y,z in orbit):
            print("FAIL swap stability or level");return 1
        if level(seed)==0:
            def fr(a): return a%5+5*((-(a//5))%5)
            f=lambda v: tuple(map(fr,v))
            if {f(v) for v in orbit}!=orbit:
                print("FAIL Frobenius exchanged cusp orbits");return 1
            if "--pointwise" in sys.argv and any(f(v)!=v for v in orbit):
                print("FAIL setwise does not imply pointwise Frobenius");return 1
            sizes.append((len(orbit),sum(f(v)==v for v in orbit),
                          sum(f(v)==(v[1],v[0],v[2]) for v in orbit)))
    if sorted(n for n,_,_ in sizes)!=[1,40,60,600]:
        print("FAIL cusp census");return 1
    print("DECISIVE: cusp orbit size, Frobenius fixes, swap-Frobenius fixes",sorted(sizes))
    return 0


if __name__=="__main__":
    sys.exit(main())
