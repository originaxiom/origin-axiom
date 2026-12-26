import json, sys
rows=[json.loads(s) for s in open(sys.argv[1]) if s.startswith('{')]
ev=[r for r in rows if not r['odd']]; od=[r for r in rows if r['odd']]
bad=lambda c,L:[r['ring'] for r in L if not c(r)]
print("even rings",len(ev),"odd rings",len(od),"failed",[r['ring'] for r in rows if r.get('failed')],"noise",[r['ring'] for r in rows if r.get('noise')])
print("list not finite:",bad(lambda r:r['dim']==0,rows))
print("even: weight in all is not t+f:",bad(lambda r:r['weight']==r['t']+r['f'],ev))
print("even: others are not t+f-2:",bad(lambda r:r['others']==r['t']+r['f']-2,ev))
print("odd: others are not t-f:",bad(lambda r:r['others']==r['t']-r['f'],od))
print("odd: weights of the quaternions:",sorted(set(r['weight']-r['others'] for r in od)))
print("others not all single:",bad(lambda r:r['simple']==1,rows))
print("form does not separate:",bad(lambda r:r.get('separating',True),rows))
print("a real one:",bad(lambda r:r['real']==0,rows))
def power(w):
    n=len(w); return any(n%k==0 and w==w[:k]*(n//k) for k in range(1,n))
for name,L in (("even",ev),("odd",od)):
    one=[r for r in L if r['others'] and len(r['families_up_to_signs'])==1]
    many=[r for r in L if r['others'] and len(r['families_up_to_signs'])>1]
    print(name,"one family:",len(one)," more than one:",len(many)," none:",sum(1 for r in L if not r['others']))
    for r in many: print("   ",r['ring'],"t",r['t'],"f",r['f'],r['families_up_to_signs'],"a history done more than once" if power(r['ring']) else "")
