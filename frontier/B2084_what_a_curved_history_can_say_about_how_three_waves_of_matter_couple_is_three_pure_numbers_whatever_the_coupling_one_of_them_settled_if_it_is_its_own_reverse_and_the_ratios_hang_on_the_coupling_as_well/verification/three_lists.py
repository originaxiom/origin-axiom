"""On an evenly curved space of three directions a tone has two marks: n, the least spin with which it turns, and v (Gelfand and Naimark). Matter with an
own spin j weighs on it, squared, (j + 1/2)^2 - n^2 - v^2 and nothing else (section 4b of the page). Here by the matrices of the six motions, for tones
drawn at random; n goes in whole steps up to j + 1/2. The tone is cut off at spin j + 7/2; what is invariant sits at spins up to j + 1/2, so the cut is not felt."""
import numpy as np


def spin(l):
    """the three turns on spin l"""
    m = np.arange(l, -l - 1, -1.0)
    up = np.diag(np.sqrt(l * (l + 1) - m[1:] * (m[1:] + 1)), 1).astype(complex) if l else np.zeros((1, 1), complex)
    return (up + up.conj().T) / 2, (up - up.conj().T) / 2j, np.diag(m).astype(complex)


def tone(n, v, top):
    """(the three turns, the three shifts) on the tone (n, v), its spins from n to top"""
    ls = np.arange(n, top + 1e-9); off = np.cumsum([0] + [int(2 * l + 1) for l in ls]); N = off[-1]
    ix = {(l, m): off[a] + i for a, l in enumerate(ls) for i, m in enumerate(np.arange(l, -l - 1, -1.0))}
    J = [np.zeros((N, N), complex) for _ in range(3)]
    for a, l in enumerate(ls):
        for q, M in enumerate(spin(l)):
            J[q][off[a]:off[a + 1], off[a]:off[a + 1]] = M
    A = lambda l: 1j * n * v / (l * (l + 1)) if l else 0
    C = lambda l: 1j / l * np.sqrt(complex((l * l - n * n) * (l * l - v * v) / (4 * l * l - 1))) if l > n else 0
    Z = np.zeros((N, N), complex)
    for (l, m), i in ix.items():
        Z[i, i] = -m * A(l)
        if (l - 1, m) in ix: Z[ix[l - 1, m], i] = C(l) * np.sqrt(l * l - m * m)
        if (l + 1, m) in ix: Z[ix[l + 1, m], i] = -C(l + 1) * np.sqrt((l + 1) ** 2 - m * m)
    com = lambda a, b: a @ b - b @ a
    return J, [-1j * com(J[1], Z), 1j * com(J[0], Z), Z]


def squared(j, n, v):
    """the square of matter's law on what is invariant in tone x spin 1/2 x own spin j: a matrix"""
    J, P = tone(n, v, j + 3.5); S, T = spin(.5), spin(j); a, t = np.eye(len(J[0])), np.eye(len(T[0])); two = np.eye(2)
    k3 = lambda x, y, z: np.kron(np.kron(x, y), z)
    whole = [k3(J[q], two, t) + k3(a, S[q], t) + k3(a, two, T[q]) for q in range(3)]
    w, U = np.linalg.eigh(sum(x @ x for x in whole)); keep = U[:, w < 1e-8]
    law = sum(k3(P[q], 2 * S[q], t) for q in range(3))
    return keep.conj().T @ law @ law @ keep


def lines():
    R = np.random.default_rng(5); worst = 0; out = ["own spin | n | states | squared, for v = 0 | by the line"]
    for j in (0, .5, 1, 1.5, 2):
        for n in np.arange((j + .5) % 1, j + .5 + 1e-9):
            for v in 1j * R.uniform(.2, 3, 5):
                X = squared(j, n, v); worst = max(worst, np.abs(X - ((j + .5) ** 2 - n * n + v.imag ** 2) * np.eye(len(X))).max())
            out.append("%s | %s | %d | %.4f | %s" % (("%g" % j), "%g" % n, len(X), round(X[0, 0].real - v.imag ** 2, 6) + 0.0, "%g" % ((j + .5) ** 2 - n * n)))
    return out + ["five tones drawn for each row, every one within 1e-12: %s" % (worst < 1e-12)]


if __name__ == "__main__":
    print("\n".join(lines()))
