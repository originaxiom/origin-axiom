"""What weight does a tone give to two records that are alike? Main's own program.
The rule of B2123, f(p, q) = f(p + q, q) + f(p, p + q), summed over the runs of one letter, is an operator
(L h)(z) = sum over n of (z + n)^(-2s) h(1/(z + n)), with h(z) = f(z + 1, 1): so h(0) is the weight of two records
that are alike. h = + L h or - L h by the sign of the exchange. Written in powers of (z - 1), Hurwitz sums."""
import mpmath as mp
mp.mp.dps = 40
TONES = (('minus', '9.53369526135'), ('minus', '12.1730083247'), ('plus', '13.7797513519'), ('minus', '14.3585095183'))
OPEN = (('plus', '14.1347251417346937904572519836'), ('plus', '21.0220396387715549926284795939'))


def table(s, N):
    z = [(1 + mp.cos(mp.pi * (2 * i + 1) / (2 * N))) / 2 for i in range(N)]
    Z = [[mp.zeta(2 * s + j, x + 1) for j in range(N)] for x in z]
    A = mp.matrix(N, N); B = mp.matrix(N, N)
    for i in range(N):
        for k in range(N):
            A[i, k] = mp.fsum(mp.binomial(k, j) * (-1) ** (k - j) * Z[i][j] for j in range(k + 1)); B[i, k] = (z[i] - 1) ** k
    return A, B


def weight(s, sign, N=30):
    """(how nearly the rule holds, |weight where alike| over the largest on 0..1)"""
    A, B = table(s, N); M = A - (1 if sign == 'plus' else -1) * B
    v = mp.matrix([mp.mpf(1)] * N)
    for _ in range(3): v = mp.lu_solve(M + mp.mpf(10) ** -30 * B, B * v); v /= max(abs(x) for x in v)
    h = lambda x: mp.polyval(list(v)[::-1], x - 1)
    top = max(abs(h(mp.mpf(i) / 20)) for i in range(21)); r = max(abs(x) for x in M * v) / top
    return float(r), float(abs(h(mp.mpf(0))) / top)


def main():
    for sign, r in TONES: print('tone %s (%s): off the rule by %.0e; where alike %.7f' % ((r[:7], sign) + weight(mp.mpc(.5, mp.mpf(r)), sign)))
    for sign, r in OPEN: print('opening, zero at %s (%s): off by %.0e; where alike %.7f' % ((r[:7], sign) + weight(mp.mpc(.25, mp.mpf(r) / 2), sign)))
    print('chance (plus): off by %.0e; where alike %.7f' % weight(mp.mpc(1, 0) , 'plus'))
    print('no tone, 11.0 (minus), the control: off by %.0e; where alike %.7f' % weight(mp.mpc(.5, 11), 'minus'))


if __name__ == '__main__': main()
