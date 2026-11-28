"""Order the runner-up exactly on every tied maximal orbit at 27, 81 and 125.

Each neutral block is a nonorthonormal restriction of a symmetric
permutation walk. On the other C-sectors W=-H for H a sum of three
unitary conjugates of sigma, hence every eigenvalue there lies in [-3,3].
After removing all copies of the target polynomial and x-6, certify every
remaining neutral root lies below a rational cut by positive Taylor
coefficients there. Descartes and a sign change isolate the one target
root above that cut, below six. Nothing relies on resolving a close gap
with floating point arithmetic.
"""
import sys
from flint import fmpz_mat,fmpz_poly


def largest(n,p):
    possible={(x,y,z) for x in range(0,n,p) for y in range(0,n,p) for z in range(0,n,p)
              if (x*x+y*y+z*z-x*y*z)%n==0}
    orbits=[]
    while possible:
        pts=[possible.pop()]
        for x,y,z in pts:
            for v in ((y,z,x),(y,x,(x*y-z)%n)):
                if v in possible:
                    pts.append(v);possible.remove(v)
        orbits.append(pts)
    size=max(map(len,orbits))
    return [o for o in orbits if len(o)==size]


def neutral(orbit,n):
    label=lambda x,y,z:min((x,y,z),(y,z,x),(z,x,y))
    reps=sorted({label(*v) for v in orbit})
    index={v:i for i,v in enumerate(reps)}
    a=fmpz_mat(len(reps),len(reps))
    for j,(x,y,z) in enumerate(reps):
        # W=2H here; H sends one point to each of the three rotated
        # sigma-images modulo rotation, including any repeated image.
        for u,v,w in ((x,y,z),(y,z,x),(z,x,y)):
            a[j,index[label(v,u,(u*v-w)%n)]]+=2
    return a.charpoly()


def shift(poly,k):
    # 1000^d p((x+k)/1000), computed by Horner's rule.
    t=fmpz_poly([k,1]);q=fmpz_poly([])
    scale=1
    for a in reversed(poly.coeffs()):
        q=q*t+int(a)*scale
        scale*=1000
    return q.coeffs()


def main():
    x=fmpz_poly([0,1]); z=x*x-20
    for n,p,f,k in ((27,3,x*x-28,5291),(81,3,z**3-192*z-512,5919),
                    (125,5,x**4-48*x*x+496,5739)):
        if "--change-target" in sys.argv: f+=1
        polys=largest(n,p)
        mult=[]
        for pts in polys:
            a=neutral(pts,n)
            while a%(x-6)==0: a=a//(x-6)
            m=0
            while a%f==0: m+=1;a=a//f
            vals=[v for v in shift(f,k) if v]
            if (not m or min(shift(a,k))<=0 or vals[0]>=0 or f(6)<=0
                    or sum((u>0)!=(v>0) for u,v in zip(vals,vals[1:]))!=1):
                print("FAIL exact ordering certificate at",n);return 1
            mult.append(m)
        print("DECISIVE: modulus, tied maximal orbits, runner-up multiplicities",n,len(polys),sorted(set(mult)))
    return 0


if __name__=="__main__":
    sys.exit(main())
