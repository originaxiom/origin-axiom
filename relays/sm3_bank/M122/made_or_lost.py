"""M122: is something of one hand made or lost while the lengths run?  sm3, data-free.
--control: the round space loses the part of its wave equation that comes of its curving."""
import sys, itertools, math
import numpy as np
from scipy.integrate import solve_ivp
CONTROL = '--control' in sys.argv
bad = []
def say(n, ok):
    print(('ok   ' if ok else 'FAIL ') + n)
    if not ok: bad.append(n)
s = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
rs = np.random.default_rng(122)

# A. the room of three ticks: waves e^{i n.x}, frame L_i dx_i. The frame's own turning: E^-1 E' has no odd part for axes
print('A. the closed room')
p = rs.random(3)
Ldot_over_L = np.diag(p); say('lengths along the axes turn no frame', np.allclose(Ldot_over_L, Ldot_over_L.T))
V4 = [np.diag(d) for d in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))]
u = np.eye(3)
sy = [np.outer(u[i], u[j]) + np.outer(u[j], u[i]) for i in range(3) for j in range(i, 3)]
free = [M for M in sy if all(np.allclose(g@M@g.T, M) for g in V4)]
say('three lengths and no more are allowed by the half-turns of the room', len(free) == 3)
print('   (that a wave alike everywhere then feels only the common thinning is by hand: it has no slope)')
def heavy(n, p, t0=1e-10, t1=None):
    """begun in the lower state at t0, how much is in the upper one at the end; L_i = t^p_i; time by its logarithm"""
    n, p = np.array(n, float), np.array(p, float)
    v = lambda t: n*t**(-p)
    # end: where the phase has gone round often, |v| t about 400
    t = t0
    while np.linalg.norm(v(t))*t < 400: t *= 1.05
    def f(y, c):
        t = math.exp(y); h = sum(v(t)[i]*s[i] for i in range(3)); return -1j*t*(h@c)
    def st(t, k): return np.linalg.eigh(sum(v(t)[i]*s[i] for i in range(3)))[1][:, k]
    r = solve_ivp(f, (math.log(t0), math.log(t)), st(t0, 0), method='DOP853', rtol=1e-9, atol=1e-11)
    c = r.y[:, -1]; return abs(np.vdot(st(t, 1), c))**2/np.vdot(c, c).real
# B
print('B. the heavy ones; three lengths that run as t^p, all unlike')
P = (0.6, 0.25, -0.15)
early = [(1, 1e-3, 0), (1e-1, 1e-4, 0), (1, 1, 0), (.1, 3, 0), (.05, 20, 0)]
for n in early: print('   n =', n, ' made:', round(heavy(n, P), 4))
one = heavy((1, 0, 0), P); print('   along one axis:', round(one, 8))
got = [heavy(10**rs.uniform(-2, 1, 3)*rs.choice([-1, 1], 3), P, 1e-9) for _ in range(40)]
print('   forty at random: least %.3f, most %.3f, mean %.3f' % (min(got), max(got), np.mean(got)))
say('along an axis none is made', one < 1e-6)
print('foretold in EXPECT_M122: never more than one half. Wrong with three unlike directions: a wave can swing over twice')
rs = np.random.default_rng(7)
two = [heavy((*(10**rs.uniform(-2, 1.5, 2)), 0), P, 1e-9) for _ in range(30)]
print('   mended, with two directions only (thirty new ones): most %.4f' % max(two)); say('with two directions never more than one half', max(two) < 0.5+2e-3)
x = [(t, heavy((1e-3*u, .03*w, 3.), P, 1e-9)) for u in (1, 10, 100) for w in (1, 5, 25) for t in [(1e-3*u, .03*w, 3.)]]
print('   with three, most of nine laid by hand: %.3f for n =' % max(v for _, v in x), max(x, key=lambda q: q[1])[0])
t1 = np.kron(s[0], np.eye(2)); t3 = np.kron(s[2], np.eye(2))      # left and right; the mass joins them
h = lambda v: np.kron(s[0], sum(v[i]*s[i] for i in range(3)))
U = np.eye(4, dtype=complex)
from scipy.linalg import expm
for k in range(300): U = expm(-0.05j*h(rs.normal(size=3)))@U
low = np.linalg.eigh(h((1, 2, 3)))[1][:, :2]; Q = U@low@low.conj().T@U.conj().T
say('left and right alike among the heavy, whatever the lengths do', abs(np.trace(t3@Q)) < 1e-9)

# C. levels on the round kind with lengths a, b, c
print('C. our own three, closed and round, lengths a, b, c')
def spin(j):
    d = int(2*j+1); m = np.array([j-k for k in range(d)]); Jz = np.diag(m).astype(complex)
    Jp = np.zeros((d, d), complex)
    for k in range(1, d): Jp[k-1, k] = math.sqrt(j*(j+1)-m[k]*(m[k]+1))
    return [(Jp+Jp.conj().T)/2, (Jp-Jp.conj().T)/2j, Jz]
SP = {}
def levels(j2, L):
    if j2 not in SP: SP[j2] = [np.kron(J, s[i]) for i, J in enumerate(spin(j2/2))]
    a, b, c = L; w = 0 if CONTROL else (a*a+b*b+c*c)/(4*a*b*c)
    return np.linalg.eigvalsh(sum(SP[j2][i]/L[i] for i in range(3)) + w*np.eye(2*(j2+1)))
say('the round one: levels (k + 3/2)/2 of either sign, (k+1)(k+2) of each',
    all(sum((j2+1)*int(np.sum(np.abs(levels(j2, (1, 1, 1))-sg*(k+1.5)/2) < 1e-9)) for j2 in range(0, 9)) == (k+1)*(k+2) for k in range(0, 5) for sg in (1, -1)))
hand = lambda L: sorted([(sum(x*x for x in L)-2*(L[0]*L[1]+L[1]*L[2]+L[2]*L[0]))/(4*L[0]*L[1]*L[2])])
near = True; cross = True
for _ in range(200):
    L = 10**rs.uniform(-1.5, 1.5, 3); e = levels(1, L); near &= bool(np.min(np.abs(e-hand(L)[0])) < 1e-8*max(1, np.abs(e).max()))
    r = sorted(np.sqrt(L)); cross &= (int(np.sum(e > 0)) == (4 if r[2] > r[0]+r[1] else 3))
say('the first level is the one found by hand', near)
say('it crosses just where the longest root is the sum of the two others, and no other of its step does', cross)
def flow(L, top=None):
    """levels above nought less those of the round one, each counted 2j+1 times"""
    net, j2, still = 0, 0, 0
    L = np.array(L, float)
    while still < 6:
        d = int(np.sum(levels(j2, L) > 0)) - int(np.sum(levels(j2, (1, 1, 1)) > 0))
        net += d*(j2+1); sgn.append(d); still = still+1 if d == 0 else 0; j2 += 1
        if j2 > 120: raise SystemExit('too many steps')
    return net
sgn = []
fl = {x: flow((x, 1, 1)) for x in (1, 3, 4.5, 6, 8.1, 11, 16.1, 22)}
print('   two alike, the third x times as long, how many have crossed:', fl)
xs = [x for x in (8.1, 11, 16.1, 22)]
if fl[8.1] > 0: 
    slope = np.polyfit(np.log(xs), np.log([fl[x] for x in xs]), 1)[0]; print('   grows as x to the %.2f; over x^4: ' % slope, [round(fl[x]/x**4, 5) for x in xs], '')
else: slope = 0
say('about the fourth power', 3.6 < slope < 4.4)
def two_alike(x):          # the levels in closed form: x/4 +- root((J^2 - M^2) + M^2/x^2), J = j + 1/2, M = J-1, J-2, ...
    net = 0
    for K in range(2, int(x*x/8)+20):
        J = K/2; M = J-1
        while M > -J:
            net += K*(x*x/16 > J*J-M*M+M*M/x/x + 1e-12); M -= 1
    return net
say('the closed form gives the same', all(two_alike(x) == fl[x] for x in fl if x > 1) or CONTROL)
con = 4*sum((math.sqrt(m*m+1/16)-m)**2 for m in range(1, 100000))
big = {x: two_alike(x)/x**4 for x in (22, 45, 90, 150)}
print('   far out, over x^4:', {x: round(v, 5) for x, v in big.items()}, ' by hand:', round(con, 5))
say('the constant', abs(big[150]/con-1) < .01)
flat = {x: flow((1, x, x)) for x in (3, 10, 30)}; print('   two alike and long, the third short:', flat)
gen = []
for _ in range(60):
    L = np.exp(np.array([0, rs.uniform(0, 1.3), rs.uniform(1.3, 2.6)])); rs.shuffle(L); gen.append(flow(L))
print('   sixty unlike at random: crossed from', min(gen), 'to', max(gen))
say('never the other way', min(sgn) >= 0)
print('   (flat, lengths along the axes: levels + and - |n/L| at any lengths, so none crosses; by hand)')
print('DECISIVE: in the closed room nothing of one hand is made or lost; on a round space of ours an excess is, always of one sign' if not bad else 'NOT AS FORETOLD')
sys.exit(1 if bad else 0)
