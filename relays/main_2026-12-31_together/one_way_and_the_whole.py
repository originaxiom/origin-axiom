"""B2124 and the SM seat's page of 2026-12-31 (row 2748), again by main: does a wave that fits round one closed history give a pure tone of a surface?
One row of three adds: e = (3 + root 13)/2, e e' = -1.  Written down here from the numbers of the field by a walk, and not from ideals:
all a = (m + n root 13)/2 with 1 <= |a/a'| < e^2 are the numbers up to e.  Tone: sum of |a/a'|^(i r) (with the sign of a a' or not) times
root(y) K_(i r)(2 pi N y) cos or sin(2 pi N x), N = |a a'|.  A tone of the surface with remainders by 13 must not change under its turns, up to the sign that belongs to 13."""
import mpmath as mp
mp.mp.dps = 20
R13 = mp.sqrt(13); E = (3 + R13)/2; TOP = 130
def numbers():
    out = []
    lim = int(2*mp.sqrt(TOP)*E) + 3
    for m in range(-lim, lim + 1):
        for n in range(-lim, lim + 1):
            if (m - n) % 2 or (m, n) == (0, 0): continue
            N4 = m*m - 13*n*n
            if N4 == 0 or abs(N4) > 4*TOP: continue
            a, b = (m + n*R13)/2, (m - n*R13)/2; q = abs(a/b)
            if a > 0 and 1 - mp.mpf('1e-12') <= q < E*E*(1 - mp.mpf('1e-12')): out.append((abs(N4)//4, 1 if N4 > 0 else -1, mp.log(q)))
    return out
NUM = numbers()
def coeff(r, odd):
    c = {}
    for N, s, l in NUM: c[N] = c.get(N, 0) + (s if odd else 1)*mp.expj(r*l)
    return {N: v for N, v in c.items() if abs(v) > 1e-15}
def tone(c, r, odd, z):
    x, y = z.real, z.imag; w = mp.sin if odd else mp.cos
    return mp.sqrt(y)*mp.fsum(v*mp.besselk(1j*r, 2*mp.pi*N*y)*w(2*mp.pi*N*x) for N, v in c.items())
def leg(d): d %= 13; return 0 if d == 0 else (1 if pow(d, 6, 13) == 1 else -1)
TURNS = [(1, 0, 13, 1), (2, 1, 13, 7), (3, 1, 26, 9), (5, 3, 13, 8), (6, 1, -13, -2)]
def fault(r, odd):
    c = coeff(r, odd); big = 0
    for z in (mp.mpc('0.11', '0.21'), mp.mpc('-0.23', '0.17')):
        f = tone(c, r, odd, z)
        for a, b, cc, d in TURNS:
            assert a*d - b*cc == 1; w = (a*z + b)/(cc*z + d)
            if w.imag < mp.mpf('0.02'): continue
            big = max(big, abs(tone(c, r, odd, w) - leg(d)*f)/max(abs(f), mp.mpf('1e-12')))
    return big
if __name__ == '__main__':
    L = mp.log(E)
    print('numbers up to e, by size:', [sum(1 for N, _, _ in NUM if N == k) for k in (1, 2, 3, 4, 9, 12, 13, 17, 27)])
    for name, r, odd in (('back with a plus', mp.pi/L, False), ('back with a minus', mp.pi/L/2, True), ('a pitch that does not fit', mp.mpf('0.8')*mp.pi/L, False), ('the plus pitch on the minus side', mp.pi/L, True)):
        print('%-34s pitch %s  largest fault %s' % (name, mp.nstr(r, 7), mp.nstr(fault(r, odd), 2)))
