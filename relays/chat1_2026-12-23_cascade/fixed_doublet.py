"""Is the best sector at unequal strengths still the same doublet?   python3 fixed_doublet.py   (numpy; compares with the maxima printed in exact_and_controls_out.txt)"""
import re, math, numpy as np
rows = {}; nm = None
for l in open("exact_and_controls_out.txt"):
    m = re.match(r"   rule (\w+):$", l); nm = m.group(1) if m else nm; m = re.search(r"q = (\d\.\d+): maximum (\d\.\d+)", l)
    if m: rows[nm, float(m.group(1))] = float(m.group(2))
w = lambda t: np.exp(2j*np.pi*t/12); u0 = np.diag([w(4), w(8)]); s0 = np.array([[0, 1], [1, 0]], complex)                      # the doublet of the permutations of three things
def H(a, b, q, k): u, s = u0*w(-2*k), s0*w(3*k); L, R = u.conj().T@s.conj().T, u@s; X = np.exp(1j*math.radians(a))*L+q*np.exp(1j*math.radians(b))*R; return X+X.conj().T
s, u = s0, u0; print("relations S^4 = 1, S^2 = U^3 for all twelve twists:", all(np.allclose(np.linalg.matrix_power(s0*w(3*k), 4), np.eye(2)) and np.allclose((s0*w(3*k))@(s0*w(3*k)), np.linalg.matrix_power(u0*w(-2*k), 3)) for k in range(12)))
for nm, a, b in (("A", 90, 90), ("C", 15, 165)):
    for q in (1., .9, .7, .5, .25):
        v = [np.linalg.eigvalsh(H(a, b, q, k))[-1] for k in range(12)]; mx = max(v); print("rule %s, q = %.2f: best over the doublet's twelve twists %.6f (twists %s); maximum over everything %.6f; same: %s" % (nm, q, mx, [k for k in range(12) if v[k] > mx-1e-9], rows[nm, q], abs(mx-rows[nm, q]) < 2e-6), "; 2 sqrt(1+q+q^2) = %.6f" % (2*math.sqrt(1+q+q*q)) if nm == "A" else "")
