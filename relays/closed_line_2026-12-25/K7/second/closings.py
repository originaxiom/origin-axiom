"""(b) Is the two-sided closing N of each unturned run of up to eleven adds hyperbolic, and how strongly is that known here.

This script is the part of the second computation that rests on SnapPy's triangulations (and, for the four closings that
are not hyperbolic, on Regina's recognition). It uses neither SnapPy's length spectrum nor its Dirichlet domain.

For each run: the bundle 'b++' + w (w: the run done twice in L and R, the letter exchanged after each P), the slope of T T
(the primitive slope that meets the longitude once and is perpendicular to it on the cusp), the closed manifold N.
 1. SnapPy's volume and first homology of N.
 2. Where the volume is not 0: a triangulation on which SnapPy's solution has every tetrahedron positively oriented. On two
    runs that is the bundle's own triangulation with the slope filled. On the other seven it is a one-cusped triangulation
    whose filling (1, 0) is N, given below by its signature; these were found by positive_search.py (a dual curve of N
    drilled out, the old cusp filled for good, retriangulated at random) and are constants here, so that this script does
    the same on every machine. For each it is checked that the filling has the volume and the first homology of N.
 3. An enclosure, written here with python-flint (complex balls): on that triangulation the shapes are refined by Newton's
    method at 200 bits, one edge equation is left out, and Krawczyk's test is applied to the remaining edge equations and the
    equation of the filled cusp, in logarithmic form (the logarithms round an edge add up to 2 pi i, and so do those along
    the filling curve). If the test passes there is exactly one solution in the box of radius 1e-20 about the refined
    shapes and every shape in the box has positive imaginary part. The equation left out then holds as well: its
    exponential is 1 because the product of all edge equations is 1 identically, so its angle sum is a positive multiple
    of 2 pi, and the angles of n positive tetrahedra add up to 2 pi n over n edges. That is a hyperbolic structure on N.
 4. Where the volume is 0 to three places: Regina's recognition of a closed triangulation given by its signature (found
    by positive_search.py: Regina's own search over retriangulations of N), with its first homology.

Kept output: closings_out.txt."""
import pathlib, sys, warnings
warnings.filterwarnings('ignore')
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from math import gcd
import snappy
import flint
import mpmath as mp
import k7lib as K

RUNS = ['FFF', 'LLLLFFF', 'LLFLLFLLF', 'FFLFLFFLL', 'LFFLFFFFF', 'FFFFFFFFF',
        'FFFLFLLLFLL', 'FFFLLFLLLFL', 'FFFFLLLFLLL', 'FFLLFLFLFLL', 'FFFFLFLFLFL', 'FFFLLLLLLLL', 'FFLLLLFLLLL']

# one-cusped triangulations whose filling (1, 0) is N, with a positively oriented solution (found by positive_search.py)
POSITIVE = {
    'LLFLLFLLF': 'nLLLLMPMPkacfghjkihlmklmnkgjhtqmkhqkjw_dEcD',
    'FFLFLFFLL': 'oLLLMzLzQQcacdefikjnnnlmlmnknnnxnkxxanakk_FeEd',
    'FFFLFLLLFLL': 'vLLLAPwzzLzQAQPbegggiihlkqrropsrtttuuhhmhthargrxtabwmlxxaxr_bebd',
    'FFFLLFLLLFL': 'vLLLAPLLzLLMPQQacefgiikjnqosturqquuttnkjsktqjohdoxhxdphfsso_EfDe',
    'FFFFLLLFLLL': 'sLALvALLQPzMQbcbehfinjmlompqrqqrhhjsjnjxjvkqkxxqsfn_BFbe',
    'FFLLFLFLFLL': 'vLLLAPzzLzAMPAQbegggiihlonqopstrssutuhhlilhargqlqocxxplmqjn_ebDB',
    'FFFFLFLFLFL': 'ALLLAzwMvvLQPPMwQQcacfgefijmpprqusqvrxwwzyyyxznkrwokljhahhqmqjsrqbkhpiinj_dCCb',
}
# closed triangulations, reached from N by Regina's moves, that Regina recognises (found by positive_search.py)
RECOGNISED = {
    'FFF': 'gLLAQbddefffdwolaor',
    'LLLLFFF': 'oMzwLPLQzMcabcdfgiijjklmnnshhhnxvvqxvhhhs',
    'FFFLLLLLLLL': 'wMzMzMLLLAAMzMzkabcdefghjkmnmnopqrstuvvrxxxxxxxjqohoqoxxxxxxxr',
    'FFLLLLFLLLL': 'wMzwwMLLwQzMzMMkabcdfgijmlolnpqrstusvuvwqqqjqsaxshjqxqhxqhrqnw',
}
ALL_POSITIVE = 'all tetrahedra positively oriented'

def cover_word(run):
    w, flip = '', False
    for c in K.letters(run) * 2:
        if c == 'P':
            flip = not flip
        else:
            w += 'R' if flip else 'L'
    return w

def closing(run):
    """(bundle, slope of T T, length of T T on the largest cusp, N)."""
    M = snappy.Manifold('b++' + cover_word(run))
    def is_longitude(p, q):
        X = M.copy()
        X.dehn_fill((p, q), 0)
        return X.homology().betti_number() == 1
    lon = next((p, q) for p in range(-9, 10) for q in range(-9, 10) if gcd(p, q) == 1 and (p, q) > (0, 0) and is_longitude(p, q))
    tr = M.cusp_neighborhood().translations(0)
    m, l = complex(tr[0]), complex(tr[1])
    Lv = lon[0] * m + lon[1] * l
    slope = next((p, q) for p in range(-30, 31) for q in range(-30, 31) if gcd(p, q) == 1 and (p, q) > (0, 0)
                 and abs(p * lon[1] - q * lon[0]) == 1 and abs(((p * m + q * l) / Lv).real) < 1e-6)
    C = M.cusp_neighborhood()
    C.set_displacement(C.stopping_displacement(0), 0)
    t = [complex(v) for v in C.translations(0)]
    length = abs(slope[0] * t[0] + slope[1] * t[1])
    N = M.copy()
    N.dehn_fill(slope, 0)
    return M, slope, length, N

def enclose(Y, bits=200):
    """Krawczyk's test in complex balls on the filled one-cusped triangulation Y. Returns (passed, least imaginary part of
    a shape over the box, the volume from the refined shapes)."""
    flint.ctx.prec = bits
    acb, arb, acb_mat = flint.acb, flint.arb, flint.acb_mat
    n = Y.num_tetrahedra()
    G = Y.gluing_equations()
    rows_n, cols_n = G.shape
    eqs = [[int(G[i, j]) for j in range(cols_n)] for i in range(rows_n)]
    edges, cusp = eqs[:n], eqs[n:]
    if len(cusp) != 1:
        return False, 0.0, 0.0
    def point(c):
        return acb(arb(c.real.mid()), arb(c.imag.mid()))
    z = [acb(complex(s).real, complex(s).imag) for s in Y.tetrahedra_shapes('rect')]
    twopi_i = acb(0, 1) * 2 * acb.pi()
    def value(row, zz):
        s = acb(0)
        for i in range(n):
            a, b, c = row[3 * i], row[3 * i + 1], row[3 * i + 2]
            if a:
                s += a * zz[i].log()
            if b:
                s += b * (1 / (1 - zz[i])).log()
            if c:
                s += c * ((zz[i] - 1) / zz[i]).log()
        return s - twopi_i
    def deriv(row, zz, i):
        a, b, c = row[3 * i], row[3 * i + 1], row[3 * i + 2]
        return a / zz[i] + b / (1 - zz[i]) + c * (1 / (zz[i] - 1) - 1 / zz[i])
    best = None
    for drop in range(n):                                  # which edge equation to leave out: the best conditioned choice
        rows = [edges[j] for j in range(n) if j != drop] + cusp
        J = acb_mat(n, n, [deriv(r, z, i) for r in rows for i in range(n)])
        try:
            Ji = J.inv()
        except Exception:
            continue
        size = max(abs(complex(Ji[i, j])) for i in range(n) for j in range(n))
        if size == size and (best is None or size < best[0]):
            best = (size, drop)
    if best is None:
        return False, 0.0, 0.0
    rows = [edges[j] for j in range(n) if j != best[1]] + cusp
    for _ in range(10):                                    # Newton's method on midpoints
        F = acb_mat(n, 1, [value(r, z) for r in rows])
        J = acb_mat(n, n, [deriv(r, z, i) for r in rows for i in range(n)])
        d = J.solve(F)
        z = [point(z[i] - d[i, 0]) for i in range(n)]
    rad = arb(10) ** -20
    box = [zi + acb(arb(0, rad), arb(0, rad)) for zi in z]
    F0 = acb_mat(n, 1, [value(r, z) for r in rows])
    C = acb_mat(n, n, [deriv(r, z, i) for r in rows for i in range(n)]).inv()
    C = acb_mat(n, n, [point(C[i, j]) for i in range(n) for j in range(n)])
    Jbox = acb_mat(n, n, [deriv(r, box, i) for r in rows for i in range(n)])
    I = acb_mat(n, n, [acb(1) if i == j else acb(0) for i in range(n) for j in range(n)])
    delta = acb_mat(n, 1, [acb(arb(0, rad), arb(0, rad)) for _ in range(n)])
    Kd = (I - C * Jbox) * delta - C * F0                   # the Krawczyk image, less the midpoint
    inside = all(bool(Kd[i, 0].real.abs_upper() < rad) and bool(Kd[i, 0].imag.abs_upper() < rad) for i in range(n))
    positive = all(bool(b.imag > 0) for b in box)
    least_im = min(float(b.imag.abs_lower()) for b in box) if positive else -1.0
    mp.mp.dps = 30
    vol = 0.0
    for zi in z:                                           # Bloch-Wigner dilogarithm of each shape
        w = mp.mpc(float(zi.real.mid()), float(zi.imag.mid()))
        vol += float(mp.im(mp.polylog(2, w)) + mp.log(abs(w)) * mp.arg(1 - w))
    return bool(inside and positive), least_im, vol

def regina_name(sig):
    """(Regina's name of the closed triangulation with this signature or None, its first homology, closed and orientable)."""
    import regina
    T = regina.Triangulation3.fromIsoSig(sig)
    st = regina.StandardTriangulation.recognise(T)
    name = st.manifold().name() if (st is not None and st.manifold() is not None) else None
    return name, T.homology().str(), bool(T.isClosed() and T.isOrientable())

def main():
    out = []
    for run in RUNS:
        M, slope, length, N = closing(run)
        vol = float(N.volume())
        h = str(N.homology())
        line = '%s\tcover word %s\tvolume of the bundle %.6f\tlength of T T %.6f\tvolume of N by SnapPy %.3f\tH_1(N) %s' % (
            run, cover_word(run), float(M.volume()) + 0.0, length + 0.0, abs(round(vol, 3)) + 0.0, h)
        if abs(vol) < 1e-3:
            line += '\tnot hyperbolic by SnapPy (no solution with a volume)'
            if run in RECOGNISED:
                name, hom, closed = regina_name(RECOGNISED[run])
                line += '\tRegina names a triangulation of it: %s (closed and orientable: %s; its first homology: %s)' % (name, closed, hom)
            else:
                line += '\tRegina: not named in the search made'
            out.append(line)
            continue
        if run in POSITIVE:
            Y = snappy.Manifold(POSITIVE[run])
            Y.dehn_fill((1, 0), 0)
            how = 'on a triangulation given by its signature'
        else:
            Y, how = N.copy(), 'on the bundle\'s own triangulation'
        same = abs(float(Y.volume()) - vol) < 1e-8 and str(Y.homology()) == h
        positive = Y.solution_type() == ALL_POSITIVE
        ok, least_im, vol2 = enclose(Y) if positive else (False, 0.0, 0.0)
        line += '\ta positively oriented solution %s (%d tetrahedra; its filling has the volume and homology of N: %s): %s' % (
            how, Y.num_tetrahedra(), same, 'yes' if positive else 'no')
        line += '\tenclosed by Krawczyk\'s test in complex balls of radius 1e-20: %s\tleast imaginary part of a shape %.3f\tvolume from the enclosed shapes %.6f' % (
            'yes' if ok else 'no', least_im + 0.0, vol2 + 0.0)
        out.append(line)
    text = '\n'.join(out) + '\n'
    (HERE / 'closings_out.txt').write_text(text)
    sys.stdout.write(text)

if __name__ == '__main__':
    main()
