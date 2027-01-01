"""Follow-up checks on the two identifications in FIRST. Python 3. Standard library."""
from match import (main_pair, E, S, J, L, R, act, compare, trace, conj, mul, inv, neg, proj,
                   inter, normalize, canonical, count, need, F, Counter, product)
import sys


def basis_check(left,right,n):
    """Enumerate all solutions of A T=T, T B=T separately for independent generators."""
    def mm(a,b):
        return tuple(sum(a[i*n+l]*b[l*n+j] for l in range(n))%3
                     for i,j in product(range(n),repeat=2))
    return [t for t in product(range(3),repeat=n*n)
            if all(mm(a,t)==t for a in left) and all(mm(t,b)==t for b in right)]


def sq(t):
    a,b,c,d=t
    return (a*a,a*b,b*b,2*a*c,a*d+b*c,2*b*d,c*c,c*d,d*d)


def allchecks():
    u,v=main_pair
    g,h=act(u),act(v)
    geo,raw=compare(u,v)
    z=((F(5,2),F(9,4)),(F(-1,5),F(9,25)))
    t0,t1=sorted(t for t,val in geo.items() if val==z)
    k=mul(t1,inv(t0))
    j=mul(inv(t0),t1)
    need((k,j)==((-1,5,0,1),(1,0,-1,-1)),'stabilizers')
    need(mul(k,k)==mul(j,j)==E and mul(k,t1)==mul(t1,j)==t0,'orbit')
    for t,n,c in [(t0,-32,0),(t1,40,2)]:
        val=2*trace(mul(g,conj(t,h)))-trace(g)*trace(h)
        need((val,count(g,h,t))==(n,c),'coarse witness')
        print('same times',t,'n',n,'shared',c)
    all2=list(product(range(3),repeat=4))
    mod=lambda t:tuple(i%3 for i in t)
    need(all(mod(mul(neg(E),t,neg(E)))==t for t in all2),'simultaneous')
    need(basis_check([neg(E)],[],2)==[(0,0,0,0)],'odd')
    need(len(basis_check([k],[j],2))==3,'reflection only')
    central=[t for t in all2 if all(mod(mul(a,t))==mod(mul(t,a)) for a in [L,R])]
    need(central==[(i,0,0,i) for i in range(3)],'commutant')
    even=basis_check([sq(k),sq(neg(E))],[sq(j),sq(neg(E))],3)
    need(len(even)==81,'even')
    need(all(mul(k,t)!=t for t in [t0,t1]),'point ambiguity')
    print('F3 independent signs: 1 odd solution; joint signs: 81; independent reflections alone: 3')
    print('F3 point stabilizers: 81 solutions on symmetric squares; L,R commutant',central)
    # Undo the orientation but keep the transported return, including its sign.
    hrev=act(v[::-1])
    actual=conj(S,inv(h))
    need(actual==neg(hrev),'transpose convention')
    if '--drop-minus' in sys.argv:
        actual=hrev
    orig=Counter()
    reverse=Counter()
    for t in geo:
        a=count(g,h,t)
        need(count(g,inv(h),t)==a,'inverse rows')
        need(count(g,actual,mul(t,S))==a,'reversed rows with lift')
        orig[a]+=1
        reverse[count(g,hrev,mul(t,S))]+=1
    print('original and transported inverse',orig,'positive reversed digits',reverse)
    signed=Counter()
    at_empty=Counter()
    for t,back,length,previous in raw:
        p=inter(g,conj(t,h))
        a,_=normalize(g,p)
        b,_=normalize(h,inter(h,conj(inv(t),g)))
        w=mul(a,t,inv(b))
        signed[proj(w),back,w==proj(w)]+=1
        if not length:at_empty[back,previous]+=1
        need(count(g,h,t)==count(g,h,w),'window move')
        need(count(g,h,t)==count(h,g,inv(t)),'exchange')
        for i in range(len(v)):
            q=act(v[:i])
            need(count(g,act(v[i:]+v[:i]),mul(t,q))==count(g,h,t),'relocation')
    need(len(at_empty)==4,'both empty branches')
    for w in geo:
        a,b,c,d=[signed[w,rev,plus] for rev,plus in product([False,True],repeat=2)]
        need((a,b,c,d) in [(2,0,0,0),(0,2,0,0),(0,0,1,1)],('raw lifts',w,a,b,c,d))
    print('empty (reverse,preceding left)',at_empty)
    print('raw lifts agree forward and oppose backward after relocation')
    t=(0,1,-1,0)
    b=(0,1,-1,-1)
    c=(1,-5,0,-1)
    need(t in geo and b in compare(v,(2,))[0] and c in compare((2,),u)[0],'loop edges')
    a,d,f=L,J,S
    loop=mul(t,b,c)
    need(mul(inv(a),t,d,inv(d),b,f,inv(f),c,a)==conj(inv(a),loop),'loop basis')
    need(mul(inv(c),inv(b),inv(t))==inv(loop) and proj(loop)!=E,'reverse loop')
    print('PASS loop',loop)


if __name__=='__main__':
    need(sys.argv[1:] in ([],['--drop-minus']),'arguments')
    allchecks()
