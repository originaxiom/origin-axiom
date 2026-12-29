"""Two seats do not agree: may a unitary weight of the moves without the exchange tell a history from its reverse? Main's own: a weight of dimension 8 (a, b, c with a a = b b = c c = (a b)^2 = (b c)^3 = 1), drawn at random."""
import numpy as np, itertools
rng=np.random.default_rng(29)
def U(n): q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))); return q*(np.diag(r)/abs(np.diag(r)))
def weight(mt,ms,m2,kp,km):
    s=np.sqrt(3)/2; B2,C2=np.diag([1,-1]).astype(complex),np.array([[-.5,s],[s,.5]],complex)      # the pair (b, c) of three mirrors; b c has order three
    n=mt+ms+2*m2; b=np.zeros((n,n),complex); c=b.copy(); i=0
    for _ in range(mt): b[i,i]=c[i,i]=1; i+=1
    for _ in range(ms): b[i,i]=c[i,i]=-1; i+=1
    for _ in range(m2): b[i:i+2,i:i+2]=B2; c[i:i+2,i:i+2]=C2; i+=2
    a=np.zeros((n,n),complex)
    for sign,k in ((1,kp),(-1,km)):
        E=np.eye(n)[:,np.isclose(np.diag(b).real,sign)]; m=E.shape[1]; V=U(m); a+=E@V@np.diag([-1]*k+[1]*(m-k))@V.conj().T@E.T
    Q=U(n); return [Q@x@Q.conj().T for x in (a,b,c)]
for shape in ((1,1,3,2,2),(1,1,2,1,2),(2,1,2,2,1),(0,1,3,1,2)):
    a,b,c=weight(*shape); I=np.eye(len(a)); assert max(abs(x-I).max() for x in (a@a,b@b,c@c,a@b@a@b,np.linalg.matrix_power(b@c,3)))<1e-12
    l=c@a; r=b@l@b; tr=lambda w: np.trace(np.linalg.multi_dot([{'l':l,'r':r}[x] for x in w]))
    S=a@b; R=S@np.linalg.inv(l)@S.conj().T
    mir=lambda w:w.translate(str.maketrans('lr','rl')); W=['lllrlrr','llrlrr','llllrlrr','lllrrlrr']
    d=max(abs(tr(w)-tr(w[::-1])) for w in W); m=max(abs(tr(w)-tr(mir(w))) for w in W); k=max(abs(tr(w[::-1])-np.conj(tr(mir(w)))) for w in W)
    print('dimension %d %s: a history from its reverse %.3f, from its mirror %.0e; S l^-1 S^-1 = r to %.0e; count(reverse) = conj count(mirror) to %.0e'%(len(a),shape,d,m,abs(R-r).max(),k))
print("the force's own number less one family's, N = 2 to 10:",[2**(N-1)-(N*N-1) for N in range(2,11)])
for c in (0.5,.6875,.75,1,1.125,1.5,3): f=[c*2**(N-1)-(N*N-1) for N in range(2,13)]; print('  matter counted %.4g times: least at N ='%c,2+int(np.argmin(f)))
