"""reads the output of states.g (o<order>.txt in the current folder) and gives every orbit its hands. S = the sum of signs of B2053, on the part of the state where l = -1"""
import sys,numpy as np,glob,re,json; from fractions import Fraction as Fr; from collections import Counter
def E(n): return np.exp(2j*np.pi/n)
def mat(s): return np.array(eval(s.replace("^","**"),{"E":E}),complex)
def lift(a,b,a2,b2):
    d=len(a); I=np.eye(d); M=np.vstack([np.kron(I,a.T)-np.kron(a2,I),np.kron(I,b.T)-np.kron(b2,I)]); s,v=np.linalg.svd(M)[1:]; assert s[-1]<1e-8 and (d==1 or s[-2]>1e-6),s[-2:]; X=v[-1].conj().reshape(d,d); return X/abs(np.linalg.det(X))**(1/d)
def phases(X,l):
    w,V=np.linalg.eig(l); k=abs(w+1)<1e-7; Q=np.linalg.svd(V[:,k])[0][:,:k.sum()]; Y=Q.conj().T@X@Q; assert abs(X@Q-Q@Y).max()<1e-7; p=np.angle(np.linalg.eigvals(Y))/(2*np.pi); return p
def S(p):                                                              # share of the circle with S != 0, the largest |S|, the mean of S^2
    r=np.round((p-p[0])%1*55440)/55440%1; e=np.unique(np.concatenate([(-r)%1,(.5-r)%1])); e=np.r_[e,e[0]+1]; m=(e[1:]+e[:-1])/2; L=np.diff(e); v=np.sign(np.round(np.sin(2*np.pi*(m[:,None]+r)),9)).sum(1); return float(L[abs(v)>.5].sum()),int(abs(v).max()),float((L*v*v).sum()),float(abs(np.exp(2j*np.pi*p).sum()))
def orbits(f):
    out=[]; cur=None; ms=[]
    for x in open(f):
        t=x.split()
        if not t: continue
        if t[0]=="O": cur=dict(N=int(t[1]),id=int(t[2]),d=int(t[3]),w=int(t[4]),size=int(t[5]),ol=int(t[6]),H=int(t[7]) if len(t)>7 else 0,odd=[]); out.append(cur); base=[]
        elif t[0]=="X": cur["odd"].append([int(t[1])]); 
        elif t[0]=="M":
            m=mat(t[1]); 
            if not cur["odd"]: base.append(m)
            else: cur["odd"][-1].append(m)
            if cur["odd"] and len(cur["odd"][-1])==3:
                n,a2,b2=cur["odd"][-1]; a,b=base; l=a@b@np.linalg.inv(a)@np.linalg.inv(b); sh=S(phases(lift(a,b,a2,b2),l)); cur["odd"][-1]=(n,)+sh
    return out
if __name__=="__main__":
    A=[o for f in sorted(glob.glob("states/o*.txt"),key=lambda f:int(f.split("/o")[1][:-4])) for o in orbits(f) if True]
    W=[o for o in A if o["w"]]; R=[o for o in W if o["odd"]]; wave=[o for o in R if any(x[1]>1e-9 for x in o["odd"])]
    print("orbits",len(A),"with W",len(W),"with a turning run back",len(R),"with waves",len(wave),"silent",len(R)-len(wave))
    print("one state, W not 0:",[(o["N"],o["id"],o["d"],o["w"]) for o in W if o["size"]==1])
    print("dims with W:",Counter((o["d"],o["w"]) for o in W)); print("sizes, dim 2:",sorted((o["size"],o["N"],o["id"]) for o in W if o["d"]==2))
    print("shares seen by dim:",{d:sorted({round(x[1],4) for o in R if o["d"]==d for x in o["odd"]}) for d in sorted({o["d"] for o in R})}); print("largest |S|:",Counter(max(x[2] for x in o["odd"]) for o in R))
    print("silent:",[(o["N"],o["id"],o["d"],o["w"],o["size"]) for o in R if o not in wave]); print("W but no turning run back:",[(o["N"],o["id"],o["d"],o["w"],o["size"]) for o in W if not o["odd"]][:60])
