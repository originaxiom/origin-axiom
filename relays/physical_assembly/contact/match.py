"""Exact M75 finite controls. Only scalar recovery uses the earlier letter counter."""
from fractions import Fraction as F
from itertools import product
from collections import Counter, defaultdict
from math import isqrt, lcm, floor, ceil
from functools import lru_cache
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from check import I as old_cost

E=(1,0,0,1)
J=(0,1,1,0)
S=(0,-1,1,0)
L=(1,1,0,1)
R=(1,0,1,1)
main_pair=((3,), (1,3,2))


def need(x, reason):
    if not x:
        raise SystemExit(f"FAIL {reason}")


def mul(*args):
    a,b,c,d=E
    for e,f,g,h in args:
        a,b,c,d=a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
    return a,b,c,d


def det(t):
    a,b,c,d=t
    return a*d-b*c


def inv(t):
    a,b,c,d=t
    k=det(t)
    need(abs(k)==1,('det',t))
    return k*d,-k*b,-k*c,k*a


def neg(t):
    return tuple(-i for i in t)


def proj(t):
    return max(t,neg(t))


def conj(t,g):
    return mul(t,g,inv(t))


def act(w):
    return mul(*[(i,1,1,0) for i in w])


def trace(g):
    return g[0]+g[3]


def cut(g,h):
    return ((2*trace(mul(g,h))-trace(g)*trace(h))**2 <
            (trace(g)**2-4*det(g))*(trace(h)**2-4*det(h)))


def row(r,t):
    a,b,c,d=t
    return ((a*r[0]+c*r[1])%3,(b*r[0]+d*r[1])%3)


@lru_cache(None)
def fixed(g):
    return frozenset(r for r in product(range(3),repeat=2) if r!=(0,0) and row(r,g)==r)


def count(g,h,t):
    return sum(row(r,t) in fixed(h) for r in fixed(g))


def lifts(w):
    z=w*2 if len(w)%2 else w
    x=tuple(i%2 for i,b in enumerate(z) for _ in range(b))
    yield x,E
    if not len(w)%2:
        yield tuple(1-a for a in x),J


def edges(w,back=False):
    for x,p in lifts(w):
        if back:
            x=tuple(1-a for a in reversed(x))
            p=mul(p,S)
        frames=[p]
        for bit in x:
            frames.append(mul(frames[-1],(L,R)[bit]))
        M=act(w)
        whole=mul(M,M) if len(w)%2 else M
        need(proj(mul(frames[-1],inv(p)))==proj(inv(whole) if back else whole),'full turn')
        yield x,frames[:-1]


def letters(u,v,mode=''):
    g,h=act(u),act(v)
    for back in (False,True):
        if back and mode=='--forward': continue
        for x,p in edges(u):
            for y,q in edges(v,back):
                n,m=len(x),len(y)
                for i,j in product(range(n),range(m)):
                    if x[i-1]==y[j-1]: continue
                    length=0
                    while x[(i+length)%n]==y[(j+length)%m]:
                        length+=1
                        need(length<lcm(n,m),'no disagreement')
                    a,b=x[i-1],x[(i+length)%n]
                    t=mul(p[i],inv(q[j]))
                    need(cut(g,conj(t,h))==(a!=b),('letter/axis',u,v,i,j,t))
                    if a==b: continue
                    for k in range(1,length+1):
                        z=mul(*(L if x[(i+l)%n]==0 else R for l in range(k)))
                        need(mul(p[i],z,inv(mul(q[j],z)))==t,'slide')
                    yield t,back,length,a


# Points of the upper half-plane as (real part, imaginary part squared).
@lru_cache(None)
def axis(g):
    a,b,c,d=g
    need(c!=0,('vertical',g))
    center=F(a-d,2*c)
    return center, center**2+F(b,c)


def inter(g,h):
    x,r=axis(g)
    z,s=axis(h)
    if x==z: return None
    a=(r-s+z*z-x*x)/(2*(z-x))
    b=r-(a-x)**2
    return (a,b) if b>0 else None


def move(t,z):
    a,b,c,d=t
    x,y=z
    den=(c*x+d)**2+c*c*y
    return (((a*x+b)*(c*x+d)+a*c*y)/den,y/(den*den))


@lru_cache(None)
def window(g):
    # Start near equal heights, with 16 rational bisections. Only the
    # verified endpoints matter for the exhaustive integer bounds.
    x,r=axis(g)
    left=x-ceil(r+1)
    right=x
    for _ in range(16):
        a=(left+right)/2
        y=r-(a-x)**2
        if y<=0 or y<move(g,(a,y))[1]:
            left=a
        else:
            right=a
    y=r-(right-x)**2
    b,z=move(g,(right,y))
    need(b>right and min(y,z)>0 and z==r-(b-x)**2,'window')
    return right,b,min(y,z),r


def inside(g,p):
    a,b,_,_=window(g)
    return a<=p[0]<b


def normalize(g,p):
    w=E
    while not inside(g,p):
        t=g if p[0]<window(g)[0] else inv(g)
        p=move(t,p)
        w=mul(t,w)
    return w,p


def canonical(g,h,t):
    p=inter(g,conj(t,h))
    need(p is not None,('no intersection',g,h,t))
    q=move(inv(t),p)
    a,p=normalize(g,p)
    b,q=normalize(h,q)
    z=proj(mul(a,t,inv(b)))
    need(move(z,q)==p and inter(h,conj(inv(z),g))==q,'canonical')
    return z,(p,q)


def root4(f):
    return isqrt(isqrt(floor(f)))


def bounds(c,x,y,r):
    return range(floor(min(c*x,c*y))-r,ceil(max(c*x,c*y))+r+1)


def matrices(g,h):
    # Integral identifications carrying a point in the h window to the g window.
    l,u,minw,maxw=window(g)
    v,f,minz,maxz=window(h)
    for c in range(root4(1/(minw*minz))+1):
        if c==0:
            for a in (-1,1):
                for b in range(ceil(l-max(a*v,a*f)),floor(u-min(a*v,a*f))+1):
                    yield proj((a,b,0,1))
            continue
        for a in bounds(c,l,u,root4(maxw/minz)+1):
            for d in bounds(-c,v,f,root4(maxz/minw)+1):
                for sign in (-1,1):
                    if (a*d-sign)%c==0:
                        yield proj((a,(a*d-sign)//c,c,d))


def geometric(g,h):
    pairs={}
    for t in matrices(g,h):
        p=inter(g,conj(t,h))
        if p is None or not inside(g,p): continue
        q=move(inv(t),p)
        if inside(h,q):
            need(t not in pairs,'duplicate matrix')
            pairs[t]=(p,q)
    return pairs


def compare(u,v,mode=''):
    g,h=act(u),act(v)
    raw=list(letters(u,v,mode))
    if mode=='--phase':raw=raw[1:]
    lifted=Counter(canonical(g,h,t) for t,_,_,_ in raw)
    geo=geometric(g,h)
    if mode=='--merge':
        geo={t:p for p,t in {p:t for t,p in geo.items()}.items()}
    want=Counter({item:2 for item in geo.items()})
    need(lifted==want,('lift list',u,v,len(raw),len(geo),list((lifted-want).items())[:1],
                        list((want-lifted).items())[:1]))
    need(F(len(raw),4)==old_cost(u,v),('scalar',u,v))
    return geo,raw


def put(label,*args):
    print(label,*args,flush=True)


def probe(mode):
    u,v=main_pair
    g,h=act(u),act(v)
    Q=act((1,))
    hr=conj(inv(Q),h)
    need((count(g,h,E),count(g,hr,E),cut(g,h),cut(g,hr))==(2,0,True,False),'bare rotation')
    carried=E if mode=='--bare' else Q
    need(count(g,hr,carried)==2 and conj(carried,hr)==h,'carried rotation')
    put('bare and carried', g,h,hr,'2 -> 0 -> 2')
    geo,raw=compare(u,v,mode)
    need(any(k==0 for _,_,k,_ in raw) and {a for _,_,k,a in raw if k==0}=={0,1},'empty')
    need({b for _,b,_,_ in raw}=={False,True},'direction')
    counts=Counter(count(g,h,t) for t in geo)
    by_point=defaultdict(list)
    stabilizers=list(matrices(g,g))
    for t,(p,q) in sorted(geo.items()):
        by_point[p,q].append((t,count(g,h,t)))
        need(mul(g,t)!=mul(t,h),'unequal returns')
        for a,b in [(L,R),(S,J),(act((3,)),Q),(neg(E),L)]:
            t1=mul(inv(a),t,b)
            need(count(conj(inv(a),g),conj(inv(b),h),t1)==count(g,h,t),'basis count')
            for r in product(range(3),repeat=2):
                need(row(row(r,a),t1)==row(row(r,t),b),'row covariance')
        need(count(g,h,neg(t))==count(g,h,t),'sign changes count')
        r=(1,1)
        plus,minus=row(r,t),row(r,neg(t))
        square=lambda z:tuple(i*j%3 for i in z for j in z)
        need(minus!=plus and square(minus)==square(plus),'central action')
        if mode=='--sign':need(minus==plus,'central sign invisible on odd rows')
    put('main raw/weight/projective/times/shared',len(raw),old_cost(u,v),len(geo),len(by_point),counts)
    put('raw (back,middle length)',sorted(Counter((b,l) for t,b,l,a in raw).items()))
    put('all normalised matchings (shape pair x,y^2 at each, stabilizer size, matrices with shared rows)')
    for (p,q),items in sorted(by_point.items()):
        stab=[t for t in stabilizers if move(t,p)==p]
        need(len(stab)>=len(items),'stabilizer')
        put(' ',tuple(map(str,p+q)),len(stab),items)
    need({(proj(inv(t)),(q,p)) for t,(p,q) in geo.items()}==set(compare(v,u)[0].items()),'exchange')
    for i in range(len(v)):
        vv=v[i:]+v[:i]
        a=act(v[:i])
        hh=act(vv)
        need(conj(a,hh)==h,'start')
        need({canonical(g,hh,mul(t,a)) for t in geo}==set(compare(u,vv)[0].items()),'rotate')
    for uu,vv in [(v[::-1],u),(u,v[::-1]),(v,u[::-1])]:
        need(len(compare(uu,vv)[0])==len(geo),'read backwards')
    # Reversal of the digit cycle transposes the matrix. S changes inverse
    # to transpose projectively. The single turn changes by det(h).
    hr=act(v[::-1])
    need({canonical(g,hr,mul(t,S)) for t in geo}==set(compare(u,v[::-1])[0].items()),'reversal')
    put('reversed fixed-row counts (transpose)',Counter(count(g,hr,mul(t,S)) for t in geo))
    a=(1,)
    for b in [(2,), (1,2)]:
        base,raw0=compare(a,b)
        need(not fixed(act(a)) and all(count(act(a),act(b),t)==0 for t in base),'absent')
        for i,j in [(2,1),(1,2),(3,1)]:
            many,rows=compare(a*i,b*j)
            reduced=Counter(canonical(act(a),act(b),t) for t in many)
            need(reduced==Counter({pair:i*j for pair in base.items()}),'powers')
    put('basis, exchange, reverse, absent character and traversal controls PASS')
    w=(2,)
    us,_=compare(v,w)
    vs,_=compare(w,u)
    loops={proj(mul(a,b,c)) for a,b,c in product(geo,us,vs)}
    need(loops-{E},'loop')
    t,b,c=next((a,b,c) for a,b,c in product(sorted(geo),sorted(us),sorted(vs))
               if proj(mul(a,b,c))!=E)
    put('loop via (2) in fixed windows',t,b,c,'product',mul(t,b,c))
    # Equal scalar totals with different common stretches. Search in order.
    words=[w for m in range(1,4) for w in product(range(1,4),repeat=m)]
    seen={}
    for x,y in product(words,repeat=2):
        raw2=list(letters(x,y))
        hist=sorted(Counter(k for _,_,k,_ in raw2).items())
        val=len(raw2)
        if val in seen and hist!=seen[val][2]:
            orig=seen[val]
            compare(x,y)
            compare(*orig[:2])
            put('same scalar',F(val,4),'different raw middle lengths',orig,(x,y,hist))
            break
        seen[val]=(x,y,hist)
    else:
        raise SystemExit('FAIL no equal-total control')
    put('PASS','M75 finite controls')


if __name__=='__main__':
    flag=next(iter(sys.argv[1:]),'')
    need(flag in ('','--bare','--forward','--phase','--sign','--merge') and len(sys.argv)<=2,'args')
    probe(flag)
