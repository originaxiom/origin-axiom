"""Step 5. Two small extra tests.
a) normal form: c(cos t, sin t) from pointwise 3x3 determinants of
   cos t h1 + sin t h2 against |A| cos(3t - alpha) + |B| cos(t - beta).
b) LLLLFLFLF with more waves (its domain has the largest outer radius).
"""
import numpy as np
from spaces import J, Group, boost_to, inv
from waves import Family, solve
from main import one, quadrature, integrals

G = Group("LLFFFFF")
coc = G.cocycles()
fam = Family("plane", 700, 41)
c, *_ = solve(G, coc, fam, 700, 42)
y, w = quadrature(G, 0.3, 2.5, 43)
h = fam.field(y, c)
Q = np.array([inv(boost_to(p)) for p in y])
k = np.einsum("nab,nmbc,ndc->nmad", Q, h, Q)[:, :, 1:, 1:]
# an orthonormal pair by Gram-Schmidt, then turned by an odd angle
ip = lambda a, b: np.einsum("n,nij,nij->", w, a, b)
k1 = k[:, 0] / np.sqrt(ip(k[:, 0], k[:, 0]))
k2 = k[:, 1] - ip(k1, k[:, 1]) * k1
k2 /= np.sqrt(ip(k2, k2))
k1, k2 = 0.6 * k1 + 0.8 * k2, -0.8 * k1 + 0.6 * k2
t = 2 * np.pi * np.arange(12) / 12
v = np.array([np.sqrt(G.volume) * w @ np.linalg.det(np.cos(s) * k1
                                                    + np.sin(s) * k2)
              for s in t])
f = np.fft.fft(v) / 12 * 2
A, B = f[3].conjugate(), f[1].conjugate()     # |A| exp(i alpha), ...
d = np.angle(B ** 3 * A.conjugate())
print(f"LLFFFFF from determinants on the circle: |A| {abs(A):.6f}"
      f" |B| {abs(B):.6f} |delta| {abs(d):.5f};"
      f" other harmonics {np.abs(f[[0, 2, 4, 5, 6]]).max():.0e}")
G = Group("LLLLFLFLF")
coc = G.cocycles()
one(G, coc, "plane", 1200, 1000, 0.15, 2.0, 44)
one(G, coc, "plane", 2000, 1100, 0.15, 2.0, 45)
