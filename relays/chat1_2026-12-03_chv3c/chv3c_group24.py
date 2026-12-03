"""CH-V3c, the group of order 24 N^2 (M115: not identified by the wall reader). Committed before it runs.

Listening, not identifying: what does the group on (0,0,0)'s 3-dimensional layer do, in its own terms, and how does it
sit against the group on the 2-dimensional layer (S_4)? Exact over F_p with the CH-V3 core, first ray point, the
quantum SL(2,Z) acting on each layer by its intertwiners (projectively).

WHAT IS DONE, for odd N = 5, 7, 9, 11, 13:
- G3 = <S, tau> on the d = 3 layer and G2 = <S, tau> on the d = 2 layer (closures);
- the graph: the closure of the pairs (S3, S2), (tau3, tau2) in G3 x G2. Its order equals |G3| exactly when
  S3 -> S2, tau3 -> tau2 extends to a homomorphism G3 -> G2;
- K = the elements of G3 whose projective order divides N: its size, whether it is closed under products, normal
  (closed under conjugation by S and tau), abelian, and its exponent;
- the kernel of G3 -> G2 (if the graph is a homomorphism): its size, and whether it equals K;
- the quotient G3 / K: its order and its element-order counts (the order of gK is the least k with g^k in K).

EXPECTATION, WRITTEN BEFORE THIS RUN
PE24. K is a normal abelian subgroup of order N^2 and exponent N; G3 maps onto G2 = S_4 with kernel K, so G3 / K has
      the element-order counts of S_4 (1, 9, 8, 6). At N = 9, K might not be (Z/9)^2; low confidence there.
"""
import random
import sys

import numpy as np

sys.dont_write_bytecode = True
HERE = __file__.rsplit('/', 1)[0]
sys.path.insert(0, HERE)
import chv3c_listen as C  # noqa: E402

K_, LS, PL = C.K, C.LS, C.PL


def layers_23(N):
    F = K_.Field(N)
    lab, w = LS.fibre(F, '000', random.Random(7))[0]
    got = {}
    for R in LS.reps_over(F, 1, w, 'frobenius'):
        for d, where, Ls in C.layer_actions(F, R, {2, 3} - set(got)):
            if Ls is not None and d not in got:
                got[d] = Ls
        if len(got) == 2:
            break
    return F, got


def key(F, M):
    return K_.proj_norm(F, M).tobytes()


def main():
    print('the group of order 24 N^2 on (0,0,0)\'s 3-dimensional layer, against S_4 on the 2-dimensional one')
    for N in (5, 7, 9, 11, 13):
        F, got = layers_23(N)
        L3, L2 = got[3], got[2]
        o3, G3 = K_.proj_closure(F, [L3['S'], L3['tau']], cap=200000)
        o2, G2 = K_.proj_closure(F, [L2['S'], L2['tau']], cap=200000)
        # graph closure
        gens = [(K_.proj_norm(F, L3['S']), K_.proj_norm(F, L2['S'])), (K_.proj_norm(F, L3['tau']),
                                                                         K_.proj_norm(F, L2['tau']))]
        start = (K_.proj_norm(F, K_.eye(3)), K_.proj_norm(F, K_.eye(2)))
        seen = {(start[0].tobytes(), start[1].tobytes())}
        frontier, pairs = [start], [start]
        while frontier:
            new = []
            for a, b in frontier:
                for ga, gb in gens:
                    na, nb = K_.proj_norm(F, K_.mmul(F, a, ga)), K_.proj_norm(F, K_.mmul(F, b, gb))
                    k = (na.tobytes(), nb.tobytes())
                    if k not in seen:
                        seen.add(k)
                        new.append((na, nb))
                        pairs.append((na, nb))
            frontier = new
        hom = len(seen) == o3
        kernel = None
        if hom:
            id2 = key(F, K_.eye(2))
            kernel = [a for a, b in pairs if b.tobytes() == id2]
        # K: projective order divides N
        Kset = [g for g in G3 if N % K_.proj_order(F, g) == 0]
        Kkeys = {g.tobytes() for g in Kset}
        closed = all(key(F, K_.mmul(F, a, b)) in Kkeys for a in Kset for b in Kset[:40])
        inv = lambda M: K_.proj_norm(F, np.linalg.matrix_power(M, 1))  # noqa: E731
        normal = True
        for g in (L3['S'], L3['tau']):
            gi = None
            # inverse of g projectively: g^(order - 1)
            o = K_.proj_order(F, g)
            gi = K_.proj_norm(F, np.linalg.matrix_power(g, 1))
            gi = K_.eye(3)
            for _ in range(o - 1):
                gi = K_.proj_norm(F, K_.mmul(F, gi, g))
            for k_ in Kset:
                if key(F, K_.mmul(F, g, k_, gi)) not in Kkeys:
                    normal = False
                    break
        abelian = all(key(F, K_.mmul(F, a, b)) == key(F, K_.mmul(F, b, a)) for a in Kset[:60] for b in Kset[:60])
        exp_ = 1
        for g in Kset:
            exp_ = int(np.lcm(exp_, K_.proj_order(F, g)))
        quot = {}
        for g in G3:
            k, cur = 1, K_.proj_norm(F, g)
            while cur.tobytes() not in Kkeys:
                cur = K_.proj_norm(F, K_.mmul(F, cur, g))
                k += 1
            quot[k] = quot.get(k, 0) + 1
        qcounts = {k: v // len(Kset) for k, v in sorted(quot.items())} if len(Kset) else None
        print('   N=%d: |G3| = %s, |G2| = %s, graph %d -> S3,tau3 -> S2,tau2 %s a homomorphism; kernel %s; '
              '|K| = %d (N^2 = %d), closed %s, normal %s, abelian %s, exponent %d; kernel = K: %s; '
              '|G3/K| = %s, its element-order counts %s' % (
                  N, o3, o2, len(seen), 'is' if hom else 'is NOT', None if kernel is None else len(kernel),
                  len(Kset), N * N, closed, normal, abelian, exp_,
                  None if kernel is None else ({x.tobytes() for x in kernel} == Kkeys),
                  None if not len(Kset) else o3 // len(Kset), qcounts))
        sys.stdout.flush()


if __name__ == '__main__':
    main()
