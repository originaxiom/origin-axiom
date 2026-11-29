"""Family-resolved coupling supports via E8 root addition, without structure constants."""
from itertools import combinations,product
from collections import Counter
import sys
roots=set()
for i,j in combinations(range(8),2):
    for a,b in product((-2,2),repeat=2):
        v=[0]*8;v[i],v[j]=a,b;roots.add(tuple(v))
roots.update(v for v in product((-1,1),repeat=8) if v.count(-1)%2==0)
matter=[v for v in roots if sum(v[-3:])==-1]
table=Counter()
for a,b in product(matter,repeat=2):
    h=tuple(-x-y for x,y in zip(a,b))
    if h not in roots or any(h[:3]):continue
    table[a[-3:].index(1),b[-3:].index(1),h[-3:].index(2)]+=1
assert len(matter)==48 and sum(table.values())==192
if '--diagonal' in sys.argv:
    table=Counter({(i,i,k):v for (i,j,k),v in table.items()})
if len(table)!=6 or any(len(set(k))!=3 or v!=32 for k,v in table.items()):
    print("FAIL family exclusion");sys.exit(1)
print("DECISIVE: six ordered distinct-family triples contribute 32 retained supports apiece")
print("DECISIVE: no same-family pair survives in this root-weight basis")
