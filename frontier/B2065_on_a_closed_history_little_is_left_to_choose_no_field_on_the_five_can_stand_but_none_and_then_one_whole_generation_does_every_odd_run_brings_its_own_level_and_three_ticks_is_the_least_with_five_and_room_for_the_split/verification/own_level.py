"""Every odd run brings its own level (the SM seat, harvest row 2201), by main's own few lines; exact; no data.
On one count modulo an odd N a run H of trace t (determinant -1) can act as a number r, a root of r r = t r + 1. r r = -1 for one of them exactly when N divides t t + 4. And what each small odd run has: its turn of the cube, the least axis with which it closes at the quarter, its own level, the parities it keeps on the fibre."""
import itertools
import numpy as np
bad = 0
for t in range(1, 80):
    for N in range(3, 400, 2):
        has = any((r*r - t*r - 1) % N == 0 and (r*r + 1) % N == 0 for r in range(N)); bad += has != ((t*t + 4) % N == 0)
print('traces 1 to 79, odd N to 399: "r r = -1 for a root" and "N divides t t + 4" part ways in %d cases' % bad)
L, P = np.array([[1, 1], [0, 1]]), np.array([[0, 1], [1, 0]]); i, j = np.array([[1j, 0], [0, -1j]]), np.array([[0, 1], [-1, 0]], complex)
def lift(A, B): M = np.vstack([np.kron(i.T, np.eye(2)) - np.kron(np.eye(2), A), np.kron(j.T, np.eye(2)) - np.kron(np.eye(2), B)]); U = np.linalg.svd(M)[2][-1].conj().reshape(2, 2, order='F'); return U / np.sqrt(np.linalg.det(U))
def turn(run):
    a, b = i, j
    for m in run: a, b = (a, b @ a) if m == 'L' else (b, a)
    c = abs(np.trace(lift(a, b))); return ('none', 1) if c > 1.9 else ('a quarter', 2) if abs(c - 2**.5) < 1e-6 else ('a third', 3) if abs(c - 1) < 1e-6 else ('a half', 0)
rows, seen = [], set()
for size in range(1, 8):
    for bits in itertools.product((0, 1), repeat=size):
        k = min(bits[x:] + bits[:x] for x in range(size))
        if sum(bits) % 2 == 0 or (size, k) in seen: continue
        seen.add((size, k)); run = ''.join('L' + 'P' * x for x in bits); H = np.eye(2, dtype=int)
        for m in run: H = H @ (L if m == 'L' else P)
        t = int(np.trace(H)); own = t*t + 4
        while own % 2 == 0: own //= 2
        ker = sum(1 for v in itertools.product((0, 1), repeat=2) if any(v) and all(x % 2 == 0 for x in (np.array(v) @ (H - np.eye(2, dtype=int))))); tn, n = turn(run); rows.append((size, run, t, tn, n or 'does not close', own if own > 1 else 'none', ker))
print('%-16s %5s  %-10s %-15s %-9s %s' % ('run', 'trace', 'cube', 'least axis', 'own level', 'parities kept'))
for r in rows[:12]: print('%-16s %5d  %-10s %-15s %-9s %s' % r[1:])
full = [r for r in rows if r[5] != 'none' and r[5] % 5 == 0 and r[6] and r[3] != 'a half']; print('odd runs up to 7 adds, one for each class: %d; that close, bring a level divisible by five and keep a parity:' % len(rows), [(r[1], 'trace %d' % r[2], 'axis %s' % r[4], 'level %s' % r[5]) for r in full][:6]); print('of these without an axis:', [r[1] for r in full if r[4] == 1])
