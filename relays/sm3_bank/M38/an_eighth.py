"""M38 on B2076. Kinds of field by a generic law; the hand with an axis; the forms with a direction taken apart; spin up to the half-turn."""
import sys
from itertools import combinations_with_replacement as cwr
import numpy as np
CONTROL = "--control" in sys.argv
rng = np.random.default_rng(2); ok = True
def spin(j):
    m = np.arange(j, -j - 1, -1); Z = np.diag(m).astype(complex)
    P = np.diag(np.sqrt(j * (j + 1) - m[1:] * (m[1:] + 1)), 1).astype(complex)
    return [(P + P.conj().T) / 2, (P - P.conj().T) / 2j, Z]
eps = np.zeros((3, 3, 3)); 
for a, b, c in ((0, 1, 2), (1, 2, 0), (2, 0, 1)): eps[a, b, c], eps[b, a, c] = 1, -1
def tensors(JL, JR):
    """all s_a : L -> R with [J_a, s_b] = i eps_abc s_c"""
    p, q = len(JL[0]), len(JR[0]); rows = []
    for a in range(3):
        for b in range(3):
            row = np.zeros((p * q, 3 * p * q), complex)
            row[:, b * p * q:(b + 1) * p * q] += np.kron(JR[a], np.eye(p)) - np.kron(np.eye(q), JL[a].T)
            for c in range(3): row[:, c * p * q:(c + 1) * p * q] -= 1j * eps[a, b, c] * np.eye(p * q)
            rows.append(row)
    M = np.vstack(rows); w, v = np.linalg.eigh(M.conj().T @ M)
    return [v[:, i].reshape(3, q, p) for i in range(len(w)) if w[i] < 1e-9]
S = {l: spin(l) for l in range(7)}
blk = {(l, k): tensors(S[l], S[k]) for l in range(6) for k in range(6)}
assert all(len(v) == (1 if abs(l - k) <= 1 and l + k > 0 else 0) for (l, k), v in blk.items())
# 1. which left halves have a law that fails in no direction, for a generic law
def has_law(ls):
    M = [[(rng.normal() * blk[l, k][0][2]) if blk[l, k] else np.zeros((2 * k + 1, 2 * l + 1)) for l in ls] for k in ls]
    sv = np.linalg.svd(np.block(M), compute_uv=False); return sv[-1] > 1e-7 * sv[0]
def pairs(ls):
    ls = sorted(ls)
    if not ls: return []
    if ls[0] + 1 not in ls[1:]: return None
    r = ls[1:]; r.remove(ls[0] + 1); q = pairs(r); return None if q is None else [ls[0]] + q
n = 0; seen = {}
for r in range(1, 9):
    for ls in cwr(range(5), r):
        law, p = has_law(ls), pairs(ls); n += 1; ok &= law == (p is not None)
        if law:
            size = 2 * sum(2 * l + 1 for l in ls); ok &= size == 8 * sum(l + 1 for l in p); seen.setdefault(size, []).append(ls)
print("left halves tried:", n, "; a law just when they pair off, and size = 8 x hand:", bool(ok))
print("kinds by size:", {k: len(v) for k, v in sorted(seen.items()) if k <= 32})
# 2. the hand with an axis of order n
def hand(l, n):
    s = 0
    for m in range(1, 2 * n, 2):
        b = m * (np.pi + np.pi / n); ch = sum(np.cos(k * b) for j in (l, l + 1) for k in range(-j, j + 1))
        s += 2 * ch / (2 * (2 + 2 * np.cos(b)))
    return int(round(2 * s / (2 * n))) if abs(2 * s / (2 * n) - round(2 * s / (2 * n))) < 1e-9 else 99
def rule(l, n): return sum((-1) ** (j // n) if n % 2 == 0 else 1 for j in range(-l, l + 1, 2) if j % n == 0)
t = {(l, n): hand(l, n) for l in range(9) for n in range(1, 13)}
good = all(abs(t[k] - rule(*k)) < 1e-6 for k in t); ok &= good
print("theorem 2, l to 8, axes to 12:", good, "; forms with a direction, no axis to order 6:", [t[0, n] + t[1, n] for n in range(1, 7)])
print("   of these the part (0, 1):", [t[0, n] for n in range(1, 7)], " the part (1, 2):", [t[1, n] for n in range(1, 7)])
# 3. the forms with a direction: spinor x (1/2 x 1).  The law is (sigma . d) x 1, carried by the space's own turns.
h, o = spin(.5), spin(1); I2, I3 = np.eye(2), np.eye(3)
Rt = [np.kron(h[a], I3) + np.kron(I2, o[a]) for a in range(3)]          # turns of R
if CONTROL: Rt = [np.kron(h[a], I3) for a in range(3)]                   # the direction not carried round by the space
C2 = sum(x @ x for x in Rt); w, v = np.linalg.eigh(C2); parts = {}
for lam in sorted(set(np.round(w, 6))): parts[float(lam)] = int(sum(abs(w - lam) < 1e-6))
P = v[:, abs(w - .75) < 1e-6]; P = P @ P.conj().T
law = [np.kron(2 * h[a], np.eye(6)) for a in range(3)]; conn = [np.kron(np.eye(2), Rt[a]) for a in range(3)]
mix = max(np.abs(x @ np.kron(I2, P) - np.kron(I2, P) @ x).max() for x in law + conn)
print("R of the forms with a direction, by total spin s(s + 1):", parts, "; the law and the carrying mix the parts by", round(mix, 12))
split = parts == {.75: 2, 3.75: 4} and mix < 1e-9; ok &= split
print("   so it is two fields, hands", [k // 2 for k in parts.values()], split)
# 4. three ticks: constant forms of degree one with a direction kept by the run's group; which part each lies in
d = [np.diag(x) for x in ((1, -1, -1), (-1, 1, -1), (-1, -1, 1))]; T = -np.eye(3)
A = sum(np.kron(g, g) for g in [np.eye(3)] + d + [T] + [T @ x for x in d]) / 8
print("three ticks: constant one-forms with a direction that stand:", int(round(np.trace(A))), "; the sum of the three is the measure of distance:", np.allclose(A @ np.eye(3).ravel(), np.eye(3).ravel()))
# 5. spin up to the half-turn: a second doublet.  h~ lifts a half-turn about z, g~ a mirror that holds z (Pin: g~ = i n.sigma or n.sigma)
s = [2 * x for x in h]; hh = -1j * s[2]; g = s[0]
E_h, E_g = np.diag([1j, -1j]), np.array([[0, 1], [1, 0]])
one = np.allclose(g @ hh @ np.linalg.inv(g), -hh)                       # spin alone: the sign that no phase takes away
both = np.allclose(np.kron(g, E_g) @ np.kron(hh, E_h) @ np.linalg.inv(np.kron(g, E_g)), np.kron(hh, E_h)) and np.allclose(np.linalg.matrix_power(np.kron(hh, E_h), 2), np.eye(4))
print("a mirror turns the lifted half-turn into its negative:", one, "; with h as i, -i and the run exchanging them both conditions hold:", both, "; traces of the run and of h times it on that doublet:", abs(np.trace(E_g)), abs(np.trace(E_h @ E_g)))
ok &= one and both
sys.exit(0 if ok else 1)
