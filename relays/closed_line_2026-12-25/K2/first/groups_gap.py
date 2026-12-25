"""The closed runs' groups in a second program, GAP (package K2, first computation).

Writes the GAP input groups_gap.g (the presentations come from runs.py), runs "gap -q --quitonbreak groups_gap.g",
and writes groups_gap_out.txt: GAP's lines, and a comparison with the kept table closings_table.tsv.

GAP (4.12.1 was used) computes, by its own coset enumeration and its own rewriting of subgroup presentations:
  for each of the 28 closings, the abelian invariants of Gamma(run, n), of the kernel of T -> Z/2 (the two-sided
  closing) and of the kernel of T -> Z/2n (the cyclic cover);
  for the five closings that are not hyperbolic, the indices and finite quotients that shapes_exact.py uses.
Needs GAP.  No data.
"""
import pathlib
import subprocess
import sys

import runs as R

H = pathlib.Path(__file__).resolve().parent


def gap_word(w):
    return '*'.join('abT'[abs(g) - 1] + ('^-1' if g < 0 else '') for g in w) if w else 'a^0'


def prime_powers(n):
    out, p = [], 2
    while n > 1:
        q = 1
        while n % p == 0:
            n //= p
            q *= p
        if q > 1:
            out.append(q)
        p += 1
    return out


def from_table(s):
    """'Z/2 + Z/12' -> the sorted list of prime powers, 0 for each Z."""
    out = []
    for part in s.split(' + '):
        if part == 'Z':
            out.append(0)
        elif part != '0':
            out.extend(prime_powers(int(part[2:])))
    return sorted(out)


def main():
    table = [l.split('\t') for l in (H / 'closings_table.tsv').read_text().strip().split('\n')]
    rows = {r[0]: dict(zip(table[0], r)) for r in table[1:]}
    hand = [r for r in rows if rows[r]['n'] != '-']
    g = ['SizeScreen([4000, 24]);;', 'F := FreeGroup("a","b","T");; a := F.1;; b := F.2;; T := F.3;;',
         'ker := function(G, k) local C; C := CyclicGroup(IsPermGroup, k); return Kernel(GroupHomomorphismByImages(G, C, [G.1, G.2, G.3], [One(C), One(C), C.1])); end;;']
    for run in hand:
        n = int(rows[run]['n'])
        g.append('G := F / [%s];;' % ', '.join(gap_word(w) for w in R.relators(run, n)))
        g.append('Print("%s ", AbelianInvariants(G), " ", AbelianInvariants(ker(G, 2)), " ", AbelianInvariants(ker(G, %d)), "\\n");' % (run, 2 * n))
    five = [
        ('F', 3, ['Print("F3 index of <aa, bb, abab>: ", Index(G, Subgroup(G, [G.1^2, G.2^2, (G.1*G.2)^2])), "\\n");',
                  'Q := G / [G.1^2, G.2^2];; Print("F3 quotient by aa, bb: order ", Size(Q), ", small group ", IdGroup(Image(IsomorphismPermGroup(Q))), "\\n");']),
        ('FFF', 1, ['Print("FFF1 index of <aa, bb, abab>: ", Index(G, Subgroup(G, [G.1^2, G.2^2, (G.1*G.2)^2])), "\\n");',
                    'Q := G / [G.1^2, G.2^2, (G.1*G.2)^2];; Print("FFF1 quotient by aa, bb, abab: order ", Size(Q), ", small group ", IdGroup(Image(IsomorphismPermGroup(Q))), "\\n");']),
        ('LF', 2, ['K := Subgroup(G, [G.1^2, G.2^2, (G.1*G.3)^2]);; Print("LF2 index of <aa, bb, aTaT>: ", Index(G, K), ", its abelian invariants ", AbelianInvariants(K), "\\n");']),
        ('LLLLFFF', 1, ['Q := G / [G.1^6];; Print("LLLLFFF1 quotient by a^6: abelian invariants ", AbelianInvariants(Q), "\\n");',
                        'D := F / [a^6, T^2, (b*T)^2, Comm(b*T, T*a)];; Print("the disc with cone points 2 and 6 and a mirror boundary: abelian invariants ", AbelianInvariants(D), "\\n");',
                        'Print("LLLLFFF1 quotient by a^6, subgroups of index up to 4, by index: ", List([1..4], i -> Number(LowIndexSubgroupsFpGroup(Q, 4), s -> Index(Q, s) = i)), "\\n");',
                        'Print("the disc with cone points 2 and 6, subgroups of index up to 4, by index: ", List([1..4], i -> Number(LowIndexSubgroupsFpGroup(D, 4), s -> Index(D, s) = i)), "\\n");']),
        ('LLLLLF', 2, ['Print("LLLLLF2 kernel of T -> Z/4: abelian invariants ", AbelianInvariants(ker(G, 4)), "\\n");',
                       'P := F / [(a*b^6)^6*a^6, (b*a^-6)^6*b^6, T];; Print("the presentation by hand of that kernel: abelian invariants ", AbelianInvariants(P), "\\n");']),
    ]
    for run, n, cmds in five:
        g.append('G := F / [%s];;' % ', '.join(gap_word(w) for w in R.relators(run, n)))
        g.extend(cmds)
    g.append('QUIT;')
    (H / 'groups_gap.g').write_text('\n'.join(g) + '\n')
    try:
        r = subprocess.run(['gap', '-q', '--quitonbreak', 'groups_gap.g'], cwd=H, capture_output=True, text=True, timeout=1200, stdin=subprocess.DEVNULL)
    except (OSError, subprocess.TimeoutExpired) as e:
        print('GAP could not be run: %s' % type(e).__name__)
        return 1
    lines = [l for l in r.stdout.split('\n') if l.strip() and not l.startswith('#I')]
    out, same = [], 0
    for l in lines:
        run = l.split(' ')[0]
        if run in rows and '[' in l:
            parts = [sorted(int(x) for x in p.strip(' []').split(',') if x.strip()) for p in l[len(run):].split(']')[:3]]
            want = [from_table(rows[run][c]) for c in ('first_homology_of_the_runs_group', 'first_homology', 'first_homology_of_cyclic_cover')]
            same += (parts == want)
        out.append('GAP: ' + l)
    out.append('abelian invariants of the run\'s group, of the two-sided closing and of the cyclic cover: GAP and the table agree on %d of %d closings' % (same, len(hand)))
    text = '\n'.join(out) + '\n'
    (H / 'groups_gap_out.txt').write_text(text)
    sys.stdout.write(text)
    return 0 if same == len(hand) else 1


if __name__ == '__main__':
    sys.exit(main())
