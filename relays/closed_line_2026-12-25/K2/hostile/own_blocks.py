"""K2, the hostile reader: the list of five, from the letters alone (standard library; exact; no data).

A rule in two clauses.  It is a reading of a picture and NOT a proof.  The cover word is an alternating braid on
three strands (L -> the first generator, R -> the inverse of the second); the closed space's manifold cover of
degree 2n is the double cover of the three-sphere branched along the closure of that braid done n times; what
that closure looks like depends on the number K of block pairs L^a R^b in the cyclic word done n times:
    K at most 2:                         the closure is a sum of links, or is cut by spheres that meet it four
                                         times: the cover is not hyperbolic.  THIS clause is in the reader's
                                         expectations, written before the two folders were opened; it named
                                         L F and L L L L L F.
    K = 3 with blocks (p, 1, 1), (1, q, 1): the Borromean rings with two opposite twist regions.  This clause was
                                         written AFTER the list was seen, from the three members F, F F F and
                                         L L L L F F F: it describes them, it did not predict them.
    otherwise:                           expected hyperbolic.
The script computes K and the blocks for the 28 runs with a hand and compares the rule's list with the list
both kept tables give.  It also prints the three hyperbolic closings with K = 3, which are the three with the
least n times length in both tables.
Writes own_blocks_out.txt.  Exit status 0 if the rule's list is the tables' list.
"""
import itertools
import pathlib
import sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent


def classes(maxadds=8):
    out = []
    key = lambda s: s.replace('L', '0').replace('F', '1')
    for m in range(1, maxadds + 1):
        seen = set()
        for bits in itertools.product('LF', repeat=m):
            if bits.count('F') % 2 == 0:
                continue
            w = ''.join(bits)
            rep = min((w[i:] + w[:i] for i in range(m)), key=key)
            if rep not in seen:
                seen.add(rep)
                out.append(rep)
    return out


def mmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


R_L = [[1, 0, 0], [0, 0, 1], [0, -1, 0]]
R_P = [[0, 1, 0], [1, 0, 0], [0, 0, -1]]
ID3 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]


def least_axis(run):
    C = ID3
    for c in run.replace('F', 'LP'):
        C = mmul(R_L if c == 'L' else R_P, C)
    CC = mmul(C, C)
    if CC == ID3 and C != ID3:
        return None
    n, M = 1, CC
    while M != ID3:
        M, n = mmul(M, CC), n + 1
    return n


def cover_word(run):
    w, flip = '', False
    for c in run.replace('F', 'LP') * 2:
        if c == 'P':
            flip = not flip
        else:
            w += 'R' if flip else 'L'
    return w


def blocks(w):
    """The cyclic word as block pairs (a_1, b_1), ..., (a_K, b_K): L^a1 R^b1 ... L^aK R^bK."""
    n = len(w)
    s = next(i for i in range(n) if w[i] == 'L' and w[i - 1] == 'R')
    w = w[s:] + w[:s]
    out, i = [], 0
    while i < n:
        a = 0
        while i < n and w[i] == 'L':
            a, i = a + 1, i + 1
        b = 0
        while i < n and w[i] == 'R':
            b, i = b + 1, i + 1
        out.append((a, b))
    return out


def borromean_pattern(bl):
    """K = 3 and, up to rotation, a = (p, 1, 1), b = (1, q, 1)."""
    if len(bl) != 3:
        return None
    for r in range(3):
        a = [bl[(r + i) % 3][0] for i in range(3)]
        b = [bl[(r + i) % 3][1] for i in range(3)]
        if a[1] == a[2] == 1 and b[0] == b[2] == 1:
            return a[0] + 1, b[1] + 1
    return None


def read(path, col):
    lines = path.read_text().strip().split('\n')
    head = lines[0].split('\t')
    return {r.split('\t')[0]: r.split('\t')[head.index(col)] for r in lines[1:]}


def main():
    out, rule, k3 = [], [], []
    for run in classes():
        n = least_axis(run)
        if n is None:
            continue
        bl = blocks(cover_word(run) * n)
        pat = borromean_pattern(bl)
        if len(bl) <= 2:
            verdict = 'not hyperbolic (K at most 2)'
            rule.append(run)
        elif pat:
            verdict = 'not hyperbolic (cone points %d, %d over the projective plane)' % pat
            rule.append(run)
        else:
            verdict = 'expected hyperbolic'
            if len(bl) == 3:
                k3.append(run)
        out.append('%-9s n=%d  K=%-2d blocks L: %s R: %s  %s' % (run, n, len(bl), tuple(a for a, _ in bl), tuple(b for _, b in bl), verdict))
    tables = []
    for sub, col in (('first', 'geometry'), ('second', 'geometry')):
        g = read(HERE.parent / sub / 'closings_table.tsv', col)
        tables.append(sorted(r for r in g if g[r] not in ('hyperbolic', '-')))
    ok = sorted(rule) == tables[0] == tables[1]
    out.append('')
    out.append('the rule\'s list: %s' % ', '.join(rule))
    out.append('the list of both kept tables: %s; the same: %s' % (', '.join(sorted(tables[0], key=lambda r: (len(r), r))), 'yes' if ok else 'no'))
    out.append('hyperbolic with K = 3 (every block longer than 1): %s' % ', '.join(k3))
    text = '\n'.join(out) + '\n'
    (HERE / 'own_blocks_out.txt').write_text(text)
    sys.stdout.write(text)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
