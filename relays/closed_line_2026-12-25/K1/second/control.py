"""K1, second computation: the control.

It plants ONE error in the stored tables, in memory only (no file is changed), and runs the same checks as
decisive.py on the altered tables. The checks must refuse the altered tables; this script then prints what was
refused and exits with status 1, without a traceback. If the planted error were NOT caught it would exit with 0 and
say so: that would mean the checks decide nothing.

    python3 control.py        the default planted error, number 1
    python3 control.py 2      another one;  also 3, 4

1. k = 8, the witness of infinity: in the stored action of G_8 on 10 points the images of points 1 and 2 under T are
   exchanged. The table is then still three permutations, but a relator no longer closes.
2. k = 7, the finite order: in the stored table of G_7 over <T> (29 cosets) the images of cosets 3 and 4 under B are
   exchanged. The table then differs from the enumeration made here.
3. k = 10, the homomorphism onto Z: the value on one edge of the homomorphism found for the stored subgroup of
   index 11 is raised by 1. The sum round a relator is then not 0.
4. k = 8 again, the abelian invariants: the stored line says [0, 4]; it is replaced by [4, 4] (a finite group).
"""
import sys

sys.dont_write_bytecode = True

import decisive as D  # noqa: E402


def altered_tables(which):
    info, tables = D.read_tables(D.HERE / 'gap_tables_out.txt')
    if which == 1:
        col = tables[8, 'H']['T']
        col[0], col[1] = col[1], col[0]
        return 'k = 8: two images under T exchanged in the stored action on 10 points', \
            lambda: D.check_infinite(8, tables[8, 'H'], [0, 4])
    if which == 2:
        col = tables[7, 'T']['B']
        col[2], col[3] = col[3], col[2]

        def run():
            E = D.Enumeration(D.GENS, D.relators(7), ['T'])
            D.need(E.run(), 'enumeration did not close')
            D.need(D.standard(tables[7, 'T']) == D.standard(E.table(D.GENS)),
                   'the stored table of G_7 over <T> differs from the enumeration made here')
        return 'k = 7: two images under B exchanged in the stored table over <T>', run
    if which == 3:
        res = D.check_infinite(10, tables[10, 'H'], [0, 2, 5])           # passes on the true table
        weight = dict(res['weight'])
        edge = sorted(weight)[0]
        weight[edge] += 1
        return 'k = 10: the homomorphism onto Z raised by 1 on the edge (point %d, %s)' % (edge[0] + 1, edge[1]), \
            lambda: D.check_homomorphism(tables[10, 'H'], D.relators(10), weight)
    if which == 4:
        return 'k = 8: the stored abelian invariants [0, 4] replaced by [4, 4]', \
            lambda: D.check_infinite(8, tables[8, 'H'], [4, 4])
    raise SystemExit('unknown planted error: use 1, 2, 3 or 4')


def main():
    which = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    what, run = altered_tables(which)
    try:
        run()
    except D.CheckFailure as err:
        print('CONTROL %d: planted error: %s.' % (which, what))
        print('CONTROL %d: the check refused it: %s. Exit status 1.' % (which, err))
        return 1
    print('CONTROL %d: planted error: %s.' % (which, what))
    print('CONTROL %d: NOT CAUGHT. The checks passed on altered tables. Exit status 0.' % which)
    return 0


if __name__ == '__main__':
    sys.exit(main())
