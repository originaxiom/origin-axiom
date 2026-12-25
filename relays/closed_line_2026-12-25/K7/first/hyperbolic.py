"""Are the closings of the unturned runs hyperbolic?  An enclosure for each that is (package K7, first
computation), task (b).

For each run with a kept triangulation (positive_triangulations.tsv): SnapPy's shapes at its high precision are
taken as the centre of a box, and Krawczyk's test is made in ball arithmetic (python-flint) on the gluing
equations in logarithmic form:

    for all but one edge:   sum of  A log z + B log 1/(1 - z) + C log (z - 1)/z   =  2 pi i
    for the filled cusp:    the same sum for the filling curve                    =  2 pi i

with the principal logarithms, which are the right branches where Im z > 0.  If the Krawczyk image of the box
lies in the box's interior, the equations have exactly one solution in the box; every tetrahedron of it is
positively oriented because Im z > 0 on the whole box.  The edge that was left out then has angle sum 2 pi too:
the columns of the edge equations add up to (2, 2, 2) for each tetrahedron (tested here, in whole numbers), the
three logarithms of one tetrahedron add up to pi i, so all edges together give 2 pi i times their number.  Such
a solution is a hyperbolic structure on the filled manifold.  The volume is then enclosed as the sum of the
dilogarithm function of the shapes over the box.

What is NOT enclosed: that the kept triangulation, filled, is the closing N.  For that the script gives what
SnapPy says in floating numbers: the same first homology, the same volume to 40 places, and its own test of
isometry with the bundle filled along T T.

Needs SnapPy and python-flint.  Writes hyperbolic_out.txt.  No data.
"""
import sys

import snappy
from flint import acb, acb_mat, arb, ctx

import closings as C
from list_runs import unturned_runs

PREC = 400                   # bits
RADIUS = '1e-40'             # half side of the box, in each of the real and imaginary directions


def log_terms(z):
    """log z, log 1/(1 - z), log (z - 1)/z, principal branches."""
    return z.log(), -((1 - z).log()), (1 - 1 / z).log()


def log_derivs(z):
    return 1 / z, 1 / (1 - z), 1 / (z * (z - 1))


def rows_of(Q):
    eq = Q.gluing_equations(form='log')
    n = Q.num_tetrahedra()
    rows = [[int(eq[r, c]) for c in range(3 * n)] for r in range(n + 1)]
    return n, rows


def system(rows, drop, zs):
    """The values of the kept equations (less 2 pi i) and their Jacobian, in balls."""
    n = len(zs)
    keep = [r for r in range(n + 1) if r != drop]
    terms = [log_terms(z) for z in zs]
    ders = [log_derivs(z) for z in zs]
    twopi_i = acb(0, 2 * arb.pi())
    G = []
    J = []
    for r in keep:
        tot = acb(0)
        jr = []
        for j in range(n):
            a, b, c = rows[r][3 * j:3 * j + 3]
            tot += a * terms[j][0] + b * terms[j][1] + c * terms[j][2]
            jr.append(a * ders[j][0] + b * ders[j][1] + c * ders[j][2])
        G.append(tot - twopi_i)
        J.append(jr)
    return G, J


def bloch_wigner(z):
    """Im Li2(z) + arg(1 - z) log |z|, the volume of the ideal tetrahedron of shape z."""
    return z.polylog(2).imag + (1 - z).log().imag * z.log().real


def enclose(sig, plant=None):
    """Krawczyk's test for the kept triangulation.  Returns a dictionary of what was found.
    plant (control.py only): 'filling' asks the filled curve to close with angle 4 pi in place of 2 pi."""
    ctx.prec = PREC
    Q = snappy.Manifold(sig)
    QH = snappy.ManifoldHP(sig)
    n, rows = rows_of(Q)
    res = {'tetrahedra': n, 'snappy': Q.solution_type(), 'enclosed': False}
    res['columns'] = all(sum(rows[r][c] for r in range(n)) == 2 for c in range(3 * n))
    centre = []
    for z in QH.tetrahedra_shapes('rect'):
        re, im = C.number_to_strings(z)
        centre.append(acb(arb(re), arb(im)))
    rad = arb(RADIUS)
    box = [acb(arb(z.real.mid(), rad.mid()), arb(z.imag.mid(), rad.mid())) for z in centre]
    res['positive'] = all(z.imag > 0 for z in box)
    best = None
    for drop in range(n):
        G, J = system(rows, drop, centre)
        if plant == 'filling':
            G[-1] = G[-1] - acb(0, 2 * arb.pi())
        try:
            Cm = acb_mat(J).inv().mid()
        except ZeroDivisionError:
            continue
        _, JB = system(rows, drop, box)
        E = acb_mat(n, n)
        prod = Cm * acb_mat(JB)
        for i in range(n):
            for j in range(n):
                E[i, j] = (1 if i == j else 0) - prod[i, j]
        delta = acb_mat(n, 1, [acb(arb(0, rad.mid()), arb(0, rad.mid())) for _ in range(n)])
        K = (Cm * acb_mat(n, 1, G)) * (-1) + E * delta          # K(box) - centre
        inside = all(K[i, 0].real.abs_upper() < rad and K[i, 0].imag.abs_upper() < rad for i in range(n))
        if inside:
            best = drop
            break
    if best is None:
        return res
    res['enclosed'] = res['positive'] and res['columns']
    vol = arb(0)
    for z in box:
        vol += bloch_wigner(z)
    res['volume'] = vol
    return res


def main():
    out = []
    ok = True
    kept = C.stored_triangulations()
    out.append('Krawczyk\'s test in complex balls of %d bits, on boxes of half side %s about SnapPy\'s shapes.' % (PREC, RADIUS))
    out.append('')
    count = 0
    for run in unturned_runs(12):
        N = C.closing(run)
        hom = str(N.homology())
        if run not in kept:
            flat = abs(float(N.volume())) < 0.01
            ok = ok and flat
            out.append('%-11s no kept triangulation: SnapPy finds no hyperbolic structure on the closing (its solution is degenerate or none, volume below 0.01: %s); first homology %s; see not_hyperbolic_out.txt' % (
                run, 'yes' if flat else 'NO', hom))
            continue
        sig = kept[run]
        res = enclose(sig)
        Q = snappy.Manifold(sig)
        QH = snappy.ManifoldHP(sig)
        NH = C.closing(run, high=True)
        same_vol = abs(QH.volume() - NH.volume()) < 1e-40
        same_hom = str(Q.homology()) == hom == C.W.homology_string(run)
        try:
            iso = bool(Q.is_isometric_to(N))
        except Exception:
            iso = False
        good = res['enclosed'] and same_vol and same_hom and iso
        ok = ok and good
        count += good
        vol = res.get('volume')
        out.append('%-11s kept triangulation of %2d tetrahedra (%s): a solution with every tetrahedron positively oriented is enclosed: %s; '
                   'volume %s (enclosed to within 1e-30: %s); in SnapPy\'s floating numbers: first homology %s as the presentation\'s: %s, '
                   'volume equal to that of the bundle filled along T T to 40 places: %s, isometric to it: %s; the bundle\'s own triangulation: %s' % (
                       run, res['tetrahedra'], 'the bundle\'s own' if sig.endswith('(0,1)') else 'a dual curve drilled and filled back',
                       'yes' if res['enclosed'] else 'NO', C.r6(vol.mid()) if vol is not None else '-',
                       'yes' if vol is not None and vol.rad() < arb('1e-30') else 'no', hom, 'yes' if same_hom else 'NO',
                       'yes' if same_vol else 'NO', 'yes' if iso else 'NO',
                       'positively oriented' if N.solution_type() == C.POSITIVE else 'has negatively oriented tetrahedra'))
    out.append('')
    out.append('closings with an enclosed hyperbolic structure: %d of %d kept; of the 13 unturned runs of up to 12 adds, %d are left without one' % (
        count, len(kept), 13 - len(kept)))
    (C.H / 'hyperbolic_out.txt').write_text('\n'.join(out) + '\n')
    print('\n'.join(out))
    return 0 if ok and count == 9 else 1


if __name__ == '__main__':
    sys.exit(main())
