"""B2079, main's own run: for histories that leave the cube unturned, closed with no axis and hyperbolic, the shortest closed curve in each of the three classes modulo 2 of
the two-sided space.  The set of three lengths; which class is which is not asked.  Main's code with SnapPy's list of closed curves and their words, in floating numbers.
    python3 three_lengths.py RUN ...            (runs in L and F = L P)"""
import warnings; warnings.filterwarnings("ignore")
import sys
def twice(run):
    """the run done twice, in L and R: the group of the two-sided space"""
    w, flip = '', False
    for ch in run*2:
        w += 'R' if flip else 'L'
        if ch == 'F': flip = not flip
    return w
def mod2(G):
    """the homomorphisms of the group to a sign, as vectors on its generators: the classes modulo 2 are told by them"""
    gens = G.generators(); idx, rows, piv, n = {g: i for i, g in enumerate(gens)}, [], {}, len(gens)
    for r in G.relators():
        v = [0]*n
        for ch in r: v[idx[ch.lower()]] ^= 1
        rows.append(v)
    for v in rows:
        for p, w in piv.items():
            if v[p]: v = [a ^ b for a, b in zip(v, w)]
        if any(v): p = v.index(1); piv = {q: ([a ^ b for a, b in zip(w, v)] if w[p] else w) for q, w in piv.items()}; piv[p] = v
    free = [i for i in range(n) if i not in piv]; basis = []
    for f in free:
        x = [0]*n; x[f] = 1
        for p, w in piv.items(): x[p] = sum(w[i]*x[i] for i in free) % 2
        basis.append(x)
    return idx, basis
def lengths(run, cuts=(0.8, 1.2, 1.7, 2.2)):
    import snappy
    N = snappy.Manifold('b++' + twice(run)); N.dehn_fill((0, 1))
    for _ in range(40):
        if N.solution_type() == 'all tetrahedra positively oriented': break
        N.randomize()
    N = snappy.ManifoldHP(N); idx, basis = mod2(N.fundamental_group(simplify_presentation=False)); best = {}; assert len(basis) == 2
    for cut in cuts:
        for g in N.length_spectrum(cut, include_words=True, grouped=False):
            r, c = float(g.length.real()), tuple(sum(x[idx[ch.lower()]] for ch in g.word) % 2 for x in basis)
            if any(c) and (c not in best or r < best[c] - 1e-9): best[c] = r
        if len(best) == 3: break
    return float(N.volume()), sorted(best.values())
if __name__ == '__main__':
    for run in sys.argv[1:]:
        try: v, l = lengths(run); print('%-12s volume %.6f   %s' % (run, v, '  '.join('%.6f' % x for x in l)), flush=True)
        except Exception as e: print('%-12s no domain met: %s' % (run, str(e).split('.')[0]), flush=True)
