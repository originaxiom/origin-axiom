"""Referee: every embedding u (prime to 2N, lifted prime to 12N) for the largest layers, own code, double precision.
Prints the largest eigenvalue-modulus ratio over all 1092 words of length <= 6 in S, tau, T (unit determinant)."""
import math, sys
sys.dont_write_bytecode = True
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import cplx
for N, d in [(int(a.split(',')[0]), int(a.split(',')[1])) for a in sys.argv[1:]]:
    us = [u for u in range(1, 2 * N) if math.gcd(u, 2 * N) == 1]
    rows = []
    for u in us:
        r = cplx.study(N, u, d, maxlen=6)
        rows.append((u, r['maxratio'][0], r['inv_res'], r['info']['S'][1], r['info']['T'][1]))
    comp = [u for u, m, *_ in rows if m <= 1 + 1e-6]
    print('N=%d d=%d: %d embeddings; ratio <= 1 + 1e-6 at %s' % (N, d, len(us), comp))
    print('   per u (largest ratio - 1): ' + ', '.join('%d: %.2e' % (u, m - 1) for u, m, *_ in rows))
    print('   worst invariance residual %.1e; smallest S/T kernel gap %.1e' % (
        max(x[2] for x in rows), min(min(x[3], x[4]) for x in rows)), flush=True)
