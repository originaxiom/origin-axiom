"""How many real numbers are free on B2094's list, as books write a theory?  The program is B2095's (numbers_two.py), the list is this page's: five letters whose angles are 1, 1, 1, 3, 3 of 6.
A letter goes to k letters, no divergence: it stands on the constant if T does +1 to it, on the volume if T does -1 to it.  Ordinary, or a change of the law, as in B2095.
All 45 are ordinary, none is a change of the law.  Counted with one family, as the history has it, and with three put in; all that stands as scalars, and only what stands on the volume.   python3 numbers_of_the_list.py"""
import pathlib, sys
from collections import Counter
HERE = pathlib.Path(__file__).resolve().parent; (NEXT,) = HERE.parents[1].glob('B2095_*/verification'); sys.path.insert(0, str(NEXT))
import numbers_two as nt, whole_list_two as w
ANGLES = (1, 1, 1, 3, 3)
def standing(k, half):
    """half 0: on the constant; half 3: on the volume"""
    a = lambda s: sum(ANGLES[i] for i in s) % 6; W = Counter(w.weight(s, x) for s in w.sub(k) for x in range(5) if (a(s) - ANGLES[x]) % 6 == half)
    if k: W.subtract(Counter(w.weight(s) for s in w.sub(k - 1) if a(s) == half))
    assert not W or min(W.values()) >= 0; return +W
def the_list(ordinary):
    return [('letters, one to %d, on the %s' % (k, what), 1, standing(k, half)) for what, deg, half in (('constant', 0, 0), ('volume', 3, 3)) for k in range(5) if ((deg + k + 1) % 2 == 0) == ordinary and standing(k, half)]
def numbers(say=True):
    """[one family, all; three, all; one family, only what is on the volume; three]"""
    out = []
    rows = the_list(True) + the_list(False)
    for name, rows in (('all that stands as scalars', rows), ('only what is on the volume', [r for r in rows if r[0].endswith('volume')])):
        real, cplx = nt.gather(rows, False)
        for n in (1, 3): out.append(nt.count('%s, families: %d' % (name, n), {r: n for r in nt.SMN}, real, cplx, say=say))
    return out
if __name__ == '__main__':
    for o in (True, False): [print('%-22s %-34s %2d  %s' % ('ordinary' if o else 'a change of the law', what, sum(W.values()), w.write(w.kinds(W)))) for what, _, W in the_list(o)]
    print('free numbers:', numbers())
