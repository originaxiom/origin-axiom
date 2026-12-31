"""M133: the closed rooms, by M35's solver and then sharpened by Newton's way to fifty digits and more. No census program.
Unknown: the traces of a, b, ab and the turn z -> U conj(z).  Asked: U conj(a) = +- f(a) U, the same for b, and U conj(U) = +- 1."""
import os, sys
import numpy as np
from mpmath import mp, mpf, mpc, matrix, sqrt, lu_solve, qr_solve, norm
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(HERE, os.pardir, "M69"))
from spaces import Run, start, close
from words import L, LP, comp, app, inv, l
mp.dps = 70


def bits_of(rows):
    """a row k: k - 1 adds and one tick"""
    b = ()
    for k in rows:
        b += (0,) * (k - 1) + (1,)
    return b


def run_of(rows):
    f = {1: (1,), 2: (2,)}
    for b in bits_of(rows):
        f = comp(f, LP if b else L)
    assert all(x > 0 for k in f for x in f[k]) and app(f, l) == inv(l)
    return f


def I2(m):
    return matrix([[m[1, 1], -m[0, 1]], [-m[1, 0], m[0, 0]]])


def conj(m):
    return m.apply(lambda z: z.conjugate())


def pair(x, y, z):
    t = (z + sqrt(z * z - 4)) / 2
    C = matrix([[t, 0], [0, 1 / t]])
    s = (y - x / t) / (t - 1 / t)
    pp = x - s
    A = matrix([[pp, pp * s - 1], [1, s]])
    return A, I2(A) * C


def word2(w, M):
    r = mp.eye(2)
    for x in w:
        r = r * (M[x] if x > 0 else I2(M[-x]))
    return r


PAULI = [matrix([[1, 0], [0, 1]]), matrix([[0, 1], [1, 0]]), matrix([[0, mpc(0, -1)], [mpc(0, 1), 0]]), matrix([[1, 0], [0, -1]])]


def real4(m, turn=False):
    """the motion on the four directions, time first; the turn is H -> U conj(H) U*"""
    ms = m.T.apply(lambda z: z.conjugate())
    R = matrix(4, 4)
    for j, p in enumerate(PAULI):
        h = m * (conj(p) if turn else p) * ms
        for i, q in enumerate(PAULI):
            g = q * h
            R[i, j] = ((g[0, 0] + g[1, 1]) / 2).real
    return R


def room(rows, seed=1):
    f = run_of(rows)
    R = Run(bits_of(rows))
    R.n = 1
    for sd in range(seed, seed + 6):
        s = start(R, np.random.default_rng(sd))
        if s is None:
            continue
        cur, w = close(R, s[0], s[1], 2 * np.pi)
        if cur > 2 * np.pi - 1e-9 and abs(R.vol(w)) > 0.05:
            break
    else:
        return None
    eps, vol = s[1], abs(R.vol(w))
    M, _ = R.mats(w)
    U, _ = R.U(w, eps)
    # the solver's word for the run may be another by a frame; take U for our own word
    Mm = {k: matrix(M[k].tolist()) for k in M}
    rowsm = []
    for k in (1, 2):
        H = np.array(word2(f[k], Mm).apply(complex).tolist(), dtype=complex) * eps[k - 1]
        rowsm.append(np.kron(np.eye(2), M[k].conj().T) - np.kron(H, np.eye(2)))
    u = np.linalg.svd(np.vstack(rowsm))[2][-1].conj().reshape(2, 2)
    u = u / np.sqrt(np.linalg.det(u) + 0j)
    sg = round(float((u @ u.conj())[0, 0].real))
    v = [mpf(float(x)) for x in w] + [mpf(float(x)) for z in u.flatten() for x in (z.real, z.imag)]

    def split(v):
        A, B = pair(*[mpc(v[i], v[i + 3]) for i in range(3)])
        U = matrix([[mpc(v[6], v[7]), mpc(v[8], v[9])], [mpc(v[10], v[11]), mpc(v[12], v[13])]])
        return {1: A, 2: B}, U

    def F(v):
        M, U = split(v)
        out = []
        for k in (1, 2):
            E = U * conj(M[k]) - eps[k - 1] * word2(f[k], M) * U
            out += [E[i, j] for i in (0, 1) for j in (0, 1)]
        E = U * conj(U) - sg * mp.eye(2)
        out += [E[i, j] for i in (0, 1) for j in (0, 1)]
        return matrix([x for z in out for x in (z.real, z.imag)])
    d = mpf(10) ** -30
    J = None
    for it in range(12):
        F0 = F(v)
        miss = norm(F0, mp.inf)
        if miss < mpf(10) ** -58:
            break
        if it < 6:
            J = matrix(len(F0), 14)
            for c in range(14):
                vv = list(v)
                vv[c] += d
                D = (F(vv) - F0) / d
                for r in range(len(F0)):
                    J[r, c] = D[r]
            # the size of U is free by a phase at most: hold the step short by a small weight
            JJ = J.T * J + mpf(10) ** -40 * mp.eye(14)
        st = lu_solve(JJ, J.T * F0)
        v = [v[i] - st[i] for i in range(14)]
    M, U = split(v)
    return dict(rows=rows, f=f, A=real4(M[1]), B=real4(M[2]), T=real4(U, True), vol=vol, miss=miss)


if __name__ == "__main__":
    import time
    for rows in ((1, 1, 1, 1, 1), (1, 1, 1, 2, 1)):
        t0 = time.time()
        r = room(rows)
        print(rows, None if r is None else (r["vol"], mp.nstr(r["miss"], 3), [mp.nstr(r["T"][i, i], 5) for i in range(4)]), round(time.time() - t0, 1), "s")
