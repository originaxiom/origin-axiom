"""A216: which arc of main names which; sorted by words into ten parts. Reads origin/main; prints no titles."""
# skeleton by citations: which arc leans on which; titles only through the mask later
import subprocess,re,json,collections,pickle
ls=subprocess.run(['git','ls-tree','-r','--name-only','origin/main','frontier'],capture_output=True,text=True).stdout.split('\n')
F={}
for p in ls:
    m=re.match(r'frontier/(B\d+)_[^/]*/FINDINGS\.md$',p)
    if m: F.setdefault(m[1],p)
V={}
for p in ls:
    m=re.match(r'frontier/(B\d+)_[^/]*/arc_verdict\.json$',p)
    if m: V.setdefault(m[1],p)
print('arcs with findings',len(F),'with verdict',len(V))
inp='\n'.join('origin/main:'+F[b] for b in F)
out=subprocess.run(['git','cat-file','--batch'],input=inp.encode(),capture_output=True).stdout
T={};i=0
for b in F:
    j=out.index(b'\n',i);h=out[i:j].decode().split();n=int(h[2]);T[b]=out[j+1:j+1+n].decode('utf8','replace');i=j+1+n+1
E=collections.defaultdict(collections.Counter)
for b,t in T.items():
    for x in re.findall(r'\bB\d{1,4}\b',t):
        if x!=b and x in F: E[b][x]+=1
inn=collections.Counter()
for b in E:
    for x in E[b]:
        if int(x[1:])<int(b[1:]): inn[x]+=1
print('links',sum(len(v) for v in E.values()))
print('most leaned on, all time:',inn.most_common(45))
rec=collections.Counter()
for b in E:
    if int(b[1:])>=2040:
        for x in E[b]:
            if int(x[1:])<int(b[1:]): rec[x]+=1
print('leaned on by the newest hundred:',rec.most_common(40))
vv=collections.Counter()
inp='\n'.join('origin/main:'+V[b] for b in V)
out=subprocess.run(['git','cat-file','--batch'],input=inp.encode(),capture_output=True).stdout
i=0;VD={}
for b in V:
    j=out.index(b'\n',i);n=int(out[i:j].decode().split()[2]);
    try: d=json.loads(out[j+1:j+1+n]); VD[b]=d
    except Exception: pass
    i=j+1+n+1
print('verdict keys',collections.Counter(k for d in VD.values() for k in d).most_common(12)); 
print('verdicts',collections.Counter(str(d.get('verdict',d.get('status')))[:28] for d in VD.values()).most_common(14))
P=[('records and moves',r'substitution|GL\(2, ?Z\)|SL\(2, ?Z\)|two records|swap|exchange|word length|letters? L|mapping class|automorphism'),
('one history (knot, bundle)',r'm00[34]|figure.eight|hyperbolic volume|cusp|Dehn|monodromy|bundle over the circle|closed (odd )?(run|histor)'),
('space of states (characters)',r'character variet|trace map|Markoff|kappa|commutator trace|Fricke|A-polynomial|SL\(2, ?C\)|representation variety'),
('common point (cube, quaternions)',r'common point|quaternion|2T\b|2O\b|binary (tetra|octa)|Q_?8|cube group|S_4'),
('all histories at once',r'all (closed )?(runs|histories|threads)|census|crowd|sum over|weave|Eisenstein|Maass|horocycl|equidistrib'),
('quantum and waves',r'skein|quantiz|Chern.Simons|zero mode|index theorem|Dirac|spectrum|eta invariant|level k|WZW|modular functor'),
('numbers (primes, modular forms)',r'modular form|mod p|p-adic|adelic|Dedekind|Hecke|L-function|prime|finite field'),
('letters and forces',r'SU\(5\)|SU\(3\)|E_?6|E_?8|gauge|hypercharge|Standard Model|anomal|Spin\(10\)|five letters'),
('masses and mixing',r'mass(es)? (ratio|matri)|Yukawa|CKM|PMNS|mixing|Koide|Higgs'),
('gravity, size, time',r'Einstein|gravity|Ricci|cosmolog|Casimir|vacuum energy|clock|arrow of time|de Sitter')]
cnt=collections.Counter(); A={}
for b,t in T.items():
    s={n:len(re.findall(r,t,re.I)) for n,r in P}; tot=sum(s.values())
    if tot: m=max(s,key=s.get); A[b]=m; cnt[m]+=1
print('arcs by main part'); [print('  ',n,cnt[n]) for n,_ in P]
mat=collections.Counter(); 
for b in E:
    for x in E[b]:
        if b in A and x in A and int(x[1:])<int(b[1:]): mat[(A[b],A[x])]+=1
N=[n for n,_ in P]; print('links from (row) to earlier (column), over what chance would give:')
tot=sum(mat.values()); ro={n:sum(mat[(n,m)] for m in N) for n in N}; co={m:sum(mat[(n,m)] for n in N) for m in N}
for n in N: print(f'{n[:30]:31}',' '.join(f'{mat[(n,m)]*tot/(ro[n]*co[m]):5.1f}' for m in N))
# which part holds the rest together: share of its links that go to other parts; and what falls apart without it
import itertools
def comp(drop):
    par={}; 
    def f(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    for b in A:
        if A[b]!=drop: par[b]=b
    for b in E:
        for x in E[b]:
            if b in par and x in par: par[f(b)]=f(x)
    c=collections.Counter(f(x) for x in par); return len(par),c.most_common(1)[0][1]
for n in N: 
    a,b=comp(n); print(f'{n[:32]:33} links to others {1-mat[(n,n)]*2/(ro[n]+co[n]):.2f}; without it the rest that hangs together: {b/a:.3f}')
era=collections.defaultdict(collections.Counter)
for b in A: era[int(b[1:])//300][A[b]]+=1
print('by age (300 arcs each):'); [print(k*300, {n[:12]:round(v/sum(era[k].values()),2) for n,v in era[k].most_common(4)}) for k in sorted(era)]
rt={b for b in VD if 'RETRACT' in str(VD[b].get('verdict')).upper()}
late=[b for b in E if any(x in rt and int(b[1:])>int(x[1:]) for x in E[b])]
print('withdrawn',len(rt),'later arcs that name one',len(late),'of them from B2050 on',sum(int(b[1:])>=2050 for b in late))
