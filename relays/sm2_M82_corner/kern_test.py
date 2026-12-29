"""The kernels on exact waves (a few plane waves), by quadrature. python3 kern_test.py"""
from kern import *; from ground import step,dstep,bend,S5,frames,sphere
rng=np.random.default_rng(1); N=sphere(7)[[1,3,4]]; C=np.array([1.,-.7,.4])[:,None]
rt=np.linspace(1e-3,5,4000)
cg,wg=np.polynomial.legendre.leggauss(30); ph=2*np.pi*np.arange(60)/60; rg,wr=np.polynomial.legendre.leggauss(80)
def test(t):
    rmax=min(5.,12*np.sqrt(t)); r=rmax*(rg+1)/2; w=rmax*wr/2; F1,F2=F(1,r,t),F(2,r,t); T1,T2=F(1,rt,t),F(2,rt,t); d1=np.array([np.interp(r,rt,np.gradient(u,rt,edge_order=2)) for u in T1]); d2=np.array([np.interp(r,rt,np.gradient(u,rt,edge_order=2)) for u in T2]); K,PK=straight(F1,F2,r,d1,d2)
    fr=[];ww=[];ir=[]
    for c,a in zip(cg,wg):
        for p in ph:
            s=np.sqrt(1-c*c); z=np.array([s*np.cos(p),s*np.sin(p),c]); x=np.array([c*np.cos(p),c*np.sin(p),-s]); y=np.cross(z,x); R=np.eye(4); R[1:,1:]=np.stack([x,y,z],1); fr.append(R); ww.append(a*2*np.pi/60)
    fr=np.array(fr); ww=np.array(ww); X=np.array([[np.cosh(.4),np.sinh(.4)*.6,0,np.sinh(.4)*.8]]); F0=frames(X)[0]; Fx=F0@fr
    from ground import field
    def st(kind,FF): return field(step,FF,N,C)[:,:,0]@WS if kind=="f" else np.einsum("np,pab,bai->ni",field({"df":dstep,"b":bend}[kind],FF,N,C)[:,:,0],S5,WSS)
    out={}
    for key,A,B_,M in (("f f",'f','f',K),("b b",'b','b',K),("df df",'df','df',K),("df PK f",'df','f',PK),("f PK df",'f','df',PK)):
        a=st(A,Fx); tot=0
        for i in range(len(r)):
            bz=np.eye(4); bz[0,0]=bz[3,3]=np.cosh(r[i]); bz[0,3]=bz[3,0]=np.sinh(r[i]); b=st(B_,Fx@bz); tot+=w[i]*np.sinh(r[i])**2*np.einsum("n,ni,ij,nj->",ww,a.conj(),M[i],b)
        out[key]=tot/(np.einsum("n,ni,ni->",ww,a.conj(),a).real/(4*np.pi))
    return out
for t in (.05,.2):
    o=test(t); print(t,{k:np.round(v,5) for k,v in o.items()}); print("   should be f %.5f b %.5f df %.5f ; P: %.5f, %.5f"%(np.exp(-2*t),np.exp(-3*t),np.exp(-6*t),np.exp(-2*t),-3*np.exp(-6*t)))
