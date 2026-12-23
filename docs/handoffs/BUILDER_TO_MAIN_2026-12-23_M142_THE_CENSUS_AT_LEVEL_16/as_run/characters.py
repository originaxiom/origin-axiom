import sys,time,pickle; sys.path.insert(0,__import__("os").environ["WAVES"]); import bundles as B, numpy as np
t=time.time(); say=lambda s: print("%5.0fs %s"%(time.time()-t,s),flush=True)
class Q(B.Quotient):
    def _list(self): super()._list(); say("order %d"%self.order)
    def _classes(self): super()._classes(); say("classes %d, largest %d"%(len(self.sizes),self.sizes.max()))
    def _characters(self): super()._characters(); say("characters")
q=Q(16); d=q.dims
say("dims "+str(dict(zip(*[x.tolist() for x in np.unique(d,return_counts=True)]))))
g=(q.chi*q.sizes)@q.chi.conj().T/q.order; say("orthonormal to %.1e; dims from whole by %.1e; sum of squares %s"%(abs(g-np.eye(len(g))).max(),abs(np.sqrt((abs(q.chi)**2@q.sizes)/q.order)-1).max(),int((d.astype(int)**2).sum())==q.order))
pickle.dump(dict(chi=q.chi,dims=d,cls=q.cls.astype(np.int16),sizes=q.sizes,reps=q.reps,keys=q.keys,minus=q.minus),open("q16.pkl","wb"),4); say("saved")
