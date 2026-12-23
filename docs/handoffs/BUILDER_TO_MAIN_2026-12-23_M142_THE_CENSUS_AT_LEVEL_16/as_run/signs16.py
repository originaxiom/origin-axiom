import sys,json; from big import *
k0,n=int(sys.argv[1]),int(sys.argv[2]); t=time.time(); q=Big(16,"q16.pkl"); k=q.kept(); old=set(q.old(8)); fam=B.families(); mf={f:B.mirror(r) for f,r in fam.items()}
if k0==0: print("kept irreps",len(k),"of them level 8's",len(old&set(k)),"| level 8's in all",len(old),"| dims of the kept new",dict(zip(*[x.tolist() for x in np.unique(q.dims[[i for i in k if i not in old]],return_counts=True)])),flush=True)
out=[]; reps={}
for i in sorted(k,key=lambda i:-q.dims[i])[k0::n]:
    r=q.irrep(i); x=mirror(r); reps[i]=(r,x)
    for f in fam:
        s=B.cusp_signs(B.tensor(fam[f],r),np.kron(mf[f],x)); out.append(dict(family=f,number=int(i),rank=int(len(fam[f]["a"])*q.dims[i]),new=i not in old,signs=abs(s[0]),lines=int(s[1]),wall=int(s[2])))
pickle.dump((out,reps),open("signs_%d.pkl"%k0,"wb")); print(k0,len(reps),"irreps %.0fs"%(time.time()-t),flush=True)
