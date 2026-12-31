"""B2144: how often runs meet, a second time, with the physical seat's own counter (its density.py; only the names of two functions are changed, test_ to check_, so that they are not taken for tests of ours)."""
import json, sys
from neighbours import runs
from contact_by_the_physical_seat import contact
part, parts = int(sys.argv[1]), int(sys.argv[2])
FEW = list(runs(8)); D = json.load(open('table_60.json'))[part::parts]; bad = []
short = lambda d: d['adds'] <= 24
n = 0
for d in D:
    r = tuple(d['run']); n += 1
    if sum(contact(r, k) for k in FEW) != d['company'] or (short(d) and contact(r, r) != d['itself']): bad.append(d['run'])
print('part', part, n, 'runs against', len(FEW), 'others; not the same:', bad)
