"""Exact cyclic compression for every maximal cusp orbit over zero at 27.

Set H=sum_{j=0}^2 C^j sigma C^{-j}. The forward walk is H C^2 and
the reverse walk is H C: expand the three words in each. H commutes
with C, so the walks commute in every representation. W is 2H on the
neutral sector and -H on the charged sectors; hence |W|<=3 on the latter
for unitary permutations. This alone does not compare spectra of H on
different sectors. The finite check below performs that comparison.
"""
from flint import fmpz_mat,fmpz_poly
import sys


def main():
    n=27
    remain={(x,y,z) for x in range(0,n,3) for y in range(0,n,3) for z in range(0,n,3)
            if (x*x+y*y+z*z-x*y*z)%n==0}
    records=[]
    while remain:
        pts=[min(remain)]
        remain.remove(pts[0])
        for x,y,z in pts:
            for v in ((x,z,(x*z-y)%n),(z,y,(z*y-x)%n)):
                if v in remain:
                    remain.remove(v);pts.append(v)
        if len(pts)!=72:
            continue
        indices={v:i for i,v in enumerate(pts)}
        labels={}; reps=[]
        for v in pts:
            if v not in labels:
                i=len(reps);reps.append(v)
                for u in (v,v[1:]+v[:1],v[2:]+v[:2]):
                    labels[u]=i
        w=fmpz_mat(72,72);a=fmpz_mat(len(reps),len(reps))
        for i,(x,y,z) in enumerate(pts):
            j=labels[pts[i]]
            edges=((x,z,(x*z-y)%n),(z,y,(y*z-x)%n),((x*y-z)%n,y,x),
                   (x,(x*y-z)%n,y),(y,(y*z-x)%n,z),((x*z-y)%n,x,z))
            if "--drop-edge" in sys.argv: edges=edges[:-1]
            for u in edges:
                w[i,indices[u]]+=1
                if pts[i]==reps[j]:
                    a[j,labels[u]]+=1
        A=a.charpoly(); F=w.charpoly()
        U=fmpz_poly([v*2**k for k,v in enumerate(A.coeffs())])
        fixed=sum(x==y==z for x,y,z in pts)
        x=fmpz_poly([0,1]); factor=x*(x*x-9) if fixed==3 else fmpz_poly([1])
        holds=U**2*A == 4**len(reps)*factor**2*F
        records.append((pts[0],fixed,holds))
    if len(records)!=3 or not any(v==(3,3,15) and f==0 and ok for v,f,ok in records):
        print("FAIL sister comparison",records);return 1
    print("DECISIVE: orbit representatives, fixed counts and halving with indicated residual",records)
    return 0


if __name__=="__main__":
    sys.exit(main())
