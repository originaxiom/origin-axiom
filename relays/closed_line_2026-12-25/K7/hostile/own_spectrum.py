"""K7, the hostile reader: a larger search. Every closed geodesic of N up to length 3, split by class.

For each of the nine hyperbolic closings: the pair A, B of own_holonomy.py (a is a, b is b), its polyhedron round
the reflection point, and this script's own listing of every group element that moves the centre by at most the
bound that holds all closed geodesics of length at most CUT (see own_holonomy.py for the bound). The elements are
sorted into closed geodesics: an element's axis that passes through the polyhedron is one lift of its geodesic, and
two such lifts belong to one geodesic exactly if face pairings carry one to the other step by step. A geodesic is
counted once, without a direction; its class is read from the exponents of a word for it.

Beside it, SnapPy's own list from its Dirichlet domain at four times double precision, on the bundle's own
triangulation, which has no names: the two lists of (length, twist up to sign) must be the same.

Then the same pair seen from another centre (conjugated by a fixed matrix): another polyhedron, with no symmetry,
and the list up to 0.05 above the largest of the three least lengths must come out the same, class by class.

What is printed for each class: the least length, how many closed geodesics (not run more than once) lie below CUT,
the next length among those, and the next length if a geodesic run three times is counted (it is in the same
class). Floating numbers; no enclosure. No data. Nothing is compared with a measured value.

usage: python3 own_spectrum.py          all nine; writes own_spectrum_out.txt
       python3 own_spectrum.py RUN ...   some of them (nothing is kept)
"""
import pathlib
import sys
import warnings

import numpy as np

warnings.filterwarnings("ignore")
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import own_holonomy as H  # noqa: E402

CUT = 3.0
OUT = []


def say(s=""):
    OUT.append(s)
    print(s, flush=True)


f6 = H.f6


def ends_batch(g):
    """the two fixed points on the sphere at infinity of each matrix (n x 2 x 2), as unit vectors (n x 3 each)"""
    a, b, c, d = g[:, 0, 0], g[:, 0, 1], g[:, 1, 0], g[:, 1, 1]
    disc = np.sqrt((a + d) ** 2 - 4 + 0j)
    small = np.abs(c) < 1e-12
    cs = np.where(small, 1, c)
    z1 = np.where(small, b / np.where(small, d - a, 1), ((a - d) + disc) / (2 * cs))
    z2 = ((a - d) - disc) / (2 * cs)

    def vec(z, at_infinity):
        n = np.abs(z) ** 2
        v = np.stack([2 * z.real, 2 * z.imag, n - 1], axis=1) / (n + 1)[:, None]
        v[at_infinity] = np.array([0.0, 0.0, 1.0])
        return v
    return vec(z1, np.zeros(len(g), dtype=bool)), vec(z2, small)


def keys_of(e1, e2):
    r1, r2 = np.round(e1, 5) + 0.0, np.round(e2, 5) + 0.0
    return [tuple(sorted([tuple(x), tuple(y)])) for x, y in zip(r1, r2)]


def meets_batch(e1, e2, normal, off, tol=1e-9):
    d = e2 - e1
    num = off[None] - e1 @ normal.T
    den = d @ normal.T
    with np.errstate(divide="ignore", invalid="ignore"):
        t = num / den
    lo = np.where(den < -1e-15, t, 0.0).max(axis=1)
    hi = np.where(den > 1e-15, t, 1.0).min(axis=1)
    bad = ((np.abs(den) <= 1e-15) & (num < 0)).any(axis=1)
    return (hi - lo > tol) & ~bad


MOVE = np.array([[1.3, 0.4 + 0.2j], [0.1 - 0.3j, (1 + (0.4 + 0.2j) * (0.1 - 0.3j)) / 1.3]])   # determinant 1; moves the centre by 0.694


def geodesics(a, b, cut=None):
    cut = CUT if cut is None else cut
    verts, fgens, fpar, fpts, tight, rad = H.domain(a, b)
    normal, off = fpts[:, 1:], fpts[:, 0] - 1
    r_used = np.ceil(rad * 1000) / 1000
    cosh_d = np.cosh(r_used) ** 2 * np.cosh(cut) + np.sinh(r_used) ** 2
    d_max = np.arccosh(cosh_d)
    emats, epar, epts = H.closure(fgens, fpar, np.cosh(d_max + r_used + 0.05))
    ln, tw = H.lengths_of(emats)
    sel = (epts[:, 0] <= cosh_d) & (ln > 1e-9) & (ln <= cut + 1e-9)
    listed = int((epts[:, 0] <= cosh_d).sum()) - 1
    emats, epar, ln, tw = emats[sel], epar[sel], ln[sel], tw[sel]
    e1, e2 = ends_batch(emats)
    through = meets_batch(e1, e2, normal, off)
    emats, epar, ln, tw, e1, e2 = emats[through], epar[through], ln[through], tw[through], e1[through], e2[through]
    keys = keys_of(e1, e2)
    axes = {}
    for i, k in enumerate(keys):
        if k not in axes or ln[i] < ln[axes[k]]:
            axes[k] = i                       # the element of least length on the axis: not a power
    klist = list(axes)
    index = {k: n for n, k in enumerate(klist)}
    parent = list(range(len(klist)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    reps = emats[[axes[k] for k in klist]]
    for f in fgens:
        h = f[None] @ reps @ H.adj(f)[None]
        h1, h2 = ends_batch(h)
        for n, kk in enumerate(keys_of(h1, h2)):
            if kk in index:
                parent[find(n)] = find(index[kk])
    comps = {}
    for n, k in enumerate(klist):
        comps.setdefault(find(n), []).append(axes[k])
    out = []
    for members in comps.values():
        i = min(members, key=lambda j: ln[j])
        out.append((float(ln[i]), float(tw[i]), (int(epar[i][0]), int(epar[i][1]))))
    out.sort()
    return out, rad, d_max, listed, len(fgens), len(verts)


def snappy_list(run):
    """SnapPy's closed geodesics up to CUT on the bundle's own triangulation filled along T T: (length, |twist|)"""
    import snappy
    from math import gcd
    m = snappy.ManifoldHP("b++" + H.cover_word(run))

    def is_long(p, q):
        n = m.copy()
        n.dehn_fill((p, q), 0)
        return n.homology().betti_number() == 1

    tr = m.cusp_neighborhood().translations(0)
    lo = next((p, q) for p in range(-9, 10) for q in range(-9, 10) if gcd(p, q) == 1 and is_long(p, q))
    t0, t1 = complex(tr[0]), complex(tr[1])
    lt = lo[0] * t0 + lo[1] * t1
    sl = next((p, q) for p in range(-20, 21) for q in range(-20, 21)
              if gcd(p, q) == 1 and abs(p * lo[1] - q * lo[0]) == 1 and abs(((p * t0 + q * t1) / lt).real) < 1e-5)
    m.dehn_fill(sl, 0)
    spec = m.length_spectrum(CUT, grouped=False)
    found = sorted((float(g.length.real()), abs(float(g.length.imag()))) for g in spec)
    long_form = [(str(g.length.real()).replace(" ", ""), str(g.length.imag()).replace(" ", "")) for g in spec]   # about 60 digits each
    # SnapPy's list can run a little past the cutoff asked for; those are counted apart
    return [x for x in found if x[0] <= CUT + 1e-9], [x for x in found if x[0] > CUT + 1e-9], long_form


NAMES = [((1, 0), "a "), ((0, 1), "b "), ((1, 1), "ab"), ((0, 0), "0 ")]


def one_run(run):
    got = H.refined(run)
    a, b = got[0], got[1]
    geo, rad, d_max, listed, nf, nv = geodesics(a, b)
    say("%s" % run)
    say("  radius of the polyhedron %s; every closed geodesic up to %s is the axis of an element moving the centre by at most %s; such elements listed: %d"
        % (f6(rad), f6(CUT), f6(d_max), listed))
    mine = sorted((l, abs(t)) for l, t, c in geo)
    theirs, beyond, long_form = snappy_list(run)
    same = len(mine) == len(theirs) and all(abs(x[0] - y[0]) < 1e-9 and abs(x[1] - y[1]) < 1e-9 for x, y in zip(mine, theirs))
    worst = max([abs(x[0] - y[0]) for x, y in zip(mine, theirs)] + [abs(x[1] - y[1]) for x, y in zip(mine, theirs)]) if len(mine) == len(theirs) else float("nan")
    say("  closed geodesics up to %s: %d here, %d in SnapPy's list; the same lengths and twists (up to sign) to 1e-9: %s%s"
        % (f6(CUT), len(mine), len(theirs), same,
           "" if not beyond else "; SnapPy's list holds %d more, of length %s, beyond the cutoff asked for"
           % (len(beyond), " ".join(sorted(set(f6(x[0]) for x in beyond))))))
    least = {}
    for c, name in NAMES:
        ls = [(l, t) for l, t, cc in geo if cc == c]
        if not ls:
            say("  class of %s: no closed geodesic up to %s" % (name, f6(CUT)))
            continue
        l0 = ls[0][0]
        at = [x for x in ls if x[0] < l0 + 1e-8]
        later = [x[0] for x in ls if x[0] > l0 + 1e-8]
        signs = sorted(set(round(t, 6) + 0.0 for l, t in at))
        both = len(signs) == 2 and abs(signs[0] + signs[1]) < 1e-5
        nxt = later[0] if later else None
        # a geodesic of the class run three times is in the class again
        with3 = sorted(later + [3 * l for l, t in ls if 3 * l <= CUT + 1e-9])
        say("  class of %s: least length %s, twist %s, closed geodesics of that length: %d; in the class up to %s: %d; the next length %s; the next if a geodesic run three times counts: %s"
            % (name, f6(l0), ("+-" + f6(abs(at[0][1]))) if both else " ".join(f6(s) for s in signs), len(at), f6(CUT), len(ls),
               f6(nxt) if nxt else "none up to " + f6(CUT), f6(with3[0]) if with3 else "none up to " + f6(CUT)))
        least[c] = l0
    # the three least lengths with 40 digits (from a word in a, b) against SnapPy's numbers at four times double precision
    import mpmath as mp
    mp.mp.dps = 40
    ma, mb = got[7], got[8]
    words = H.short_words(a, b, 10)
    digits = []
    for c in ((1, 0), (0, 1), (1, 1)):
        w = min((len(w), w) for w, cc, l, t in words if cc == c and abs(l - least[c]) < 1e-8)[1]
        le, te = H.length_twist_mp(H.word_matrix_mp(w, ma, mb))
        d = min(max(abs(mp.mpf(x) - le), abs(abs(mp.mpf(y)) - abs(te))) for x, y in long_form)
        digits.append(d)
    say("  the three least lengths and their twists, from words in a and b with 40 digits, against SnapPy's entries (its own four times double precision): the same to 1e-25: %s"
        % (max(digits) < mp.mpf(10) ** -25))
    deep = max(digits) < mp.mpf(10) ** -25
    # once more from another centre: the pair conjugated by a fixed matrix, so that the polyhedron is another one
    top = max(least[c] for c in ((1, 0), (0, 1), (1, 1))) + 0.05
    a2, b2 = MOVE @ a @ H.adj(MOVE), MOVE @ b @ H.adj(MOVE)
    geo2, rad2, d2, listed2, nf2, nv2 = geodesics(a2, b2, cut=top)
    first_list = sorted((round(l, 9), round(abs(t), 9), c) for l, t, c in geo if l <= top + 1e-9)
    second_list = sorted((round(l, 9), round(abs(t), 9), c) for l, t, c in geo2)
    agree = len(first_list) == len(second_list) and all(
        abs(x[0] - y[0]) < 1e-8 and abs(x[1] - y[1]) < 1e-8 and x[2] == y[2] for x, y in zip(first_list, second_list))
    say("  from a centre moved by 0.694: a polyhedron of %d faces, %d vertices, radius %s (the first has %d, %d, %s); closed geodesics up to %s: %d and %d, the same lengths, twists and classes: %s"
        % (nf2, nv2, f6(rad2), nf, nv, f6(rad), f6(top), len(second_list), len(first_list), agree))
    return same and agree and deep, worst


def main(argv):
    runs = argv or H.RUNS
    ok = True
    worst = 0.0
    for run in runs:
        same, w = one_run(run)
        ok &= same
        worst = max(worst, w)
        say()
    say("on every run the list made here and SnapPy's list are the same to 1e-9 (largest difference below 1e-11: %s), the least lengths agree with SnapPy's to 1e-25, and the second centre gives the same: %s" % (worst < 1e-11, ok))
    if not argv:
        (HERE / "own_spectrum_out.txt").write_text("\n".join(OUT) + "\n")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
