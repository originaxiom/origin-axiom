"""Is a space curved evenly like a saddle at rest, by Einstein's law with nothing there, if four more directions stand over each of its places?
The shape: Bryant and Salamon (1989) have it for the round space; here the curving is turned round.  g = 3 (1 - r)^(2/3) (saddle space) + 4 (1 - r)^(-1/3) |D y|^2, r = |y|^2 < 1, y a spinor of the space.
Einstein's law with nothing there is Ricci = 0.  By differences with 60 digits, at places taken by lot.  No measured number.   --control: the same with the wrong power; --alone: the saddle space without the four."""
import sys, random
import mpmath as mp
mp.mp.dps = 60; H = mp.mpf(10)**-12
CONTROL, ROUND = '--control' in sys.argv, '--round' in sys.argv
qm = lambda a, b: [a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3], a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2], a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1], a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0]]
def metric(p):
    """coordinates: x1, x2, z > 0 of the saddle space, rods dx/z; then the four of y"""
    x1, x2, z = p[:3]; y = p[3:]; r = sum(t*t for t in y); n = 7; g = mp.zeros(n)
    # turning of the rods: w_13 = - e1, w_23 = - e2, w_12 = 0; on a spinor D y = d y + A y, A = (w_23 i + w_31 j + w_12 k)/2
    A = [[0, 0, 1/(2*z)*(1), 0], [0, -1/(2*z), 0, 0], [0, 0, 0, 0]]          # along dx1: w_31 = e1 -> j/2z; along dx2: w_23 = - e2 -> - i/2z
    rows = [qm(A[k], y) for k in range(3)] + [[mp.mpf(i == j) for j in range(4)] for i in range(4)]
    a, b = 3*(1-r)**(mp.mpf(2)/3), 4*(1-r)**(-mp.mpf(1)/3) if not CONTROL else 4*(1-r)**(-mp.mpf(1)/2)
    for i in range(n):
        for j in range(n): g[i, j] = b*sum(rows[i][k]*rows[j][k] for k in range(4)) + (a/z**2 if i == j < 3 else 0)
    return g
def ricci(met, p):
    """with 60 digits, whatever another program in the same run has set (2026-12-31)"""
    with mp.workdps(60): return ricci_60(met, p)
def ricci_60(met, p):
    n = len(p); g = met(p); gi = g**-1
    at = lambda *s: met([p[k] + sum(H*c for m, c in s if m == k) for k in range(n)])
    d = [(at((k, 1)) - at((k, -1)))/(2*H) for k in range(n)]
    dd = {}
    for k in range(n):
        for l in range(k, n): dd[k, l] = dd[l, k] = (at((k, 1)) - 2*g + at((k, -1)))/H**2 if k == l else (at((k, 1), (l, 1)) - at((k, 1), (l, -1)) - at((k, -1), (l, 1)) + at((k, -1), (l, -1)))/(4*H*H)
    G1 = [[[(d[j][i, k] + d[k][i, j] - d[i][j, k])/2 for k in range(n)] for j in range(n)] for i in range(n)]                    # first index down
    G = [[[sum(gi[i, m]*G1[m][j][k] for m in range(n)) for k in range(n)] for j in range(n)] for i in range(n)]
    R = mp.zeros(n)
    for j in range(n):
        for k in range(j, n):
            s = mp.mpf(0)
            for i in range(n):
                for m in range(n):
                    if gi[i, m] != 0: s += gi[i, m]*((dd[j, i][m, k] + dd[m, k][i, j] - dd[j, k][m, i] - dd[m, i][j, k])/2)
            # R_jk = g^{im} R_{mjik}-type sum: second derivatives above, and the products of the turnings
            s += sum(gi[i, m]*(sum(G[t][j][i]*G1[t][m][k] - G[t][m][i]*G1[t][j][k] for t in range(n))) for i in range(n) for m in range(n))
            R[j, k] = R[k, j] = s
    return R, g
if __name__ == "__main__":
    rs = random.Random(3); worst = 0
    saddle = lambda p: mp.matrix(3, 3) + mp.diag([1/p[2]**2]*3)
    R, g = ricci(saddle, [mp.mpf(1)/3, mp.mpf(2)/7, mp.mpf(5)/4]); print('control, the saddle space alone: Ricci over the measure', mp.nstr(R[0, 0]/g[0, 0], 12), mp.nstr(R[2, 2]/g[2, 2], 12), '(minus two: not at rest)')
    for _ in range(3):
        p = [mp.mpf(rs.uniform(-1, 1)), mp.mpf(rs.uniform(-1, 1)), mp.mpf(rs.uniform(.5, 2))] + [mp.mpf(rs.uniform(-.4, .4)) for _ in range(4)]
        R, g = ricci(metric, p); m = max(abs(R[i, j]) for i in range(7) for j in range(7)); worst = max(worst, m); print('at r = %.3f: the largest part of Ricci among seven' % float(sum(t*t for t in p[3:])), mp.nstr(m, 5))
    print('DECISIVE:', 'at rest with nothing there' if worst < mp.mpf(10)**-15 else 'not at rest')
