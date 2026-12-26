"""usage: python3 table.py CASE ; traces and S_j(t) for two cutoffs."""
import sys
from lib import *
case=int(sys.argv[1]); f=open('table_%d_out.txt'%case,'w')
def log(*a): print(*a); print(*a,file=f)
A=Space(case); C=Space(case,A.L-0.5)
log('case',case,'cutoffs',A.L,C.L)
log('traces Tr_n(t) of exp(-t nu^2) (n=0 with exp(-t(1+nu^2))); second number: change when the cutoff goes down by 0.5')
for sg in ('1','ab','a','b'):
    for t in (0.2,0.4,0.6,0.8,1.0,1.5,2.0,2.5,3.0,3.5):
        r=[]
        for n in (0,1,2):
            x=A.trace(sg,n,t)*np.exp(-t*(n==0)); y=C.trace(sg,n,t)*np.exp(-t*(n==0)); r+=[x,x-y]
        log('%2s t=%.2f '%(sg,t)+'  '.join('n=%d %.6f (%.0e)'%(n,r[2*n],r[2*n+1]) for n in range(3)))
log('S_j(t)')
for j in ('1/2','3/2'):
    for sg in ('ab','a','b'):
        log('j=%s sign %2s '%(j,sg)+' '.join('S(%.1f)=%.6f'%(t,A.S(j,sg,t)) for t in (0.1,0.2,0.4,0.6,0.8,1.0,1.5,2.0,2.5)))
