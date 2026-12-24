"""the shortest runs of K, not a repetition of a shorter word, whose class in the homology is +-(3,3,3) up to signs: words in L and the tick LP, by size (number of L's); classes by main's four_paths.py"""
import runpy,io,contextlib,sys,os,glob
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..",".."); sys.dont_write_bytecode=True
with contextlib.redirect_stdout(io.StringIO()): ns=runpy.run_path(glob.glob(R+"/frontier/B2061_*/verification/four_paths.py")[0])
gens,mult,GX,ID3,cls,solve3,A3=(ns[k] for k in ("gens","mult","GX","ID3","cls","solve3","A3"))
base=list(ns["rep"]); 
def vec(w): return tuple(int(v) for v in solve3(A3,cls(w)))
def neck(b,n): return min(b[i:]+b[:i] for i in range(n))==b
found={}
for n in range(3,int(sys.argv[1])+1):
    c=0
    for m in range(1<<n):
        b=tuple((m>>i)&1 for i in range(n))
        if sum(b)%2==0: continue
        M=ID3
        for x in b:
            M=mult(M,GX["L"]); M=mult(M,GX["P"]) if x else M
        if M!=ID3 or not neck(b,n): continue
        w="".join("LP" if x else "L" for x in b); prim=all(b!=b[:d]*(n//d) for d in range(1,n) if n%d==0); v=vec(w); a=tuple(sorted(map(abs,v)))
        found.setdefault((a,prim),[]).append((n,w))
    print(n,{str(k[0])+("" if k[1] else " repeated"):len(v) for k,v in sorted(found.items())},flush=True)
for p in (True,False): print("(3,3,3)","primitive" if p else "repeated",found.get(((3,3,3),p),[])[:4])
