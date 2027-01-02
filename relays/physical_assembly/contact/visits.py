"""Single-word mirror visits on the original M75 doubled traversals."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from typing import NamedTuple
import sys


class Visit(NamedTuple):
    step: int
    chart: tuple
    height2: F
    scaled_slope: F
    direction: int


def require(test, why):
    if not test:
        raise SystemExit('FAIL '+str(why))


def times(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)


def undo(x):
    a,b,c,d=x
    require(a*d-b*c==1,'not an oriented chart')
    return (d,-b,-c,a)


def visits(word):
    """No target height, partner, chosen point, old windows or placements."""
    require(len(word)%2==1 and all(n>0 for n in word),'odd positive lists only')
    turns=((1,1,0,1),(1,0,1,1))
    cycle=(0,1,-1,1)
    prefix=(1,0,0,1)
    frames=[]
    for k,n in enumerate(word*2):
        for _ in range(n):
            frames.append(prefix)
            prefix=times(prefix,turns[k%2])
    result=[]
    for step,frame in enumerate(frames):
        for _ in range(3):
            a,b,c,d=times(times(undo(frame),prefix),frame)
            require(c!=0 and a+d>2,'nonhyperbolic or vertical')
            h=F(2*b+a-d,2*c)-F(1,4)
            if h>F(3,4):
                result.append(Visit(step,frame,h,F(a-d-c,2*c),1 if c>0 else -1))
            frame=times(frame,cycle)
    return result


def join(left,right,mode):
    for u in left:
        for v in right:
            if u.height2!=v.height2 and mode!='--ignore-height':
                continue
            if u.scaled_slope==v.scaled_slope:
                continue
            direction=u.direction*v.direction
            yield u,v,(-direction if mode=='--flip' else direction)


def check(mode):
    g,h=(3,),(1,3,2)
    x=visits(g)
    ys=[visits(h[i:]+h[:i]) for i in range(len(h))]
    for w,events in ((g,x),(h,ys[0])):
        print(w,'visits (step,height^2,scaled_slope,direction)',flush=True)
        for v in events:
            print(v.step,str(v.height2),str(v.scaled_slope),v.direction,flush=True)
    for w,events in [(g,x)]+[(h,y) for y in ys]:
        n=sum(w)
        require(Counter((v.step,v.height2,v.scaled_slope,v.direction) for v in events)==
                Counter(((v.step+n)%(2*n),v.height2,-v.scaled_slope,-v.direction) for v in events),
                'half pass exchange')
    if mode=='--one-pass':
        x=[u for u in x if u.step<sum(g)]
    outputs=[list(join(x,y,mode)) for y in ys]

    # Only here consult the earlier M75 comparison and one-turn windows.
    from match import (act,conj,geometric,mul,inv,move,normalize,proj,trace)
    G,H=act(g),act(h)
    grouped=defaultdict(list)
    for t,pair in geometric(G,H).items():
        grouped[pair].append(t)
    expected=Counter()
    for pair,ts in grouped.items():
        if len(ts)==1:
            continue
        require(len(ts)==2,'different stabilizer')
        for t in ts:
            b=conj(t,H)
            sense=1 if G[2]*trace(G)*b[2]*trace(b)>0 else -1
            expected[pair,t,sense]=2
    require(sum(expected.values())==8,'old mirror count')
    for k,out in enumerate(outputs):
        r=act(h[:k])
        found=Counter()
        for u,v,direction in out:
            place=(F(1,2),u.height2)
            other=(F(1,2),v.height2)
            lframe,rframe=u.chart,mul(r,v.chart)
            l,p=normalize(G,move(lframe,place))
            m,q=normalize(H,move(rframe,other))
            t=proj(mul(l,lframe,inv(mul(m,rframe))))
            found[(p,q),t,direction]+=1
            if u.height2==v.height2:
                # Tangents are proportional to direction * (y, y dy/dx).
                a,b=u.scaled_slope,v.scaled_slope
                d=1 if mode=='--unscaled' else u.height2
                dot=direction*(d+a*b)
                image=conj(t,H)
                n=2*trace(mul(G,image))-trace(G)*trace(image)
                require(dot*n>0 and 1924*dot**2==n*n*(d+a*a)*(d+b*b),
                        ('angle',k,u.step,v.step,n))
        print('rotation',k,'events',len(out),'height^2',sorted({str(u.height2) for u,_,_ in out}),
              'direction counts',sorted(Counter(d for _,_,d in out).items()),flush=True)
        require(found==expected,('mirror list',k,(found-expected).most_common(1),
                                 (expected-found).most_common(1)))
        require({u.height2 for u,_,_ in out}=={F(9,4)},'height target')
    print('PASS signed angles against one-turn traces')
    print('PASS independent inputs, all raw mirror multiplicities, directions and placements')


if __name__=='__main__':
    require(sys.argv[1:] in ([],['--one-pass'],['--flip'],['--ignore-height'],['--unscaled']),'argument')
    check(sys.argv[1] if len(sys.argv)>1 else None)
