"""ab is not ba.  What has to be put beside them so that, closed to a ring, nobody can tell which of the two it was?
Tried on EVERY word of two letters up to a length, with nothing said about moves, histories or mending.  Then compared with what histories write (break_and_mend.py).   python3 reconcile.py"""
import itertools
from math import gcd
from break_and_mend import written
def same_ring(u, v): return len(u) == len(v) and v in u + u
def answers(n): return {w for w in map(''.join, itertools.product('ab', repeat=n)) if same_ring('ab' + w, 'ba' + w)}
def histories(n):
    """all that the rule writes with n letters, by every sequence of choices"""
    out = set(); todo = [()]
    while todo:
        c = todo.pop(); w = written(c)[0]
        if len(w) == n: out.add(w)
        if len(w) < n: todo += [c + ('a',), c + ('b',)]
    return out
def main(N=15):
    print('letters put beside | words tried | that make ab and ba one ring | written by a history | the same? | numbers below n + 2 with no factor in common with it')
    for n in range(N + 1):
        A, H = answers(n), histories(n); print('%18d | %11d | %28d | %20d | %9s | %d' % (n, 2**n, len(A), len(H), A == H, sum(gcd(k, n + 2) == 1 for k in range(1, n + 2))))
    print('with up to four letters:', [sorted(answers(n)) for n in range(5)])
    print('how the ring is parted (a, b), five letters in all:', sorted({(('ab' + w).count('a'), ('ab' + w).count('b')) for w in answers(3)}), {w: (('ab' + w).count('a'), ('ab' + w).count('b')) for w in sorted(answers(3))})
if __name__ == '__main__': main()
