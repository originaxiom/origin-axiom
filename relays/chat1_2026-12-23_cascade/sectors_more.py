"""Added after run 2: the exact maxima, the mirror's action on the best sectors, and rule A's bound. numpy.   python3 sectors_more.py"""
import math, numpy as np
from scipy.optimize import minimize
from scipy.linalg import expm
w6 = lambda t: np.exp(2j*np.pi*t/6); print("L = U^-1 S^-1, L^-1 = S U, R = U S, R^-1 = S^-1 U^-1:", end=" "); S = np.array([[0, -1], [1, 0]]); U = np.array([[0, 1], [-1, 1]]); Si, Ui = np.array([[0, 1], [-1, 0]]), np.array([[1, -1], [1, 0]])
print(all([(Ui@Si == [[1, 1], [0, 1]]).all(), (S@U == [[1, -1], [0, 1]]).all(), (U@S == [[1, 0], [1, 1]]).all(), (Si@Ui == [[1, 0], [-1, 1]]).all()]))
def LR(s, u): si, ui = s.conj().T, u.conj().T; return ui@si, u@s
def best(a, b, su, uu, tries=12):
    d = len(su); s = np.diag(su).astype(complex); D = np.diag(uu); n = d*(d-1)//2; iu = np.triu_indices(d, 1); rg = np.random.default_rng(5)
    def rep(x): X = np.zeros((d, d), complex); X[iu] = x[:n]+1j*x[n:]; V = expm(X-X.conj().T); return s, V@D@V.conj().T
    def H(x): l, r = LR(*rep(x)); M = np.exp(1j*math.radians(a))*l+np.exp(1j*math.radians(b))*r; return M+M.conj().T
    r = min((minimize(lambda x: -np.linalg.eigvalsh(H(x))[-1], rg.normal(size=2*n), method="BFGS", options={"gtol": 1e-10}) for _ in range(tries)), key=lambda r: r.fun); return -r.fun, rep(r.x)
tr = lambda s, u: [np.trace(m) for m in (s, u, s@u, s@u@u, s@u@s@u, s@u@s@u@u, s@u@u@s@u@u)]
def mirrored(s, u, k):
    """rho after L -> L^-1, R -> R^-1, times the k-th character (L -> e(k/12), R -> e(-k/12)); given again by its S and U"""
    l, r = LR(s, u); l2, r2 = np.exp(2j*np.pi*k/12)*l.conj().T, np.exp(-2j*np.pi*k/12)*r.conj().T; ri = r2.conj().T; return (l2@ri@l2).conj().T, l2@ri                # S = (L R^-1 L)^-1, U = L R^-1
A = best(90, 90, [1j, -1j], [w6(1), w6(5)]); C1 = best(15, 165, [1, -1], [w6(2), w6(4)]); C2 = best(15, 165, [1j, -1j], [w6(1), w6(3)])
print("rule A: %.10f, 2 sqrt 3 = %.10f" % (A[0], 2*math.sqrt(3))); print("rule B: 4 cos 15 = %.10f, sqrt(8+4 sqrt 3) = %.10f" % (4*math.cos(math.pi/12), math.sqrt(8+4*math.sqrt(3)))); print("rule C: %.10f and %.10f, sqrt(6+3 sqrt 3) = %.10f" % (C1[0], C2[0], math.sqrt(6+3*math.sqrt(3))))
for nm, X, a, b, targets in (("A", A[1], 90, 90, [("itself", A[1])]), ("C, the sector with -1 -> +1", C1[1], 15, 165, [("itself", C1[1]), ("the other one", C2[1])]), ("C, the sector with -1 -> -1", C2[1], 15, 165, [("itself", C2[1]), ("the other one", C1[1])])):
    for k in range(12):                                                    # the character has to bring the mirrored rule back: (-a, -b) = (a, b) + k (30, -30) with the sign that H asks for
        if (2*a-30*k) % 360 or (2*b+30*k) % 360: continue
        Y = mirrored(*X, -k)
        for t, Z in targets:
            if np.allclose(tr(*Y), tr(*Z), atol=1e-4): print("the mirror sends rule %s to %s (character %d)" % (nm, t, k))
s, u = A[1]; D = u-u.conj().T; l, r = LR(s, u); H = 1j*(l-l.conj().T+r-r.conj().T); print("rule A, -1 -> -1: H = i(DS-SD) with D = U-U^-1:", np.allclose(H, 1j*(D@s-s@D)), "; norm of D %.6f = sqrt 3" % np.linalg.norm(D, 2)); print("order of L in rule A's sector:", next(n for n in range(1, 50) if np.allclose(np.linalg.matrix_power(l, n), np.eye(2), atol=1e-6)))
print("tops of the regular spectrum (run 2, size 1200) against the maxima: A 3.324 / 3.464, B 3.698 / 3.864, C 3.233 / 3.346, trivial 3.827 / 4")
