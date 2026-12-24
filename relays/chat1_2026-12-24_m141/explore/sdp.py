import cvxpy as cp, numpy as np, math, sys
th=math.pi/12
# PSL(2,Z): normal words as tuples over 'e','u','v' (v=u^-1)
def red(w):
    out=[]
    for c in w:
        if out:
            p=out[-1]
            if c=='e' and p=='e': out.pop(); continue
            if c!='e' and p!='e':
                out.pop(); k=({'u':1,'v':2}[p]+{'u':1,'v':2}[c])%3
                if k: 
                    out.append('uv'[k-1])
                continue
        out.append(c)
    return ''.join(out)
def redf(w):
    a=red(w)
    while True:
        b=red(a)
        if a==b: return a
        a=b
inv=lambda w: ''.join({'e':'e','u':'v','v':'u'}[c] for c in reversed(w))
def words(m):
    W={''}; 
    for _ in range(m): W|={redf(w+c) for w in W for c in 'euv'}
    return sorted(W,key=lambda w:(len(w),w))
def coeffs(g):
    z=np.exp(1j*th); C={}
    def add(h,i,j,c): C.setdefault(redf(h),np.zeros((2,2),complex))[i,j]+=c
    for i in (0,1): add('ve',i,i,z); add('eu',i,i,z.conjugate())
    for h in ('v','eve'): add(h,0,1,g*z)
    for h in ('u','eue'): add(h,1,0,g*z.conjugate())
    return C
def bound(g,m,solver='CLARABEL'):
    W=words(m); n=len(W); C=coeffs(g); Q=cp.Variable((2*n,2*n),hermitian=True); c=cp.Variable()
    groups={}
    for a,x in enumerate(W):
        for b,y in enumerate(W): groups.setdefault(redf(inv(x)+y),[]).append((a,b))
    cons=[Q>>0]
    for h,l in groups.items():
        T=C.get(h,np.zeros((2,2)))
        for i in (0,1):
            for j in (0,1):
                s=sum(Q[2*a+i,2*b+j] for a,b in l)
                cons.append(s==(c if (h=='' and i==j) else 0)-T[i,j])
    assert set(C)<=set(groups)
    p=cp.Problem(cp.Minimize(c),cons); p.solve(solver=solver); return c.value,n
if __name__=='__main__':
    for m in (1,2,3):
        for g in (.05,.1,.2,.2003,.25,.5,1,2,4):
            try: v,n=bound(g,m); print(m,n,g,v, v-2*math.cos(th)-2*g,flush=True)
            except Exception as ex: print(m,g,type(ex).__name__, str(ex)[:80])
