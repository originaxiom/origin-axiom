"""The same lengths from SnapPy's other algorithm, which builds no Dirichlet domain (package K7, first
computation), for task (d).

SnapPy has a second way to list closed geodesics (its method length_spectrum_alt): it tiles from the
triangulation itself, with every tetrahedron positively oriented, and gives all geodesics up to a length.  It is
used here on the kept triangulations (on one run another one: see ALTERNATIVE) at 100 bits, up to just above
the largest of the run's three least lengths,
and its list, split by the triangulation's own sign characters, is laid beside the list that three_lengths.py
gets from the Dirichlet domain of the same triangulation.  Not interval arithmetic: numerically, like the first.

Slow: about a quarter of an hour here for the nine runs.  python3 second_algorithm.py RUN ... does only the
runs named.

Needs SnapPy.  Writes second_algorithm_out.txt (when run for all nine).  No data.
"""
import sys

import snappy

import closings as C
import hyperbolic as HY
import name_classes as NC
import three_lengths as TL
from list_runs import unturned_runs

MARGIN = 0.02
BITS = 100
# On the kept triangulation of this run (the bundle's own) the second algorithm stops with an error of its own
# ("the line fixed by the given word could not be moved ..."), at 100, 150, 212 and 300 bits.  Another
# triangulation with every tetrahedron positively oriented is used for it, found by the search of
# find_triangulations.py (a dual curve drilled and filled back); hyperbolic.enclose() is asked about it here too.
ALTERNATIVE = {'FFFFFLFFL': 'tLLLvAQwzPvQQkacefhkjihlnonqqrqrssnkvvxaxmsajbspemepjj_DecD(1,0)'}


def one(run, kept, marks):
    sig = ALTERNATIVE.get(run, kept[run])
    _, _, named, _ = TL.named_and_unnamed(run, kept, marks)
    A = TL.split(named)
    top = max(A[c][0][0] for c in TL.ORDER) + MARGIN
    cut = lambda lists: {c: [x for x in v if x[0] < top - 1e-6] for c, v in lists.items() if [x for x in v if x[0] < top - 1e-6]}
    QH = snappy.ManifoldHP(sig)
    G, sq = TL.spectrum(QH)
    chars = TL.sign_characters(G)
    val = lambda w: tuple(sum(ch[abs(x) - 1] for x in NC.to_ints(w)) % 2 for ch in chars)
    B = cut(TL.split([(val(w), length, twist) for (length, twist, w) in sq]))
    Q = snappy.Manifold(sig)
    found = [(val(g.word), float(g.length.real()), float(g.length.imag())) for g in Q.length_spectrum_alt(max_len=top, bits_prec=BITS)]
    D = cut(TL.split(found))
    extra = ''
    if run in ALTERNATIVE:
        good = HY.enclose(sig)['enclosed'] and bool(Q.is_isometric_to(C.closing(run))) and abs(float(QH.volume()) - float(C.closing(run, high=True).volume())) < 1e-9
        extra = ' (on another positively oriented triangulation than the kept one; its structure is enclosed and SnapPy finds it isometric to the closing: %s)' % ('yes' if good else 'NO')
        if not good:
            D = {}
    return top, B, D, extra


def main():
    kept = C.stored_triangulations()
    marks = NC.read_markings()
    runs = [r for r in unturned_runs(11) if r in kept]
    chosen = [r for r in runs if r in sys.argv[1:]] if len(sys.argv) > 1 else runs
    out = ['SnapPy\'s second algorithm (no Dirichlet domain) at %d bits on the kept triangulations, beside the Dirichlet domain\'s list.' % BITS, '']
    ok = True
    for run in chosen:
        try:
            top, B, D, extra = one(run, kept, marks)
        except Exception as err:
            ok = False
            out.append('%-11s the second algorithm stopped with an error (%s)' % (run, type(err).__name__))
            print(out[-1], flush=True)
            continue
        same = B == D and len(D) >= 3
        ok = ok and same
        out.append('%-11s up to %s: %d closed geodesics by the second algorithm, %d by the Dirichlet domain; the same lengths and twists to 6 places, class by class: %s; least length in each of the three classes: %s%s' % (
            run, C.r6(top), sum(len(v) for v in D.values()), sum(len(v) for v in B.values()), 'yes' if same else 'NO',
            ', '.join(sorted(C.r6(D[c][0][0]) for c in D if c != (0, 0))), extra))
        print(out[-1], flush=True)
    out.append('')
    out.append('the two algorithms give the same lists on every run: %s' % ('yes' if ok else 'NO'))
    print(out[-1])
    if chosen == runs:
        (C.H / 'second_algorithm_out.txt').write_text('\n'.join(out) + '\n')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
