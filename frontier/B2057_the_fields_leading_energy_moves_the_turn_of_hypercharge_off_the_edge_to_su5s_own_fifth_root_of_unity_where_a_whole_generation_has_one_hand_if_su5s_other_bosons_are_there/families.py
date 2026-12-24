# the older road's family triplet, the three quaternion units (B1644), on unturned runs: 2 x 3 x 32 states, the parity on the fibre or not; and the rule by the doublet group's representation
import sys, itertools, numpy as np, importlib.util
s = importlib.util.spec_from_file_location("sf", "split_on_the_fibre.py"); sf = importlib.util.module_from_spec(s); s.loader.exec_module(sf); cp = sf.cp; inv = np.linalg.inv
units = [cp.qi, cp.qj, cp.qi @ cp.qj]
def ad(g): return np.array([[np.trace(units[i].conj().T @ g @ units[j] @ inv(g)).real / 2 for j in range(3)] for i in range(3)])
def spin(k, g):          # the representation of SU(2) of dimension k + 1 on homogeneous polynomials
    from math import comb, factorial as f
    a, b, c, d = g[0, 0], g[0, 1], g[1, 0], g[1, 1]; M = np.zeros((k + 1, k + 1), complex)
    for j in range(k + 1):
        p = np.array([1.0 + 0j])
        for _ in range(k - j): p = np.convolve(p, [a, c])
        for _ in range(j): p = np.convolve(p, [b, d])
        M[:, j] = p
    return M
n = bad = 0; res = set()
for size, w in sf.runs(9):
    U = cp.lift(w)
    if abs(abs(np.trace(U)) - 2) > 1e-9: continue
    n += 1; (A, ca), (B, cb) = sf.fibre_images(w); sg = np.sign(np.trace(U).real)
    for chi in ((0, 0), (1, 0), (0, 1), (1, 1)):
        fam = {"a": ad(cp.qi), "b": ad(cp.qj)}
        for st, par in (("Q", 1), ("u", 0), ("d", 0), ("e", 0), ("L", 1)):
            y = sf.__dict__.get("Y", {"Q": 1, "u": -4, "d": 2, "e": 6, "L": -3})[st]; v = np.exp(2j * np.pi * y / 5); ea, eb = (-1.0) ** (par * chi[0]), (-1.0) ** (par * chi[1])
            ra, rb, X = np.kron(cp.qi, fam["a"]) * ea, np.kron(cp.qj, fam["b"]) * eb, np.kron(U * sg, ad(U)) * v
            wa = np.kron(A, ad(A)) * (-1.0) ** (par * (ca @ np.array(chi) % 2)); wb = np.kron(B, ad(B)) * (-1.0) ** (par * (cb @ np.array(chi) % 2))
            bad += np.abs(X @ ra @ inv(X) - wa).max() > 1e-9 or np.abs(X @ rb @ inv(X) - wb).max() > 1e-9 or np.abs(ra @ rb @ inv(ra) @ inv(rb) + np.eye(6)).max() > 1e-9
            res.add((st, int(np.sign(np.linalg.eigvals(X).imag).sum())))
print("unturned runs to size 9: %d; flatness fails %d times; S with the family triplet (each generation counts 2): %s" % (n, bad, sorted(res)))
for k in (1, 3, 5, 7): l = spin(k, cp.qi) @ spin(k, cp.qj) @ inv(spin(k, cp.qi)) @ inv(spin(k, cp.qj)); X = spin(k, np.eye(2)) * np.exp(2j * np.pi / 5); print("a representation of the doublet's SU(2) of dimension %d: l = %+.0f; S = %+d, that is %d of one hand" % (k + 1, l[0, 0].real, np.sign(np.linalg.eigvals(X).imag).sum(), abs(np.sign(np.linalg.eigvals(X).imag).sum()) // 2))
