"""Actual return words, labelled by spelling. Matrix checks only after decoding."""
from math import isqrt
import sys

LIMIT = 2000000


def require(ok, message):
    if not ok:
        sys.exit('FAIL: ' + message)


def mechanical(d):
    # floor(n*(sqrt(d)-1)) at each n, exact.
    last = 0
    for n in range(1, LIMIT+1):
        new = isqrt(d*n*n)-n
        yield 'R' if new > last else 'L'
        last = new


def fibonacci():
    a, b = 'L', 'LR'
    while len(b) < LIMIT:
        a, b = b, b+a
    return b[:LIMIT]


def rank_two(digits):
    return any((x*v-y*u) % 5 for x, y in digits for u, v in digits)


def decode(table):
    require(set(table) == set(range(25)), 'incoming directions')
    y = table[0] % 5
    def sample(i):
        return (table[i]-i-y)//5 % 5
    x = -(sample(2)-2*sample(1)+sample(0))*3 % 5
    return x, y


def evaluate(word, folded):
    a, b, c, d = 1, 0, 0, 1
    for letter in word:
        if letter == 'L':
            a, b = (a+c) % 125, (b+d) % 125
        else:
            c, d = (a+c) % 125, (b+d) % 125
    sign = 1 if a % 5 == 1 else -1
    require(c % 5 == 0 and a % 5 == d % 5 == sign % 5 and (sign == 1 or folded),
            'invalid endpoint')
    return sign*b % 5, sign*(c//5) % 5


def observe(name, stream, folded):
    count = 13 if folded else 25
    tables = {}
    x, y = 1, 0
    start = 0
    letters = []
    filled = 0
    for n, letter in enumerate(stream, 1):
        letters.append(letter)
        if letter == 'L':
            x = (x+y) % 125
        else:
            y = (x+y) % 125
        if y % 5 or (x % 5 != 1 and not (folded and x % 5 == 4)):
            continue
        word = ''.join(letters)
        letters.clear()
        end = (y*pow(x, -1, 125) % 125)//5
        t = tables.setdefault(word, {})
        if start not in t:
            filled += 1
        require(t.setdefault(start, end) == end, 'nonrepeatable')
        start = end
        require(len(tables) <= count, 'unexpected extra word')
        if filled == count*25:
            break
    require(filled == count*25, f'{name} incomplete at {n}: {len(tables)} words, {filled} samples')
    digits = {w: decode(t) for w, t in tables.items()}
    require(rank_two(digits.values()), 'no independent pair')
    require(all(q == evaluate(w, folded) for w, q in digits.items()), 'wrong decoded digit')
    return n


def periodic():
    # y remains 1 throughout the L run, and vanishes on the final R only.
    block = 'RLLLLLRRRR'
    x, y, phase = 1, 0, 0
    words = set()
    seen = set()
    while (x, y, phase) not in seen:
        seen.add((x, y, phase))
        word = ''
        while True:
            if block[phase] == 'L':
                x = (x+y) % 5
                word += 'L'
            else:
                y = (x+y) % 5
                word += 'R'
            phase = (phase+1) % len(block)
            if y == 0 and x in (1, 4):
                words.add(word)
                break
    require(words == {block}, 'periodic cut')
    require(rank_two([evaluate(w, True) for w in words]), 'periodic stream lacks independent returns')


if __name__ == '__main__':
    require(sys.argv[1:] in ([], ['--periodic']), 'arguments')
    if sys.argv[1:]:
        periodic()
    else:
        for name, source in [('Fibonacci', fibonacci), ('sqrt2', lambda: mechanical(2)),
                             ('sqrt3', lambda: mechanical(3))]:
            steps = [observe(name, source(), fold) for fold in (True, False)]
            print(f'DECISIVE: {name} 13 and 25 words, full direction coverage at steps {steps}')
        print('DECISIVE: all six streams have rank two and all decoded digits match')
