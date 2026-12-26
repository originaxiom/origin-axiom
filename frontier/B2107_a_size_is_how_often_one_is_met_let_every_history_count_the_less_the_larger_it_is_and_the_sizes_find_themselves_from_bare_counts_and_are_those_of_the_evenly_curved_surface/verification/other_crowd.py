"""The control: the same two countings, but the others are picked by their number of letters and not by their size.   python3 other_crowd.py [N ...]"""
import itertools, sys
from math import log
import counted as c, inside_outside as io
def by_letters(N):
    out = []
    for n in range(2, N + 1):
        for w in itertools.product('lr', repeat=n):
            w = ''.join(w)
            if 'l' in w and 'r' in w and w == min(w[i:] + w[:i] for i in range(n)) and all(w != w[i:] + w[:i] for i in range(1, n)): out.append(w)
    return out
def over(R, longest=60):
    """crossings over what the growth says, lr being one"""
    o = c.crossed(c.WHO, R, longest); k = o['lr']/log(io.inside('lr')); return {w: o[w]/k/log(io.inside(w)) for w in c.WHO}
if __name__ == '__main__':
    for N in map(int, sys.argv[1:] or ['9', '11']): R = by_letters(N); print('all %4d rings of up to %2d letters  : crossed over what the growth says:' % (len(R), N), ' '.join('%s %.3f' % z for z in over(R, 30).items()), flush=True)
    R = c.rings(45); print('all %4d rings with a trace of 45   : crossed over what the growth says:' % len(R), ' '.join('%s %.3f' % z for z in over(R).items()))
