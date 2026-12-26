"""usage: python3 axes.py CASE L OUTDIR ; compiles axes.c, runs it, checks the count of elements in balls."""
import sys,subprocess,os,time
import numpy as np
from geom import lorentz
case=int(sys.argv[1]); L=float(sys.argv[2]); out=sys.argv[3]; os.makedirs(out,exist_ok=True)
g=np.load('geom_%d.npz'%case); F=g['F']; R=float(g['R'])+1e-6; V=float(g['vol'])
t=os.path.join(out,'in_%d.txt'%case)
with open(t,'w') as f:
    print(len(F),file=f)
    for k in range(len(F)):
        A=F[k]; X=lorentz(A); W=X[:,0]; LI=lorentz(np.linalg.inv(A))
        row=[x for z in A.ravel() for x in (z.real,z.imag)]
        print(*['%.17g'%x for x in row],int(g['bits'][k]),int(g['inv'][k]),*['%.17g'%x for x in g['planes'][k]],*['%.17g'%x for x in W],*['%.17g'%x for x in LI.ravel()],file=f)
exe=os.path.join(out,'axes'); subprocess.check_call(['gcc','-O3','-march=native','-ffast-math','-o',exe,'axes.c','-lm'])
t0=time.time(); o=subprocess.run([exe,t,str(L),repr(R),os.path.join(out,'rec_%d.bin'%case)],capture_output=True,text=True,check=True).stdout
with open('axes_%d_out.txt'%case,'w') as f:
    lines=o.strip().split('\n'); 
    def log(*a): print(*a); print(*a,file=f)
    log('case',case,'L',L,lines[0]); dmax=np.arccosh(np.cosh(R)**2*np.cosh(L)+np.sinh(R)**2)
    log('radius | elements found | ball volume / volume')
    for l in lines[1:]:
        d,n=l.split(); d=float(d)
        if d<=dmax and d==int(d): log(d,n,'%.1f'%(np.pi*(np.sinh(2*d)-2*d)/V))
print('seconds',time.time()-t0)
