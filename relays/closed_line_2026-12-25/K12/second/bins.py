"""usage: python3 bins.py CASE FOLDER L
Puts the geodesic measure on a fine grid in l (two-point linear deposit, second order in the step):
 B[c,n,i] = sum over g with sign bits c of len(axis meet D)/(2(cosh l - cos th)) w_n,  w_0=1, w_n=2 cos n th."""
import sys,numpy as np
case=int(sys.argv[1]); fold=sys.argv[2]; L=float(sys.argv[3]); h=5e-4
N=int(round(L/h))+2; B=np.zeros((4,3,N)); f='%s/rec_%d.bin'%(fold,case)
mm=np.memmap(f,mode='r',dtype=float).reshape(-1,4); cnt=0; short=np.inf
for i in range(0,len(mm),4000000):
    r=np.array(mm[i:i+4000000]); r=r[r[:,0]<=L]; cnt+=len(r); short=min(short,r[:,0].min())
    x=r[:,0]/h; k=x.astype(int); u=x-k; c=r[:,3].astype(int); base=r[:,2]/(2*(np.cosh(r[:,0])-np.cos(r[:,1])))
    for n in range(3):
        w=base*(1 if n==0 else 2*np.cos(n*r[:,1]))
        for q in range(4):
            m=c==q
            B[q,n]+=np.bincount(k[m],w[m]*(1-u[m]),N)[:N]+np.bincount(k[m]+1,w[m]*u[m],N)[:N]
np.savez_compressed('bins_%d.npz'%case,B=B,h=h,L=L)
with open('bins_%d_out.txt'%case,'w') as o:
    for z in ('case %d L %g records %d shortest %.8f'%(case,L,cnt,short),
      'equidistribution: mass of B[c,0] on the last unit of length, four sign classes: '+' '.join('%.2f'%x for x in B[:,0][:,-2002:].sum(1)),
      'expected (e^L - e^(L-1))/4 = %.2f'%((np.exp(L)-np.exp(L-1))/4)):
        print(z); print(z,file=o)
