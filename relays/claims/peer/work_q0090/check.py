"""Identify exactly which matter parity is visible in the fourth diagnostic."""
from itertools import product
import sys
spinors=[s for s in product((-1,1),repeat=5) if s.count(-1)%2==0]
pairs=sum(1 for s,t in product(spinors,repeat=2) if sorted(abs(a+b) for a,b in zip(s,t))==[0,0,0,0,2])
assert pairs==80
def allowed(ps,pv):
    return pairs if ps*ps*pv==1 else 0
values=[allowed(ps,pv) for pv in (-1,1) for ps in (-1,1)]
expected=[0,0,80,80] if '--spin-sensitive' not in sys.argv else [0,80,0,80]
if values!=expected:print("FAIL independent-sign table",values);sys.exit(1)
print("DECISIVE: independent spinor and vector parity choices give ordered counts 0 0 80 80")
print("DECISIVE: I4 detects vector parity only, leaving the spinor parity undetermined when varied independently")
