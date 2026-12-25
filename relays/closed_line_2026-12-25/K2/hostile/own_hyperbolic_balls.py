"""K2, the hostile reader: the 23 closings both computations call hyperbolic, with ball arithmetic.

Neither computation ran interval arithmetic (both say so).  This script does, with python-flint's complex balls.
It is NOT a decisive script: the triangulations and their gluing equations come from SnapPy (3.3.2 was used), a
second program.  What python-flint adds is exact: an enclosure of a true solution of the logarithmic gluing
equations in which every tetrahedron has its shape strictly in the upper half plane.

For each closing a triangulation with one cusp and a filling is taken:
  * 'closing':   SnapPy's bundle 'b++' + w filled by (n p, n q), (p, q) the slope of T T (found here as the
                 primitive slope that meets the homological longitude once and is perpendicular to it);
  * 'closing*':  the same filled bundle on another triangulation (kept below as a decorated isomorphism
                 signature); checked here: its cusped manifold is isometric to the bundle, by SnapPy, and its
                 filling is plus or minus n times the perpendicular slope of that triangulation;
  * 'cover':     the cyclic cover of degree n, the manifold 'b++' + w^n filled along its own perpendicular
                 slope, on a triangulation made by drilling a short closed geodesic and filling it back (kept
                 below as a decorated isomorphism signature with the filling (1, 0)); checked here: its first
                 homology is that of the kernel of T -> Z/2n, from the matrix of psi; that it is the same
                 closed manifold rests on SnapPy's drilling.
The signatures were found by a search with random retriangulation (not kept; any triangulation would do).  They
are constants here so that this script and its output are the same on every run.

The test (Krawczyk's operator; the way of Hoffman, Ichihara, Kashiwagi, Masai, Oishi and Takayasu, from memory,
not read here).  Unknowns: the shapes z_1 .. z_N.  Equations: N - 1 of the N edge equations and the filling
equation, each in the form  sum of (whole numbers) x (log z, log 1/(1-z), log (z-1)/z) = 2 pi i, the three
logarithms with imaginary parts in (0, pi).  With z0 a point, Z the box of half-width r about it, Y a matrix:
    K = z0 - Y f(z0) + (1 - Y J(Z)) (Z - z0)  inside the interior of Z
shows that f has exactly one zero in Z.  The edge equation left out then holds as well: the edge rows add up to
(2, 2, 2) on every tetrahedron (checked), and log z + log 1/(1-z) + log (z-1)/z = pi i.  A solution with all
shapes in the upper half plane is a hyperbolic structure on the filled space, with an axis of cone angle
2 pi / n where the filling is (n p, n q) (Thurston's notes, chapter 4; from memory, not read here).
For 'cover' the closing itself is then hyperbolic because a finite group of maps of a closed hyperbolic
3-manifold is a group of isometries after conjugation (cited, as both computations cite it; not proved here).

The volume is the sum of the Bloch-Wigner function over the box; it is printed to 6 places and compared with
the closed volume in both kept tables (times n for 'cover').

Writes own_hyperbolic_balls_out.txt.  Exit status 0 if every closing passes.  No data.

A control:  python3 own_hyperbolic_balls.py control  plants one error, the slope of five ticks moved by one
longitude.  A solution is still enclosed (that filling is hyperbolic too), but its volume is not the tables';
the control prints this, writes nothing and exits with status 1.
"""
import warnings
warnings.filterwarnings('ignore')
import pathlib
import sys
from math import gcd

sys.dont_write_bytecode = True
import snappy
from flint import acb, arb, acb_mat, ctx

HERE = pathlib.Path(__file__).resolve().parent
PREC = 400                      # bits
RADIUS = '1e-60'                # half-width of the box

KEPT = {      # run: (kind, decorated isomorphism signature with its filling)
    'LLLFLFF': ('closing*', 'pLALLPMzMzQcbbeggihjklmnoooqqnnakhkxqxxhxpi_baab(0,-3)'),
    'LLLFFLF': ('closing*', 'pLALLPMzMzQcbbeggihjklmnoooqqnnakhkxqxxhxpi_baaB(0,-3)'),
    'LLFLLFLF': ('closing*', 'rLLLPMzAMzMPccdgehfijkilmnopqqqhshqjsxqhrqxhxhxnc_BaaB(0,-2)'),
    'LLF': ('cover', 'nLLLLMPMPkacfghjkihlmklmnkgjhtqmkhqkjw_dEcD(1,0)'),
    'LFFF': ('cover', 'rLLLvMvPMQAQccefegkkiomnmnpopqqphmnrainppojwnoots_EdDc(1,0)'),
    'LLLLF': ('cover', 'ALAvLMvPwMLzAQzQAMccbbhfjnmkpqsturvsswxuuwwyzzhhkhaxhahxhxhhqhvchhbghahhs_GbFb(1,0)'),
    'LLLFFF': ('cover', 'wLALLALMvLPAPQzkbcbegghjjlqoprrtsrttuvvhhjstjsajhhnbltxhpfshhn_gFfE(1,0)'),
    'LLLLLLF': ('cover', 'JLAMvLvvMAQMzMzMzMPMzMzQccbbdeiooqnrpmostuvwxyzABCCCDEFGHIGHIqqnqqqhhhaqqqqxxhhqxxhhqxxahhqhhqkjw_IhhG(1,0)'),
    'LLLLLFFF': ('cover', 'DLAMvLAzwwPLvMQPAMMPcbcbdeihijkmqotvxuwvtyuvzAyBCCCxxjxxqxpodvhwaexdqtwqwcxxnxxvc_IbhB(1,0)'),
    'LLLLFLFF': ('cover', 'GLAwLvQPvLvvMMPMQzQMAMccbbdfhihlkqwustztrAyvxBCxzzDDDEFFhhkhjjsjqqqbgcvqnnxhrqxhrjsxxahhj_DccB(1,0)'),
    'LLLLFFLF': ('cover', 'GLAwLvQvMPvPLzLwMAAQQPccbbdfgkilkontorwuzBCzyxyEDAACCFFFhhkhjjxcmqnvxwvtitxqjjssqlbktixlm_HbGb(1,0)'),
}
NOT_HYPERBOLIC = ('F', 'LF', 'FFF', 'LLLLLF', 'LLLLFFF')


# ---------------------------------------------------------------- the runs (exact; nothing imported)
def classes(maxadds=8):
    import itertools
    out = []
    key = lambda s: s.replace('L', '0').replace('F', '1')
    for m in range(1, maxadds + 1):
        seen = set()
        for bits in itertools.product('LF', repeat=m):
            if bits.count('F') % 2 == 0:
                continue
            w = ''.join(bits)
            rep = min((w[i:] + w[:i] for i in range(m)), key=key)
            if rep not in seen:
                seen.add(rep)
                out.append(rep)
    return out


def mmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


R_L = [[1, 0, 0], [0, 0, 1], [0, -1, 0]]
R_P = [[0, 1, 0], [1, 0, 0], [0, 0, -1]]
ID3 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]


def least_axis(run):
    C = ID3
    for c in run.replace('F', 'LP'):
        C = mmul(R_L if c == 'L' else R_P, C)
    CC = mmul(C, C)
    if CC == ID3 and C != ID3:
        return None
    n, M = 1, CC
    while M != ID3:
        M, n = mmul(M, CC), n + 1
    return n


def cover_word(run):
    w, flip = '', False
    for c in run.replace('F', 'LP') * 2:
        if c == 'P':
            flip = not flip
        else:
            w += 'R' if flip else 'L'
    return w


def psi_matrix(run):
    A = [[1, 0], [0, 1]]
    for c in run.replace('F', 'LP'):
        A = mmul([[1, 1], [0, 1]] if c == 'L' else [[0, 1], [1, 0]], A)       # psi applies its first letter first
    return A


def cyclic_homology(run, n):
    """First homology of < a, b | x = psi^(2n)(x) >, as SnapPy prints it."""
    A = psi_matrix(run)
    B = [[1, 0], [0, 1]]
    for _ in range(2 * n):
        B = mmul(B, A)
    B = [[B[0][0] - 1, B[0][1]], [B[1][0], B[1][1] - 1]]
    det = abs(B[0][0] * B[1][1] - B[0][1] * B[1][0])
    d1 = gcd(gcd(abs(B[0][0]), abs(B[0][1])), gcd(abs(B[1][0]), abs(B[1][1])))
    return ' + '.join('Z/%d' % d for d in (d1, det // d1) if d > 1)


# ---------------------------------------------------------------- SnapPy: the slope and the triangulations
def perpendicular_slope(M):
    def betti_one(p, q):
        N = M.copy()
        N.dehn_fill((p, q), 0)
        return N.homology().betti_number() == 1
    cand = [(p, q) for p in range(0, 12) for q in range(-11, 12) if gcd(p, q) == 1 and (p > 0 or q > 0)]
    ls = [s for s in cand if betti_one(*s)]
    assert len(ls) == 1, ls
    l = ls[0]
    tr = M.cusp_neighborhood().translations(0)
    a, b = complex(tr[0]), complex(tr[1])
    L = l[0] * a + l[1] * b
    cs = [(p, q) for p in range(0, 41) for q in range(-40, 41) if gcd(p, q) == 1 and (p > 0 or q > 0)
          and abs(p * l[1] - q * l[0]) == 1 and abs(((p * a + q * b) / L).real) < 1e-7]
    assert len(cs) == 1, cs
    return cs[0]


def triangulation(run, n, moved=0):
    """(kind, the filled SnapPy manifold, the degree over the closing, what was checked about it).
    `moved` (the control only) adds that many longitudes to the slope before the filling."""
    w = cover_word(run)
    if run not in KEPT:
        M = snappy.Manifold('b++' + w)
        c = perpendicular_slope(M)
        if moved:
            c = (c[0] + moved, c[1])                                    # the longitude of 'b++' + w is (1, 0)
        M.dehn_fill((n * c[0], n * c[1]), 0)
        return 'closing', M, 1, 'the bundle b++%s filled by %d times its perpendicular slope' % (w, n)
    kind, sig = KEPT[run]
    N = snappy.Manifold(sig)
    fill = tuple(int(x) for x in N.cusp_info(0)['filling'])
    if kind == 'closing*':
        cusped = N.copy()
        cusped.dehn_fill((0, 0), 0)
        assert cusped.is_isometric_to(snappy.Manifold('b++' + w)), run
        c = perpendicular_slope(cusped)
        assert fill in ((n * c[0], n * c[1]), (-n * c[0], -n * c[1])), (run, fill, c)
        return kind, N, 1, 'another triangulation of the bundle b++%s (isometric, by SnapPy), filled by %d times its perpendicular slope' % (w, n)
    assert fill == (1, 0) and str(N.homology()) == cyclic_homology(run, n), (run, fill, str(N.homology()))
    return kind, N, n, 'the cyclic cover of degree %d, drilled and filled back; first homology %s as the matrix of psi gives' % (n, N.homology())


# ---------------------------------------------------------------- python-flint: the test
def to_acb(z):
    return acb(arb(str(z.real()).replace(' ', '')), arb(str(z.imag()).replace(' ', '')))


def midpoint(z):
    return acb(z.real.mid(), z.imag.mid())


def logs(z):
    """log z, log 1/(1 - z), log (z - 1)/z with imaginary parts in (0, pi) for z in the upper half plane."""
    lz = z.log()
    return lz, -(1 - z).log(), (z - 1).log() - lz


def dlogs(z):
    return 1 / z, 1 / (1 - z), 1 / (z - 1) - 1 / z


def system(rows, zs):
    N = len(zs)
    two_pi_i = acb(0, 2) * acb.pi()
    L = [logs(z) for z in zs]
    D = [dlogs(z) for z in zs]
    f = acb_mat(N, 1)
    J = acb_mat(N, N)
    for i, r in enumerate(rows):
        s = -two_pi_i
        for t in range(N):
            for k in range(3):
                if r[3 * t + k]:
                    s += r[3 * t + k] * L[t][k]
            J[i, t] = sum((r[3 * t + k] * D[t][k] for k in range(3) if r[3 * t + k]), acb(0))
        f[i, 0] = s
    return f, J


def bloch_wigner(z):
    return z.polylog(2).imag + (1 - z).arg() * abs(z).log()


def certify(N):
    """Returns (passed, number of tetrahedra, volume ball or None, the edge equation left out)."""
    ctx.prec = PREC
    nt = N.num_tetrahedra()
    E = N.gluing_equations('log')
    nr, nc = E.shape
    assert nc == 3 * nt and nr == nt + 1, (nr, nc, nt)
    rows = [[int(E[i, j]) for j in range(nc)] for i in range(nr)]
    edges, filling = rows[:nt], rows[nt]
    assert all(sum(r[j] for r in edges) == 2 for j in range(nc))          # each of the three shapes of a tetrahedron sits at two of its edges
    z = [to_acb(s) for s in N.high_precision().tetrahedra_shapes('rect')]
    for drop in range(nt - 1, -1, -1):
        use = [r for i, r in enumerate(edges) if i != drop] + [filling]
        zs = [midpoint(x) for x in z]
        try:
            for _ in range(8):                                          # Newton, to bring the point close
                f, J = system(use, zs)
                step = J.solve(f)
                zs = [midpoint(zs[t] - step[t, 0]) for t in range(nt)]
            f0, J0 = system(use, zs)
            Yb = J0.inv()
        except ZeroDivisionError:
            continue
        Y = acb_mat(nt, nt)
        for i in range(nt):
            for j in range(nt):
                Y[i, j] = midpoint(Yb[i, j])
        r = arb(RADIUS)
        box = acb(arb(0, float(RADIUS)), arb(0, float(RADIUS)))
        Z = [zs[t] + box for t in range(nt)]
        _, JZ = system(use, Z)
        one = acb_mat(nt, nt)
        for i in range(nt):
            one[i, i] = 1
        B = acb_mat(nt, 1)
        for t in range(nt):
            B[t, 0] = box
        K = (one - Y * JZ) * B - Y * f0                                  # K - z0
        inside = all(bool(K[t, 0].real.abs_upper() < r * arb('0.5')) and bool(K[t, 0].imag.abs_upper() < r * arb('0.5')) for t in range(nt))
        upper = all(bool(Z[t].imag > 0) for t in range(nt))
        if not (inside and upper):
            continue
        vol = sum((bloch_wigner(Z[t]) for t in range(nt)), arb(0))
        return True, nt, vol, drop
    return False, nt, None, None


def read(path):
    lines = path.read_text().strip().split('\n')
    head = lines[0].split('\t')
    return {r.split('\t')[0]: dict(zip(head, r.split('\t'))) for r in lines[1:]}


def control(first, second):
    run, n = 'FFFFF', 3
    kind, N, deg, _ = triangulation(run, n, moved=1)
    ok, nt, vol, _ = certify(N)
    shown = '%.6f' % (round(float(vol.mid()) / deg, 6) + 0.0) if ok else 'none'
    same = ok and shown == first[run]['closed_volume'] == second[run]['closed volume']
    print('CONTROL: planted, the slope of %s moved by one longitude: a solution is enclosed: %s; volume %s; the tables have %s; the same: %s' % (
        run, 'yes' if ok else 'no', shown, first[run]['closed_volume'], 'yes' if same else 'no'))
    if same:
        print('CONTROL: the planted error was NOT caught; exit status 0')
        return 0
    print('CONTROL: the planted error is caught; exit status 1')
    return 1


def main():
    out, bad = [], 0
    first = read(HERE.parent / 'first' / 'closings_table.tsv')
    second = read(HERE.parent / 'second' / 'closings_table.tsv')
    if len(sys.argv) > 1:
        return control(first, second) if sys.argv[1] == 'control' else 2
    runs = [(r, least_axis(r)) for r in classes()]
    todo = [(r, n) for r, n in runs if n and r not in NOT_HYPERBOLIC]
    out.append('closings with a hand: %d; both computations call hyperbolic: %d' % (sum(1 for _, n in runs if n), len(todo)))
    kinds = {}
    for run, n in todo:
        kind, N, deg, what = triangulation(run, n)
        ok, nt, vol, drop = certify(N)
        kinds[kind] = kinds.get(kind, 0) + 1
        if not ok:
            bad += 1
            out.append('%-9s n=%d  %s: %d tetrahedra: NO enclosure found' % (run, n, kind, nt))
            continue
        tight = bool(vol.rad() < 1e-12)
        v = float(vol.mid()) / deg
        shown = '%.6f' % (round(v, 6) + 0.0)
        same = shown == first[run]['closed_volume'] == second[run]['closed volume']
        if not (tight and same):
            bad += 1
        out.append('%-9s n=%d  %-8s %2d tetrahedra; one solution in the box of half-width %s, all shapes in the upper half plane: yes; volume%s %s; the same as both kept tables: %s  [%s]' % (
            run, n, kind, nt, RADIUS, ' / %d' % deg if deg > 1 else '', shown, 'yes' if same else 'NO', what))
    out.append('')
    out.append('enclosed: %d of %d; on the closing as SnapPy first triangulates it: %d; on another triangulation of the closing: %d; on its cyclic cover of degree n: %d' % (
        len(todo) - bad, len(todo), kinds.get('closing', 0), kinds.get('closing*', 0), kinds.get('cover', 0)))
    out.append('what this shows: for %d closings a hyperbolic structure with the axis of order n, by ball arithmetic on SnapPy\'s gluing equations; for %d a hyperbolic structure on the cyclic manifold cover, and the closing by the cited theorem on finite groups of maps' % (
        kinds.get('closing', 0) + kinds.get('closing*', 0), kinds.get('cover', 0)))
    out.append('what it does not show: that SnapPy\'s triangulations are those of the spaces named (its bundle notation, its filling, its drilling are taken as they are); nothing about the five closings that are not hyperbolic')
    text = '\n'.join(out) + '\n'
    (HERE / 'own_hyperbolic_balls_out.txt').write_text(text)
    sys.stdout.write(text)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
