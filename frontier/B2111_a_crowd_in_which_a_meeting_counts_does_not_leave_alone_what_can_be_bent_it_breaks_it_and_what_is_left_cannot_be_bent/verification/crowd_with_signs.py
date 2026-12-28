"""Main's own check of agy's claim (row 2483, wall 2): all simple rings on the surface with one hole; each weighs e^-l; a pair counts how often it meets, times
q = 1: one; q > 1: the mean of a character over the q x q phases that rings can carry, by what they go round (the two read either way): 1 if alike, else -1/(q^2-1).
Traces from matrices along the Farey tree; sums done by classes modulo q and not pair by pair. Shape: the right-angled line, from x = y on out to the open end; and across it."""
import numpy as np
from math import acosh, sqrt, cos, sin, pi
def rings(x, y, z, T):
    out = {}; st = [((1,0),(0,1),x,y,z),((0,1),(-1,0),y,x,x*y-z)]
    for (a,t) in (((1,0),x),((0,1),y)): out[a]=t
    while st:
        a,b,ta,tb,tc = st.pop(); c=(a[0]+b[0],a[1]+b[1])
        if tc>T: continue
        out[c]=tc; st += [(a,c,ta,tc,ta*tc-tb),(c,b,tc,tb,tc*tb-ta)]
    return out
def energy(x,y,z,T=1500):
    R=rings(x,y,z,T); v=np.array(list(R)); t=np.array(list(R.values())); w=np.exp(-2*np.arccosh(t/2)); D=abs(np.outer(v[:,0],v[:,1])-np.outer(v[:,1],v[:,0])); W=np.outer(w,w)*D; o=[W.sum()]
    for q in (2,3,4,5):
        same=lambda s: ((v[:,None,:]-s*v[None,:,:])%q==0).all(2); k=lambda M: np.where(M,1.,-1./(q*q-1)); o.append((W*(k(same(1))+k(same(-1)))/2).sum())
    return np.array(o),len(R)
def shape(al,s=0.):
    x=2/cos(al); y=sqrt(s*s+4/sin(al)**2); return x,y,x*y/2+s*sqrt(x*x-4)/2
if __name__=='__main__':
    print('three alike (3,3,3):',np.round(energy(3,3,3)[0],5))
    for d in (45,38,31,24.6,18,14.5,10,7,5): e,n=energy(*shape(d*pi/180),T=1500); print('right angles, %4.1f degrees (shortest ring %.2f): q=1..5 '%(d,2*acosh(1/cos(d*pi/180))),np.round(e,5),n)
    for q,d in ((2,14.5),(3,24.6)):
        e=[energy(*shape(d*pi/180,s))[0][q-1] for s in (-.6,-.3,0,.3,.6)]; print('q =',q,'across the line at its lowest:',np.round(e,7))
