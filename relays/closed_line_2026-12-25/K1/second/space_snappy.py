"""K1, second computation, item (f): the space behind G_k for even k. EXPLORATION with SnapPy (a second program;
numerical where it gives volumes). Nothing in decisive.py depends on it.

1. Exact, on words: SnapPy's group of its census manifold m000 is < a, b | a a b b A B >. The substitution
   a -> T^-1, b -> B T is a change of free generators and takes that relator to a cyclic conjugate of the tick's
   relator T T B T^-1 B^-1 T^-1 B^-1 or of its inverse. So the tick's group G = < B, T | T T B = B T B T > (A = T B T^-1)
   is the group SnapPy gives for m000, and SnapPy's second curve on the end, "aa", is (T T)^-1.
2. SnapPy: m000 is one-sided with one end, and its two-sided cover is isometric to the complement of the knot 4_1.
3. Numerical: the volume of the knot 4_1 with a cone of order n along it, for n = 4 .. 8 (SnapPy's hyperbolic
   solution); the closing of the tick with an axis of order n, whose group is G_(2n), has half of it.
"""
import pathlib
import sys
import warnings

warnings.simplefilter('ignore')
import snappy  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent


def reduce(w):
    out = []
    for c in w:
        if out and out[-1] == c.swapcase():
            out.pop()
        else:
            out.append(c)
    return ''.join(out)


def canonical(w):
    """Least rotation of the cyclically reduced word or of its inverse."""
    w = reduce(w)
    while len(w) > 1 and w[0] == w[-1].swapcase():
        w = w[1:-1]
    return min(min(v[i:] + v[:i] for i in range(len(v))) for v in (w, w[::-1].swapcase()))


def substitute(w, images):
    return reduce(''.join(images[c] if c in images else images[c.swapcase()][::-1].swapcase() for c in w))


def main():
    M = snappy.Manifold('m000')
    G = M.fundamental_group()
    rels = G.relators()
    print('SnapPy m000: generators %s, relators %s, curves on the end %s' % (G.generators(), rels, G.peripheral_curves()))
    ok = len(rels) == 1 and G.generators() == ['a', 'b']
    # lower case = generator, upper case = inverse in SnapPy; here upper case B, T are generators, lower case inverses
    images = {'a': 't', 'b': 'BT'}                      # a -> T^-1, b -> B T
    image = substitute(rels[0], images) if ok else ''
    same = ok and canonical(image) == canonical('TTBtbtb')
    # the substitution is invertible: T = a^-1, B = b a.  Put these back into the images of a and b.
    back = {'T': 'A', 'B': 'ba'}                        # in SnapPy's letters
    inverse_ok = substitute(images['a'], back) == 'a' and substitute(images['b'], back) == 'b'
    print('a -> T^-1, b -> B T takes the relator to %s; a cyclic conjugate of the tick\'s relator or its inverse: %s; '
          'the substitution is invertible (T = a^-1, B = b a): %s' % (image, same, inverse_ok))
    curves = G.peripheral_curves()
    print('SnapPy\'s second curve on the end goes to %s (T T inverted: %s)'
          % (substitute(curves[0][1], images), substitute(curves[0][1], images) == 'tt'))
    print('m000 is orientable: %s; ends: %d; its two-sided cover is isometric to the complement of 4_1: %s'
          % (M.is_orientable(), M.num_cusps(), M.orientation_cover().is_isometric_to(snappy.Manifold('4_1'))))
    for n in range(4, 9):
        K = snappy.Manifold('4_1(%d,0)' % n)
        v = float(K.volume())
        print('cone of order %d along 4_1: volume %.6f (SnapPy, numerical); the closing of the tick with an axis of '
              'order %d, group G_%d: %.6f' % (n, round(v, 6) + 0.0, n, 2 * n, round(v / 2, 6) + 0.0))
    return 0 if same and inverse_ok else 1


if __name__ == '__main__':
    sys.exit(main())
