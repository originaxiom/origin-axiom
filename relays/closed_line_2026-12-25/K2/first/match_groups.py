"""Is SnapPy's filled bundle the two-sided closing of the run?  A comparison of two groups (package K2, first computation).

For each of the 28 runs with a hand, least axis n:
  (1) the group SnapPy reads off its triangulation of 'b++' + w filled by (n p, n q), (p, q) the slope found as
      "primitive, meets the longitude once, translation perpendicular to the longitude's";
  (2) the subgroup < a, b, S = T T > of Gamma(run, n), written from the definition:
      < a, b, S | S a S^-1 = psi(psi(a)), S b S^-1 = psi(psi(b)), S^n = 1 >   (runs.py).
GAP lists, for both, the subgroups of index up to 4 up to conjugacy, each with its index and abelian invariants;
the two sorted lists are compared.  Equal lists do not prove the groups isomorphic; unequal lists would prove that
the slope, the cover word or the presentation is wrong.  First homology alone cannot see the slope (the longitude
is a commutator); these lists can.  As a control the same is done with the slope moved by one longitude, for the
tick: the lists must then differ.

Writes match_groups_out.txt (the GAP input match_groups.g is written, run and removed: it holds SnapPy's
presentations and is long).  Needs SnapPy and GAP.  No data.
"""
import warnings
warnings.filterwarnings('ignore')
import pathlib
import subprocess
import sys

import snappy

import runs as R
from closings_snappy import slopes

H = pathlib.Path(__file__).resolve().parent


def gap_word(w, names):
    return '*'.join(names[abs(g) - 1] + ('^-1' if g < 0 else '') for g in w)


def snappy_word(s):
    return '*'.join('x%d' % (ord(c.lower()) - 96) + ('^-1' if c.isupper() else '') for c in s)


def main():
    runs = [R.name(b) for b in R.classes() if R.turn(R.name(b))[1] is not None]
    g = ['SizeScreen([4000, 24]);;',
         'sig := function(G) return SortedList(List(LowIndexSubgroupsFpGroup(G, 4), s -> [Index(G, s), AbelianInvariants(s)])); end;;',
         'F := FreeGroup("a","b","S");; a := F.1;; b := F.2;; S := F.3;;']
    cases = [(run, R.turn(run)[1], 0) for run in runs] + [('F', 3, 1)]
    for run, n, shift in cases:
        M = snappy.Manifold('b++' + R.cover_word(run))
        l, c = slopes(M)
        c = (c[0] + shift * l[0], c[1] + shift * l[1])
        M.dehn_fill((n * c[0], n * c[1]), 0)
        G = M.fundamental_group()
        k = G.num_generators()
        g.append('Y := FreeGroup(%d);; %s' % (k, ' '.join('x%d := Y.%d;;' % (i, i) for i in range(1, k + 1))))
        g.append('A := sig(Y / [%s]);;' % ', '.join(snappy_word(r) for r in G.relators()))
        g.append('B := sig(F / [%s]);;' % ', '.join(gap_word(w, 'abS') for w in R.relators_two_sided(run, n)))
        g.append('Print("%s %d %d ", Length(A), " ", A = B, "\\n");' % (run, n, shift))
    g.append('QUIT;')
    (H / 'match_groups.g').write_text('\n'.join(g) + '\n')
    try:
        r = subprocess.run(['gap', '-q', '--quitonbreak', 'match_groups.g'], cwd=H, capture_output=True, text=True, timeout=1400, stdin=subprocess.DEVNULL)
    except (OSError, subprocess.TimeoutExpired) as e:
        print('GAP could not be run: %s' % type(e).__name__)
        return 1
    (H / 'match_groups.g').unlink()
    out, same, moved = [], 0, None
    for l in r.stdout.split('\n'):
        p = l.split()
        if len(p) != 5 or p[4] not in ('true', 'false'):
            continue
        if p[2] == '0':
            same += (p[4] == 'true')
            out.append('%-9s axis %s: %s classes of subgroups of index up to 4; the two lists of (index, abelian invariants) are equal: %s' % (p[0], p[1], p[3], 'yes' if p[4] == 'true' else 'no'))
        else:
            moved = p[4]
            out.append('control, the tick with the slope moved by one longitude: the two lists are equal: %s' % ('yes' if p[4] == 'true' else 'no'))
    out.append('SnapPy\'s filled bundle and the subgroup < a, b, T T > of the run\'s group give equal lists on %d of %d closings; the control differs: %s' % (
        same, len(runs), 'yes' if moved == 'false' else 'no'))
    text = '\n'.join(out) + '\n'
    (H / 'match_groups_out.txt').write_text(text)
    sys.stdout.write(text)
    return 0 if same == len(runs) and moved == 'false' else 1


if __name__ == '__main__':
    sys.exit(main())
