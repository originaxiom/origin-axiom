"""Asked after run2, before this run: families with an odd number of members up to signs were seen (1, 3, 5, 7).
A family with an odd number has a real member. So some ways are their own mirror image UP TO SIGNS, though none is
real in x, y, z. How many are there on each ring?  Exact: real roots of the form in x^2, y^2, z^2, xyz.
Expected: at least one for each family with an odd number; never the curved space itself."""
import json, sys
from ways import *
for s in open(sys.argv[1]):
    r = json.loads(s)
    if not r['others']: continue
    d, m = parse(singular(r['ring'])); n = d['others']
    c2 = charpoly(m['M2'], n); sq = c2 // c2.gcd(c2.derivative())
    # the form separates the classes up to signs iff there are n/f of them
    print(json.dumps(dict(ring=r['ring'], t=r['t'], f=r['f'], classes=n//r['f'], separates=sq.degree() == n//r['f'],
          own_mirror=sturm(sq), families=[(g.degree(), sturm(g) if g.degree() > 0 else 0) for g, e in c2.factor()[1]])), flush=True)
