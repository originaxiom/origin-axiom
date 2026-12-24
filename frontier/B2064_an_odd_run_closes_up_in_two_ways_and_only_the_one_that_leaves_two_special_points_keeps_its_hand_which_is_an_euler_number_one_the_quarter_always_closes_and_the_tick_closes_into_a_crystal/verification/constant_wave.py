"""The wave on the tick's closed space, by hand (main, 2026-12-24; exact; no data). In flat space a field with D psi = 0 on a closed space is constant, so the waves are the constant vectors of S x E that every element keeps.
S, the spin of the crystal (Pin+: a reflection squares to +1, so turning everything over is i or -i): A -> i, B -> j, T -> (+-i) U. E, the common point's doublet carrying the moves exactly (B2063): A -> i, B -> j, T -> i U. The same matrices."""
import importlib.util, pathlib
import numpy as np
H = pathlib.Path(__file__).resolve().parent
def load():
    f = sorted(H.parents[1].glob("B2053_*/verification/common_point.py")) + sorted(pathlib.Path("/Users/dri/origin-axiom/frontier").glob("B2053_*/verification/common_point.py"))
    s = importlib.util.spec_from_file_location("b2053_common_point", f[0]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
cp = load(); qi, qj, I = cp.qi, cp.qj, np.eye(2); U = cp.lift("LP"); chi = {'none': (1, 1), 'of a': (-1, 1), 'of b': (1, -1), 'of both': (-1, -1)}
def kept(ms):                                                        # the common fixed vectors
    M = np.vstack([m - np.eye(len(m)) for m in ms]); _, s, v = np.linalg.svd(M); return v[np.sum(s > 1e-9):].conj()
assert np.allclose(np.linalg.matrix_power(1j * U, 6), -np.eye(2)); print('T six times: -1 on the spin and -1 on the state, +1 on both together: the axis of order three closes')
for sign in (1, -1):
    A, B, T = np.kron(qi, qi), np.kron(qj, qj), np.kron(sign * 1j * U, 1j * U); f = kept([A, B]); v = f[0]; t = np.vdot(v, T @ v)
    assert np.allclose(T @ A @ np.linalg.inv(T), B @ A) and np.allclose(T @ B @ np.linalg.inv(T), A); print('spin lift %+d: constants kept by A and B: %d, the vector %s; T on it: %+d' % (sign, len(f), np.round(v / v[1], 6).real.tolist(), round(t.real)))
print('so of the two hands in four dimensions, on which T acts with opposite signs, one keeps the constant and the other has nothing: one wave, one hand')
fs = {}
for n, (x, y) in chi.items(): fs[n] = kept([np.kron(qi, x * qi), np.kron(qj, y * qj)]); assert len(fs[n]) == 1
print('with a parity on the state too: one constant for each of the four; as 2 x 2 matrices they are the identity (a number) and the three units (the three directions)')
P = [np.kron(I, m) for m in (I,)]; EPS = np.array([[0, 1], [-1, 0]]); v = kept([np.kron(qi, qi), np.kron(qj, qj)])[0]; pair = v @ np.kron(EPS, EPS) @ v; print('the constant wave paired with itself by a field that is the same everywhere: %.6f of its own square' % abs(pair / np.vdot(v, v)))
