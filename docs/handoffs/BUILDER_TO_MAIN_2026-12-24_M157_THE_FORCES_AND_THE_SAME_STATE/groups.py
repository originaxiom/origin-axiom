"""E8, the third of a turn: for each face of E6's alcove (which roots of E6 stay gauged), is there a c on it for which the 27 stands whole and the roots are silent?"""
import itertools,numpy as np,byhand as B; from scipy.optimize import milp,LinearConstraint,Bounds
th=max(B.R,key=lambda r:sum(float(a*c) for a,c in zip(r,[sum(B.sympy.Matrix(B.A).inv()[i,j] for j in range(6)) for i in range(6)]))); simple=[tuple(B.A[i]) for i in range(6)]; W=sorted(B.W27); R=[r for r in B.R if r>tuple(-a for a in r)]
def face(J,sign):
    n=len(W)+3*len(R)+len(R); N=6+len(W)+4*len(R)+1; A=[];lo=[];hi=[]           # y | integers of 3 mu | three interval switches per root | integers of roots | room
    def row(d,a,b): v=np.zeros(N); [v.__setitem__(k,v[k]+c) for k,c in d]; A.append(v); lo.append(a); hi.append(b)
    for i in range(7):
        r=simple[i] if i<6 else tuple(-a for a in th); d=[(k,float(r[k])) for k in range(6)]; c0=0 if i<6 else 1
        if i in J: row(d,-c0,-c0)
        else: row(d+[(N-1,-1.)],-c0,np.inf)
    for i,w in enumerate(W):
        d=[(k,3.*w[k]) for k in range(6)]+[(6+i,-1.)]; a,b=(0,.5) if sign>0 else (.5,1); row(d+[(N-1,-1.)],a,np.inf); row(d+[(N-1,1.)],-np.inf,b)
    iv=[(-1/6,1/6),(1/3,2/3)]; o=6+len(W)
    for i,r in enumerate(R):
        s=[o+4*i,o+4*i+1]; row([(k,1.) for k in s],1,1); d=[(k,float(r[k])) for k in range(6)]+[(o+4*i+3,-1.)]; row(d+[(s[q],-iv[q][0]) for q in (0,1)]+[(N-1,-1.)],0,np.inf); row(d+[(s[q],-iv[q][1]) for q in (0,1)]+[(N-1,1.)],-np.inf,0)
    lb=np.full(N,-20.); ub=np.full(N,20.); integ=np.ones(N); integ[:6]=0; integ[-1]=0; lb[-1]=0; ub[-1]=.1
    for i in range(len(R)): lb[o+4*i:o+4*i+3]=0; ub[o+4*i:o+4*i+3]=1
    c=np.zeros(N); c[-1]=-1; Z=milp(c,constraints=LinearConstraint(np.array(A),lo,hi),bounds=Bounds(lb,ub),integrality=integ,options=dict(time_limit=60)); return None if Z.x is None else (Z.x[-1],Z.x[:6])
E=set(B.E)|{(b,a) for a,b in B.E}; adj=lambda i,j:(i,j) in E if 6 not in (i,j) else {i,j}=={1,6}
def typ(J):
    J=set(J); out=[]
    while J:
        c={J.pop()}; T=list(c)
        while T:
            i=T.pop()
            for j in list(J):
                if adj(i,j): J.discard(j); c.add(j); T.append(j)
        deg=max((sum(adj(i,j) for j in c) for i in c)); out.append(("D%d"%len(c) if deg==3 and len(c)<6 else ("E6" if deg==3 else "A%d"%len(c))))
    return "+".join(sorted(out)) or "circles only"
if __name__=="__main__":
    from multiprocessing import Pool
    res={}; ok=[]
    for m in range(6,-1,-1):
        for J in itertools.combinations(range(7),m):
            if any(set(J)<=set(K) for K in ok): continue
            z=face(J,1)
            if z and z[0]>1e-6: ok.append(J); print("largest: roots",typ(J),"nodes",J,"circles",6-len(J),"room %.4f"%z[0],"y",np.round(z[1],4).tolist(),flush=True)
        print("  faces with",m,"walls done",flush=True)
        if m==2: break
