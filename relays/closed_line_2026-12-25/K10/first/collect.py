"""K10: the runs of coupling.py put into one table, rounded to what stayed between two orders of the method. Reads the json files named on the command line."""
import json, sys
rows = {}
for f in sys.argv[1:]:
    r = json.load(open(f)); rows.setdefault(r['run'], []).append(r)
out = []
for run, rs in rows.items():
    rs.sort(key=lambda r: r['L']); r = rs[-1]; d = max((max(abs(r['A'] - q['A']), abs(r['B'] - q['B'])) for q in rs[:-1]), default=None); assert d is None or d < 2.5e-4, run
    ang = None if r['angle'] is None else abs(r['angle']); ang = None if ang is None else 0.0 if ang < 6e-3 else 3.14 if ang > 3.1356 else round(ang, 2)
    out.append((round(r['V'], 6), run, r, d, ang))
print('history\tvolume of the two-sided space\torders of the method\tA\tB\tangle (0 or 3.14: a mirror)\tstrengths along each returning direction but g, as three numbers at the norm 1 (y0 of the direction)')
for V, run, r, d, ang in sorted(out, key=lambda t: t[:2]):
    z = max(r['A'], r['B']) < 1e-4; st = 'a ring of them, 3 : 2 : 1' if z else '; '.join('%.3f %.3f %.3f (%.3f)' % (*[x + 0.0 for x in q['s']], q['v'][0]) for q in r['directions'] if q['v'][0] < 1 - 1e-6)
    print('%s\t%.4f\t%s\t%s\t%s\t%s\t%s' % (run, V, ', '.join(str(q['L']) for q in rows[run]), *(('0', '0') if z else ('%.4f' % r['A'], '%.4f' % r['B'] if r['B'] > 1e-4 else '0')), '-' if ang is None else ang, st))
