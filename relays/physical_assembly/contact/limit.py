"""Exact local order-of-limits control at a mirror, following approach.py."""
import sys
from fractions import Fraction as F
from match import act, main_pair, mul, conj, inter, inv, move, axis, need

G,H=map(act,main_pair)
T0,T1=(2,-1,1,0), (3,1,1,0)
K=mul(T1,inv(T0))
m=F(5,2)


def point(g,x):
    center,r=axis(g)
    h=r-(x-center)**2
    need(h>0,'outside axis')
    return x,h


def signs(B,flip=False):
    C=conj(T0,B)
    need(C[2]<0 and G[2]>0,'axis orientation')
    x=inter(G,C)[0]
    offset=x-m
    out=[]
    for t in ([abs(offset)*r for r in (F(1,2),1,2)] if offset else [F(1,100)]):
        a=point(G,x-t)
        b=point(C,x-t if flip else x+t)
        other=move(T1,move(inv(T0),b))
        need(other==move(K,b) and b[1]==other[1],'reflection')
        d=(a[0]-b[0])**2-(a[0]-other[0])**2
        out.append((d>0)-(d<0))
    return offset,out


if __name__=='__main__':
    need(sys.argv[1:] in ([],['--depart']),'args')
    old=None
    for j in range(1,9):
        B=act(main_pair[1]*j+(6,)+main_pair[1]*j)
        delta,order=signs(B,bool(sys.argv[1:]))
        print('j',j,'delta',delta,'order',order,flush=True)
        need((delta==F(3,1286) if j==1 else delta*old<0 and abs(delta)<abs(old)),'offset')
        need(order==[-1,0,1],'three regions')
        old=delta
    need(signs(H)==(0,[1]),'unperturbed mirror')
    print('PASS local comparison')
