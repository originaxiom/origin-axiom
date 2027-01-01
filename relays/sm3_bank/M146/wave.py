#!/usr/bin/env python3
"""M146, second half. The wave equation solved on a history H done twice (+) and on the same with the opposite (-).
   python3 wave.py             H = L P (the figure-eight and its sister), then L L P and L P L P L P
   python3 wave.py --control   the bundle's sign left out of the - side, so that the product is moved; must fail (exit 1)
A zero mode is r times a flat one; in upper half-space with the end at infinity it is a plain sum of decaying exponentials,
and it has to agree with itself under the group at points carried upward. Nothing of the record's code is used."""
import sys
import numpy as np, warnings
warnings.filterwarnings('ignore')
from lifts import act, acts, comm, conjugator, fixed_triple, matrices, COMMON, inv, I2

def frame(p): z, r = p; return np.array([[np.sqrt(r), z / np.sqrt(r)], [0, 1 / np.sqrt(r)]], complex)
def split(g):
    """g = frame(p) k with k in SU(2)."""
    X = g @ g.conj().T; r = 1 / X[1, 1].real; p = (X[0, 1] * r, r)
    return p, inv(frame(p)) @ g
SIG = lambda g: inv(g.conj().T)                       # the turning over at the point (0,1); leaves SU(2) as it is

def setup(word, opp, control=False):
    """holonomy of -HH or HH with the end at infinity, the mirror H itself, and the bundle."""
    w2 = word + word; lr = ''; flip = False
    for c in w2:                                      # write HH in L and R
        if c == 'P': flip = not flip
        else: lr += c.translate(str.maketrans('LR', 'RL')) if flip else c
    for T in fixed_triple(lr):
        pr = matrices(T); l = comm(pr)
        v = np.linalg.svd(l + I2)[2][-1].conj()       # the fixed line of l
        C = np.array([v, [-v[1].conj(), v[0].conj()]]).T; C = C / np.sqrt(np.linalg.det(C) + 0j)
        pr = tuple(inv(C) @ x @ C for x in pr); l = comm(pr)
        c = np.diag([np.sqrt(1 / -l[0, 1] + 0j), 1 / np.sqrt(1 / -l[0, 1] + 0j)]); pr = tuple(c @ x @ inv(c) for x in pr)   # l = -(z -> z+1)
        im = acts(pr, word); s = tuple(SIG(x) for x in pr)
        try: B = conjugator(s, im)                     # B sigma(rho(x)) B^-1 = rho(H x)
        except AssertionError: continue
        U = conjugator(COMMON, acts(COMMON, word))
        if np.trace(B @ SIG(B)).real < 0: B = 1j * B      # of the two ways to lift a mirror the one with T T of trace +2
        for name, W in (('B', B), ('U', U)):               # the sign left over, by a rule: the first entry that is not nought points right, or up
            x = next(x for x in W.ravel() if abs(x) > 1e-6); neg = x.real < -1e-6 or (abs(x.real) <= 1e-6 and x.imag < 0)
            if neg: B, U = (-B, U) if name == 'B' else (B, -U)
        T2 = B @ SIG(B)                                # the mirror done twice, as a spin lift
        E = conjugator(pr, acts(pr, 'h'))              # half a turn along l
        K = I2
        return dict(pr=pr, B=B, U=U, T2=T2, E=E, low=.5, len=4)
    raise ValueError('no curved shape found for ' + word)

def solve(S, opp, t, control, depth=13.0, seed=0):
    pr, B, U, E = S['pr'], S['B'], S['U'], S['E']
    X = np.exp(2j * np.pi * t) * U
    M = S['T2'] @ I2; XM = X @ X
    if opp:                                            # the closing loop of -HH is e T T
        E1 = E * np.sign(np.trace(E).real); M = E1 @ M
        if control: XM = XM * 1j                       # a bundle that the mirror does not keep along with the lift
    lam = 1.0; l = comm(pr)
    m = M[0, 1] / M[1, 1]; s = np.sign((np.trace(M) / 2).real)
    ph, W = np.linalg.eig(XM); W = np.linalg.qr(W)[0] if np.allclose(ph[0], ph[1]) else W
    G = [(pr[0], COMMON[0]), (pr[1], COMMON[1])]; G += [(inv(a), inv(b)) for a, b in G]
    words = list(G); layer = list(G)
    for _ in range(S['len'] - 1):
        layer = [(a @ c, b @ d) for a, b in layer for c, d in G]; words += layer
    cs = np.array([abs(w[0][1, 0]) for w in words]); cmin = cs[cs > 1e-6].min(); top = 1 / cmin
    gens = [w for w, c in zip(words, cs) if 1e-6 < c < 2.2 * cmin]
    low = S['low'] * top; kmax = depth / low
    modes = []
    for j in range(2):                                 # the dual lattice: 1 along l, angle al along m
        al = np.angle(s * ph[j]) / (2 * np.pi)
        for p in range(-40, 41):
            for q in range(-40, 41):
                # k.1 = 2 pi p ; k.m = 2 pi (q + al)
                kx = 2 * np.pi * p; ky = (2 * np.pi * (q + al) - kx * m.real) / m.imag; k = np.hypot(kx, ky)
                if 1e-9 < k < kmax: modes.append((kx, ky, k, j))
    modes = np.array(modes)
    def val(p):
        z, r = p; kx, ky, k = modes[:, 0], modes[:, 1], modes[:, 2]; j = modes[:, 3].astype(int)
        f = r * np.exp(1j * (kx * z.real + ky * z.imag) - k * r + low * k)
        sp = np.array([1j * (kx + 1j * ky) / k, np.ones_like(k)])
        return np.einsum('an,bn,n->abn', sp, W[:, j], f).reshape(4, -1)
    rng = np.random.default_rng(seed)
    rows, size = [], []
    tries = 0
    while len(rows) < modes.shape[0] and tries < 200000:
        tries += 1
        p = (complex(rng.uniform(0, 1) + m.real * rng.uniform(0, 1), 0) + 1j * m.imag * rng.uniform(0, 1), rng.uniform(low, 1.15 * top))
        g, V = gens[rng.integers(len(gens))]; g2 = g @ frame(p); q, k = split(g2)
        if q[1] < low: continue
        a, b = val(p), val(q); rows.append(b - np.kron(k, V) @ a); size.append(b); size.append(a)
    A, N = np.vstack(rows), np.vstack(size) / 2 ** .5
    Q, R = np.linalg.qr(np.vstack([A, N])); u, sv, vh = np.linalg.svd(Q[:len(A)], full_matrices=False); idx = np.argsort(sv)
    c = np.linalg.lstsq(R, vh[-1].conj(), rcond=1e-13)[0]
    # the mirror H itself: (f psi)(g) = X^-1 psi(B sigma(g)), a number +-1 (up to a fixed sign) on a single wave
    num = []
    for _ in range(60):
        p = (complex(rng.uniform(0, 1)) + 1j * m.imag * rng.uniform(0, 1), rng.uniform(low * 1.2, top))
        q, k = split(B @ SIG(frame(p)));
        if q[1] < low: continue
        lhs = np.kron(k.conj().T, inv(X)) @ (val(q) @ c); rhs = val(p) @ c; num.append((np.vdot(rhs, lhs), np.vdot(rhs, rhs)))
    num = np.array(num); hand = num[:, 0].sum() / num[:, 1].sum()
    half = E * np.sign(np.trace(E).real); tn = 0        # the opposite's lift e on the wave: half a turn along l, nothing in the bundle
    for _ in range(10):
        p = (complex(rng.uniform(0, 1)) + 1j * m.imag * rng.uniform(0, 1), rng.uniform(low * 1.2, top))
        q, k = split(half @ frame(p)); x, y = np.kron(inv(k), I2) @ (val(q) @ c), val(p) @ c
        tn += np.vdot(y, x) / np.vdot(y, y) / 10
    return sv[-1], sv[-2], hand, tn

def rule(U, t):
    b = np.arccos(np.clip(np.trace(U).real / 2, -1, 1)) / (2 * np.pi)
    return -(np.sign(np.sin(2 * np.pi * (t + b))) + np.sign(np.sin(2 * np.pi * (t - b)))) / 2

def main(control):
    bad = 0
    for word, n in (('LP', 12), ('LLP', 8), ('LPLPLP', 4))[:1 if control else 3]:
        S = setup(word, False); E = S['E'] * np.sign(np.trace(S['E']).real); B = S['B']
        mv = B @ SIG(E) @ inv(B); M = E @ S['T2']; kept = B @ SIG(M) @ inv(B) @ inv(M)
        l = comm(S['pr']); k = next(k for k in (l, inv(l)) if min(np.linalg.norm(kept - k), np.linalg.norm(kept + k)) < 1e-6)
        sg = 1 if np.linalg.norm(kept - k) < 1e-6 else -1
        print(f'H = {word}: the mirror takes the closing loop of -HH to itself times one turn of l; on the spin lift that comes with the sign {sg:+d}, and on the bundle l is {int(round(comm(COMMON)[0, 0].real)):+d}')
        bad += sg != -1
        print('      t      rule | HH : least angle, next, H and e on the wave | -HH : least angle, next, H and e on the wave')
        for i in range(n):
            t = (i + .5) / n / 1.0; want = rule(S['U'], t); out = []
            for opp in (False, True):
                a, b, h, e = solve(S, opp, t, control); out.append((a, b, h, e))
                has = a < 1e-4; bad += has != (want != 0)
                if want and has: bad += abs(abs(h) - 1) > .05 or abs(e - 1) > .01
            f = lambda o: f'{o[0]:.1e}  {o[1]:.1e}  ' + (f'H {o[2].real:+.3f}  e {o[3].real:+.3f}' if o[0] < 1e-4 else 'no wave            ')
            bad += has and abs(out[0][2] - out[1][2]) > .01
            print(f'   {t:.4f}   {want + 0.:+.0f}   |  {f(out[0])}  |  {f(out[1])}', flush=True)
    print('all as the rule asks' if not bad else f'{bad} place(s) where it is not as the rule asks')
    return 1 if bad else 0
if __name__ == '__main__': sys.exit(main('--control' in sys.argv))
