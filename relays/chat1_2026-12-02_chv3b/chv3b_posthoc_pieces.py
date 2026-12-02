"""CH-V3b post hoc 5: the sizes of the two pieces where SL(2,Z) acts reducibly on a layer. Committed before it runs.

Why. Post hoc 4 (run at f320acfcd) found, exactly and at two primes, that on every odd-dimensional layer of dimension
d >= 5 at (0,0,0), and on (2,2,2)'s middle split at N = 9 and 15, the action of S, tau, T is semisimple with a
two-dimensional commutant: two non-isomorphic irreducible pieces. Their sizes are not fixed by the algebra's dimension
alone (at d = 11, 85 = 81 + 4 = 49 + 36). This splits each such layer with CH-V3b's split_layer (eigenspaces of a
random central element of the algebra of S, tau, T), and gives each piece's size and the projective orders of S, tau,
T on it.

EXPECTATION, WRITTEN BEFORE THIS RUN
PC5. At (0,0,0) the pieces of an odd layer d are (d + 1)/2 and (d - 1)/2 (the even and odd halves of a Weil-type
     representation). Post hoc 4's algebra dimensions already disagree with this at d = 7 (37 = 36 + 1, not 16 + 9), so
     this expectation is already in doubt; it is recorded as written. At (2,2,2): (4, 1) at N = 9 d = 5; (4, 3) and
     (6, 2) at N = 15.
"""
import random
import sys

sys.dont_write_bytecode = True
HERE = __file__.rsplit('/', 1)[0]
sys.path.insert(0, HERE)
import chv3b_listen as B  # noqa: E402

K, LS, PL = B.K, B.LS, B.PL


def main():
    print('post hoc 5: pieces of the reducible layers (first ray point)')
    for N in range(5, 18, 2):
        F = K.Field(N)
        rng = random.Random(7)
        rng2 = random.Random(55)
        done = set()
        for P in ('000', '222'):
            lab, w = LS.fibre(F, P, rng)[0]
            for R in LS.reps_over(F, 1, w, 'frobenius'):
                m = PL.wclass(PL.lam_power(F, R, R.H * R.H % F.p))
                for d, sig, simple, where in PL.layer_reps(F, R):
                    if not simple or d < 2 or (P, d) in done:
                        continue
                    Ls = {}
                    for g in ('S', 'tau', 'T'):
                        sp = K.intertwiners(F, list(sig), list(K.act(F, R.A, g, *sig)))
                        if len(sp) == 1:
                            Ls[g] = sp[0]
                    if len(Ls) < 3:
                        continue
                    gens = [Ls['S'], Ls['tau'], Ls['T']]
                    if len(K.algebra(F, gens)) == d * d:
                        continue
                    done.add((P, d))
                    sp = B.split_layer(F, gens, rng2)
                    pieces = []
                    for q in sp['parts']:
                        po = None
                        if q['sigma'] is not None:
                            po = [K.proj_order_bsgs(F, M) for M in q['sigma']]
                        pieces.append((q['d'], q['mult'], po))
                    print('   N=%d %s d=%d m=%s: centre %d, covered %d of %d; pieces (size, multiplicity, projective'
                          ' orders of S, tau, T) %s' % (N, P, d, m, sp['centre_dim'], sp['covered'], d, pieces))
                    sys.stdout.flush()


if __name__ == '__main__':
    main()
