"""WHAT_AN_EVEN_HISTORY_CANNOT_TELL_APART.md: a tone of an evenly curved space is a sort (n, v): n directions at the least, v on a scale. What does a field weigh on it, whatever label it has?
By the matrices of the space's motions themselves (Naimark's), for tones drawn at random; no history goes in.   python3 three_lists.py        --control: one number of the matrices is changed"""
import sys
import numpy as np
BAD = "--control" in sys.argv
def turns(s):
    m = np.arange(s, -s - 1, -1); p = np.diag(np.sqrt(s * (s + 1) - m[1:] * (m[1:] + 1)), 1); return np.array([(p + p.T) / 2, (p - p.T) / 2j, np.diag(m)], complex)
def sort(n, v, top):
    """turns J and shifts K of the sort (n, v) on its spins n, n + 1, ..., top"""
    l1 = 1j * v; spins = list(range(n, top + 1)); at = {}; k = 0
    for s in spins:
        for m in range(s, -s - 1, -1): at[s, m] = k; k += 1
    J = np.zeros((3, k, k), complex); K3, Kp, Km = (np.zeros((k, k), complex) for _ in range(3)); A = lambda s: 1j * n * l1 / (s * (s + 1)) if s else 0; C = lambda s: 1j / s * np.sqrt((s * s - n * n) * (s * s - l1 * l1) / (4 * s * s - 1) + 0j) if s > n else 0
    for s in spins: i = at[s, s]; J[:, i:i + 2 * s + 1, i:i + 2 * s + 1] = turns(s)
    r = lambda x: np.sqrt(max(x, 0)); up = 1.1 if BAD else 1.
    def put(M, i, S, m, c):
        if (S, m) in at: M[at[S, m], i] += c
    for (s, m), i in at.items():
        put(K3, i, s - 1, m, up * C(s) * r(s * s - m * m)); put(K3, i, s, m, -A(s) * m); put(K3, i, s + 1, m, -C(s + 1) * r((s + 1) ** 2 - m * m))
        put(Kp, i, s - 1, m + 1, up * C(s) * r((s - m) * (s - m - 1))); put(Kp, i, s, m + 1, -A(s) * r((s - m) * (s + m + 1))); put(Kp, i, s + 1, m + 1, C(s + 1) * r((s + m + 1) * (s + m + 2)))
        put(Km, i, s - 1, m - 1, -up * C(s) * r((s + m) * (s + m - 1))); put(Km, i, s, m - 1, -A(s) * r((s + m) * (s - m + 1))); put(Km, i, s + 1, m - 1, -C(s + 1) * r((s - m + 1) * (s - m + 2)))
    return J, np.array([(Kp + Km) / 2, (Kp - Km) / 2j, K3])
def still(gens):
    """what no turn moves"""
    q = sum(g @ g for g in gens); w, u = np.linalg.eigh((q + q.conj().T) / 2); return u[:, w < 1e-8]
def motion_squared(j, n, v):
    """matter with the own spin j on its label: the squares of its motion on the tone"""
    top = int(j + .5) + 1
    if n > j + .5: return []
    J, K = sort(n, v, top); S, E = label(.5), label(j); d, e = len(J[0]), len(E[0]); I = np.eye; T = [np.kron(np.kron(J[i], I(2)), I(e)) + np.kron(np.kron(I(d), S[i]), I(e)) + np.kron(np.kron(I(d), I(2)), E[i]) for i in range(3)]
    D = sum(np.kron(np.kron(K[i], 2 * S[i]), I(e)) for i in range(3)); U = still(T); w = np.linalg.eigvals(U.conj().T @ D @ D @ U); return np.sort(w.real) if np.abs(w.imag).max() < 1e-6 else w
def label(j):
    m = np.arange(j, -j - 1, -1); p = np.diag(np.sqrt(j * (j + 1) - m[1:] * (m[1:] + 1)), 1); return np.array([(p + p.T) / 2, (p - p.T) / 2j, np.diag(m)], complex)
def differences_squared(s, n, v):
    """a field with whole spin s on its label: the square of all its differences on the tone"""
    if n > s: return None
    J, K = sort(n, v, s + 1); E = label(s); d, e = len(J[0]), len(E[0]); T = [np.kron(J[i], np.eye(e)) + np.kron(np.eye(d), E[i]) for i in range(3)]; Q = sum(np.kron(K[i] @ K[i], np.eye(e)) for i in range(3)); U = still(T); return np.linalg.eigvals(U.conj().T @ Q @ U)[0].real
rng = np.random.default_rng(4); worst = 0.
for n in (0, 1, 2):
    for v in rng.uniform(.2, 5, 4):
        for s in (0, 1, 2):
            if n <= s: worst = max(worst, abs(differences_squared(s, n, v) - (v * v - n * n + 1 + s * (s + 1))))
        for j in (.5, 1.5, 2.5):
            w = motion_squared(j, n, v)
            if len(w): worst = max(worst, np.abs(w - (v * v - n * n + (j + .5) ** 2)).max())
print("a field with spin s on its label: differences squared = v^2 - n^2 + 1 + s (s + 1); matter with the own spin j: motion squared = v^2 - n^2 + (j + 1/2)^2; off by at most %.0e" % worst)
print("%-34s %10s %10s %10s" % ("what it weighs, squared, less v^2", "n = 0", "n = 1", "n = 2")); v = 1.7; f = lambda x: "-" if x is None else "%+.3f" % (x - v * v)
one = lambda j, n: (lambda w: None if not len(w) else w[0])(motion_squared(j, n, v)); many = lambda j, n: len(motion_squared(j, n, v))
print("%-34s %10s %10s %10s" % ("the force: numbers", f(differences_squared(0, 0, v)), "-", "-")); print("%-34s %10s %10s %10s" % ("the force: steps (curving: - 2)", "eaten", f(differences_squared(1, 1, v) - 2), "-")); print("%-34s %10s %10s %10s" % ("the letter, its doublet at nothing", f(differences_squared(1, 0, v) - 2), f(differences_squared(1, 1, v) - 2), "-"))
for j, t in ((.5, "matter, own spin 1/2"), (1.5, "matter, own spin 3/2")): print("%-34s %10s %10s %10s     (as often as %s times)" % (t, f(one(j, 0)), f(one(j, 1)), f(one(j, 2)), " ".join(str(many(j, n)) for n in (0, 1, 2))))
sys.exit(0 if worst < 1e-8 else 1)
