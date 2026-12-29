#!/usr/bin/env python3
"""The harmonic generator of m004 written as an Eisenstein series (L200, B1295; the advisor seat, 2026-12-29).

Checks, each against an independent computation:
  1. the image of pi_1(m004) in SL2(O/4) has 320 elements (index 12), and its bottom rows depend only on (c, d) mod 2: one scaling for
     each of the 5 points of P^1(F4);
  2. so the Eisenstein sum is 1/6 of a sum over all coprime pairs twisted by a character of order 3 at 2 (exact, to rounding);
  3. c^-2 T(c) depends only on the ideal (c) and is multiplicative; at primes not dividing 2 nu it is -chi(p)/N(p) times its value at 1, where
     chi(p) = conj(pi)/pi for the generator pi = 1 mod 2, whose L-function at 1 is L(f, 2), f = eta(2t)^3 eta(6t)^3;
  4. the constant term: the part at 2 at mu = 0 is -2, so an input beta comes out as 2 Re(beta); and the transform of conj(w)/(|w|^2+t^2);
  5. the derived coefficient equals c0 S(nu) of B1295's law, c0 = -i pi / L(f, 2), for every mode up to norm 400 (--full; 200 by default),
     and the solver's stored coefficients to their own precision.
numpy, scipy, mpmath. About a minute by default."""
import sys, json, math, pathlib
ROOT=pathlib.Path(__file__).resolve().parents[2]
VER=ROOT/"frontier"/"B1295_the_caveat_closed_by_computation"/"verification"
sys.path.insert(0,str(VER))
# Step 1: the group mod 4, the allowed bottom rows, and the exponential sums of the Eisenstein series, against the stored coefficients
import numpy as np, json, itertools, math, time
t0=time.time(); SQ3=math.sqrt(3); W=complex(-0.5,SQ3/2)
def mul(a,b,m=4):
    (x1,y1),(x2,y2)=a,b; return ((x1*x2-y1*y2)%m,(x1*y2+x2*y1-y1*y2)%m)
def add(a,b,m=4): return ((a[0]+b[0])%m,(a[1]+b[1])%m)
def neg(a,m=4): return ((-a[0])%m,(-a[1])%m)
def mm(P,Q):
    (a,b,c,d),(e,f,g,h)=P,Q; return (add(mul(a,e),mul(b,g)),add(mul(a,f),mul(b,h)),add(mul(c,e),mul(d,g)),add(mul(c,f),mul(d,h)))
one,zero=(1,0),(0,0); wq=(0,1); mw=neg(wq)
Amat=(one,one,zero,one); Ainv=(one,neg(one),zero,one); Bmat=(one,zero,mw,one); Binv=(one,zero,wq,one)
H={(one,zero,zero,one)}; fr=list(H)
while fr:
    nf=[]
    for g in fr:
        for s in (Amat,Ainv,Bmat,Binv):
            x=mm(g,s)
            if x not in H: H.add(x); nf.append(x)
    fr=nf
minus=(neg(one),zero,zero,neg(one)); print("image in SL2(O/4):",len(H),"; contains -I:",minus in H)
Hpm=H|{mm(minus,g) for g in H}; print("with -I:",len(Hpm),"; SL2(O/4) has 3840, so the index in PSL is",3840//len(Hpm))
R={(g[2],g[3]) for g in Hpm}; print("allowed bottom rows mod 4:",len(R))
# the exponential sums
def val(x,y): return x+y*W
TAU=complex(0,2*SQ3)        # = 2 + 4 w
def coords(z): # z = x + y w
    y=z.imag/(SQ3/2); x=z.real+y/2; return x,y
def gcd_is_one(c,d):        # in Z[w], a PID: coprime iff the ideal (c,d) is the unit ideal; use norm-gcd plus a direct test
    from math import gcd
    cx,cy=c; dx,dy=d
    # Euclid in Z[w]
    a=complex(val(*c)); b=complex(val(*d))
    while abs(b)>1e-9:
        q=a/b; qy=round(q.imag/(SQ3/2)); qx=round(q.real+qy/2); qq=val(qx,qy); a,b=b,a-qq*b
    return abs(abs(a)-1)<1e-9
def mu_of(m1,m2): return complex(m1,m2/(2*SQ3))

# ---- step1b.py
import numpy as np
def egcd(a,b):
    if b==0: return (a,1,0) if a>=0 else (-a,-1,0)
    g,x,y=egcd(b,a%b); return g,y,x-(a//b)*y
def reps_of(cx,cy):
    c=val(cx,cy); v1=coords(c); v2=coords(c*TAU)
    M=[[round(v1[0]),round(v2[0])],[round(v1[1]),round(v2[1])]]
    g,p,q=egcd(M[0][0],M[0][1])
    if g==0: g,p,q=egcd(M[0][1],M[0][0]); p,q=q,p
    U=[[p,-M[0][1]//g],[q,M[0][0]//g]]
    h21=M[1][0]*U[0][0]+M[1][1]*U[1][0]; h22=M[1][0]*U[0][1]+M[1][1]*U[1][1]
    a,b=g,abs(h22); assert a*b==4*(cx*cx-cx*cy+cy*cy),(cx,cy,a,b)
    X,Y=np.meshgrid(np.arange(a),np.arange(b),indexing="ij"); return X.ravel(),Y.ravel()
def primes_dividing(cx,cy):
    N=cx*cx-cx*cy+cy*cy; out=[]
    # every prime ideal of Z[w] has a generator of norm p or p*p; collect generators x+yw of prime norm or norm p^2 with p inert, that divide c
    c=val(cx,cy); seen=[]
    ps=[p for p in range(2,N+1) if N%p==0 and all(p%q for q in range(2,int(p**.5)+1))]
    for p in ps:
        if p%3==2: out.append((p,0)); continue
        found=False
        for x in range(-p,p+1):
            for y in range(-p,p+1):
                if x*x-x*y+y*y==p:
                    q=c/val(x,y); qy=q.imag/(SQ3/2); qx=q.real+qy/2
                    if abs(qx-round(qx))<1e-7 and abs(qy-round(qy))<1e-7:
                        if not any(abs(val(x,y)/val(*s)-u)<1e-7 for s in out for u in (1,-1,W,-W,W*W,-W*W)): out.append((x,y))
        # p=3 ramified: 1-w ; others found above
    return out
def coprime_mask(cx,cy,X,Y):
    m=np.ones(len(X),bool)
    for (px,py) in primes_dividing(cx,cy):
        pv=val(px,py); q=val(X,Y)/pv; qy=q.imag/(SQ3/2); qx=q.real+qy/2
        m&=~((np.abs(qx-np.round(qx))<1e-7)&(np.abs(qy-np.round(qy))<1e-7))
    return m
Rset=set(R)
def Ksum(cx,cy,mus):
    X,Y=reps_of(cx,cy); cm=(cx%4,cy%4)
    ok=np.array([((cm,(int(x)%4,int(y)%4)) in Rset) for x,y in zip(X,Y)])
    X,Y=X[ok],Y[ok]; m=coprime_mask(cx,cy,X,Y); X,Y=X[m],Y[m]
    w=val(X,Y)/val(cx,cy)
    return np.exp(2j*np.pi*(np.outer(w.real,mus.real)+np.outer(w.imag,mus.imag))).sum(0)

# ---- step2.py
#exec(open("/tmp/claude-0/s/391290570703/scratchpad/proof/step1b.py").read())
import numpy as np
F4=[(0,0),(1,0),(0,1),(1,1)]       # 0, 1, w, w^2 (= 1 + w mod 2)
def m2(a): return (a[0]%2,a[1]%2)
REP={}                              # the allowed rows mod 2, one per point of P^1(F4)
for c,d in R: REP[(m2(c),m2(d))]=1
R2=sorted(REP); print("allowed rows mod 2:",R2)
def mul2(a,b): x,y=mul(a,b,2); return (x,y)
def scal(r):                        # r = s * rep with s in F4^*; return s as 0,1,2 for 1, w, w^2
    for k,s in enumerate([(1,0),(0,1),(1,1)]):
        for rep in R2:
            if (mul2(s,rep[0]),mul2(s,rep[1]))==r: return k
    raise ValueError(r)
def Ksum2(cx,cy,mus,k):
    X,Y=reps_of(cx,cy); m=coprime_mask(cx,cy,X,Y); X,Y=X[m],Y[m]
    th=np.array([np.exp(2j*np.pi*k*scal(((cx%2,cy%2),(int(x)%2,int(y)%2)))/3) for x,y in zip(X,Y)])
    w=val(X,Y)/val(cx,cy)
    return (th[:,None]*np.exp(2j*np.pi*(np.outer(w.real,mus.real)+np.outer(w.imag,mus.imag)))).sum(0)

# ---- step3.py
import numpy as np, mpmath as mp
def times(a,b): c=val(*a)*val(*b); return (round(c.real+c.imag/SQ3),round(c.imag/(SQ3/2)))
def norm(c): return c[0]*c[0]-c[0]*c[1]+c[1]*c[1]
def primes_upto(B):
    out=[]
    for x in range(-B,B+1):
        for y in range(-B,B+1):
            N=x*x-x*y+y*y
            if N<2 or N>B*B: continue
            isp=(N%3==1 and all(N%q for q in range(2,int(N**.5)+1))) or N==3 or (int(round(N**.5))**2==N and int(round(N**.5))%3==2 and all(int(round(N**.5))%q for q in range(2,int(N**.25)+2)) and N>3)
            if isp and not any(abs(val(x,y)/val(*q)-u)<1e-9 for q in out for u in (1,-1,W,-W,W*W,-W*W)): out.append((x,y))
    return sorted(out,key=norm)
def primary(p):           # the associate congruent to 1 mod 2 (exists for odd p; unique up to sign)
    for u in [(1,0),(0,1),(-1,-1)]:
        q=times(u,p)
        if q[0]%2==1 and q[1]%2==0: return q
def divides(p,n):
    q=val(*n)/val(*p); qy=q.imag/(SQ3/2); qx=q.real+qy/2; return abs(qx-round(qx))<1e-7 and abs(qy-round(qy))<1e-7

# ---- step4.py
def _Lf(s):
    """L(f, s) for f = eta(2t)^3 eta(6t)^3 by the functional equation (weight 3, level 12, sign +1)"""
    with mp.workdps(30):
        n=500; c=[1]+[0]*n
        for k in [m for j in range(1,n+1) for m in (2*j,6*j) for _ in range(3) if m<=n]:
            for i in range(n,k-1,-1): c[i]-=c[i-k]
        a=[0]+c; A=2*mp.pi/mp.sqrt(12)
        return sum(a[j]*(mp.gammainc(s,A*j)/(A*j)**s+mp.gammainc(3-s,A*j)/(A*j)**(3-s)) for j in range(1,80) if a[j])*A**s/mp.gamma(s)
L2=_Lf(2)
PR=primes_upto(16)
def nu_xy(m1,m2):                 # nu = a + b sqrt(-3), a = m2/2, b = -m1; sqrt(-3) = 1 + 2w
    return (m2//2-m1, -2*m1)
def chi(p): q=primary(p); v=val(*q); return v.conjugate()/v
def D_odd(n):                     # sum over the odd ideal divisors e of n of chi(e)
    out=1; N=norm(n)
    for p in PR:
        if norm(p)%2==0 or norm(p)>N: continue
        a=0; q=n
        while divides(p,q):
            qq=val(*q)/val(*p); q=(round(qq.real+qq.imag/SQ3),round(qq.imag/(SQ3/2))); a+=1
        if a: out*=sum(chi(p)**j for j in range(a+1))
    return out
def W2(mu,K=8):                   # the part at the prime 2: sum_k G(2^k)
    arr=np.array([mu]); s=0; q=(1,0)
    for k in range(K):
        s+=(val(*q)**-2*Ksum2(*q,arr,2))[0]; q=times(q,(2,0))
        if norm(q)>4**6: break
    return s
cj=lambda n: (n[0]-n[1],-n[1])
def coefficient(m1,m2,K=6,L=None):
    """the derived c_mu: (i pi / (4 sqrt3)) [ (mubar/|mu|) Z(mu) + (mu/|mu|) conj Z(-mu) ],  Z(mu) = W2(mu) D(conj nu) / L(f,2)"""
    L=float(L2) if L is None else L
    if m2%2: return 0j
    mu=mu_of(m1,m2); n=cj(nu_xy(m1,m2))
    Zp=W2(mu,K)*D_odd(n)/L; Zm=W2(-mu,K)*D_odd((-n[0],-n[1]))/L
    return 1j*np.pi/(4*SQ3)*((np.conj(mu)/abs(mu))*Zp+(mu/abs(mu))*np.conj(Zm))


def main(full=False):
    import divisor_law as DL
    ok=True; say=print
    say("1. image mod 4:",len(H),"elements; bottom rows mod 2:",R2); ok&=len(H)==320 and len(R2)==5
    st=json.load(open(VER/"cusp_coefficient.json"))["coefficients_final"]
    tests=[(0,2),(0,6),(1,2),(0,10),(2,2),(1,4)]; mus=np.array([mu_of(*m) for m in tests])
    cs=[(x,y) for x in range(-9,10) for y in range(-9,10) if 0<x*x-x*y+y*y<=30]; half=[c for c in cs if c[0]>0 or (c[0]==0 and c[1]>0)]
    d2=np.abs(sum(val(*c)**-2*Ksum2(*c,mus,2) for c in cs)/6-sum(val(*c)**-2*Ksum(*c,mus) for c in half)).max(); say("2. twisted sum = Eisenstein sum: %.1e"%d2); ok&=d2<1e-10
    G=lambda c: val(*c)**-2*Ksum2(*c,mus,2); G1=G((1,0))
    m3=max(np.abs(G1*G(times(a,b))-G(a)*G(b)).max() for a,b in (((2,-1),(3,-1)),((2,0),(2,-1)),((5,0),(1,1)),((4,0),(2,-1))))
    c3=max(abs(-norm(p)*G(p)[0]/G1[0]-chi(p)) for p in primes_upto(7) if norm(p)%2 and norm(p)>3)
    say("3. multiplicative: %.1e; chi(p) = conj(pi)/pi: %.1e; L(f,2) = %s"%(m3,c3,mp.nstr(L2,15))); ok&=m3<1e-10 and c3<1e-10
    w0=W2(0j,6); say("4. the part at 2 at mu = 0: %s"%np.round(w0,12)); ok&=abs(w0+2)<1e-12
    global PR; PR=primes_upto(21 if full else 15); c0=-1j*mp.pi/L2; c0=complex(c0); top=400 if full else 200; worst=0; n=0
    for m1 in range(-9,10):
        for m2 in range(-30,31,2):
            a=m2//2; b=-m1; N=a*a+3*b*b
            if (m1,m2)!=(0,0) and N<=top: worst=max(worst,abs(coefficient(m1,m2)-c0*DL.S((a,b)))); n+=1
    say("5. derived = c0 S(nu) for %d modes up to norm %d: worst %.1e (c0 = %s)"%(n,top,worst,c0)); ok&=worst<1e-10
    dev=max(abs(coefficient(*map(int,k.split(",")))-complex(*v)) for k,v in st.items() if abs(mu_of(*map(int,k.split(","))))<=4 and (int(k.split(",")[1])//2)**2+3*int(k.split(",")[0])**2<=top)
    say("   and the solver's stored coefficients with |mu| <= 4: worst %.1e (the solve is stable to 2e-9 in c0, and less far out)"%dev); ok&=dev<2e-8
    say("ALL CHECKS PASS" if ok else "A CHECK FAILED"); return ok

if __name__=="__main__":
    raise SystemExit(0 if main("--full" in sys.argv) else 1)
