"""Card CH-V3b (M113): go on listening to Voice 3's quantization, by the same rule. The web seat's own code.

Data-free. No frame, no nineteen, no claim card. Built on the CH-V3 instrument (relays/chat1_2026-12-02_chv3/, the
core and the fibre sampling unchanged), so the objects and the moves are those of A126: the skein algebra of the
once-punctured torus at A = e(1/2N); the pull-backs of the N-dimensional Chekhov-Fock irreducibles; each placed by its
threading; the nodes (0,0,0) and (2,2,2), their fibres sampled at the diagonal ray and on each branch; every puncture
weight; exact arithmetic over F_p.

WHAT IS DONE (the card's three places, nothing chosen)
A. Odd N = 11, 13, 15, 17 (15 is the first odd N with two prime factors). At both nodes, every weight, the ray points
   and one random point per fibre branch: the generated algebra, its radical layers, whether each layer is simple; the
   weight -> top-layer rule of A126 read on every row.
B. The groups. For odd N = 11 to 17 at both nodes, and even N = 10, 12, 14 at (2,2,2), at the first ray point: on each
   simple layer of dimension d >= 2, the intertwiners of S, tau, T; T's projective order and whether T is
   semisimple; the projective orders of the five words of A126's post hoc 2 at three primes; then, unless a word's
   orders differ between the primes (finite values) or T is not semisimple (either is read as infinite), the projective
   closure of <S, tau> (cap 200,000 for d <= 4, 50,000 above), its element-order counts when at most 5000.
   Also N = 3 to 9 at (0,0,0)'s d = 3 layer and at (2,2,2), so that the whole N range is in one output.
C. The even-N layers at (0,0,0), split into simples. N = 2 to 14 even, the threading's own family, every weight, the
   first ray point and one random curve point. Each radical layer is semisimple; it is split by the eigenspaces of a
   random central element (eigenvalues found by evaluating the characteristic polynomial on all of F_p) into isotypic
   parts; each part's simple dimension d (its algebra has dimension d^2) and multiplicity; a simple submodule is cut from
   a part by an eigenspace of a random element of its commutant. Then the action of S, tau, T on the simple types (which
   type each twist is isomorphic to) as a permutation, and on each type fixed by all three, the projective group.
D. Plate data (plate-data/1) for the numbers that vary with N: the projective group orders on (0,0,0)'s d = 2 and d = 3
   layers and on (2,2,2)'s middle split, against N.
The core's trace-form radical is replaced here by the same computation with its Gram matrix formed as one product
(speed only).

EXPECTATIONS, WRITTEN BEFORE THE RUN (nothing passes or fails on them)
X1. Nothing new in A: at N = 11, 13, 15, 17, one irreducible weight at each node and every split (t, N - t) with the
    weight fixing t by A126's rule; N = 15 the same as the primes.
X2. (0,0,0): S_4 on d = 2 and a group of order 24 N^2 on d = 3 at every N run (2904, 4056, 5400, 6936 for N = 11 to
    17); d >= 4 infinite; T semisimple of order 4N on d >= 3.
X3. (2,2,2): the middle split ((N+1)/2, (N-1)/2) gives |PSL(2,Z/N)|: 660, 1092, 1440, 2448 for N = 11, 13, 15, 17; T of
    order N; T not semisimple on layers above (N+1)/2; the other small layers infinite.
X4. Even N at (2,2,2), N = 10, 12, 14: finite groups on some layers, with T of order 2N; T not semisimple above
    N/2 + 1.
X5. C: the referee's centres (one layer isotypic, the other with four one-dimensional types) recur at every even N; the
    four one-dimensional types are permuted by S and tau (as the sign changes of x, y, z are), and the isotypic layer's
    simple carries a finite group. Low confidence.
"""
import json
import random
import sys
import time

import numpy as np

sys.dont_write_bytecode = True
HERE = __file__.rsplit('/', 1)[0]
sys.path.insert(0, HERE + '/../chat1_2026-12-02_chv3')
import chv3_core as K  # noqa: E402
import chv3_listen as LS  # noqa: E402
import chv3_posthoc_layers as PL  # noqa: E402
import chv3_posthoc_words as PW  # noqa: E402
import chv3_posthoc_jordan as PJ  # noqa: E402

LS.NRAND = 1
SEED = 113


def fast_radical(F, mats):
    """the core's trace-form radical, with the Gram matrix tr(b_i b_j) computed as one product (same result)."""
    p = F.p
    Bf = np.array([Mx.flatten() for Mx in mats], dtype=np.int64)
    BTf = np.array([Mx.T.flatten() for Mx in mats], dtype=np.int64)
    G = (Bf @ BTf.T) % p
    ns = K.nullspace(F, G)
    out = []
    for v in ns:
        Mx = np.zeros_like(mats[0])
        for coef, Bm in zip(v, mats):
            if coef:
                Mx = (Mx + int(coef) * Bm) % p
        out.append(Mx)
    return out


K.radical = fast_radical


# ---------- A: modules ----------
def modules(N, rng):
    F = K.Field(N)
    inv2 = pow(2, -1, N)
    out = {'N': N, 'p': F.p, 'rows': []}
    for P in ('000', '222', '333', 'generic'):
        for lab, w in LS.fibre(F, P, rng):
            rs = LS.reps_over(F, 1, w, 'frobenius')
            if rs is None:
                out['rows'].append({'P': P, 'pt': lab, 'skipped': True})
                continue
            for R in rs:
                X, Y, Z = R.gens()
                rel = K.check_relations(F, R.A, X, Y, Z)
                thr = all(K.scalar_of(K.cheb(F, (-G) % F.p, N)) == v
                          for G, v in zip((X, Y, Z), LS.classical(F, w)))
                m = PL.lam_power(F, R, R.H * R.H % F.p)
                lays = PL.layer_reps(F, R)
                top = [d for d, _, _, where in lays if where in ('top', 'whole')][0]
                if P == '000':
                    pred = N if m[0] == 0 else m[0] * (N // m[1])
                elif P == '222':
                    j = ((m[0] * 2 * N // m[1] - N) // 2) % N
                    pred = N if j == 0 else (j * inv2) % N
                else:
                    pred = N
                out['rows'].append({'P': P, 'pt': lab, 'm': m, 'rel': rel, 'thr': thr,
                                    'layers': [(d, where, simple) for d, _, simple, where in lays],
                                    'rule': top == pred})
    return out


def summarize_modules(res):
    lines = []
    for r0 in res:
        rows = [r for r in r0['rows'] if 'layers' in r]
        bad = sum(1 for r in rows if not (r['rel'] and r['thr']))
        rule = sum(1 for r in rows if not r['rule'])
        shapes = {}
        for r in rows:
            k = (r['P'], tuple(sorted(d for d, _, _ in r['layers'])), all(s for _, _, s in r['layers']))
            shapes[k] = shapes.get(k, 0) + 1
        lines.append('N=%d p=%d: %d representations; relations or threading failing %d; weight rule failing %d; '
                     'skipped points %d' % (r0['N'], r0['p'], len(rows), bad, rule,
                                            sum(1 for r in r0['rows'] if 'skipped' in r)))
        for k in sorted(shapes, key=str):
            lines.append('   (P, layer dims, all simple) %s x%d' % (k, shapes[k]))
    return lines


# ---------- B: groups ----------
def layer_groups(N, nodes, skip, want_closure):
    F = K.Field(N, skip=skip)
    rng = random.Random(7)
    out = {}
    for P in nodes:
        lab, w = LS.fibre(F, P, rng)[0]
        for R in LS.reps_over(F, 1, w, 'frobenius'):
            m = PL.wclass(PL.lam_power(F, R, R.H * R.H % F.p))
            lays = PL.layer_reps(F, R)
            dims = sorted(d for d, _, _, _ in lays)
            for d, sig, simple, where in lays:
                if not simple or d < 2 or (P, d, m) in out:
                    continue
                Ls = {}
                for g in ('S', 'tau', 'T'):
                    sp = K.intertwiners(F, list(sig), list(K.act(F, R.A, g, *sig)))
                    if len(sp) == 1:
                        Ls[g] = sp[0]
                if len(Ls) < 3:
                    out[(P, d, m)] = {'int': False}
                    continue
                e = {'int': True, 'split': dims, 'T_order': K.proj_order_bsgs(F, Ls['T']),
                     'T_ss': PJ.semisimple(F, Ls['T'])[0],
                     'words': {nm: K.proj_order_bsgs(F, Wd) for nm, Wd in PW.words(F, Ls).items()}}
                if want_closure:
                    e['Ls'] = Ls
                out[(P, d, m)] = e
    return F, out


def groups(N, nodes):
    trip = [layer_groups(N, nodes, s, s == 0) for s in (0, 1, 2)]
    F0, base = trip[0]
    res = []
    for key in sorted(base, key=str):
        e = base[key]
        row = {'P': key[0], 'd': key[1], 'm': key[2]}
        if not e['int'] or any(not t[1].get(key, {}).get('int') for t in trip):
            row['verdict'] = 'no intertwiner'
            res.append(row)
            continue
        row['split'] = e['split']
        row['T_order'] = [t[1][key]['T_order'] for t in trip]
        row['T_ss'] = [t[1][key]['T_ss'] for t in trip]
        row['words'] = {nm: [t[1][key]['words'][nm] for t in trip] for nm in e['words']}
        differ = any(len(set(v)) > 1 and None not in v for v in row['words'].values())
        all_none = [nm for nm, v in row['words'].items() if v == [None, None, None]]
        if not all(row['T_ss']):
            row['verdict'] = 'infinite (T not semisimple)'
        elif differ:
            row['verdict'] = 'infinite (word orders differ between primes)'
        else:
            cap = 200000 if key[1] <= 4 else 50000
            order, elems = K.proj_closure(F0, [e['Ls']['S'], e['Ls']['tau']], cap=cap)
            row['closure'] = order
            if order is not None and order <= 5000:
                st = {}
                for Mx in elems:
                    o = K.proj_order(F0, Mx)
                    st[o] = st.get(o, 0) + 1
                row['elem_orders'] = dict(sorted(st.items()))
            if order is not None:
                row['verdict'] = 'finite, order %d' % order
            elif key[1] == 2:
                row['verdict'] = 'infinite (d = 2 closure past 60)'
            else:
                row['verdict'] = 'closure past the cap; words beyond 9 million at three primes: %s' % all_none
        res.append(row)
    return F0.p, res


# ---------- C: even-N layers at (0,0,0) ----------
def roots_poly(F, coeffs):
    """all roots in F_p of the polynomial (highest coefficient first), by evaluation on all of F_p."""
    p = F.p
    xs = np.arange(p, dtype=np.int64)
    acc = np.zeros(p, dtype=np.int64)
    for c in coeffs:
        acc = (acc * xs + int(c)) % p
    return [int(v) for v in np.nonzero(acc == 0)[0]]


def restrict(F, gens, Bm):
    return [K.solve_cols(F, Bm, K.mmul(F, G, Bm)) % F.p for G in gens]


def kernel_cols(F, Mx):
    ns = K.nullspace(F, Mx)
    return np.array(ns, dtype=np.int64).T if ns else None


def split_layer(F, sig, rng):
    """isotypic parts of a semisimple layer: list of (d, mult, simple gens, part dim)."""
    p = F.p
    s = len(sig[0])
    mats = K.algebra(F, list(sig))
    cols = []
    for Bm in mats:
        cols.append(np.concatenate([((K.mmul(F, Bm, G) - K.mmul(F, G, Bm)) % p).flatten() for G in sig]))
    cen = K.nullspace(F, np.array(cols, dtype=np.int64).T)
    central = []
    for v in cen:
        Mx = np.zeros((s, s), dtype=np.int64)
        for coef, Bm in zip(v, mats):
            if coef:
                Mx = (Mx + int(coef) * Bm) % p
        central.append(Mx)
    out = {'centre_dim': len(central), 'parts': []}
    c = np.zeros((s, s), dtype=np.int64)
    for Mx in central:
        c = (c + rng.randrange(p) * Mx) % p
    eig = roots_poly(F, PJ.charpoly(F, c))
    covered = 0
    for lam in eig:
        W = kernel_cols(F, (c - lam * K.eye(s)) % p)
        if W is None:
            continue
        k = W.shape[1]
        covered += k
        rg = restrict(F, sig, W)
        D = len(K.algebra(F, rg))
        d = int(round(D ** 0.5))
        mult = k // d if d else 0
        simple = rg
        if mult > 1:
            simple = None
            for _ in range(30):
                comm = K.intertwiners(F, rg, rg)
                cc = np.zeros((k, k), dtype=np.int64)
                for Mx in comm:
                    cc = (cc + rng.randrange(p) * Mx) % p
                ev = roots_poly(F, PJ.charpoly(F, cc))
                for mu in ev:
                    U = kernel_cols(F, (cc - mu * K.eye(k)) % p)
                    if U is not None and U.shape[1] == d:
                        simple = restrict(F, rg, U)
                        break
                if simple is not None:
                    break
        out['parts'].append({'d': d, 'mult': mult, 'dim': k, 'sigma': simple, 'alg': D})
    out['covered'] = covered
    return out


def even_layers(N, rng):
    F = K.Field(N)
    res = []
    pts = LS.fibre(F, '000', rng)
    use = [pts[0]] + [q for q in pts if q[0].startswith('curve')][:1]
    for lab, w in use:
        rs = LS.reps_over(F, 1, w, 'frobenius')
        if rs is None:
            res.append({'pt': lab, 'skipped': True})
            continue
        for R in rs:
            X, Y, Z = R.gens()
            mats = K.algebra(F, [X, Y, Z])
            lay = LS.layers(F, [X, Y, Z], mats, N)
            series = lay['series']
            row = {'pt': lab, 'm': PL.lam_power(F, R, R.H * R.H % F.p), 'dimB': len(mats), 'layers': []}
            for U2, U1 in zip(series[:-1], series[1:]):
                if len(U2) == len(U1):
                    continue
                sig = [LS.induced(F, G, U2, U1, N) for G in (X, Y, Z)]
                sp = split_layer(F, sig, rng)
                types = [q for q in sp['parts'] if q['sigma'] is not None]
                perm = {}
                for g in ('S', 'tau', 'T'):
                    img = []
                    for q in types:
                        tw = list(K.act(F, R.A, g, *q['sigma']))
                        hit = [i for i, q2 in enumerate(types)
                               if q2['d'] == q['d'] and len(K.intertwiners(F, list(q2['sigma']), tw)) == 1]
                        img.append(hit[0] if len(hit) == 1 else None)
                    perm[g] = img
                fixed_groups = []
                for i, q in enumerate(types):
                    if q['d'] >= 2 and all(perm[g][i] == i for g in perm):
                        Ls = {}
                        for g in ('S', 'tau', 'T'):
                            spg = K.intertwiners(F, list(q['sigma']), list(K.act(F, R.A, g, *q['sigma'])))
                            if len(spg) == 1:
                                Ls[g] = spg[0]
                        if len(Ls) == 3:
                            order, _ = K.proj_closure(F, [Ls['S'], Ls['tau']], cap=100000)
                            fixed_groups.append({'type': i, 'd': q['d'], 'order': order,
                                                 'T_order': K.proj_order_bsgs(F, Ls['T']),
                                                 'T_ss': PJ.semisimple(F, Ls['T'])[0]})
                one_dim_chars = []
                for q in types:
                    if q['d'] == 1:
                        one_dim_chars.append(tuple(int(G[0, 0]) for G in q['sigma']))
                row['layers'].append({'dim': len(U2) - len(U1), 'centre_dim': sp['centre_dim'],
                                      'covered': sp['covered'],
                                      'parts': [(q['d'], q['mult']) for q in sp['parts']],
                                      'perm': perm, 'fixed_groups': fixed_groups,
                                      'one_dim_chars_squared': sorted(tuple(c * c % F.p for c in ch)
                                                                      for ch in one_dim_chars)})
            res.append(row)
    return F.p, res


def main():
    t0 = time.time()
    rng = random.Random(SEED)
    out = {}
    out['A'] = [modules(N, rng) for N in (11, 13, 15, 17)]
    print('A done (%.0f s)' % (time.time() - t0), flush=True)
    out['B'] = {}
    plan = [(N, ('000', '222')) for N in (3, 5, 7, 9, 11, 13, 15, 17)] + [(N, ('222',)) for N in (10, 12, 14)]
    for N, nodes in plan:
        out['B'][N] = groups(N, nodes)
        print('B N=%d done (%.0f s)' % (N, time.time() - t0), flush=True)
    out['C'] = {N: even_layers(N, rng) for N in (2, 4, 6, 8, 10, 12, 14)}
    print('C done (%.0f s)' % (time.time() - t0), flush=True)

    print('SUMMARY')
    print('A. Modules at odd N (threading family; ray points and one point per branch; every weight)')
    for line in summarize_modules(out['A']):
        print(line)
    print('B. Groups on the simple layers (first ray point; orders at three primes; None = beyond 9 million)')
    for N, (p, rows) in out['B'].items():
        print('N=%d' % N)
        for r in rows:
            if r.get('verdict') == 'no intertwiner':
                print('   %s d=%d m=%s: no intertwiner' % (r['P'], r['d'], r['m']))
                continue
            print('   %s d=%d m=%s split %s: T order %s semisimple %s; %s%s' % (
                r['P'], r['d'], r['m'], r['split'], r['T_order'], r['T_ss'], r['verdict'],
                ('; element orders %s' % r['elem_orders']) if 'elem_orders' in r else ''))
    print('C. Even-N layers at (0,0,0), split into simples')
    for N, (p, rows) in out['C'].items():
        agg = {}
        for r in rows:
            if 'layers' not in r:
                continue
            for L in r['layers']:
                k = (L['dim'], L['centre_dim'], tuple(sorted(L['parts'])), L['covered'] == L['dim'],
                     tuple((g, tuple(L['perm'][g])) for g in ('S', 'tau', 'T')),
                     tuple((f['d'], f['order'], f['T_order'], f['T_ss']) for f in L['fixed_groups']))
                agg[k] = agg.get(k, 0) + 1
        print('N=%d p=%d (layer dim, centre dim, (d, mult) parts, parts cover the layer, type permutations by S, tau,'
              ' T, groups on types fixed by all three (d, order, T order, T semisimple))' % (N, p))
        for k in sorted(agg, key=str):
            print('   %s x%d' % (k, agg[k]))
    # D: plate data
    series = {'(0,0,0), 2-dimensional layer': [], '(0,0,0), 3-dimensional layer': [],
              '(2,2,2), middle split': []}
    for N, (p, rows) in out['B'].items():
        if N % 2 == 0:
            continue
        for r in rows:
            v = r.get('verdict', '')
            if not v.startswith('finite'):
                continue
            order = int(v.split()[-1])
            if r['P'] == '000' and r['d'] == 2:
                series['(0,0,0), 2-dimensional layer'].append([N, order])
            elif r['P'] == '000' and r['d'] == 3 and r['split'] != [N]:
                series['(0,0,0), 3-dimensional layer'].append([N, order])
            elif r['P'] == '222' and sorted(r['split']) == [(N - 1) // 2, (N + 1) // 2] and \
                    r['d'] in ((N - 1) // 2, (N + 1) // 2) and r['d'] == (N + 1) // 2:
                series['(2,2,2), middle split'].append([N, order])
    plate = {'format': 'plate-data/1', 'x': {'label': 'N (A a primitive 2N-th root of unity)'},
             'y': {'label': 'order of the projective group of S and tau on the layer'},
             'series': [{'name': k, 'points': sorted(set(map(tuple, v)))} for k, v in series.items()],
             'source': {'seat': 'chat1', 'script': 'relays/chat1_2026-12-02_chv3b/chv3b_listen.py',
                        'report': 'relays/CHAT1_TO_CC_2026-12-02_A127_CHV3B.md'},
             'note': 'Finite groups only; layers whose group is infinite are left out.'}
    plate['series'] = [{'name': s['name'], 'points': [list(pt) for pt in s['points']]} for s in plate['series']]
    with open(HERE + '/chv3b_plate.json', 'w') as fh:
        json.dump(plate, fh, indent=1)
    print('D. plate data:', json.dumps(plate['series']))
    print('time %.0f s' % (time.time() - t0))

    def clean(o):
        if isinstance(o, dict):
            return {str(k): clean(v) for k, v in o.items() if k not in ('Ls', 'sigma')}
        if isinstance(o, (list, tuple)):
            return [clean(v) for v in o]
        if isinstance(o, np.integer):
            return int(o)
        if isinstance(o, np.bool_):
            return bool(o)
        return o
    with open(HERE + '/chv3b_listen_out.json', 'w') as fh:
        json.dump(clean(out), fh, indent=1, sort_keys=True)


if __name__ == '__main__':
    main()
