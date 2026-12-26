"""From inside: do a history again and again and count what the two records hold; by how much do they grow with each round?  From outside: how often do all rings with a trace of at most X cross it?
Nothing else goes in: letters are counted on the one side and crossings on the other.   python3 inside_outside.py [X]"""
import sys
from math import log
import counted as c
def inside(w, rounds=40):
    """two records of one and one; l adds the second to the first, r the first to the second; the growth of their sum in one round, late"""
    a, b = 1, 1; was = 0
    for _ in range(rounds):
        was = a + b
        for x in w: a, b = (a + b, b) if x == 'l' else (a, a + b)
    return (a + b)/was
if __name__ == '__main__':
    X = int(sys.argv[1]) if len(sys.argv) > 1 else 45; R = c.rings(X); out = c.crossed(c.WHO, R); k = out['lr']/log(inside('lr'))
    print('rings with a trace of at most %d: %d' % (X, len(R)))
    for w in c.WHO: g = inside(w); print('%-6s inside: one round makes the records %8.4f times as many ; outside: crossed %6d times ; and as many as the logarithm of the one says, measured by lr: %8.1f' % (w, g, out[w], k*log(g)))
