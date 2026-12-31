"""B2059, last section: V irreducible on the closed run L L P, so that no circle is left beside the force. Main's own search, made before sm3's was read (relays/sm3_bank/thoughts/NO_CIRCLE_LEFT.md).
T is diagonal with 2n-th roots of one; b is sought by starts at random:  a = T b T^-1,  T a T^-1 = b a a.  A kind is told from another by the phases at the two points T and T l and by the trace of b.
A search can show that something is there and never that nothing else is.    python3 no_circle_left_main.py N D STARTS [PART OF]      N the order of T, D the dimensions; 8 2 finds the common point (the control)"""
import itertools, sys
import numpy as np


def basis(d):
    G = []
    for i in range(d):
        for j in range(i, d):
            m = np.zeros((d, d), complex); m[i, j] = m[j, i] = 1; G.append(m)
            if j > i: m = np.zeros((d, d), complex); m[i, j] = 1j; m[j, i] = -1j; G.append(m)
    return np.array(G)


def lot(rng, k, d): z = rng.normal(size=(k, d, d)) + 1j * rng.normal(size=(k, d, d)); q, r = np.linalg.qr(z); p = np.einsum('kii->ki', r); return q * (p / abs(p))[:, None, :]
def turn(H): w, v = np.linalg.eigh(H); return (v * np.exp(1j * w)[..., None, :]) @ v.conj().swapaxes(-1, -2)


def solve(t, k, rng, G):
    d = len(t); c = np.outer(t, t.conj()); c2 = c * c; b = lot(rng, k, d); lam = np.ones(k); res = lambda b: c2 * b - b @ (c * b) @ (c * b); f = res(b); e = (abs(f) ** 2).sum((1, 2))
    for it in range(90):
        a = c * b; dB = 1j * np.einsum('kij,gjl->kgil', b, G); dA = c * dB; A = a[:, None]; J = (c2 * dB - dB @ A @ A - b[:, None] @ (dA @ A + A @ dA)).reshape(k, len(G), -1); J = np.concatenate([J.real, J.imag], 2); r = f.reshape(k, -1); r = np.concatenate([r.real, r.imag], 1)
        M = J @ J.swapaxes(1, 2); M[:, range(len(G)), range(len(G))] += lam[:, None]; s = -np.linalg.solve(M, J @ r[..., None])[..., 0]; nb = b @ turn(np.einsum('kg,gij->kij', s, G)); nf = res(nb); ne = (abs(nf) ** 2).sum((1, 2)); g = ne < e
        b[g], f[g], e[g] = nb[g], nf[g], ne[g]; lam = np.where(g, np.maximum(lam / 6, 1e-13), np.minimum(lam * 4, 1e6))
        if it > 25 and (e < 1e-22).mean() > .98: break
    return b, e, c


def hand(p): x = np.mod(p, 1); return int(((x > .125 + 1e-6) & (x < .375 - 1e-6)).sum() - ((x > .625 + 1e-6) & (x < .875 - 1e-6)).sum())
def phases(U): return np.angle(np.linalg.eigvals(U)) / 2 / np.pi
def two(p): return [p[i] + p[j] for i in range(len(p)) for j in range(i)]
def alone(ms): I = np.eye(len(ms[0])); return int((np.linalg.svd(np.vstack([np.kron(m, I) - np.kron(I, m.T) for m in ms]), compute_uv=False) < 1e-6).sum()) == 1


def search(N, d, starts, part=0, of=1):
    rng = np.random.default_rng(1000 * N + 10 * d + part); G = basis(d); tab = {}
    S = [s for s in itertools.combinations_with_replacement(range(N), d) if sum(s) % N == 0 and max(s.count(x) for x in s) < d]; S = [s for s in S if s <= tuple(sorted(-x % N for x in s))][part::of]
    for s in S:
        t = np.exp(2j * np.pi * np.array(s) / N); T = np.diag(t); b, e, c = solve(t, starts, rng, G)
        for B in b[e < 1e-20]:
            a = c * B; l = a @ B @ a.conj().T @ B.conj().T
            if abs(np.linalg.det(B) - 1) > 1e-6 or not alone([T, B]): continue
            p, q = phases(T), phases(T @ l); at = tuple(sorted(int(x) for x in np.rint(np.mod(q, 1) * N) % N)); key = (s, at, (hand(p) + hand(q)) / 2, (hand(two(p)) + hand(two(q))) / 2); tab.setdefault(key, set()).add((round(float(np.trace(B).real), 3) + 0., round(abs(float(np.trace(B).imag)), 3)))
    return len(S), tab


if __name__ == "__main__":
    N, d, starts, part, of = (list(map(int, sys.argv[1:])) + [0, 1])[:5]; n, tab = search(N, d, starts, part, of)
    for k, v in sorted(tab.items()): print("T %s  T l %s  in 1/%d | V %+g, V with V %+g | %d shapes" % (k[0], k[1], N, k[2], k[3], len(v)))
    print("dimensions %d, order %d, part %d of %d: %d sorts of T, %d starts each, %d kinds irreducible" % (d, N, part, of, n, starts, len(tab)))
