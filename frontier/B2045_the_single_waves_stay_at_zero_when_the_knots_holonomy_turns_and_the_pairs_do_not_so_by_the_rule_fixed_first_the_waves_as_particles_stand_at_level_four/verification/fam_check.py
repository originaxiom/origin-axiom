# family check: 2 x 0's walls (predicted +-1/6) and the shift relations 2''x15(x) = 2x9(x - 1/12), 2''x2(x) = 2x0(x - 1/12), 2'x3(x) = 2x0(x + 1/12)
import os, sys, json
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from turn_single import sig
if __name__ == '__main__':
    jobs = [("2", 0, x, 0.) for x in (0., .02, .1567, .1767, -.1567, -.1767)]
    jobs += [("2", 9, .0567, 0.), ("2''", 15, .1400, 0.), ("2", 0, -.0533, 0.), ("2''", 2, .0300, 0.), ("2", 0, .1133, 0.), ("2'", 3, .0300, 0.)]
    with Pool(2) as p: res = p.map(sig, jobs, chunksize=1)
    json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fam_check.json'), 'w'))
    for f, i, x, lam, s in res: print('%-3s x %2d  x = %+.4f  s = %.10e' % (f, i, x, s))
