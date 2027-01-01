"""M75 only. Score the original two histories and the cyclic changes of origin."""
import sys
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import lcm
from match import (act, main_pair, move, inv, inter, proj, conj, need, mul, det,
                   edges, window, geometric, canonical)

U,V = main_pair
G,H = act(U),act(V)
P,Q = (F(5,2),F(9,4)),(F(-1,5),F(9,25))
T0,T1 = (2,-1,1,0),(3,1,1,0)


def address(g,z):
    """Read the lift position in this history's own chart, no other path."""
    lo,hi,_,_ = window(g)
    sheet = 1
    while z[0]<lo or z[0]>=hi:
        z = move(g if z[0]<lo else inv(g),z)
        sheet = -sheet
    return z,sheet


def starts(v):
    # Keep the indices dropped by letters(). j belongs to the chosen reading.
    for back in (False,True):
        (x,p), = edges(U)
        (y,q), = edges(v,back)
        n,m = len(x),len(y)
        for i,j in product(range(n),range(m)):
            if x[i-1]==y[j-1]:
                continue
            for k in range(lcm(n,m)):
                a,b = x[(i+k)%n],y[(j+k)%m]
                if a!=b:
                    if a!=x[i-1]:
                        yield (back,i,j),mul(p[i],inv(q[j]))
                    break


def check(fault):
    choices = defaultdict(dict)
    for t,pair in geometric(G,H).items():
        need(det(t) not in choices[pair],'not a simple stabilizer')
        choices[pair][det(t)] = t
    need(choices[P,Q]=={1:T0,-1:T1},'known mirror pair')
    for k in range(len(V)):
        v = V[k:]+V[:k]
        r = act(V[:k])
        h = act(v)
        need(conj(r,h)==H,'changed chart')
        found = {}
        labels = defaultdict(Counter)
        for key,t in starts(v):
            need(det(t)==1,'orientation of raw comparison')
            z = inter(G,conj(t,h))
            w = move(inv(t),z)
            p,left = address(G,z)
            q,right = address(H,move(r,w))
            if fault!='--prefix':
                right *= det(r)
            if fault=='--erase':
                right = 1
            if fault=='--flip':
                left *= -1
            predicted = choices[p,q].get(left*right)
            actual,pair = canonical(G,H,mul(t,inv(r)))
            need(pair==(p,q) and predicted==actual,('placement',k,key))
            found[key] = (actual,left,right)
            labels[pair][left,right] += 1
        need(len(found)==40 and set(labels)==set(choices),'full old list')
        for (back,i,j),(actual,left,right) in found.items():
            other = back,(i+sum(U))%(2*sum(U)),(j+sum(v))%(2*sum(v))
            need(found.get(other)==(actual,-left,-right),'half period')
        for pair,options in choices.items():
            expected = Counter((a,b) for a,b in product((-1,1),repeat=2) if a*b in options)
            need(labels[pair]==expected,'labels per position')
        print('rotation',k,'raw',len(found),'signs at p,q',sorted(labels[P,Q].items()),flush=True)
    print('PASS placements, start pairs, simultaneous half-period and chart changes')


if __name__=='__main__':
    need(sys.argv[1:] in ([],['--prefix'],['--erase'],['--flip']),'argument')
    check(sys.argv[1] if len(sys.argv)>1 else None)
