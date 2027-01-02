"""The fixed M75 marked mirror in a family of opponent words. Exact arithmetic."""
import sys
from itertools import product
from fractions import Fraction as F
from match import act, mul, conj, inter, need, main_pair

G=act(main_pair[0])
P=(F(5,2),F(9,4))
T0,T1=(2,-1,1,0),(3,1,1,0)
FORM=(5,1,1,2)


def digits(labels):
    return tuple(d for t in labels for d in (1,t,2))


def transpose(m):
    a,b,c,d=m
    return a,c,b,d


def recover(ds,mode):
    x,y=(2,1) if mode=='--seed' else (1,1)
    for t in ds:
        x,y=t*x+y,x
    out=[]
    while (x,y)!=(1,1):
        need(x>y>0,'invalid row')
        t=(x-1)//y
        out.append(t)
        x,y=y,x-t*y
    return tuple(reversed(out))


def aligned(m):
    return tuple(inter(G,conj(t,m))==P for t in (T0,T1))


def score(labels,mode):
    ds=digits(labels)
    m=act(ds)
    answer=labels==labels[::-1]
    if mode=='--unordered':
        answer=sorted(labels)==sorted(labels[::-1])
    if mode=='--rotate':
        answer=any(labels[i:]+labels[:i]==labels[::-1] for i in range(len(labels)))
    need(recover(ds,mode)==ds,('row',labels))
    f=(1,0,0,1) if mode=='--transpose' else FORM
    need(mul(transpose(m),f)==mul(f,act(digits(labels[::-1]))),('adjoint',labels))
    fm=mul(f,m)
    need((fm==transpose(fm))==answer,('bilinear',labels))
    need(aligned(m)==(answer,answer),('geometry',labels))
    return answer


def check(mode):
    outer=[(x,z) for x,z in product(range(1,13),repeat=2)
           if all(aligned(act((x,t,z)))==(True,True) for t in (1,3))]
    need(outer==[(1,2)],('outer',outer))
    for n in range(1,9):
        hits=sum(score(w,mode) for w in product((1,2,3),repeat=n))
        need(hits==3**((n+1)//2),('count',n))
        print('blocks',n,'strings',3**n,'passes',hits,flush=True)
    for n in range(1,8):
        words=list(product((1,3),repeat=n))
        for u,v in product(words,repeat=2):
            m=act(digits(u+(2,)+v[::-1]))
            need(aligned(m)==(u==v,u==v),('prefix',u,v))
        print('identity table',len(words),'by',len(words),flush=True)
    print('PASS marked axes, reversal, row recovery, outer pair and distinct continuations')


if __name__=='__main__':
    need(sys.argv[1:] in ([],['--seed'],['--unordered'],['--rotate'],['--transpose']),'argument')
    check(sys.argv[1] if len(sys.argv)>1 else None)
