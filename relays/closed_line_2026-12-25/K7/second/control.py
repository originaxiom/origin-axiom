"""A control that must fail. The planted error: the class of a word is read with the exponent sums of a and b exchanged
(three_lengths.word_class). On L F F L F F F F F the run's reversal exchanges the classes of a and a b and keeps that of b, and
the two least lengths in the classes it exchanges are equal. With the classes misread the equal pair is no longer the pair
the symmetry exchanges, and the generators a and b no longer have the classes (1, 0) and (0, 1). The script exits 1 when the
planted error is detected, as it must be; it exits 0 if the check cannot tell."""
import pathlib, sys, warnings
warnings.filterwarnings('ignore')
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import three_lengths as TL
import decisive as D

RUN = 'LFFLFFFFF'

def main():
    hol = TL.load_holonomy()[RUN]
    right = TL.analyse(RUN, hol)
    if 'error' in right or not D.symmetry_agrees(RUN, D.triple(right)) or not right['gen_class_ok']:
        print('control: the check does not pass without the planted error; the control says nothing')
        return 0
    honest = TL.word_class
    TL.word_class = lambda label: honest(label)[::-1]            # the planted error
    try:
        wrong = TL.analyse(RUN, hol)
    finally:
        TL.word_class = honest
    t = D.triple(wrong)
    detected = (not D.symmetry_agrees(RUN, t)) and (not wrong['gen_class_ok'])
    if detected:
        print('control: with the classes of a and b misread, the least lengths on %s read a %s, b %s, ab %s; the pair the '
              'reversal exchanges (a, ab) is no longer the equal pair, and a, b no longer have the classes (1, 0), (0, 1): '
              'the check can fail' % (RUN, TL.f6(t['a'][0]), TL.f6(t['b'][0]), TL.f6(t['ab'][0])))
        return 1
    print('control did not fail: the check cannot tell the two readings apart')
    return 0

if __name__ == '__main__':
    sys.exit(main())
