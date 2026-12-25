"""(e), (f): the symmetries of N that the run's shape gives, as automorphisms of the free group on a, b that carry the
relators' normal subgroup to itself, and what each does to the three classes modulo 2.

Exact part (words, free reduction; standard library):
  d : a -> a^-1, b -> a b a^-1          (an involution)
  h : a -> b a^-1 b^-1, b -> b a b^-1 a^-1 b^-1
  1. d L d = L^-1;  d P d = P h;  h L = L h;  P h P h = 1.        (four identities on short words)
  2. So for every run, with rev the automorphism of the run's letters taken in the opposite order:
        d psi d = rev^-1 h,    and     d psi psi d = rev^-2.
     The first is checked here on each run by free reduction (rev d psi d = h); the second follows from it and from 1.
  3. If the reversed word is a rotation of the run, rev = t psi t^-1 with t a product of the run's first letters, and
        theta = t^-1 d      gives      theta psi psi theta^-1 = psi^-2,
     so theta carries { psi psi (w) w^-1 } to { psi^-2 (w') w'^-1 }, the same normal subgroup: theta is an automorphism of
     the group of N. Checked here in the form  psi theta psi = k theta  and  k psi k = psi,  k = t^-1 h t.
     theta reverses the run, so it keeps the orientation of N when it turns the fibre over (determinant -1) and reverses
     it when it does not (determinant +1).
  4. If the run is a power of a shorter run w, psi_w commutes with psi and is an automorphism of the group of N.
  5. The reversed word of F F F L F L L L F L L is a rotation of F F F L L F L L L F L: the same theta is an isomorphism of
     the two groups.
What each does to the classes is its matrix of exponent sums modulo 2.

Numerical part (mpmath): with the holonomy of holonomy.tsv, the character of rho after the automorphism is that of rho
('same') or its complex conjugate ('mirror'), up to the signs of a lift, and the relators stay relators.
  6. A rotation of the run conjugates psi by the automorphism t of the letters passed; t renames the three classes.
Kept output: symmetries_out.txt. Reads three_lengths.tsv for the last two tables."""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import mpmath as mp
import k7lib as K

D0 = {'a': 'A', 'b': 'abA'}
H0 = {'a': 'bAB', 'b': 'baBAB'}
L, P = K.SUBST['L'], K.SUBST['P']
LINV = {'a': 'a', 'b': 'bA'}
ID = {'a': 'a', 'b': 'b'}
INV = {'L': LINV, 'P': P}

def comp(*fs):
    """f1 o f2 o ... o fk (the last is applied first)."""
    out = ID
    for f in reversed(fs):
        out = K.compose(f, out)
    return out

def partial(lets):
    """s_j o ... o s_1 for the letters given in order."""
    out = ID
    for c in lets:
        out = K.compose(K.SUBST[c], out)
    return out

def partial_inverse(lets):
    """(s_j o ... o s_1)^-1 = s_1^-1 o ... o s_j^-1."""
    out = ID
    for c in reversed(lets):
        out = K.compose(INV[c], out)
    return out

def perm_mod2(f):
    """What the automorphism does to the classes a, b, ab."""
    (m11, m12), (m21, m22) = K.exponent_matrix(f)
    img = {'a': (m11 % 2, m12 % 2), 'b': (m21 % 2, m22 % 2)}
    img['ab'] = ((img['a'][0] + img['b'][0]) % 2, (img['a'][1] + img['b'][1]) % 2)
    return {k: K.CLASS_NAME[v] for k, v in img.items()}

def det(f):
    (m11, m12), (m21, m22) = K.exponent_matrix(f)
    return m11 * m22 - m12 * m21

def letter_identities():
    return [('d d = 1', comp(D0, D0) == ID),
            ('d L d = L^-1', comp(D0, L, D0) == LINV),
            ('d P d = P h', comp(D0, P, D0) == comp(P, H0)),
            ('h L = L h', comp(H0, L) == comp(L, H0)),
            ('P h P h = 1', comp(P, H0, P, H0) == ID),
            ('h fixes a b a^-1 b^-1', K.apply_hom(H0, 'abAB') == 'abAB'),
            ('L fixes a b a^-1 b^-1 and P inverts it', K.apply_hom(L, 'abAB') == 'abAB' and K.apply_hom(P, 'abAB') == 'baBA')]

def reversal(run, target=None):
    """theta = t^-1 d with theta psi_run^2 theta^-1 = psi_target^-2 (target = run if None), or None if the reversed word of
    run is not a rotation of target. Returns (theta, k, checks)."""
    target = target or run
    c, ct = K.letters(run), K.letters(target)
    crev = c[::-1]
    shifts = [j for j in range(len(ct)) if ct[j:] + ct[:j] == crev]
    if not shifts:
        return None
    j = shifts[0]
    psi, psit = K.psi_words(run), K.psi_words(target)
    rev = partial(crev)                                   # the letters of run in the opposite order
    t, tinv = partial(ct[:j]), partial_inverse(ct[:j])
    theta = comp(tinv, D0)
    k = comp(tinv, H0, t)
    checks = [('rev d psi d = h', comp(rev, D0, psi, D0) == H0),
              ('rev = t psi_target t^-1', comp(rev, t) == comp(t, psit)),
              ('psi_target theta psi = k theta', comp(psit, theta, psi) == comp(k, theta)),
              ('k psi_target k = psi_target', comp(k, psit, k) == psit)]
    return theta, k, checks, j, len(shifts)

def load_holonomy():
    """The characters of holonomy.tsv, each made exact to 50 digits again by solving the two relators (they are kept to 30
    places, and the checks below pass through psi psi, which loses up to ten of them)."""
    import find_holonomy as FH
    out = {}
    path = HERE / 'holonomy.tsv'
    if not path.exists():
        return out
    mp.mp.dps = 50
    for line in path.read_text().splitlines()[1:]:
        f = line.split('\t')
        x, y, z, res, sv = FH.polish(f[0], mp.mpc(f[3], f[4]), mp.mpc(f[5], f[6]), mp.mpc(f[7], f[8]), digits=50)
        out[f[0]] = (x, y, z)
    return out

def rep(xyz):
    x, y, z = xyz
    al = (x + mp.sqrt(x * x - 4)) / 2
    be = (y + mp.sqrt(y * y - 4)) / 2
    t = z - al * be - 1 / (al * be)
    return mp.matrix([[al, 1], [0, 1 / al]]), mp.matrix([[be, 0], [t, 1 / be]])

def evaluate(w, A, B):
    Ai = mp.matrix([[A[1, 1], -A[0, 1]], [-A[1, 0], A[0, 0]]])
    Bi = mp.matrix([[B[1, 1], -B[0, 1]], [-B[1, 0], B[0, 0]]])
    M = mp.eye(2)
    for c in w:
        M = M * {'a': A, 'A': Ai, 'b': B, 'B': Bi}[c]
    return M

def character_after(f, xyz_source, xyz_target, run_target):
    """With rho the holonomy of the target run: is the character of rho o f that of the source holonomy ('same'), its
    complex conjugate ('mirror'), or neither, up to the signs of a lift; and do the source's relators stay relators."""
    mp.mp.dps = 50
    A, B = rep(xyz_target)
    Fa, Fb = evaluate(f['a'], A, B), evaluate(f['b'], A, B)
    got = (Fa[0, 0] + Fa[1, 1], Fb[0, 0] + Fb[1, 1], (Fa * Fb)[0, 0] + (Fa * Fb)[1, 1])
    def match(u, v):
        return any(abs(u[0] - sa * v[0]) + abs(u[1] - sb * v[1]) + abs(u[2] - sa * sb * v[2]) < mp.mpf(10) ** -20
                   for sa in (1, -1) for sb in (1, -1))
    kind = 'same' if match(got, xyz_source) else 'mirror' if match(got, tuple(mp.conj(v) for v in xyz_source)) else 'neither'
    return kind

def relators_kept(f, run_source, xyz_target):
    """rho_target(f(psi_source psi_source (x))) = rho_target(f(x)) for x = a, b: f carries the source's relators to trivial
    elements of the target group (the target holonomy is faithful)."""
    mp.mp.dps = 50
    A, B = rep(xyz_target)
    Fa, Fb = evaluate(f['a'], A, B), evaluate(f['b'], A, B)
    X, Y = K.pair_map(run_source, Fa, Fb, lambda p, q: p * q)
    X, Y = K.pair_map(run_source, X, Y, lambda p, q: p * q)
    err = max(abs((X - Fa)[i, j]) for i in range(2) for j in range(2)) + max(abs((Y - Fb)[i, j]) for i in range(2) for j in range(2))
    return bool(err < mp.mpf(10) ** -20)

def load_lengths():
    out = {}
    path = HERE / 'three_lengths.tsv'
    if not path.exists():
        return out
    for line in path.read_text().splitlines()[1:]:
        f = line.split('\t')
        if f[4] == 'yes':
            out[f[0]] = {'a': f[6], 'b': f[8], 'ab': f[10], 'ta': f[7], 'tb': f[9], 'tab': f[11]}
    return out

RUNS = ['FFF', 'LLLLFFF', 'LLFLLFLLF', 'FFLFLFFLL', 'LFFLFFFFF', 'FFFFFFFFF',
        'FFFLFLLLFLL', 'FFFLLFLLLFL', 'FFFFLLLFLLL', 'FFLLFLFLFLL', 'FFFFLFLFLFL', 'FFFLLLLLLLL', 'FFLLLLFLLLL']

def main():
    out = []
    out.append('1. the identities on the letters:')
    for name, ok in letter_identities():
        out.append('   %-45s %s' % (name, ok))
    hol, lengths = load_holonomy(), load_lengths()
    out.append('')
    out.append('2. run by run')
    summary = []
    for run in RUNS:
        psi = K.psi_words(run)
        base, kpow = K.root(run)
        out.append('== %s' % run)
        out.append('   psi: a -> %d letters, b -> %d letters; psi is the identity on the classes modulo 2: %s' % (
            len(psi['a']), len(psi['b']), perm_mod2(psi) == {'a': 'a', 'b': 'b', 'ab': 'ab'}))
        note = []
        # powers
        if kpow > 1:
            pw = K.psi_words(base)
            again = ID
            for _ in range(kpow):
                again = K.compose(pw, again)
            pm = perm_mod2(pw)
            ring = len({pm['a'], pm['b'], pm['ab']}) == 3 and pm['a'] != 'a' and pm['b'] != 'b'
            line = '   a power: (%s)^%d; psi of %s done %d times is psi: %s; it turns the cube by 1/%d; on the classes: a -> %s, b -> %s, ab -> %s (a ring of three: %s)' % (
                base, kpow, base, kpow, again == psi, K.turn_order(base), pm['a'], pm['b'], pm['ab'], ring)
            if run in hol:
                line += '; character of rho after it: %s; relators stay relators: %s' % (
                    character_after(pw, hol[run], hol[run], run), relators_kept(pw, run, hol[run]))
            out.append(line)
            out.append('      psi of %s: a -> %s, b -> %s' % (base, pw['a'], pw['b']))
            if ring:
                note.append('the run %s turns the three classes in a ring' % base)
        # reversal
        r = reversal(run)
        if r is None:
            rc = min(K.rotations(K.reverse_class(run)))
            out.append('   not its own reverse (the reverse is the class of %s)' % rc)
        else:
            theta, k, checks, j, nshift = r
            pm = perm_mod2(theta)
            moved = [c for c in ('a', 'b', 'ab') if pm[c] != c]
            kept = [c for c in ('a', 'b', 'ab') if pm[c] == c]
            line = '   its own reverse: theta = t^-1 d, t the first %d letters (L, P) of the run; exact checks: %s' % (
                j, '; '.join('%s: %s' % c for c in checks))
            out.append(line)
            out.append('      theta: a -> %s, b -> %s' % (theta['a'] if len(theta['a']) < 80 else '(%d letters)' % len(theta['a']),
                                                          theta['b'] if len(theta['b']) < 80 else '(%d letters)' % len(theta['b'])))
            line = '      on the classes: a -> %s, b -> %s, ab -> %s; determinant of its matrix %+d, so it %s the orientation of N (it reverses the run)' % (
                pm['a'], pm['b'], pm['ab'], det(theta), 'keeps' if det(theta) == -1 else 'reverses')
            if run in hol:
                line += '; character of rho after it: %s; relators stay relators: %s' % (
                    character_after(theta, hol[run], hol[run], run), relators_kept(theta, run, hol[run]))
            out.append(line)
            if len(moved) == 2:
                note.append('theta exchanges %s and %s and keeps %s' % (moved[0], moved[1], kept[0]))
            else:
                note.append('theta keeps all three classes')
        summary.append((run, note))
    out.append('')
    out.append('3. the two runs that are neither: F F F L F L L L F L L and its reverse F F F L L F L L L F L')
    r = reversal('FFFLFLLLFLL', 'FFFLLFLLLFL')
    theta, k, checks, j, nshift = r
    pm = perm_mod2(theta)
    out.append('   theta = t^-1 d, t the first %d letters (L, P) of F F F L L F L L L F L; exact checks: %s' % (
        j, '; '.join('%s: %s' % c for c in checks)))
    out.append('   it carries the relators of the first to those of the second, so it is an isomorphism of the two groups; on the classes: a -> %s, b -> %s, ab -> %s' % (
        pm['a'], pm['b'], pm['ab']))
    if 'FFFLFLLLFLL' in hol and 'FFFLLFLLLFL' in hol:
        out.append('   character of the second holonomy after theta, against the first holonomy: %s; the first relators stay relators: %s' % (
            character_after(theta, hol['FFFLFLLLFLL'], hol['FFFLLFLLLFL'], 'FFFLLFLLLFL'),
            relators_kept(theta, 'FFFLFLLLFLL', hol['FFFLLFLLLFL'])))
    if 'FFFLFLLLFLL' in lengths and 'FFFLLFLLLFL' in lengths:
        l1, l2 = lengths['FFFLFLLLFLL'], lengths['FFFLLFLLLFL']
        out.append('   lengths of the first (a, b, ab): %s %s %s; of the second: %s %s %s' % (l1['a'], l1['b'], l1['ab'], l2['a'], l2['b'], l2['ab']))
        out.append('   the first carried over by theta (class c of the first is class theta(c) of the second): %s' % (
            ', '.join('%s of the first = %s of the second: %s against %s' % (c, pm[c], l1[c], l2[pm[c]]) for c in ('a', 'b', 'ab'))))
        out.append('   the two share one triple: %s; the three lengths are all different: %s' % (
            all(abs(float(l1[c]) - float(l2[pm[c]])) < 2e-6 for c in ('a', 'b', 'ab')),
            len({l1['a'], l1['b'], l1['ab']}) == 3 and min(abs(float(l1[p]) - float(l1[q])) for p, q in (('a', 'b'), ('a', 'ab'), ('b', 'ab'))) > 1e-6))
    out.append('')
    out.append('4. the lengths against the symmetries (three_lengths.tsv)')
    out.append('run\tthe three lengths (a, b, ab)\twhich are equal (to 1e-6)\twhat the symmetries found give')
    for run, note in summary:
        if run not in lengths:
            out.append('%s\tnot hyperbolic: no lengths\t-\t%s' % (run, '; '.join(note) if note else 'no symmetry from the run\'s shape'))
            continue
        l = lengths[run]
        eq = [p + ' = ' + q for p, q in (('a', 'b'), ('a', 'ab'), ('b', 'ab')) if abs(float(l[p]) - float(l[q])) < 1e-6]
        out.append('%s\t%s %s %s\t%s\t%s' % (run, l['a'], l['b'], l['ab'], ', '.join(eq) if eq else 'none',
                                              '; '.join(note) if note else 'no symmetry from the run\'s shape'))
    out.append('')
    out.append('5. the names under rotation. The classes a, b, ab are named by the representative of the run. For the rotation that')
    out.append('   starts k letters (L, F) later, psi\' = t psi t^-1 with t the automorphism of the letters passed (exact check below), and')
    out.append('   the class c of the run is the class t(c) of the rotation.')
    out.append('run\trotation\tpsi\' t = t psi\ta, b, ab of the run are named\tleast lengths of the rotation (a, b, ab)')
    for run in RUNS:
        if run not in lengths:
            continue
        psi = K.psi_words(run)
        for k in range(len(run)):
            rot = run[k:] + run[:k]
            t = partial(K.letters(run[:k]))
            exact = comp(K.psi_words(rot), t) == comp(t, psi)
            pm = perm_mod2(t)
            new_l = {pm[c]: lengths[run][c] for c in ('a', 'b', 'ab')}
            out.append('%s\t%s\t%s\t%s, %s, %s\t%s %s %s' % (run, rot, exact, pm['a'], pm['b'], pm['ab'], new_l['a'], new_l['b'], new_l['ab']))
    text = '\n'.join(out) + '\n'
    (HERE / 'symmetries_out.txt').write_text(text)
    sys.stdout.write(text)

if __name__ == '__main__':
    main()
