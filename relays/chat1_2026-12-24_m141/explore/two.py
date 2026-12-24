import numpy as np, math
from scipy.optimize import minimize_scalar, brentq
import sys; sys.argv=['x']
src=open('explore.py').read().split('for g in (0.0')[0]; exec(src)
def G2(g):
    b=(-9,)
    for d in ((0,1),(0,2),(1,2)):
        D=np.diag([w**q for q in d])
        def f(a):
            c,s=math.cos(a),math.sin(a); e=np.array([[c,s],[s,-c]],complex); return -np.linalg.eigvalsh(H(e,D,g))[-1]
        for a0 in np.linspace(0,math.pi,9)[:-1]:
            r=minimize_scalar(f,bounds=(a0,a0+math.pi/8),method='bounded',options=dict(xatol=1e-13))
            if -r.fun>b[0]+1e-13: b=(-r.fun,d,r.x)
    return b
gs=brentq(lambda g:G2(g)[0]-2*math.cos(th)-2*g,.15,.24,xtol=1e-14); print('g*',gs,G2(gs),2*math.cos(th)+2*gs)
for g in (0,.05,.1,.2,gs): print(g,G2(g))
