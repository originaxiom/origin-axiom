"""ab is not ba.  Which things, put beside them and closed to a ring, still know which of the two it was?  And what is the least ring that can be told from itself read backwards?
Tried on every word up to a length.   python3 who_remembers.py"""
import itertools
from reconcile import same_ring, histories
words = lambda n: map(''.join, itertools.product('ab', repeat=n))
ring = lambda w: min(w[i:] + w[:i] for i in range(len(w)))
def gaps(w):
    """the numbers of a between one b and the next, round the ring"""
    k = w.index('b'); v = w[k:] + w[:k]; return tuple(len(x) for x in v.split('b')[1:])
def main():
    print('1. things that read the same both ways, put beside ab and beside ba, closed to a ring')
    for n in range(0, 12):
        S = [w for w in words(n) if w == w[::-1]]; forget = [w for w in S if same_ring('ab' + w, 'ba' + w)]; keep = [w for w in S if w not in forget]
        assert set(forget) == histories(n) and all(ring('ab' + w) == ring(('ba' + w)[::-1]) for w in S)
        print('   %2d letters: %3d of them; the difference is lost for %3d, kept by %3d %s' % (n, len(S), len(forget), len(keep), keep[:4] if n < 6 else ''))
    print('   (those that lose it are just what histories write; and for all the others the two rings are each other read backwards)')
    print('2. rings that can be told from themselves read backwards, by the number of letters and how many are a and b')
    for n in range(1, 11):
        R = sorted({ring(w) for w in words(n)}); T = [r for r in R if ring(r[::-1]) != r]; least = min((min(r.count('a'), r.count('b')) for r in T), default=None)
        print('   %2d letters: %3d rings, %3d can; the fewest of the rarer letter in one that can: %s %s' % (n, len(R), len(T), least, T if n == 6 else ''))
    bad = 0; seen = 0
    for n in range(3, 15):
        for w in words(n):
            if w.count('b') == 3 and w[0] == 'b': seen += 1; bad += (ring(w[::-1]) != ring(w)) != (len(set(gaps(w))) == 3)
    print('3. rings with three b: they can be told from themselves read backwards just if the three gaps are all different; exceptions', bad, 'of', seen, '; the least gaps:', gaps('baabab'.replace('ab', 'ab')), sorted(gaps('bbabaa')))
if __name__ == '__main__': main()
