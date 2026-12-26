"""What does a history do while it goes on?  In its own words: two things that can be told apart, a and b, written one after the other.
RULE.  When what is written reads the same both ways, either letter may be put.  Then the least is written that makes it read the same both ways again.
Every line below is tried on EVERY sequence of choices up to a length; none is picked.   python3 break_and_mend.py"""
import itertools
from fractions import Fraction as F
def mend(w, x):
    """put x behind w, then the least that makes it read the same both ways"""
    v = w + x; r = v[::-1]
    for i in range(len(v)):
        if v[i] == x and v[i:] == r[:len(v) - i]: return v + r[len(v) - i:]
def written(choices):
    w = ''; stops = ['']
    for x in choices: w = mend(w, x); stops.append(w)
    return w, stops
def moves(choices):
    """the two records after the same choices, made with the record's own moves: to choose x is to write x before every other letter (an add); an exchange is a change of what is chosen"""
    im = {'a': 'a', 'b': 'b'}
    for x in reversed(choices): im = {k: ''.join(c if c == x else x + c for c in v) for k, v in im.items()}
    return im
pieces = lambda w, n: {w[i:i + n] for i in range(len(w) - n + 1)}
name = {(0, 0): 'between', (1, 0): 'on a', (0, 1): 'on b'}; both = lambda s: (s.count('a') % 2, s.count('b') % 2)
def middle(x, k):
    """a thing that reads the same both ways, after the choice x: x before every other letter, and x once more at the end; where is its middle now?"""
    s = {(0, 0): 'aa', (1, 0): 'a', (0, 1): 'b'}[k]; v = ''.join(c if c == x else x + c for c in s) + x; assert v == v[::-1]; return both(v)
def main(N=10, K=7):
    n = 0
    for k in range(N + 1):
        for c in itertools.product('ab', repeat=k): w = written(c)[0]; im = moves(c); assert {w + 'ab', w + 'ba'} == {im['a'] + im['b'], im['b'] + im['a']}; n += 1
    print('1. the rule and the two moves say the same, for all %d sequences of up to %d choices: what the rule has written, with ab or ba behind it, is the one record beside the other' % (n, N))
    L = [len(written(c)[0]) for c in itertools.product('ab', repeat=N)]; print('2.', N, 'free letters make a word of', min(L), 'to', max(L), 'letters; taking turns, where it reads the same both ways:', [len(s) for s in written('ab'*5)[1]])
    bad = seen = 0
    for c in itertools.product('ab', repeat=8):
        im = moves(''.join(c) + 'abab'); w = im['a'] + im['b'] + im['a'] + im['b']
        for m in range(1, K + 1):
            P, Q = pieces(w, m), pieces(w, m + 1); opens = [p for p in P if p + 'a' in Q and p + 'b' in Q]; same = [p for p in P if p == p[::-1]]; seen += 1
            bad += not (len(P) == m + 1 and opens == [w[:m][::-1]] and len(same) == 2 - (m % 2 == 0))
    print('3. all', 2**8, 'beginnings, lengths 1 to', K, ': one piece more than the length; one of them is open, the beginning read backwards; one of an even length and two of an odd one read the same both ways; exceptions', bad, 'of', seen)
    kinds = {}
    for m in range(1, 12):
        for t in itertools.product('ab', repeat=m):
            if t == t[::-1]: kinds.setdefault(both(t), set()).add('between' if m % 2 == 0 else 'on ' + t[m//2])
    print('4. what reads the same both ways, by (odd in a, odd in b), and where its middle is:', {k: sorted(v) for k, v in sorted(kinds.items())}, '; odd in both:', (1, 1) in kinds)
    for x in 'ab': print('   the choice', x, 'takes a middle', {name[k]: name[middle(x, k)] for k in name})
    tick = lambda k: middle('a', k)[::-1]; r = [(0, 0)]
    while tick(r[-1]) != r[0]: r.append(tick(r[-1]))
    print('   choose, then exchange, takes the three round:', [name[k] for k in r], ', back after', len(r))
    R = set()
    for c in itertools.product('ab', repeat=N): im = moves(c); w = im['a'] + im['b']; R.add(F(w.count('a'), w.count('b')))
    print('5. how much a there is beside b tells every choice: sequences of', N, 'choices', 2**N, ', different ratios', len(R), '; taking turns:', [str(F((m['a'] + m['b']).count('a'), (m['a'] + m['b']).count('b'))) for m in (moves(('ab'*6)[:k]) for k in range(1, 10))])
if __name__ == '__main__': main()
