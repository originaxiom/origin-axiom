import json,time; from big import *
t=time.time(); q=Big(8); k=q.kept(); o=q.old(4); fam=B.families(); mf={f:B.mirror(r) for f,r in fam.items()}; print("kept irreps",len(k),"level 4's",len(o),"%.0fs"%(time.time()-t))
c={(b["family"],b["number"]):b for b in json.load(open(sys.argv[1]))["bundles"]}; assert sorted({i for (f,i),b in c.items() if b["mirror"]})==k
bad=0; two=0
for i in k:
    r=q.irrep(i); x=mirror(r)
    for f in fam:
        s=B.cusp_signs(B.tensor(fam[f],r),np.kron(mf[f],x)); w=c[f,i]["mirror"]; bad+=(abs(s[0]),s[1],s[2])!=(w["signs"],w["lines"],w["at a wall"]); two+=abs(s[0])==2
print("kept bundles",7*len(k),"differ from the committed census:",bad,"| with sum 2:",two,"%.0fs"%(time.time()-t))
