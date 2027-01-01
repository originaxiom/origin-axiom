"""M75, same family as APPROACH section 3. Coordinates are (x,y^2)."""
import sys
from fractions import Fraction as F
from match import act, main_pair, conj, inv, inter, mul, trace, move, need, neg, E
from approach import lines, sign

G,H = map(act,main_pair)
X = act((6,))
P,Q = (F(5,2),F(9,4)), (F(-1,5),F(9,25))
T = ((2,-1,1,0),(3,1,1,0))
K = mul(T[1],inv(T[0]))
D = conj(inv(T[0]),K)


def order(a,z,w):
    """Own directed axis, encounter and own local wall passage only."""
    return sign(trace(a)*a[2]*(z[0]-w[0]))


def cosh2(z,w):
    x,h = z
    t,k = w
    return ((x-t)**2+h+k)**2/(4*h*k)


def wall(a,z,k):
    """sinh^2(distance to mirror), sign of derivative for forward motion."""
    x,h = z
    b,c,d = k[1:]
    f = c*(x*x+h)+(d-k[0])*x-b
    # derivative of f along the unscaled tangent, divided by 2y
    v = a[2]*(d-k[0])+c*(a[0]-a[3])
    r = a[0]-a[3]-2*a[2]*x
    return f*f/(4*h),sign(trace(a)*f*(2*h*v-f*r))


def check(fault):
    need(K==(-1,5,0,1) and D==(1,0,-1,-1),'mirrors')
    need(move(K,P)==P and inter(H,D)==Q,'passages')
    for t in T:
        need(inter(G,conj(t,H))==P and move(t,Q)==P,'limit points')
        need(conj(t,D)==K,'same wall')
    for a,z,k in ((G,P,K),(H,Q,D)):
        need(order(a,z,z)==0 and wall(a,z,k)==(0,0),'no strict order at limit')
    seen = set()
    prev,u,power = 0,1,E
    for j in range(1,33):
        power = mul(power,H)
        n,e = u*trace(mul(power,X)),(-1)**j
        prev,u = u,12*u+prev
        b = act(main_pair[1]*j+(6,)+main_pair[1]*j)
        w = inter(b,D)
        need(w and w[0]==F(-4*n-e,20*n+8*e),'own passage')
        ga,hb,radii,pairs = [],[],[],[]
        for i,t in enumerate(T):
            z = inter(G,conj(t,b))
            q = move(inv(t),z)
            need(inter(b,conj(inv(t),G))==q,'right point')
            delta = z[0]-P[0]
            need(delta==F(-3*e,2*((10*n+7*e,6*n-3*e)[i])),'offset')
            left,right = order(G,z,P),order(b,q,w)
            pairs.append((left,right))
            seen.add((left,right))
            r,l = wall(G,z,K)
            s,h = wall(b,q,D)
            need((l,h)==(left,right) and 0<r==s,'unsigned distance check')
            need(wall(neg(b),q,neg(D))==(s,h),'change of representatives')
            need(order(inv(G),z,P)==-left and order(inv(b),q,w)==-right,'reversal')
            need(order(conj(D,b),move(D,q),w)==right,'independent reflection')
            comparison = left*(-right if fault=='--reverse-one' else right)
            need(comparison==2*i-1 and lines(G,b,t)==(3+comparison)//2,'relative sign')
            ga.append(cosh2(z,P))
            hb.append(cosh2(q,w))
            radii.append(r)
        need(pairs==[(-e,e),(-e,-e)],'parity')
        if fault=='--swap':
            hb.reverse()
        need(1<ga[0]<ga[1] and 1<hb[0]<hb[1] and 0<radii[0]<radii[1],'joint rank')
        if j<=2 or j==32:
            print('j',j,'T0, T1',pairs,'nearer on both T0',flush=True)
    need(len(seen)==4,'four sign pairs')
    print('PASS j=1..32, exact, all four pairs, zero order at coincidence')


if __name__=='__main__':
    need(sys.argv[1:] in ([],['--reverse-one'],['--swap']),'argument')
    check(sys.argv[1] if len(sys.argv)>1 else None)
