"""The four sides of B2124 as four ways to hold one drum (the builder, row 2489; this program is main's own, and counts no history).
The surface of all shapes, folded up by the moves, is half a triangle: 0 <= x <= 1/2, x^2 + y^2 >= 1. Elements of the first order; the top is held at y = 9, which is sound where nothing hears the opening.
    python3 four_ways_to_hold_a_drum.py"""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
def tones(fixed,nx=60,ny=260,Y=9.0,k=3):
    # half triangle 0<=x<=1/2, x^2+y^2>=1, y<=Y; P1 elements; energy is conformal, mass 1/y^2
    xs=np.linspace(0,.5,nx+1); pts=[]; idx=lambda i,j:i*(ny+1)+j
    for x in xs:
        y0=np.sqrt(1-x*x); pts+= [(x,y0*(Y/y0)**(j/ny)) for j in range(ny+1)]
    P=np.array(pts); T=[]
    for i in range(nx):
        for j in range(ny): a,b,c,d=idx(i,j),idx(i+1,j),idx(i+1,j+1),idx(i,j+1); T+=[(a,b,c),(a,c,d)]
    T=np.array(T); p=P[T]; e1=p[:,1]-p[:,0]; e2=p[:,2]-p[:,0]; A=.5*(e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0]); yc=p[:,:,1]
    g=np.stack([p[:,[1,2,0],1]-p[:,[2,0,1],1], p[:,[2,0,1],0]-p[:,[1,2,0],0]],-1)/(2*A)[:,None,None]
    K=np.einsum('tia,tja,t->tij',g,g,A); w=1/yc.mean(1)**2; M=(np.ones((3,3))+np.eye(3))[None]*(A*w/12)[:,None,None]
    I=np.repeat(T,3,1).ravel(); J=np.tile(T,(1,3)).ravel(); n=len(P)
    K=sp.csr_matrix((K.ravel(),(I,J)),(n,n)); M=sp.csr_matrix((M.ravel(),(I,J)),(n,n))
    out=set(idx(i,ny) for i in range(nx+1))      # top held: sound where no opening
    if 'right' in fixed: out|={idx(0,j) for j in range(ny+1)}
    if 'alike' in fixed: out|={idx(nx,j) for j in range(ny+1)}|{idx(i,0) for i in range(nx+1)}
    if 'arc' in fixed: out|={idx(i,0) for i in range(nx+1)}
    f=np.setdiff1d(np.arange(n),list(out)); v=sl.eigsh(K[f][:,f],k=k,M=M[f][:,f],sigma=0.1,return_eigenvectors=False)
    return np.sqrt(np.sort(v)-.25)
WAYS = (("nought at right angles (an add -, an exchange +)", ("right",)), ("nought where alike (an add -, an exchange -)", ("alike",)), ("nought at both (an add +, an exchange -)", ("right", "alike")),
        ("control, held on a wrong pair: right angles and the arc alone", ("right", "arc")))
if __name__ == "__main__":
    for name, held in WAYS: print("%s: %s" % (name, "  ".join("%.3f" % r for r in tones(held))))
