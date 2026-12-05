"""Exact linear updates and common-frame controls for the written relation."""
import sys
from itertools import product

I = (1,0,0,1)
L = (1,1,0,1)
R = (1,0,1,1)


def mul(x,y):
    a,b,c,d = x
    e,f,g,h = y
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h


def inv(x):
    a,b,c,d = x
    return d,-b,-c,a


def act(x,v):
    a,b,c,d = x
    i,j = v
    return a*i+b*j,c*i+d*j


def trace(x):
    return x[0]+x[3]


def conj(g,x):
    return mul(mul(g,x),inv(g))


def run():
    omit = "--omit-writer" in sys.argv
    distinct = set()
    for length in range(1,9):
        for word in product((L,R),repeat=length):
            x = I
            for letter in word:
                x = mul(x,letter)
            distinct.add(x)
    cases = 0
    hits = set()
    for x in sorted(distinct):
        t,c = trace(x),x[2]
        for n in range(-10,11):
            shift = (1,n,0,1)
            composed = mul(x,conj(shift,x))
            if trace(composed) != t*t-2-n*n*c*c:
                return 1
            writer = I if omit else inv(shift)
            for scale in (-2,1,3):
                seed = (scale,0)
                written = act(writer,act(x,seed))
                read = act(x,written)
                after = act(L,read)
                if (after[0]-read[0],after[1]-read[1]) != (scale*c*(t-n*c),0):
                    return 1
                if c and t == n*c and read != (-scale,0):
                    return 1
                if x == mul(L,R) and after == read:
                    hits.add(n)
                for frame in (R,(0,-1,1,0)):
                    newx = conj(frame,x)
                    newread = act(newx,act(conj(frame,writer),act(newx,act(frame,seed))))
                    if newread != act(frame,read) or act(conj(frame,L),newread) != act(frame,after):
                        return 1
                cases += 1
    print("DECISIVE: distinct positive matrices tested",len(distinct))
    print("DECISIVE: integer register cases passing displacement and transport",cases)
    print("DECISIVE: LR writer depths returning a fixed record in the tested interval",sorted(hits))
    return int(hits != {3})


if __name__ == "__main__":
    sys.exit(run())
