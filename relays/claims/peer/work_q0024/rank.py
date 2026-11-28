"""Test what the base-line ratios actually imply for local dimension.

Use logarithms to base 2. The four independent coordinates ud, uu, d, z
stand for the two up log ratios and the two down log ratios (12,23).
Let w be the bare lepton 23 log ratio; set its bare 12 equal to d.
Then D/c² = bare down12/bare lepton12 = 1 exactly for every w.
The observed lepton pair is (d-2t,w+t), where t=log_2(c). Thus the
card's left-null relation evaluates to 2(w-z). Near any strictly
ordered positive diagonal spectra, w and z can vary independently.
Only imposing w=z as well restores both fixed-c relations.
"""
from fractions import Fraction
import sys


def rank(cols):
    a=[list(map(Fraction,row)) for row in zip(*cols)]
    i=0
    for j in range(len(cols)):
        pivot=next((k for k in range(i,len(a)) if a[k][j]),None)
        if pivot is None:
            continue
        a[i],a[pivot]=a[pivot],a[i]
        v=a[i][j]
        a[i]=[x/v for x in a[i]]
        for k,row in enumerate(a):
            if k!=i:
                a[k]=[x-row[j]*y for x,y in zip(row,a[i])]
        i+=1
    return i


def main():
    # Positive, ordered diagonal spectra; ratios 12 are equal while 23 differ.
    d12,e12=Fraction(1,8),Fraction(1,8)
    d23=Fraction(1,16)
    e23=d23 if "--equalize-second-ratio" in sys.argv else Fraction(1,32)
    c=2
    D=c**2*(e23/d23)*(d12*d23)/(e12*e23)
    obs12,obs23=e12/c**2,e23*c
    exponentiated_relation=(obs12/d12)*(obs23/d23)**2
    if D!=c**2 or exponentiated_relation==1:
        print("FAIL example does not separate the two identities",D,exponentiated_relation)
        return 1
    base=[(1,0,0,0,0,0),(0,1,0,0,0,0),(0,0,1,0,1,0)]
    z,w=(0,0,0,1,0,0),(0,0,0,0,0,1)
    t=(0,0,0,0,-2,1)
    shared=base+[tuple(a+b for a,b in zip(z,w))]
    single=base+[z,w]
    ranks=[rank(single),rank(single+[t]),rank(shared),rank(shared+[t])]
    if ranks!=[5,6,4,5]:
        print("FAIL dimension test",ranks); return 1
    print("DECISIVE: D and multiplicative left-null test",D,exponentiated_relation)
    print("DECISIVE: unconstrained tangent ranks with D alone; with both bare ratios shared",*ranks)
    return 0


if __name__=="__main__":
    sys.exit(main())
