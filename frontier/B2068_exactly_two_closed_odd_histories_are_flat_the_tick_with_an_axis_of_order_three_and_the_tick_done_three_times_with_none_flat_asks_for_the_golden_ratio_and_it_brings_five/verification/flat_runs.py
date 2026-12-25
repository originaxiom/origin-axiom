"""Which closed odd histories are flat? (the SM seat's theorem, harvest row 2206; main's own lines). No data.
A closed flat space is covered, without its axis and taken two-sided, by a closed flat space that can be oriented; there are six of these, and only Hantzsche and Wendt's has a finite first homology, with 4 x 4 = 16 elements (known; Wolf). The cover of a run H closed along T T with an axis of order n is the space of H^(2n) with T^(2n) = 1: its first homology is Z^2 / (H^(2n) - 1), with |2 - tr H^(2n)| elements."""
def trace(t, k):                                                                    # trace of H^k for trace t and determinant -1: L(k) = t L(k-1) + L(k-2)
    a, b = 2, t
    for _ in range(k): a, b = b, t*b + a
    return a
hits = [(t, n) for t in range(1, 200) for n in range(1, 40) if abs(2 - trace(t, 2*n)) == 16]; print('(trace, order of the axis) with sixteen elements, trace to 199, axis to 39:', hits)
print('elements for the least runs, by axis 1, 2, 3, 4:', {t: [abs(2 - trace(t, 2*n)) for n in range(1, 5)] for t in (1, 2, 3, 4, 5, 6)})
def inverse(w): return w[::-1].swapcase()
def red(w):
    o = []
    for c in w: (o.pop() if o and o[-1] == c.swapcase() else o.append(c))
    return ''.join(o)
def H(w, t):                                                                        # L^t P: a -> b a^t, b -> a
    im = {'a': 'b' + 'a'*t, 'b': 'a'}; im.update({k.upper(): inverse(v) for k, v in list(im.items())}); return red(''.join(im[c] for c in w))
t = 4; aa, bb = H(H('a', t), t), H(H('b', t), t); print('L L L L P closed with T T = 1: a =', aa, 'and b =', bb, '; the second says a^4 = 1, and then the first says', red(''.join('b' if c == 'b' else c for c in 'a' + 'b'*t)), '= a, so b^4 = 1: a free product of two groups of order four')
