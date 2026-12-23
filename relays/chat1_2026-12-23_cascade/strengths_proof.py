"""Rule A with strengths p (L) and q (R), both positive: the maximum is 2 sqrt(p^2+q^2+pq), only in the doublet of the permutations.   python3 strengths_proof.py
-1 as -1: H = M*T + T M, M = pU - qU*, so H <= 2 |M|, and U's angles are 60, 180, 300 degrees.  -1 as +1: H = N*T + T N, N = -i(pU + qU*); N may be moved by i c (c real)
without changing H, and U's angles are 0, 120, 240.  With s = (p+q)^2 = 1, d = (p-q)^2, m^2 = (3+d)/4 and c = 1 - m the bound is again 2m."""
import numpy as np, sympy as sp
rg = np.random.default_rng(3); q_ = lambda N: np.linalg.qr(rg.normal(size=(N, N))+1j*rg.normal(size=(N, N)))[0]; ok = []
for _ in range(20):
    p, q = rg.uniform(.05, 2, 2); N = 12; V, W = q_(N), q_(N); T = V@np.diag([1]*6+[-1]*6)@V.conj().T
    for sg in (1, -1):
        U = (W*np.exp(2j*np.pi*np.array(([0, 2, 4] if sg > 0 else [1, 3, 5])*4)/6))@W.conj().T; S = T if sg > 0 else 1j*T; L, R = U.conj().T@S.conj().T, U@S; H = 1j*(p*L+q*R); H = H+H.conj().T
        M = (-1j*(p*U+q*U.conj().T)) if sg > 0 else p*U-q*U.conj().T; c = rg.normal() if sg > 0 else 0; M2 = M+1j*c*np.eye(N); ok.append(np.allclose(H, M2.conj().T@T+T@M2)); ok.append(np.linalg.eigvalsh(H)[-1] < 2*np.sqrt(p*p+q*q+p*q))
print("the two forms of H, and H below the bound, in 20 random cases of size 12:", all(ok))
p, q, m = sp.symbols("p q m", positive=True); t = sp.pi/3; f = lambda th: sp.simplify(sp.expand_complex(sp.Abs(p*sp.exp(sp.I*th)-q*sp.exp(-sp.I*th))**2)); print("-1 as -1: |M|^2 at 60, 180, 300 degrees:", [sp.factor(sp.simplify((p*sp.cos(x)-q*sp.cos(x))**2+(p*sp.sin(x)+q*sp.sin(x))**2)) for x in (t, 3*t, 5*t)], "-> the largest is p^2+pq+q^2")
d = 4*m**2-3; print("-1 as +1, s = 1: |N + ic|^2 at 0 degrees:", sp.expand((1-(1-m))**2), "; at 120 and 240 minus m^2:", sp.factor(sp.expand((sp.Rational(1, 2)+1-m)**2+sp.Rational(3, 4)*d-m**2)), "(negative for m < 1, that is for p, q > 0)")
ph, x, y, T0 = sp.symbols("phi x y t0", real=True); print("the vector: T v = Mv/|M| with M = |M| diag(e^{i phi}, e^{-i phi}) and v = (x, y) > 0 forces x = y and T with zero diagonal: from z = (e^{i phi}-t0) x/y = (e^{i phi}+t0) y/x,")
print("   imaginary part: sin(phi) (x/y - y/x) = 0, so x = y; then t0 = 0. T exchanges U's two eigenvectors: the permutations of three things, for every p and q.")
