"""Two M75 encounter marks in a single continuous lift. All coordinates (x,y^2)."""
import sys
from fractions import Fraction as F
from match import act, main_pair, conj, inv, inter, move, need, trace, det, J
from approach import angle
from relative import G, H, P, Q, T, D, K, cosh2


def normalized(v):
    for x in v:
        if x:
            return tuple(F(y)/x for y in v)
    return None


def join(z,w):
    # Homogeneous coefficients of c*(x^2+y^2) + d*x + e = 0.
    x,h = z
    t,k = w
    a,b = x*x+h,t*t+k
    return normalized((x-t,b-a,a*t-b*x))


def recover(z,w,mirror):
    return join(z,move(mirror,w))


def locus(a):
    return normalized((a[2],a[3]-a[0],-a[1]))


def sine2(a,b):
    s = (trace(a)**2-4*det(a))*(trace(b)**2-4*det(b))
    return 1-F(angle(a,b)**2,s)


def ratio(z,w,passage):
    a,b = cosh2(z,passage)-1,cosh2(w,passage)-1
    return b/a if a else None


def check(fault):
    for j in range(1,33):
        b = act(main_pair[1]*j+(6,)+main_pair[1]*j)
        images = [conj(t,b) for t in T]
        z = [inter(G,a) for a in images]
        q = [move(inv(t),p) for t,p in zip(T,z)]
        for marks,k,own,other in (
                (z,K,G,images),
                (q,D,b,[conj(inv(t),G) for t in T]),
                ([move(J,p) for p in z],conj(J,K),conj(J,G),[conj(J,a) for a in images])):
            u,v = marks
            need(join(u,v)==locus(own),'plain join')
            candidates = {recover(u,v,k),recover(v,u,k)}
            if fault=='--plain':
                candidates = {join(u,v)}
            need(len(candidates)==2 and candidates==set(map(locus,other))
                 and locus(own) not in candidates,'unfolded partner')
        a0,a1 = (sine2(G,c) for c in images)
        target = a1/a0 if fault=='--invert' else a0/a1
        need(ratio(*z,P)==ratio(*q,inter(b,D))==target>1,'angle ratio')
    print('PASS two directions and chart change, j=1..32, exact angle ratios',flush=True)
    limit = [sine2(G,conj(t,H)) for t in T]
    need(limit[0]/limit[1]==F(25,9),'incident angles')
    for p,k in ((P,K),(Q,D)):
        result = F(25,9) if fault=='--fill' else ratio(p,p,p)
        need(result is None and recover(p,p,k) is None,'coincident marks')
    print('PASS angle ratio squared 25/9, both reconstructions undefined at coincidence')


if __name__=='__main__':
    need(sys.argv[1:] in ([],['--plain'],['--invert'],['--fill']),'argument')
    check(sys.argv[1] if len(sys.argv)>1 else None)
