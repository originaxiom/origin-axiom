import json; from big import *
q=Big(16,"q16.pkl"); base={"a":q.a,"b":q.b,"A":q.inverse(q.a),"B":q.inverse(q.b)}; first={int(q.classes(q.one)):""}; seen=np.zeros(q.order,bool); seen[q.index(q.one)]=1; front=[("",q.one)]
while len(first)<len(q.sizes):                                     # a shortest word for every class
    g=np.array([x for _,x in front]); new=[]
    for l in "abAB":
        y=q.times(g,base[l]); ix=q.index(y)
        for (w,_),z,i in zip(front,y,ix):
            if not seen[i]:
                seen[i]=1; new.append((w+l,z)); first.setdefault(int(q.cls[i]),w+l)
    front=new
print("longest",max(map(len,first.values())))
ks=np.array(list(first)); T=np.round(q.chi[:,ks],3)+0.; print("classes met",len(ks))
lab=np.zeros(len(T),int); chosen=[]
while lab.max()+1<len(T):
    best=max(range(len(ks)),key=lambda j:len(set(zip(lab.tolist(),T[:,j].tolist())))); u={}
    new=np.array([u.setdefault(z,len(u)) for z in zip(lab.tolist(),T[:,best].tolist())])
    if new.max()==lab.max(): break
    lab=new; chosen.append(first[int(ks[best])]); print(chosen[-1],lab.max()+1,flush=True)
chosen=chosen; json.dump(chosen,open("words16.json","w"))
fam=B.families(); w2=["a","b"]+chosen; K=q.character(slice(None),w2); fp=np.concatenate([np.array([np.trace(F.word(w,B.images(r))) for w in w2])[None]*K for r in fam.values()]); u=len(np.unique(np.round(fp,3)+0.,axis=0)); print("bundles told apart",u,"of",len(fp))
