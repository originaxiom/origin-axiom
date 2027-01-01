"""Finite identity checks. Run with python3 -B from this directory."""
from itertools import product
from fractions import Fraction
import sys
from check import I, phases, score

mode = sys.argv[1:]
if mode not in ([], ['--spacing'], ['--fold'], ['--diagonal']):
    raise SystemExit('argument')


def check(value, expected, where):
    if value != expected:
        raise SystemExit(f'FAILED {where} actual {value} expected {expected}')


def runs(a, d):
    total = 2*sum(min(a, b) for b in d) - len(d)
    gaps = [i for i, b in enumerate(d) if a != b]
    for i, j in zip(gaps, gaps[1:]+gaps[:1]):
        step = (j-i) % len(d) or len(d)
        same = (a < d[i]) == (a < d[j])
        total += same == (True if mode == ['--spacing'] else bool(step % 2))
    return total


def letters(a, d):
    if mode == ['--fold']:
        return Fraction(sum(score(u, v) for u in phases((a,)) for v in phases(d)), 4)
    return I((a,), d)


counts = [0, 0, 0]
for n in range(1, 5):
    for d in product(range(1, 6), repeat=n):
        b = d[0]
        e = (b+1,)+d[1:]
        delta = []
        for a in range(1, 8):
            for word in (d, e):
                actual = letters(a, word)
                check(actual, runs(a, word), ('bonus', a, word))
                if n == 1:
                    check(actual, 2*min(a, word[0])-int(mode != ['--diagonal'] and a == word[0]),
                          ('single', a, word))
                counts[0] += 1
            effect = letters(a, e) - letters(a, d)
            if a < b or a > b+1:
                check(effect, 2*int(a > b+1), ('far', a, d))
            delta.append(effect)
        diffs = [int(y-x) for x, y in zip(delta, delta[1:])]
        for a, val in enumerate(diffs, start=1):
            if abs(a-b) > 1:
                check(val, 0, ('support', a, d))
            if n == 1:
                check(val, int(abs(a-b) == 1), ('chain', a, d))
        if b >= 2:
            check(sum(diffs), 2, ('sum', d))
            counts[1] += 1
        if d == (2,2,4):
            print('mixed example', d, diffs, flush=True)
            check(diffs[1] != 0, True, 'mixed centre')
        counts[2] += 1
print('PASS comparisons, interior sums, edits', counts)
