import multiprocessing as mp; from big import *
def job(a):
    q=Big(16,"q16.pkl"); el=q.unkey(q.keys); m=np.load("moved.npy",mmap_mode="r+")
    for j in range(a,512,4): m[j]=q.classes(q.times(el,H[j]))
    m.flush()
if __name__=="__main__":
    q=Big(16,"q16.pkl"); q._cusp2(); H=q._h2[0]; t=time.time(); np.lib.format.open_memmap("moved.npy","w+",np.int16,(512,q.order)).flush(); ps=[mp.get_context("fork").Process(target=job,args=(a,)) for a in range(4)]
    [p.start() for p in ps]; [p.join() for p in ps]; print("table %.0fs"%(time.time()-t))
