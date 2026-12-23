"""level 16's kept bundles: representations from a state looked up on demand, the mirror by averaging, the signs at the cusp"""
import sys,time,pickle; sys.path.insert(0,__import__("os").environ["WAVES"]); import bundles as B, flow as F, numpy as np
class Big(B.Quotient):
    def __init__(self,n,path=None):
        if path is None: B.Quotient.__init__(self,n); self.ncls=self.cls
        else:
            P=pickle.load(open(path,"rb")); self.n=n; mw=[0,n-1]
            self.a=np.array([[1,0],[1,0],[0,0],[1,0]]); self.b=np.array([[1,0],[0,0],mw,[1,0]]); self.one=np.array([[1,0],[0,0],[0,0],[1,0]])
            self._base=np.array([n**k for k in range(8)]).reshape(4,2)
            self.chi,self.dims,self.cls,self.sizes,self.reps,self.keys,self.minus=(P[k] for k in ("chi","dims","cls","sizes","reps","keys","minus")); self.order=len(self.keys)
        self._h2=None
    def unkey(self,k):
        return ((np.asarray(k)[...,None]//self._base.ravel())%self.n).reshape(np.shape(k)+(4,2))
    def classes(self,g): return self.cls[self.index(g)]
    def conj(self,g):                                             # w -> conj w = -1 - w
        return np.stack([g[...,0]-g[...,1],-g[...,1]],-1)%self.n
    def tau(self,g):
        p=np.array([[1,0],[1,1],[0,0],[1,0]])                     # 1 + w = (1 + sqrt -3)/2
        return self.times(self.times(p,self.conj(g)),self.inverse(p))
    def kept(self):
        t=self.classes(self.tau(self.reps)); assert np.array_equal(self.tau(self.a),self.a) and np.array_equal(self.tau(self.b),self.times(self.times(self.b,self.a),self.inverse(self.b)))
        return [i for i in range(len(self.dims)) if abs(self.chi[i][t]-self.chi[i]).max()<1e-4]
    def old(self,m):                                              # trivial on the kernel of reduction to level m
        g=self.reps; ker=((g-self.one)%m==0).all((1,2))
        return [i for i in range(len(self.dims)) if abs(self.chi[i][ker]-self.dims[i]).max()<1e-4]
    def _cusp2(self):
        gens=[self.a,self.element(F.longitude_word())]+[g for g,s in zip(self.reps,self.sizes) if s==1]
        h,keys=[self.one],{int(self.key(self.one))}
        for g in h:
            for s in gens:
                k=self.times(g,s)
                if int(self.key(k)) not in keys: keys.add(int(self.key(k))); h.append(k)
        h=np.array(h); h=h[np.argsort(self.key(h))]
        rng,mix=np.random.default_rng(0),np.zeros((len(h),)*2,complex)
        for s in gens:
            z=rng.normal()+1j*rng.normal(); j=np.searchsorted(self.key(h),self.key(self.times(s,h))); mix[j,np.arange(len(h))]+=z; mix[np.arange(len(h)),j]+=np.conj(z)
        _,v=np.linalg.eigh(mix); lam=(v/v[np.searchsorted(self.key(h),self.key(self.one))]).T.conj()
        self._h2=(h,lam)
    def irrep(self,i):
        for over in (12,40,130,400):                              # a larger pool when one misses a direction
            try: return self._irrep(i,over)
            except ArithmeticError as e:
                if "the pool spans" not in str(e): raise
        raise ArithmeticError("no pool spans representation %d"%i)
    def _irrep(self,i,over):
        if self._h2 is None: self._cusp2()
        h,lam=self._h2; chi,d=self.chi[i],int(self.dims[i])
        held=np.round((lam.conj()@chi[self.classes(h)]/len(h)).real).astype(int)
        j=min((j for j in range(len(h)) if held[j]),key=lambda j:held[j]); c=lam[j].conj()/len(h)
        rank,rng=d*int(held[j]),np.random.default_rng(1); pool=self.unkey(self.keys[rng.integers(self.order,size=over*rank+40)])
        if self.n==16:                                            # the class of g h for every g, h, once for all (moved.py)
            m=np.load("moved.npy",mmap_mode="r"); whole=np.zeros(self.order,complex)
            for hj,cj in enumerate(c): whole+=cj*chi[m[hj]]
        else:
            el=self.unkey(self.keys); whole=sum(cj*chi[self.classes(self.times(el,hh))] for hh,cj in zip(h,c))
        phi=lambda x: whole[self.index(x)]
        # pivoted Cholesky on <g phi, g' phi> = phi(g^-1 g'): the vectors farthest from those already taken
        pi=self.inverse(pool); left=np.full(len(pool),float(held[j])); fac=np.zeros((len(pool),rank),complex); take=[]
        for k in range(rank):
            p=int(np.argmax(left)); take.append(p)
            if left[p]<1e-6: raise ArithmeticError("the pool spans %d of %d"%(k,rank))
            col=phi(self.times(pi,pool[p])); fac[:,k]=(col-fac[:,:k]@fac[p,:k].conj())/np.sqrt(left[p]); left=np.maximum(left-abs(fac[:,k])**2,0)
        if left.max()>1e-7: raise ArithmeticError("the pool spans more than %d: %.1e"%(rank,left.max()))
        g=pool[take]; gi=self.inverse(g)
        def inner(s): return phi(self.times(gi[:,None],(g if s is None else self.times(s,g))[None]))
        u,s,_=np.linalg.svd(inner(None))
        if s[rank-1]<1e-6*s[0]: raise ArithmeticError("poor vectors %s"%s[[0,-1]])
        t=u[:,:rank]/np.sqrt(s[:rank]); r={x:t.conj().T@inner(e)@t for x,e in (("a",self.a),("b",self.b))}
        if held[j]>1:
            x=rng.normal(size=(rank,rank))+1j*rng.normal(size=(rank,rank)); x=x+x.conj().T; ws=words(r,rng)
            for _ in range(5000):
                y=(x+sum(m@x@m.conj().T+m.conj().T@x@m for m in ws))/(2*len(ws)+1); x,step=y,abs(y-x).max()
                if step<1e-13: break
            v=np.linalg.eigh(x)[1][:,:d]; r={x:v.conj().T@m@v for x,m in r.items()}
        out={}
        for x,m in r.items():
            p,_,qq=np.linalg.svd(m)
            if abs(p@qq-m).max()>1e-6: raise ArithmeticError("not unitary %.1e"%abs(p@qq-m).max())
            out[x]=p@qq
        self._check(i,out); return out
def words(r,rng,count=10):
    m=B.images(r); return [m["a"],m["b"]]+[F.word("".join(rng.choice(list("abAB"),size=9)),m) for _ in range(count)]
def mirror(r):
    """X as in bundles.mirror, by averaging X -> R(tau g) X R(g)^-1 over words; the bundle is known to be kept, and it is checked"""
    m=B.images(r); d=len(m["a"]); t={"a":m["a"],"b":m["b"]@m["a"]@m["B"]}; t["A"],t["B"]=t["a"].conj().T,t["b"].conj().T
    rng=np.random.default_rng(5); ws=["a","b","A","B"]+["".join(rng.choice(list("abAB"),size=9)) for _ in range(12)]
    pairs=[(F.word(w,t),F.word(w,m).conj().T) for w in ws]; pairs+=[(x.conj().T,y.conj().T) for x,y in pairs]
    x=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    for _ in range(3000):
        y=sum(p@x@q for p,q in pairs)/len(pairs); y/=np.linalg.norm(y)/np.sqrt(d); step=abs(y-x).max(); x=y
        if step<1e-13: break
    miss=max(abs(x@m["a"]-t["a"]@x).max(),abs(x@m["b"]-t["b"]@x).max(),abs(x@x.conj().T-np.eye(d)).max())
    if miss>1e-7: raise ArithmeticError("no mirror, %.1e"%miss)
    return x/np.sqrt(np.trace(x@x@m["A"])/d)
