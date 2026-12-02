"""CH-V3b post hoc 4: does SL(2,Z) act irreducibly on each simple layer? Exact, over F_p. Committed before it runs.

Why. Post hoc 3 (run at de462abe8) found, in double precision, a two-dimensional space of invariant Hermitian forms on
every odd-dimensional layer of dimension 5 or more at (0,0,0), and on (2,2,2)'s middle split at N = 9 and 15. Two
independent invariant forms on a space on which the group acts irreducibly cannot both exist (Schur). So either the
mapping class group's action on those layers is reducible, or the numerical rank was misjudged. This asks it exactly.

WHAT IS DONE. Over F_p with the CH-V3 core, odd N = 3 to 17, both nodes, first ray point, each simple layer of
dimension d >= 2 (as in CH-V3b's part B): the intertwiners L_S, L_tau, L_T; the dimension of the algebra they
generate (d^2 exactly when the action is absolutely irreducible); the dimension of their commutant; the radical layers
of that action (sizes, and whether each is simple), by the core's functions; and, where it splits, the projective orders
of S, tau, T on each piece. Each count is repeated over a second prime.

EXPECTATION, WRITTEN BEFORE THIS RUN
PC4. The action is reducible exactly on the layers where post hoc 3 found two forms: at (0,0,0) every odd d >= 5, two
     pieces of sizes (d+1)/2 and (d-1)/2; at (2,2,2) the middle split at N = 9, 15. Everywhere else irreducible.
"""
import sys
import time

sys.dont_write_bytecode = True
HERE = __file__.rsplit('/', 1)[0]
sys.path.insert(0, HERE)
import chv3b_listen as B  # noqa: E402  (brings the CH-V3 core, the fast radical and the fibre code)

K, LS, PL = B.K, B.LS, B.PL


def layers_of(N, skip):
    F = K.Field(N, skip=skip)
    import random
    rng = random.Random(7)
    out = {}
    for P in ('000', '222'):
        lab, w = LS.fibre(F, P, rng)[0]
        for R in LS.reps_over(F, 1, w, 'frobenius'):
            m = PL.wclass(PL.lam_power(F, R, R.H * R.H % F.p))
            for d, sig, simple, where in PL.layer_reps(F, R):
                if not simple or d < 2 or (P, d, m) in out:
                    continue
                Ls = {}
                for g in ('S', 'tau', 'T'):
                    sp = K.intertwiners(F, list(sig), list(K.act(F, R.A, g, *sig)))
                    if len(sp) == 1:
                        Ls[g] = sp[0]
                if len(Ls) < 3:
                    out[(P, d, m)] = None
                    continue
                gens = [Ls['S'], Ls['tau'], Ls['T']]
                alg = K.algebra(F, gens)
                comm = K.intertwiners(F, gens, gens)
                row = {'alg': len(alg), 'comm': len(comm)}
                if len(alg) < d * d:
                    lay = LS.layers(F, gens, alg, d)
                    row['pieces'] = [(k, simp) for k, _, simp in lay['layers']]
                    pieces = []
                    series = lay['series']
                    for U2, U1 in zip(series[:-1], series[1:]):
                        if len(U2) == len(U1):
                            continue
                        ind = {g: LS.induced(F, Ls[g], U2, U1, d) for g in Ls}
                        pieces.append({g: K.proj_order_bsgs(F, ind[g]) for g in ind})
                    row['piece_orders'] = pieces
                out[(P, d, m)] = row
    return F.p, out


def main():
    t0 = time.time()
    print('post hoc 4: the action of S, tau, T on each simple layer (first ray point; two primes)')
    for N in range(3, 18, 2):
        (p0, a), (p1, b) = layers_of(N, 0), layers_of(N, 1)
        print('N=%d primes %d, %d' % (N, p0, p1))
        for key in sorted(a, key=lambda k: (k[0], k[1])):
            r0, r1 = a[key], b.get(key)
            if r0 is None:
                print('   %s d=%d m=%s: no intertwiner' % (key[0], key[1], key[2]))
                continue
            same = r1 is not None and r1['alg'] == r0['alg'] and r1['comm'] == r0['comm']
            d = key[1]
            print('   %s d=%d m=%s: algebra %d of %d, commutant %d%s%s' % (
                key[0], d, key[2], r0['alg'], d * d, r0['comm'], '' if same else ' (SECOND PRIME DIFFERS)',
                ('; pieces (size, simple) %s, projective orders of S, tau, T on them %s'
                 % (r0['pieces'], r0['piece_orders'])) if 'pieces' in r0 else '; irreducible'))
        sys.stdout.flush()
    print('time %.0f s' % (time.time() - t0))


if __name__ == '__main__':
    main()
