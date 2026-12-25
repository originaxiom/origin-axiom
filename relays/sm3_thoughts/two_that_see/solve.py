exec(open('wave.py').read())
# equivariance on the domain's walls: x on wall of p_j, g_j^-1 x also on the boundary. sign s_T for the twisted side
hand=int(sys.argv[3]) if len(sys.argv)>3 else 1   # +1: plain coefficients, -1 with sign of orientation
ls=[(l,m) for l,m in lm if (l%2==0)==(hand==1)]     # T=-1 at the centre: f(-x)=hand*f(x) up to linear
rng=np.random.default_rng(0); n=rng.normal(size=(7*len(ls),3)); n/=np.linalg.norm(n,axis=1)[:,None]
r,fc=rad(n); r=r*(1+.2*rng.random(len(r))); X=np.hstack([np.cosh(r)[:,None],np.sinh(r)[:,None]*n])
col={tuple(np.round(g[:,0],5)):g for g in els}
used=sorted(set(fc)); GJ={j:next(g for g in els if np.allclose(g[:,0],P[j],atol=1e-5)) for j in used}
Y=np.array([inv(GJ[j])@x for j,x in zip(fc,X)]); sg=np.array([np.sign(np.linalg.det(GJ[j])) for j in fc])
if hand==1: sg=np.ones(len(sg))
print('largest radius used',np.arccosh(max(X[:,0].max(),Y[:,0].max())).round(3))
A=basis(X,ls)-sg[:,None]*basis(Y,ls); C=np.zeros((len(X),4*len(used)))
for i,j in enumerate(fc): C[i,4*used.index(j):4*used.index(j)+4]=X[i]
Q,_=np.linalg.qr(C); A=A-Q@(Q.T@A)
ni=rng.normal(size=(5*len(ls),3)); ni/=np.linalg.norm(ni,axis=1)[:,None]; ri=rad(ni)[0]*rng.random(len(ni))**(1/3)
Bm=basis(np.hstack([np.cosh(ri)[:,None],np.sinh(ri)[:,None]*ni]),ls)
A/=np.sqrt(len(A)); Bm/=np.sqrt(len(Bm)); St=np.vstack([A,Bm]); u,s,vt=np.linalg.svd(St,full_matrices=False); r_=(s>1e-11*s[0]).sum()
u=u[:,:r_]; ua,sa,va=np.linalg.svd(u[:len(A)],full_matrices=False)
print("hand",hand,"unknowns",len(ls),"kept",r_,"faces",len(used),"mismatch of the best functions",np.array2string(sa[-5:],precision=2))
if sa[-2]/sa[-3]>.1: sys.exit("no two waves here")
c=vt[:r_].T@((va[-2:].T)/s[:r_,None])
# h = second differences of the degree-one extension, on tangent frame
rn=int(os.environ.get('RN',14)); gx,gw=np.polynomial.legendre.leggauss(rn)
sel=slice(None); RR=(gx+1)/2*rd[:,None]; wr=gw/2*rd[:,None]*np.sinh(RR)**2*W[:,None]
Nn=np.repeat(N[:,None],rn,1).reshape(-1,3); RR=RR.ravel(); wr=wr.ravel()
Xq=np.hstack([np.cosh(RR)[:,None],np.sinh(RR)[:,None]*Nn])
def dens(X,c):
    e=1e-3; n=X[:,1:]/np.linalg.norm(X[:,1:],axis=1)[:,None]; sh_=np.linalg.norm(X[:,1:],axis=1)
    E1=np.hstack([sh_[:,None],X[:,:1]*n]); t=np.where(abs(n[:,2:])<.9,np.array([[0,0,1.]]),np.array([[1.,0,0]])); a=np.cross(n,t); a/=np.linalg.norm(a,axis=1)[:,None]; b=np.cross(n,a)
    z=np.zeros((len(X),1)); E=[E1,np.hstack([z,a]),np.hstack([z,b])]
    F=lambda Z: basis(Z,ls)@c
    f0=F(X); H=np.empty((len(X),3,3,c.shape[1]))
    for i in range(3): H[:,i,i]=(F(X+e*E[i])+F(X-e*E[i])-2*f0)/e**2
    for i in range(3):
        for j in range(i): H[:,i,j]=H[:,j,i]=(F(X+e*(E[i]+E[j]))+F(X-e*(E[i]+E[j]))-F(X+e*(E[i]-E[j]))-F(X-e*(E[i]-E[j])))/(4*e*e)
    return H
sub=np.nonzero(Xq[:,3]>0)[0]; Xs=Xq[sub]; w=wr[sub]
H=dens(Xs,c); print("trace / size",np.abs(np.trace(H,axis1=1,axis2=2)).max()/np.abs(H).max())
w=w/w.sum(); M2=np.einsum('n,nija,nijb->ab',w,H,H); Lc=np.linalg.inv(np.linalg.cholesky(M2)); H=np.einsum('ab,nijb->nija',Lc,H)
g=np.einsum('nija,nijb->nab',H,H); rho=np.trace(g,axis1=1,axis2=2)
print("both waves together: V int rho^2/(int rho)^2 =",(w@rho**2/(w@rho)**2).round(5),"rho min,max / mean",(rho.min()/2).round(3),(rho.max()/2).round(3))
q=[(w@((np.cos(t)**2*g[:,0,0]+np.sin(t)**2*g[:,1,1]+2*np.sin(t)*np.cos(t)*g[:,0,1])**2)).round(5) for t in np.linspace(0,np.pi,9)]
print("one wave, by the angle one picks:",q)
np.savez(nm+"_H%d_%d.npz"%(hand,Lmax),H=H,w=w,X=Xs)
