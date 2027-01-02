"""Two different visits within the same cyclic history. M75, no third participant."""
import sys
from fractions import Fraction as F
from math import gcd
from match import act, main_pair, S, J, L, inv, mul, proj, move, conj, inter, trace, need
from visits import visits

g,h=main_pair
d=(1,1,2)
G,H=act(g),act(h)
R=mul(H,H)
P,Q=(F(5,2),F(9,4)),(F(-1,5),F(9,25))
T=((2,-1,1,0),(3,1,1,0))


def word(w):
    return ''.join('LR'[i%2]*n for i,n in enumerate(2*w))


def read(s,start,count):
    return ''.join(s[i%len(s)] for i in range(start,start+count))


def signature(m,z):
    x,y2=z
    a,b,c,e=m
    return c*(x*x+y2)+(e-a)*x-b


def certificates(w,mode):
    x,y=word(g),word(w)
    back=y if mode=='--forward' else y[::-1].translate(str.maketrans('LR','RL'))
    n=sum(w)
    need((read(x,1,3),read(back,-1,3))==('LLR','RLL'),'first certificate')
    need((read(x,0,5),read(y,n-3,5))==('LLLRR','RLLRL'),'second certificate')
    # Edge frames at the central triangle in the two readings.
    need(proj(mul(L,L,inv(S)))==proj(T[0]),'reverse edge')
    need(proj(mul(L,L,inv(mul(J,inv(L)))))==proj(T[1]),'forward edge')


def marked(w):
    a=act(w)
    n=sum(w)
    charts={n-1:mul(a,J,inv(L)),2*n-1:mul(a,a,inv(S))}
    own=[v for v in visits(w) if v.step in charts and proj(v.chart)==proj(charts[v.step])]
    need(len(own)==2 and own[0].height2==own[1].height2,'two lifts')
    height=own[0].height2
    places=[inter(G,conj(t,a)) for t in T]
    need(all(places),'transverse intersections')
    return height,places


def check(mode):
    old=None
    for j in range(3,33):
        u,v=h*j+d+h*j,h*(j+2)+d+h*(j-2)
        a,b=act(u),act(v)
        n,k=sum(u),6*(j-2)
        need(v==u[-6:]+u[:-6] and word(v)==word(u)[-12:]+word(u)[:-12],'rotation')
        need(gcd(u.count(2),u.count(3))==1 and len(u)%2==1,'primitive odd')
        need(read(word(u),-k,2*k)==read(word(v),-k,2*k),'identical local turns')
        need(b==conj(R,a) and trace(a)==trace(b) and
             all((x-y)%3==0 for x,y in zip(a,b)),'return data')
        certificates(u,mode)
        certificates(v,mode)
        first,z=marked(u)
        second,w=marked(v)
        kept=Q if mode=='--no-transport' else move(R,Q)
        need(signature(a,Q)==0 and signature(b,kept)==0,'carried mark')
        need(signature(b,Q)==(-1)**j*F(31536,5),'second visit residual')
        need(first==P[1] and z==[P,P],'first visit')
        if mode=='--merge':
            second=first
        need(second!=first and w[0]!=w[1] and P not in w,'separate visits')
        diff=w[0][0]-P[0]
        need(diff*(w[1][0]-P[0])>0 and (old is None or diff*old<0),'sides')
        old=diff
        if j in (3,4,32):
            print('j',j,'one pass',n,'matching turns each side',k,
                  'exact heights?',first==P[1],second==P[1],'x side',1 if diff>0 else -1,flush=True)
    print('PASS j=3..32, seam distinction, transported mark and both finite crossings')


if __name__=='__main__':
    need(sys.argv[1:] in ([],['--forward'],['--merge'],['--no-transport']),'argument')
    check(sys.argv[1] if len(sys.argv)>1 else None)
