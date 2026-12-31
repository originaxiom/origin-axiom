"""B2146, Theorem B gone through by main, from the metric.

Larger space: e^(2A(z)) ( -dt^2 + dx1^2 + dx2^2 + dx3^2 + dz^2
                          + f(z)^2 (history, evenly curved, minus one)
                          + g(z)^2 (closed thing beside: flat, or round) ).
Everything is made from the metric by differentiation; nothing is taken from
the web seat's page but the statements that are tested.
"""
import sys
import sympy as sp

z = sp.symbols('z')


def ricci(metric, xs):
    n = len(xs)
    inv = metric.inv()
    G = [[[sum(inv[a, d]*(sp.diff(metric[d, b], xs[c]) + sp.diff(metric[d, c], xs[b])
              - sp.diff(metric[b, c], xs[d])) for d in range(n))/2
           for c in range(n)] for b in range(n)] for a in range(n)]
    R = sp.zeros(n)
    for b in range(n):
        for c in range(b, n):
            v = 0
            for a in range(n):
                v += sp.diff(G[a][b][c], xs[a]) - sp.diff(G[a][b][a], xs[c])
                for d in range(n):
                    v += G[a][a][d]*G[d][b][c] - G[a][c][d]*G[d][b][a]
            R[b, c] = R[c, b] = v
    return R


def space(A, f, g, beside):
    t, x1, x2, x3, a, b, h, p, q = sp.symbols('t x1 x2 x3 a b h p q', positive=True)
    xs = [t, x1, x2, x3, z, a, b, h, p, q]
    W = sp.exp(2*A)
    # upper half space: (da^2+db^2+dh^2)/h^2, evenly curved, minus one
    side = [g**2, g**2] if beside == 'flat' else [g**2, g**2*sp.sin(p)**2]
    diag = [-1, 1, 1, 1, 1, f**2/h**2, f**2/h**2, f**2/h**2] + side
    return sp.diag(*[W*d for d in diag]), xs, h, W


def rays(A, f, g, beside):
    """Ricci on the two light rays, each with unit parts in the frame without warp."""
    m, xs, h, W = space(A, f, g, beside)
    R = ricci(m, xs)
    along_history = R[0, 0] + R[5, 5]*h**2/f**2
    along_line = R[0, 0] + R[4, 4]
    return sp.simplify(along_history), sp.simplify(along_line)


def main(plant):
    A, f, g = (sp.Function(n)(z) for n in 'Afg')
    k = 2                         # directions beside
    n = 1 + 3 + k
    D = sp.exp((n + 2)*A)*f**3*g**k
    for beside in ('flat', 'round'):
        r1, r2 = rays(A, f, g, beside)
        # step 1: D (ln 1/f)' grows, its slope is D (2/f^2 + ray)
        P = D*sp.diff(-sp.log(f), z)
        two = 3 if plant == 'two' else 2
        left = sp.simplify(sp.diff(P, z)/D - two/f**2 - r1)
        print('step 1,', beside, 'beside: P\'/D - 2/f^2 - ray along the history =', left)
        assert left == 0
        # step 2: d lam = e^(2A) dz; th = d ln D / d lam;
        # th' = - (sum of squares of the rates across) - ray along the line, in lam
        dl = lambda y: sp.diff(y, z)*sp.exp(-2*A)
        th = dl(sp.log(D))
        rate = [dl(A)]*3 + [dl(A + sp.log(f))]*3 + [dl(A + sp.log(g))]*k
        if plant == 'rate':
            rate = rate[1:]
        left = sp.simplify(dl(th) + sum(r**2 for r in rate) + r2*sp.exp(-4*A))
        print('step 2,', beside, 'beside: th\' + squares + ray along the line =', left)
        assert left == 0

    # an exact space, complete and of finite content, with the first ray at nothing:
    # it shows what each condition is for
    c = sp.cos(z)
    ex = dict(A=-sp.log(c), f=sp.sqrt(2)*c, g=c**(1 + sp.Rational(3, k)))
    r1, r2 = rays(ex['A'], ex['f'], ex['g'], 'flat')
    Dx = sp.simplify((sp.exp((n + 2)*ex['A'])*ex['f']**3*ex['g']**k))
    print('example, f = sqrt2 cos z, e^A = 1/cos z, beside cos^(5/2) z, z from -pi/2 to pi/2')
    print('  ray along the history:', sp.simplify(r1), '  ray along the line:', sp.simplify(r2))
    print('  content for each step of z:', Dx, '  true size of the history:',
          sp.simplify(sp.exp(ex['A'])*ex['f']))
    print('  true length to the end:', sp.limit(sp.log(sp.sec(z) + sp.tan(z)), z, sp.pi/2, '-'))
    assert sp.simplify(r1) == 0
    assert sp.simplify(Dx - 2*sp.sqrt(2)) == 0
    vals = [float(r2.subs(z, v)) for v in (0.3, 0.8, 1.3, -0.8)]
    print('  ray along the line at four places:', ['%.4f' % v for v in vals])
    assert max(vals) < 0
    print('all as stated')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '')
