"""(a) The runs that leave the cube unturned, of up to twelve adds: one representative of each class under rotation, with the
quaternion test, whether it is a power of a shorter word, whether it is its own reverse as a cyclic word, and the first
homology of the two-sided closing N from the presentation < a, b | psi(psi(a)) = a, psi(psi(b)) = b >.
Standard library only. Output: runs_out.txt."""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import k7lib as K

def main():
    out = []
    out.append('the lifts: u_L i u_L^-1 = i, u_L j u_L^-1 = j i, u_P exchanges i and j: %s' % K.lifts_are_right())
    total = {}
    rows = []
    for n in range(1, 13):
        cl = K.classes(n)
        total[n] = len(cl)
        for run in cl:
            if K.unturned(run):
                rows.append(run)
    out.append('classes of odd runs under rotation, adds 1 to 12: ' + ' '.join('%d:%d' % (n, total[n]) for n in range(1, 13)))
    out.append('runs that leave the cube unturned, up to 12 adds: %d classes; by adds: %s' % (
        len(rows), ' '.join('%d:%d' % (n, sum(1 for r in rows if len(r) == n)) for n in sorted({len(r) for r in rows}))))
    out.append('')
    out.append('run (least rotation, F before L)\tadds\tname in the record\tpower of\town reverse\tpsi modulo 2 is the identity\tH_1(N)\tthree classes modulo 2')
    for run in rows:
        base, k = K.root(run)
        rec = [r for r in K.rotations(run) if r in K.RECORD_NAME]
        rev = K.reverse_class(run)
        own = rev in K.rotations(run)
        p = K.psi_words(run)
        (m11, m12), (m21, m22) = K.exponent_matrix(p)
        mod2 = (m11 % 2, m12 % 2, m21 % 2, m22 % 2) == (1, 0, 0, 1)
        h = K.homology_of_closing(run)
        three = (h[0] % 2 == 0 and h[1] % 2 == 0)
        out.append('%s\t%d\t%s\t%s\t%s\t%s\tZ/%d + Z/%d\t%s' % (
            run, len(run), rec[0] if rec else '-',
            ('(%s)^%d, a turn of order %d' % (base, k, K.turn_order(base))) if k > 1 else 'no',
            'yes' if own else 'no (reverse: %s)' % min(K.rotations(rev)), 'yes' if mod2 else 'no', h[0], h[1], 'yes' if three else 'no'))
    out.append('')
    out.append('the two checks named in the task: H_1 for F F F is Z/%d + Z/%d; for L L F L L F L L F it is Z/%d + Z/%d' % (
        K.homology_of_closing('FFF') + K.homology_of_closing('LLFLLFLLF')))
    # every run with psi = identity modulo 2 that is NOT unturned, to show that the quaternion test asks for more
    more = [r for n in range(1, 13) for r in K.classes(n)
            if not K.unturned(r) and tuple(x % 2 for row in K.exponent_matrix(K.psi_words(r)) for x in row) == (1, 0, 0, 1)]
    out.append('odd runs of up to 12 adds whose psi is the identity modulo 2 and whose lift is not +-1: %d' % len(more))
    text = '\n'.join(out) + '\n'
    (HERE / 'runs_out.txt').write_text(text)
    sys.stdout.write(text)

if __name__ == '__main__':
    main()
