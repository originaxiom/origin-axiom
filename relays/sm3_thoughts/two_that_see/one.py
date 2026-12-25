import sys; from coh import *
nm=sys.argv[1]; bits=tuple(1 if c=="F" else 0 for c in nm)
R=Run(bits); rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 1); v,eps=start(R,rng); cur,w=close(R,v,eps,2*np.pi); vol=abs(R.vol(w))
if cur<2*np.pi-1e-9 or vol<.05: print(nm,"no volume",round(cur/2/np.pi,3),round(vol,3)); sys.exit()
M,Mi=R.mats(w); U,e=R.U(w,eps); G={1:O31(M[1]),2:O31(M[2]),3:O31(U,True)}
a,b=h1(G,R.h,1,1),h1(G,R.h,1,-1)
np.savez(nm+".npz",a=G[1],b=G[2],T=G[3],vol=vol)
print(nm,"turn",R.turn,"vol",round(vol,5),"h1 +",a[0],"-",b[0],"res %.0e"%a[1],np.array2string(a[2][:6],precision=1),flush=True)
