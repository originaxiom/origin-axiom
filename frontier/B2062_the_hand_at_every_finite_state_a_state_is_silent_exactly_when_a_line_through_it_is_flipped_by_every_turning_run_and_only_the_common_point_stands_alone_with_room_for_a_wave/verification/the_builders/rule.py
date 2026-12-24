"""checks on the whole list: silent iff tr X = 0 on W for every turning run; and the two halves: an involution J on W, kept by the even runs' group and reversed by the turning ones"""
import read,numpy as np,glob; from math import gcd
def J2(n):
    r=n*n; p=2; m=n
    while m>1:
        if m%p==0:
            r=r*(p*p-1)//(p*p)
            while m%p==0: m//=p
        p+=1
    return r
bad=0; tot=0; sil=[]
for f in glob.glob("states/o*.txt"):
    for o in read.orbits(f):
        if not o["odd"]: continue
        t=[x[4] for x in o["odd"]]; quiet=all(x[1]<1e-9 for x in o["odd"]); tot+=1; bad+=quiet!=(max(t)<1e-7); n2=sum(x[0]*a*a for x,a in zip(o["odd"],t))/sum(x[0] for x in o["odd"]); o["m"]=round(n2,6); sil.append(o)
print("orbits",tot,"rule broken on",bad); print("mean of |tr X|^2:",sorted({o["m"] for o in sil})); 
T={}
for o in sil:
    if o["d"]==2:
        c=[n for n in range(1,60) if J2(n)==o["size"]]; T[(o["size"],o["N"])]=(o["m"],o["N"],c,"silent" if o["m"]==0 else "waves %.4f"%(sum(x[0]*x[1] for x in o["odd"])/sum(x[0] for x in o["odd"])))
for k in sorted(T): print(k,T[k])
print("odd w with a turning run:",[o["N"] for o in sil if o["w"]%2])
print("dim>2, silent / waves:",sum(o["d"]>2 and o["m"]==0 for o in sil),sum(o["d"]>2 and o["m"]>0 for o in sil))
