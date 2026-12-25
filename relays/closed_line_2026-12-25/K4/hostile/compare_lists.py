"""K4, the hostile reader: the two computations' kept lists read against each other and against this reader's own, line by line.
It only reads: ../first/closing_fields_out.txt, ../first/moves_field_out.txt, ../second/closing_and_fields_out.txt,
../second/fibre_sign_out.txt and own_route_out.txt beside this file. Exact; no data. Writes compare_lists_out.txt beside itself.
 1. the lists at the three least axes (3 + 14 + 42 classes): phases, order, dimension of the group left, the fifteen hands, both anomalies
 2. the lists with the sign on the fibre (6 + 50 classes): the hands of d, L, u, Q, e
 3. the hand of the neutral state on the named runs of up to 8 adds, with the moves carried exactly (i for each swap), against the column the first computation prints"""
import itertools, pathlib, re, sys
from fractions import Fraction as Q

HERE = pathlib.Path(__file__).resolve().parent
K4 = HERE.parent
LINES = []; BAD = []
def say(s=''):
    LINES.append(s); print(s)
def must(ok, what):
    if not ok: BAD.append(what)
    return ok
def read(p):
    if not p.exists():
        print('missing: %s' % p.relative_to(K4)); sys.exit(2)
    return p.read_text().splitlines()

PH = r'((?:\d+(?:/\d+)?\s+){4}\d+(?:/\d+)?)'
def norm(s): return tuple(s.split())

# ---- 1. the least axes
def first_lists():
    out = {}; cur = None
    for ln in read(K4 / 'first' / 'closing_fields_out.txt'):
        m = re.match(r'\s+The cube turned by (none|a quarter|a third) \(b = \S+\), axis (\d+): (\d+) classes', ln)
        if m: cur = m.group(1); out[cur] = {}; continue
        m = re.match(r'\s+' + PH + r'\s+order (\d+)\s+(\S+)\s+dim\s+(\d+)\s+five-bar (\S+)\s+ten (\S+)\s+one (\S+)\s+cubic (0|not 0)\s+mixed (0|not 0)', ln)
        if m and cur: out[cur][norm(m.group(1))] = (int(m.group(2)), int(m.group(4)), m.group(5), m.group(6), m.group(7), m.group(8) == '0', m.group(9) == '0')
        if ln.startswith('3. THE STATEMENT'): cur = None
    return out
def second_lists():
    out = {}; cur = None
    for ln in read(K4 / 'second' / 'closing_and_fields_out.txt'):
        m = re.match(r'\s+--- the cube turned by (none|a quarter|a third), b = \S+, axis n = (\d+): (\d+) classes', ln)
        if m: cur = m.group(1); out[cur] = {}; continue
        m = re.match(r'\s+' + PH + r'\s+\|\s+(\d+) \| (.+?)\s+(\d+) \| (\S+) \| (\S+) \| (\S+) \| (True|False)\s+\| (True|False)\s+\| (True|False)\s+\| (True|False)', ln)
        if m and cur: out[cur][norm(m.group(1))] = (int(m.group(2)), int(m.group(4)), m.group(5), m.group(6), m.group(7), m.group(8) == 'True', m.group(9) == 'True')
        if ln.startswith('5. LARGER AXES'): cur = None
    return out
def own_lists():
    out = {}; cur = None
    for ln in read(HERE / 'own_route_out.txt'):
        m = re.match(r'\s+--- turn (none|a quarter|a third), b = \S+, axis (\d+): (\d+) classes', ln)
        if m: cur = m.group(1); out[cur] = {}; continue
        m = re.match(r'\s+' + PH + r'\s+order (\d+)\s+(.+?)\s+dim\s+(\d+)\s+5bar (\S+)\s+10 (\S+)', ln)
        if m and cur: out[cur][norm(m.group(1))] = (int(m.group(2)), int(m.group(4)), m.group(5), m.group(6))
        if ln.startswith('4. THE ANOMALY'): cur = None
    return out
# this reader's own anomaly forms, typed again here
W15 = [tuple(-int(k == i) for k in range(5)) for i in range(5)] + [tuple(int(k in c) for k in range(5)) for c in itertools.combinations(range(5), 2)]
LIN = [[w[i] - w[4] for i in range(4)] for w in W15]
def cubic_zero(h): return all(sum(x * v[a] * v[b] * v[c] for x, v in zip(h, LIN)) == 0 for a, b, c in itertools.combinations_with_replacement(range(4), 3))
def mixed_zero(h): return all(sum(x * v[a] for x, v in zip(h, LIN)) == 0 for a in range(4))
VAL = {'-': -1, '0': 0, '+': 1}
A, B, C = first_lists(), second_lists(), own_lists()
say('1. THE LISTS AT THE LEAST AXES, read from the three kept outputs')
for tn, want in (('none', 3), ('a quarter', 14), ('a third', 42)):
    a, b, c = A.get(tn, {}), B.get(tn, {}), C.get(tn, {})
    keys = set(a) | set(b) | set(c)
    same_keys = set(a) == set(b) == set(c) and len(keys) == want
    same_ab = sum(a.get(k) == b.get(k) for k in keys)
    same_c = sum(a.get(k, (None,) * 7)[:4] == c.get(k) for k in keys)
    anom = sum(k in a and (cubic_zero([VAL[x] for x in a[k][2] + a[k][3]]), mixed_zero([VAL[x] for x in a[k][2] + a[k][3]])) == (a[k][5], a[k][6]) for k in keys)
    say('   turn %-9s: classes in the first, the second, this reader\'s list: %d, %d, %d; the same classes in all three: %s' % (tn, len(a), len(b), len(c), same_keys))
    say('                   first against second (order, dimension, five-bar, ten, one, cubic, mixed): %d of %d lines the same' % (same_ab, len(keys)))
    say('                   first against this reader (order, dimension, five-bar, ten): %d of %d the same; both anomalies computed again from the printed hands: %d of %d as printed' % (same_c, len(keys), anom, len(keys)))
    must(same_keys and same_ab == want and same_c == want and anom == want, 'lists ' + tn)

# ---- 2. the sign on the fibre
def first_sign():
    out = {}; cur = None; on = False
    for ln in read(K4 / 'first' / 'closing_fields_out.txt'):
        if ln.startswith('5. A SIGN'): on = True
        if ln.startswith('6. BESIDE'): on = False
        if not on: continue
        m = re.match(r'\s+The cube turned by (none|a quarter), axis (\d+): (\d+) classes', ln)
        if m: cur = m.group(1); out[cur] = {}; continue
        m = re.match(r'\s+three (.+?)\s+two (.+?)\s+order \d+\s+S\(.+?\)\s+d (\S+)\s+L (\S+)\s+u (\S+)\s+Q (\S+)\s+e (\S+)\s+n (\S+)', ln)
        if m and cur: out[cur][(norm(m.group(1)), norm(m.group(2)))] = tuple(m.group(i) for i in range(3, 9))
    return out
def second_sign():
    out = {}; cur = None
    for ln in read(K4 / 'second' / 'fibre_sign_out.txt'):
        m = re.match(r'\s+--- the cube turned by (none|a quarter), axis (\d+): (\d+) classes', ln)
        if m: cur = m.group(1); out[cur] = {}; continue
        if ln.startswith('3. LARGER AXES'): cur = None
        m = re.match(r'\s+(.+?)\s+\| (.+?)\s+\| S\(.+?\)\s+\d+ \| (\S+) \| (\S+) \| (\S+) \| (\S+) \| (\S+) \| (\S+) \| (True|False)', ln)
        if m and cur: out[cur][(norm(m.group(1)), norm(m.group(2)))] = tuple(m.group(i) for i in range(3, 9))
    return out
S1, S2 = first_sign(), second_sign()
say('')
say('2. THE LISTS WITH THE SIGN OF TYPE 3 + 2 ON THE FIBRE (hands of d, L, u, Q, e and the neutral state)')
for tn, want in (('none', 6), ('a quarter', 50)):
    a, b = S1.get(tn, {}), S2.get(tn, {})
    same = sum(a.get(k) == b.get(k) for k in set(a) | set(b))
    say('   turn %-9s: classes in the first and in the second: %d, %d; lines the same: %d of %d' % (tn, len(a), len(b), same, len(set(a) | set(b))))
    must(len(a) == len(b) == want and same == want, 'sign ' + tn)

# ---- 3. the neutral state on the named runs
def qmul(p, q):
    a, b, c, d = p; e, f, g, h = q
    return (a*e - b*f - c*g - d*h, a*f + b*e + c*h - d*g, a*g - b*h + c*e + d*f, a*h + b*g - c*f + d*e)
def sg(x): x = x % 1; return 0 if x in (0, Q(1, 2)) else (1 if x < Q(1, 2) else -1)
def neutral(word, exact):
    """the hand -S/2 of the neutral state on the run, the doublet's turn being i^k U (exact: k swaps) or i U; U the product of 1 - i and i + j over sqrt 2"""
    W = (1, 0, 0, 0); k = n = 0
    for c in word:
        W = qmul((1, -1, 0, 0), W); n += 1
        if c == 'F': W = qmul((0, 1, 1, 0), W); k += 1; n += 1
    tr2 = Q(W[0] * W[0] * 4, 2 ** n)                                    # (trace of U) squared
    beta = {(4, 1): Q(0), (4, -1): Q(1, 2), (2, 1): Q(1, 8), (2, -1): Q(3, 8), (1, 1): Q(1, 6), (1, -1): Q(1, 3), (0, 0): Q(1, 4)}[(int(tr2), (W[0] > 0) - (W[0] < 0))]
    t = Q(k if exact else 1, 4)
    s = sg(t + beta) + sg(t - beta)
    return {2: '-', -2: '+', 0: '0'}[s], k
rows = []
for ln in read(K4 / 'first' / 'moves_field_out.txt'):
    m = re.match(r'\s+([LF]+)\s+((?:[LP] )+)\s*\| (none|a quarter|a third|a half)\s+\|.*\| \S+ \S+ (\S)\s*$', ln)
    if m: rows.append((m.group(1), m.group(3), m.group(4)))
say('')
say('3. THE NEUTRAL STATE\'S HAND ON THE NAMED RUNS OF UP TO 8 ADDS (the last column of the first computation\'s table of runs)')
must(len(rows) == 42, 'table of runs')
same_iU = sum(neutral(w, False)[0] == h for w, tn, h in rows)
diff = [(w, neutral(w, True)[1], h, neutral(w, True)[0]) for w, tn, h in rows if neutral(w, True)[0] != h]
say('   rows read: %d; with the doublet turned by i U (one i, whatever the number of swaps) this reader gets the printed sign on %d of %d' % (len(rows), same_iU, len(rows)))
say('   with the moves carried exactly, i for each swap (i^k U, k swaps), the sign differs on %d runs; all of them have k = 3 modulo 4: %s' % (len(diff), all(k % 4 == 3 for _, k, _, _ in diff)))
say('   they are: %s' % ', '.join('%s (printed %s, exact %s)' % (w, h, e) for w, k, h, e in diff))
say('   the tick and three ticks, carried exactly: F %s, FFF %s (the same hand; the printed column has %s and %s)' % (
    neutral('F', True)[0], neutral('FFF', True)[0], dict((w, h) for w, _, h in rows)['F'], dict((w, h) for w, _, h in rows)['FFF']))
must(same_iU == 42 and all(k % 4 == 3 for _, k, _, _ in diff) and neutral('F', True)[0] == neutral('FFF', True)[0], 'neutral state')

say('')
say('ALL COMPARISONS AS STATED' if not BAD else 'FAILED: ' + '; '.join(BAD))
(HERE / 'compare_lists_out.txt').write_text('\n'.join(LINES) + '\n')
sys.exit(1 if BAD else 0)
