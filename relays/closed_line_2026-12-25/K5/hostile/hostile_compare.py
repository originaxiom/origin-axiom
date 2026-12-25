"""K5, the hostile reader: the first computation's kept outputs against this folder's own count, number by number.

Reads ../first/tables_out.txt and ../first/decisive_out.txt (read only) and hostile_count_out.txt of this folder
(python3 hostile_count.py). Compares, for the tick to index 48 and three ticks to index 32:
  1. every row of TABLE 1 (subgroups up to conjugacy, reversing, with 0, 2, 4, 8 and six special points);
  2. the reversing covers by point group (the first computation's TABLE 2, with its names mapped to the usual ones);
  3. the number of symmetries and of those with a linear part of order three;
  4. the reversing covers kept up to conjugacy by every symmetry, in all and by number of special points;
  5. the reversing covers that are normal and kept by every symmetry;
  6. the reversing covers by the number of different lines the three parities give;
  7. the rows of the second program's table (hostile_gap_out.txt: GAP, from the three relators alone) against this
     folder's count, to the second program's bounds.
The two computations share no code: the first lists subgroups from relators by a coset table; this folder lists
them from point group, lattice and shifts. Exit 0 if every number is the same, 1 if not.
Standard library only. Run:  python3 hostile_compare.py   (writes hostile_compare_out.txt)
"""
import pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
FIRST = HERE.parent / 'first'
ROW = re.compile(r'^\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*$')
NAMES = {'-1 and no turn': '-1', 'glides, no -1, and no turn': 'm', '-1 and one half turn': '2/m',
         'glides, no -1, and one half turn': 'mm2', '-1 and thirds of a turn about one axis': '-3',
         '-1 and three half turns': 'mmm', '-1 and the twelve turns of the tetrahedron': 'm-3'}


def sections(text, start):
    out, name = {}, None
    for line in text.splitlines():
        m = start(line)
        if m: name = m; out[name] = []
        elif name: out[name].append(line)
    return out


def table1(lines):
    rows, live = {}, False
    for line in lines:
        if line.strip().startswith('index   all'): live = not rows
        elif live:
            r = ROW.match(line)
            if r: rows[int(r.group(1))] = tuple(int(x) for x in r.groups()[1:])
            else: live = False
    return rows


def main():
    first = sections((FIRST / 'tables_out.txt').read_text(), lambda s: s.strip('= ').strip() if s.startswith('=====') else None)
    mine = sections((HERE / 'hostile_count_out.txt').read_text(), lambda s: s.strip('= ').strip() if s.startswith('== ') and 'control' not in s else None)
    dec = (FIRST / 'decisive_out.txt').read_text().splitlines()
    out, ok = [], True
    for name in ('the tick', 'three ticks'):
        a, b = table1(first[name]), table1(mine[name])
        same = a == b and len(a) > 0; ok = ok and same
        out.append('%s: TABLE 1: %d rows in the first computation, %d here; all seven numbers the same in every row: %s; totals here %s'
                   % (name, len(a), len(b), same, [sum(r[k] for r in b.values()) for k in range(7)]))
        # by point group
        pa = {}
        for line in first[name]:
            m = re.match(r'^\s+order\s+\d+\s+(.*?)\s+covers\s+(\d+)\s+points\' groups (\[.*?\])\s+forms (\[.*?\])', line)
            if m: pa[NAMES[m.group(1)]] = (int(m.group(2)), m.group(3), m.group(4))
        pb = {}
        for line in mine[name]:
            m = re.match(r'^\s+(\S+)\s+\| (\d+) \| (\[.*?\]) \| (\[.*?\]) \| (\d+) \| (\d+)$', line)
            if m: pb[m.group(1)] = (int(m.group(6)), m.group(3), m.group(4))
        same = pa == pb and len(pa) > 0; ok = ok and same
        out.append('%s: reversing covers by point group (covers, orders of the points\' groups, forms): %d point groups; the same: %s'
                   % (name, len(pb), same))
        # the lines of decisive_out.txt against the lines here
        def grab(lines, pattern):
            for line in lines:
                m = re.search(pattern, line)
                if m: return m.groups()
            return None
        d = [s for s in dec if s.startswith('DECISIVE: ' + name + ':')]
        for what, pf, pm in (
                ('symmetries, and those of order three', r'symmetries .*?: (\d+); of these with a linear part of order three: (\d+)',
                 r'symmetries .*?: (\d+); with a linear part of order three: (\d+)'),
                ('kept up to conjugacy by every symmetry', r'kept up to conjugacy by every symmetry: (\d+) of (\d+); by number of special points: (.*)$',
                 r'kept up to conjugacy by every symmetry: (\d+) of (\d+); by number of special points: (.*)$'),
                ('by the number of different lines', r'by the number of different flat lines .*?\): (.*)$', r'by the number of different lines the three parities give: (.*)$')):
            x, y = grab(d, pf), grab(mine[name], pm)
            same = x is not None and x == y; ok = ok and same
            out.append('%s: %s: the first computation %s, here %s; the same: %s' % (name, what, list(x or ()), list(y or ()), same))
        x = grab(d, r'normal and kept by every symmetry, as \(index, special points, point group\): (.*)$')
        y = grab(mine[name], r'normal and kept by every symmetry, as \(index, special points, point group\): (.*)$')
        fx = sorted((int(i), int(n), NAMES[g]) for i, n, g in re.findall(r'\((\d+), (\d+), ([^)]*)\)', x[0]))
        fy = sorted((int(i), int(n), g) for i, n, g in re.findall(r'\((\d+), (\d+), ([^)]*)\)', y[0]))
        same = fx == fy and len(fx) > 0; ok = ok and same
        out.append('%s: normal and kept by every symmetry: %s; the same: %s' % (name, fy, same))
    gap = sections((HERE / 'hostile_gap_out.txt').read_text(), lambda s: s.split(':')[0] if 'from its three relators alone' in s else None)
    for name in ('the tick', 'three ticks'):
        g = table1(['  index   all  reversing     0     2     4     8   six'] + gap[name]); top = max(g)
        b = {i: r for i, r in table1(mine[name]).items() if i <= top}
        same = g == b and len(g) > 0; ok = ok and same
        out.append('%s: the second program from the three relators alone, rows up to index %d: %d there, %d here; the same: %s'
                   % (name, top, len(g), len(b), same))
    out.append('every number compared is the same in the two computations: %s' % ok)
    text = '\n'.join(out) + '\n'
    (HERE / 'hostile_compare_out.txt').write_text(text); sys.stdout.write(text)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
