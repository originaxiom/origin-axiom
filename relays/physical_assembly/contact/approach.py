"""Exact single-contact controls after M149. No neighbouring-point sampling for sector choice."""
from collections import Counter, defaultdict
from itertools import combinations
import sys
from family import first, cycles, shared, stab
from match import (F, E, act, mul, inv, neg, proj, conj, row, trace, det, need,
                   compare, inter, move, main_pair, count)


def sign(a):
    return (a > 0) - (a < 0)


def angle(g,h):
    return sign(trace(g)*trace(h))*(2*trace(mul(g,h))-trace(g)*trace(h))


def side(g,k):
    a,b,c,d=k
    s=sign(trace(g))*sign(g[2]*(d-a)+c*(g[0]-g[3]))
    need(s,('tangent to mirror',g,k))
    return s


def lines(g,h,t):
    def kept(m,r):
        return row(r,m) in (r,tuple(-i%3 for i in r))
    return sum(kept(g,r) and kept(h,row(r,t)) for r in [(0,1),(1,0),(1,1),(1,2)])


def sections(u,v,mode):
    g,h=act(u),act(v)
    geo,_=compare(u,v)
    groups=defaultdict(list)
    for t,pq in geo.items():
        groups[pq].append(t)
    for (p,q),ts in groups.items():
        mirrors=[k for k in stab(p) if det(k)<0]
        scores={}
        same=[]
        opposite=[]
        for t in ts:
            b=conj(t,h)
            scores[t]=angle(g,b)
            need(angle(neg(g),b)==scores[t] and angle(g,inv(b))==-scores[t],'direction')
            need(angle(inv(g),inv(b))==scores[t],'reverse both')
            sig=[side(g,k)*side(b,k) for k in mirrors]
            if all(s>0 for s in sig):same.append(t)
            if all(s<0 for s in sig):opposite.append(t)
            need(all(side(inv(g),k)==-side(g,k) and side(inv(b),k)==-side(b,k)
                     for k in mirrors),'tangent reversal')
        objective={t:(abs(s) if mode=='--unsigned' else s) for t,s in scores.items()}
        if mode=='--turn-one':
            same=opposite
        winners=[t for t in ts if objective[t]==max(objective.values())]
        last=[t for t in ts if scores[t]==min(scores.values())]
        need(len(winners)==1 and winners==same,('sector/max',u,v,p,q,scores))
        need(len(last)==1 and last==opposite,('opposite/min',p))
        need((same==opposite)==(len(ts)==1),'same vs opposite')
        yield ts,same[0],opposite[0]


def old_tests(mode):
    words=[w for m in (1,3,5) for w in cycles(m,6)
           if w==first(w) and all(w!=w[i:]+w[:i] for i in range(1,m))]
    sizes=Counter()
    changes=Counter()
    lines_differ=0
    for u,v in combinations(words,2):
        if first(v[::-1])==u:continue
        g,h=act(u),act(v)
        for ts,a,b in sections(u,v,mode):
            sizes[len(ts)]+=1
            for m in (2,3,5):
                changes[m]+=len({shared(g,h,t,m) for t in ts})>1
            lines_differ+=len({lines(g,h,t) for t in ts})>1
    print('same=max, opposite=min by orbit size',sorted(sizes.items()))
    print('varying fixed rows',sorted(changes.items()),'varying lines mod 3',lines_differ)
    need(sizes=={1:1268,2:72,4:55} and changes=={2:4,3:6,5:0} and lines_differ==16,'totals')
    for u,v in [main_pair,((1,3),(2,3))]:
        g,h=act(u),act(v)
        s=list(sections(u,v,mode))
        ts=[t for tlist,_,_ in s for t in tlist]
        original=Counter(count(g,h,t) for t in ts)
        same=Counter(count(g,h,a) for _,a,_ in s)
        line=Counter(lines(g,h,t) for t in ts)
        print(u,v,'one turn',original,'same side',same,'lines',line)
        if (u,v)==main_pair:
            g2,h2=(g,h) if mode=='--omit-double' else (mul(g,g),mul(h,h))
            doubled=Counter(count(g2,h2,t) for t in ts)
            need(original=={2:6,0:14} and same=={2:6,0:12} and line=={0:4,1:12,2:4},'one')
            need(doubled=={8:20},'double')
            print('squares at the same placements',doubled)
        else:
            need(original=={0:16,2:4},'even')


def f(g,p):
    x,y=p
    return g[2]*(x*x+y)+(g[3]-g[0])*x-g[1]


def split(mode):
    u,v=main_pair
    g,h=act(u),act(v)
    X=act((6,)) if mode!='--no-edit' else h
    p=(F(5,2),F(9,4))
    q=(F(-1,5),F(9,25))
    ts=[(2,-1,1,0),(3,1,1,0)]
    need(len(stab(p))==len(stab(q))==2 and f(h,q)==0,'mirror')
    need([inter(g,conj(t,h)) for t in ts]==[p,p] and
         [move(t,q) for t in ts]==[p,p],'original')
    print('base angle numerators',[angle(g,conj(t,h)) for t in ts])
    last=[None,None]
    power=E
    for j in range(1,9):
        power=mul(power,h)
        B=mul(power,X,power)
        need(f(B,q)!=0,'point never splits')
        need(f(B,q)==(-1)**j*F(3,5),'sandwich')
        need(tuple(a%3 for a in B)==tuple(a%3 for a in h),'mod 3')
        need(B==act(v*j+(6,)+v*j),'word')
        places=[]
        for i,t in enumerate(ts):
            b=conj(t,B)
            point=inter(g,b)
            need(point is not None,'transverse')
            other=move(inv(t),point)
            need(f(g,point)==f(B,other)==0,'membership')
            err=tuple(abs(x-y) for x,y in zip(point+other,p+q))
            need(point!=p and other!=q and (not last[i] or max(err)<max(last[i])),'convergence')
            last[i]=err
            need(stab(point)==stab(other)=={E},'not regular')
            need((count(g,B,t),lines(g,B,t))==(2*i,i+1),'labels')
            places.append(point)
        need(places[0]!=places[1],'same point')
        print('j',j,'separation in x',abs(places[0][0]-places[1][0]),'both regular')
    print('PASS split')


if __name__=='__main__':
    mode=next(iter(sys.argv[1:]),'')
    need(mode in ('','--no-edit','--omit-double','--turn-one','--unsigned') and len(sys.argv)<=2,'argument')
    if mode in ('','--no-edit'):split(mode)
    if mode!='--no-edit':old_tests(mode)
    print('PASS all')
