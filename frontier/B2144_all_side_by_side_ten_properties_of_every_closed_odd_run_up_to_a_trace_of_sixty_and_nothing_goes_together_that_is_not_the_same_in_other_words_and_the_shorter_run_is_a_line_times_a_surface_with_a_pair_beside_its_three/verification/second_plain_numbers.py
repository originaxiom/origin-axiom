"""B2144: which open shapes are arithmetic, a second time: not from a list out of books, but from the shapes.
Necessary for arithmetic: every corner shape lies in one imaginary quadratic field, so twice its real part and the
square of its length are plain fractions.  Shapes to 60 digits.   python3 second_plain_numbers.py PART PARTS"""
import json, sys, warnings; warnings.filterwarnings('ignore')
from fractions import Fraction as F
import snappy
part, parts = int(sys.argv[1]), int(sys.argv[2]); D = json.load(open('table_60.json'))[part::parts]; yes = []; wrong = []
def word(ms):
    w, flip = '', False
    for m in ms*2: w += ('R' if flip else 'L')*m; flip = not flip
    return w
def plain(x):                                              # a fraction with a small denominator, to 40 digits
    a = F(str(x).replace(' ', '')); f = a.limit_denominator(10**6); return abs(a - f) < F(1, 10**40)
for d in D:
    if d['run'] == [1]: M = snappy.Manifold('b++LR')
    else: M = snappy.Manifold('b++' + word(d['run']))
    s = M.tetrahedra_shapes('rect', bits_prec=220)
    q = all(plain((2*z.real())) and plain((z.real()*z.real() + z.imag()*z.imag())) for z in s)
    if q: yes.append(d['run'])
    if q != d['plain_field']: wrong.append(d['run'])
print('part', part, len(D), 'runs; in a quadratic field:', yes, '; not as in the table:', wrong)
