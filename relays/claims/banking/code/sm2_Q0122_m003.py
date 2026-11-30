"""sm2 (fam1-v1-unset-05): what of Q0122 can be recomputed from the card's definitions alone (standard library only).
Run: python3 relays/claims/banking/code/sm2_Q0122_m003.py [--control]
Exact arithmetic in Z[omega], an element a + b omega held as the integer pair (a, b) with omega^2 = -1 - omega. The spectra are not
recomputed (see the verdict); the 140 gaps are the card's own eigenvalue lists, checked for their arithmetic only.
Control: A_3's entry -1 made +1, and the shift c = 0 dropped from the 140 comparisons."""
import sys, math, itertools
CTRL = '--control' in sys.argv
ok = {}
def add(x, y): return (x[0] + y[0], x[1] + y[1])
def neg(x): return (-x[0], -x[1])
def mul(x, y): return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0] - x[1] * y[1])
def conj(x): return (x[0] - x[1], -x[1])
Z0, Z1, W = (0, 0), (1, 0), (0, 1)
W2 = mul(W, W)
def mm(A, B): return tuple(tuple(add(mul(A[i][0], B[0][j]), mul(A[i][1], B[1][j])) for j in range(2)) for i in range(2))
def det(A): return add(mul(A[0][0], A[1][1]), neg(mul(A[0][1], A[1][0])))
def inv(A): return ((A[1][1], neg(A[0][1])), (neg(A[1][0]), A[0][0]))          # det 1
def mneg(A): return tuple(tuple(neg(x) for x in r) for r in A)
def mconj(A): return tuple(tuple(conj(x) for x in r) for r in A)
def word(w, g):
    R = ((Z1, Z0), (Z0, Z1))
    for ch in w: R = mm(R, g[ch])
    return R
I2 = ((Z1, Z0), (Z0, Z1))
A3 = ((W, (1, 0) if CTRL else (-1, 0)), (W2, add(W2, neg(W))))
B3 = ((neg(W), Z1), (W2, Z1))
def up(t): return ((Z1, t), (Z0, Z1))
reps = {'rho_1': {'a': A3, 'A': inv(A3), 'b': B3, 'B': inv(B3)}, 'rho_2': {'a': mneg(A3), 'A': inv(mneg(A3)), 'b': B3, 'B': inv(B3)}}
REL = 'abAAbabbb'                         # a b a^-2 b a b^3
LAM, MUI = 'ABAbab', 'bbaba'              # lambda_3 = a^-1 b^-1 a^-1 b a b; mu_3^-1 = b^2 a b a
want = {'rho_1': (up((0, 2)), mneg(up((2, 0)))), 'rho_2': (mneg(up((0, 2))), mneg(up((2, 0))))}
alg = {'det A_3 = det B_3 = 1': det(A3) == Z1 and det(B3) == Z1}
for r, g in reps.items():
    alg['%s: a b a^-2 b a b^3 = I' % r] = word(REL, g) == I2
    alg['%s: lambda_3, mu_3^-1 as the card states' % r] = (word(LAM, g), word(MUI, g)) == want[r]
# the sister map
g3, g3i = up(neg(W)), up(W)
X2 = mm(B3, mneg(A3)); Y2 = mm(mm(mm(mm(inv(B3), inv(mneg(A3))), inv(B3)), mneg(A3)), inv(B3))
h = {'x': X2, 'X': inv(X2), 'y': Y2, 'Y': inv(Y2)}
alg['g_3 conj(A_3) g_3^-1 = B_3 (-A_3) = X_2'] = mm(mm(g3, mconj(A3)), g3i) == X2
alg['g_3 conj(B_3) g_3^-1 = Y_2'] = mm(mm(g3, mconj(B3)), g3i) == Y2
alg['X_2^-1 Y_2 X_2 Y_2 X_2 = -A_3'] = word('Xyxyx', h) == mneg(A3)
alg['Y_2^-1 X_2^-1 Y_2^-1 X_2 = B_3'] = word('YXYx', h) == B3
# m004
A4, B4 = up(Z1), ((Z1, Z0), (neg(W), Z1))
g4 = {'a': A4, 'A': inv(A4), 'b': B4, 'B': inv(B4)}
alg["m004: l_4 = B A^-1 B^-1 A^2 B^-1 A^-1 B = -[[1, 2 + 4 omega], [0, 1]]"] = word('bABaaBAb', g4) == mneg(up((2, 4)))
print('DECISIVE: exact in Z[omega]: %s' % alg)
ok['algebra'] = all(alg.values())
# cusp lattices, dual bases and least shifted frequencies (floats, compared to 1e-12)
s3 = math.sqrt(3); om = complex(-0.5, s3 / 2)
def dual(v1, v2):
    M = [[v1.real, v1.imag], [v2.real, v2.imag]]; d = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    return complex(M[1][1] / d, -M[1][0] / d), complex(-M[0][1] / d, M[0][0] / d)   # Re(conj(u_k) v_j) = delta
def least(u1, u2, shift):
    return min(abs(shift + i * u1 + j * u2) for i in range(-6, 7) for j in range(-6, 7))
u1, u2 = dual(2 * om, 2 + 0j)
lat = {'u_1 = i/sqrt3, u_2 = 1/2 + i/(2 sqrt3)': abs(u1 - 1j / s3) < 1e-12 and abs(u2 - complex(0.5, 1 / (2 * s3))) < 1e-12}
m3r1 = least(u1, u2, u2 / 2); m3r2 = least(u1, u2, (u1 + u2) / 2)
w1, w2 = dual(1 + 0j, 2 + 4 * om)
lat['2 + 4 omega = 2 i sqrt3 (Lambda_4 = Z + 2 i sqrt3 Z)'] = abs((2 + 4 * om) - 2j * s3) < 1e-12
m4 = least(w1, w2, w2 / 2)
lat['least frequencies: m003 rho_1, rho_2 = 1/(2 sqrt3); m004 rho_1 = 1/(4 sqrt3); ratio 2'] = (
    abs(m3r1 - 1 / (2 * s3)) < 1e-12 and abs(m3r2 - 1 / (2 * s3)) < 1e-12 and abs(m4 - 1 / (4 * s3)) < 1e-12 and abs(m3r1 / m4 - 2) < 1e-12)
print('DECISIVE: lattices (shift by half the dual vector of each generator of trace -2): %s; values %.10f, %.10f, %.10f'
      % (lat, m3r1, m3r2, m4))
ok['lattices'] = all(lat.values())
# the card's own eigenvalue lists: arithmetic only
lam3 = [2.069185483792, -3.927871432506, 4.431932321276, 4.989421411970]
lamD = [2.974550580169, 4.327822424158, 4.729049554822, 5.677208786043, 6.005162637329]
rM = [3.938916864286, 4.900085373091, 5.670720034409, 5.912917882379]
cs = [0, 1, 0.25, -0.25, 1.5, -1.5, 2.25]
if CTRL: cs = cs[1:]
gaps = [(abs(l - math.sqrt(r * r + c)), i + 1, k + 1, c) for (i, l), (k, r), c in itertools.product(enumerate(lamD), enumerate(rM), cs)]
g = min(gaps)
pm = [(a, b) for a, b in itertools.combinations(lam3, 2) if abs(a + b) < 1e-6]
dp1 = sorted({round(l, 1) for l in lamD} & {round(math.sqrt(r * r + c), 1) for r in rM for c in cs})
ar = {'140 comparisons': len(gaps) == 140, 'least gap 6.48875e-3 at lambda_D4, r_3, c = 0': (round(g[0], 8), g[1], g[2], g[3]) == (0.00648875, 4, 3, 0),
      'no +-lambda pair in (m003, rho_1)': not pm, '1-dp coincidences at 5.7 and 6.0 (among those found)': {5.7, 6.0} <= set(dp1)}
print('DECISIVE: on the card\'s own values: %d comparisons, least gap %.8f at lambda_D%d, r_%d, c = %s; 1-dp coincidences %s; %s'
      % (len(gaps), g[0], g[1], g[2], g[3], dp1, ar))
ok['arithmetic'] = all(ar.values())
print('   information: the card names the 1-dp coincidences 5.7 and 6.0; under the 7 shifts there is a third, 4.7 (lambda_D3 = 4.729 against sqrt(r_2^2 - 3/2) = 4.745)')
print('NOT COMPUTED: the spectra (the kernel at lambda = 0, the 4 eigenvalues of (m003, rho_1), the 5 Dirac and 4 Maass values of m004, the two-height drifts): they need the Hejhal collocation, which is not rebuilt here, and the producer\'s frozen matrices are not loaded (K2)')
print('RESULT:', ', '.join('%s %s' % (k, 'holds' if v else 'fails') for k, v in ok.items()))
sys.exit(0 if all(ok.values()) else 1)
