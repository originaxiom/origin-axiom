"""Checks of the trace formula and of the axis list.
usage: python3 weights_check.py CASE FOLDER L
 n = 0 : functions.  n = 1 : co-closed one-forms.  n = 2 : transverse traceless symmetric tensors.
 Tr_n(t) = identity + sum over g of  chi(g) len(axis(g) meet D)/(2(cosh l - cos th)) (4 pi t)^(-1/2) exp(-l^2/4t) w_n,
 w_0 = 1, w_n = 2 cos(n th);  spectral parameter nu, Gaussian exp(-t nu^2)."""
import sys, numpy as np
case=int(sys.argv[1]); fold=sys.argv[2]; L=float(sys.argv[3])
f=open('weights_check_%d_out.txt'%case,'w')
def log(*a): print(*a); print(*a,file=f)
g=np.load('geom_%d.npz'%case); V=float(g['vol'])
r=np.fromfile('%s/rec_%d.bin'%(fold,case)).reshape(-1,4); r=r[r[:,0]<=L]
l,th,ax,b=r.T; b=b.astype(int)
sg={'1':np.ones(len(l)),'a':1-2.*(b&1),'b':1-2.*((b>>1)&1),'ab':1-2.*((b^(b>>1))&1)}
o=np.argsort(l,kind='stable'); 
log('case',case,'L',L,'records',len(l))
log('classes: length, angle, sum of axis pieces / length, bits')
i=0;n=0;L0=l[o];T0=np.abs(th[o])
T0=np.where(T0>np.pi,2*np.pi-T0,T0)
while n<14:
    j=np.nonzero((np.abs(L0[:4000]-L0[i])<1e-7))[0]
    for t in np.unique(T0[j].round(6)):
        for c in range(4):
            m=j[(np.abs(T0[j]-t)<2e-6)&(b[o][j]==c)]
            if len(m): log('%.8f %.6f %.8f %d'%(L0[i],t,ax[o][m].sum()/L0[i],c)); n+=1
    i=j.max()+1
D=2*(np.cosh(l)-np.cos(th))
def geo(n,t,s):
    w=1 if n==0 else 2*np.cos(n*th)
    return (s*ax/D*w*np.exp(-l*l/(4*t))).sum()/np.sqrt(4*np.pi*t)
def ident(n,t):
    # int (nu^2+n^2) exp(-t nu^2) = sqrt(pi/t)(1/(2t)+n^2)
    return V/(4*np.pi**2)*(1 if n==0 else 2)*np.sqrt(np.pi/t)*(1/(2*t)+n*n)
log('traces with exp(-t D^2) shift: n=0 with exp(-t(1+nu^2)), n=1,2 with exp(-t nu^2)')
for name in sg:
    for t in (0.5,1.,1.5,2.,2.5,3.):
        log('sign %2s t %.2f  functions %.5f  one-forms(n=1) %.5f  n=2 %.5f'%(name,t,np.exp(-t)*(ident(0,t)+geo(0,t,sg[name])),ident(1,t)+geo(1,t,sg[name]),ident(2,t)+geo(2,t,sg[name])))
