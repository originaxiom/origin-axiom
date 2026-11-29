"""sm2 (fam1-v1-unset-05): recomputation of Q0117 from the card's definitions alone (numpy and the standard library).
Run: python3 relays/claims/banking/code/sm2_Q0117_weil.py [--control]
Every identity is checked in double precision to 1e-9 (the card's 1e-38 is its own mpmath precision, not a claim of mine);
the decisive lines print counts and booleans only. Control: L = diag(zeta^(r j^2)) (inv2 dropped), so C is no longer the
card's order-3 operator."""
import sys, math, cmath
import numpy as np
CTRL = '--control' in sys.argv
TOL = 1e-9
ok = {}
def jacobi(a, n):
    a %= n; t = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): t = -t
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: t = -t
        a %= n
    return t if n == 1 else 0
def leg3(r): return {0: 0, 1: 1, 2: -1}[r % 3]
def G(N, a):
    b = np.arange(N); return np.exp(2j * np.pi * ((a * b * b) % N) / N).sum()
w = cmath.exp(2j * cmath.pi / 3)
def weil(N, r):
    inv2 = (N + 1) // 2; j = np.arange(N); z = lambda e: np.exp(2j * np.pi * (e % N) / N)
    Lm = np.diag(z((r * j * j) if CTRL else (r * inv2 * j * j)))
    Gr = G(N, -r * inv2)
    S = z(r * np.outer(j, j)) / Gr
    C = S.conj().T @ Lm.conj().T
    P = np.zeros((N, N)); P[(-j) % N, j] = 1
    return Lm, S, C, P, Gr
def projs(C):
    E = np.eye(len(C)); return {q: (E + w ** (-q) * C + w ** q * C.conj().T) / 3 for q in (1, 2)}
pairs = [(N, r) for N in range(3, 50, 2) for r in range(1, N) if math.gcd(r, N) == 1]
fails = {k: [] for k in ('C^3', 'trC', 'index', 'flip', 'G_r^2/N', 'S^2', 'split')}
for N, r in pairs:
    Lm, S, C, P, Gr = weil(N, r); E = np.eye(N)
    if not np.allclose(C @ C @ C, E, atol=TOL): fails['C^3'].append((N, r))
    want = 1j * math.sqrt(3) * leg3(r) if N % 3 == 0 else jacobi(-3, N)   # the card: (-3/N), real, for 3 not dividing N
    if abs(np.trace(C) - want) > TOL: fails['trC'].append((N, r))
    Pi = projs(C); d = {q: np.trace(Pi[q]).real for q in (1, 2)}
    if abs((d[1] - d[2]) - (2 * leg3(r) if N % 3 == 0 else 0)) > TOL: fails['index'].append((N, r))
    if abs(np.trace(P @ C) - 1) > TOL: fails['flip'].append((N, r))
    m1 = 1 if N % 4 == 1 else -1
    if abs(Gr * Gr / N - m1) > TOL: fails['G_r^2/N'].append((N, r))
    if not np.allclose(S @ S, m1 * P, atol=TOL): fails['S^2'].append((N, r))
    half = [(np.trace(Pi[1] @ (E + s * P) / 2) - np.trace(Pi[2] @ (E + s * P) / 2)).real for s in (1, -1)]
    if not (abs(half[0] - (d[1] - d[2]) / 2) < TOL and abs(half[1] - (d[1] - d[2]) / 2) < TOL): fails['split'].append((N, r))
print('DECISIVE: %d coprime (N, r), N odd from 3 to 49; failures of C^3 = I, tr C = i sqrt3 (r/3) (3 | N) or (-3/N) (3 not dividing N), d_1 - d_2 = 2 (r/3) or 0, tr(P_flip C) = 1, G_r^2/N = (-1/N), S_inv^2 = (-1/N) P_flip, index split half and half: %s'
      % (len(pairs), {k: len(v) for k, v in fails.items()}))
ok['all-N laws'] = len(pairs) == 510 and not any(fails.values())
# Gauss-sum lemmas
per = [(N, r) for N, r in pairs if N % 3 == 0 and abs(G(N, 3 * (-r * ((N + 1) // 2))) - 3 * G(N // 3, -r * ((N + 1) // 2))) > 1e-8]
rec = [(t, u) for t in (2, 3, 4) for u in range(1, 3 ** t) if u % 3 and abs(G(3 ** t, u) - 3 * G(3 ** (t - 2), u)) > 1e-8]
g3 = [u for u in (1, 2) if abs(G(3, u) - 1j * math.sqrt(3) * leg3(u)) > TOL]
qr = [m for m in range(1, 100, 2) if m % 3 and jacobi(-3, m) * leg3(m) != 1]
print('DECISIVE: G_{N,3a} = 3 G_{N/3,a} failures over the %d pairs with 3 | N: %d; G_{3^t,u} = 3 G_{3^(t-2),u} (t = 2, 3, 4) failures: %d; G_{3,u} = i sqrt3 (u/3) failures: %d; (-3/m)(m/3) = 1 failures for odd m <= 99 prime to 3: %d'
      % (sum(1 for N, r in pairs if N % 3 == 0), len(per), len(rec), len(g3), len(qr)))
ok['lemmas'] = not (per or rec or g3 or qr)
# mirror and iso-spectrality, odd N from 3 to 35
def spectra(N, r):
    Lm, S, C, P, Gr = weil(N, r)
    Wp = sum(np.linalg.matrix_power(C, k) @ Lm @ np.linalg.matrix_power(C.conj().T, k) for k in range(3))
    W6 = Wp + Wp.conj().T; Pi = projs(C); out = []
    for q in (1, 2):
        e, v = np.linalg.eigh(Pi[q]); Q = v[:, e > 0.5]
        out.append(np.sort(np.linalg.eigvalsh(Q.conj().T @ W6 @ Q)))
    return out, (Lm, S, C, W6, Pi, Gr)
iso_r1, iso_all, mirror_bad = [], [], []
for N in range(3, 36, 2):
    sq = [a for a in range(1, N) if (a * a + 1) % N == 0]
    isos = []
    for r in [r for r in range(1, N) if math.gcd(r, N) == 1]:
        (s1, s2), (Lm, S, C, W6, Pi, Gr) = spectra(N, r)
        isos.append(len(s1) == len(s2) and np.allclose(s1, s2, atol=1e-8))
        if sq:
            a = sq[0]; U = np.zeros((N, N)); U[(a * np.arange(N)) % N, np.arange(N)] = 1
            mir = lambda X: U @ X.conj() @ U.T
            good = (abs(Gr.imag) < TOL and all(np.allclose(mir(X), X, atol=1e-8) for X in (Lm, S, C, W6))
                    and np.allclose(mir(Pi[1]), Pi[2], atol=1e-8))
            if not good: mirror_bad.append((N, r))
    if isos[0]: iso_r1.append(N)
    if all(isos): iso_all.append(N)
print('DECISIVE: odd N from 3 to 35: W_hat_6 iso-spectral on the two charged sectors at r = 1: %s; at every r: %s; N with a^2 = -1 mod N: %s; mirror M_a = U_a K failing to commute with L, S_inv, C, W_hat_6, to swap Pi_1 and Pi_2 or to find G_r real: %s'
      % (iso_r1, iso_all, [N for N in range(3, 36, 2) if any((a * a + 1) % N == 0 for a in range(1, N))], mirror_bad))
ok['mirror'] = iso_r1 == [5, 13, 17, 25, 29] and iso_all == iso_r1 and not mirror_bad
# CRT at N = 15
L3, S3, C3, _, _ = weil(3, 2); L5, S5, C5, _, _ = weil(5, 2); L15, S15, C15, _, _ = weil(15, 1); L4, S4, C4, _, _ = weil(15, 4)
Pc = np.zeros((15, 15))
for x in range(3):
    for y in range(5):
        jj = next(j for j in range(15) if j % 3 == x and j % 5 == y); Pc[jj, 5 * x + y] = 1
crt = [np.allclose(Pc @ np.kron(A, B) @ Pc.T, Cm, atol=1e-9) for A, B, Cm in ((L3, L5, L15), (S3, S5, S15), (C3, C5, C15))]
U2 = np.zeros((15, 15)); U2[(2 * np.arange(15)) % 15, np.arange(15)] = 1
sc = [np.allclose(U2 @ X1 @ U2.T, X4, atol=1e-9) for X1, X4 in ((L15, L4), (S15, S4), (C15, C4))]
sc_inv = [np.allclose(U2.T @ X1 @ U2, X4, atol=1e-9) for X1, X4 in ((L15, L4), (S15, S4), (C15, C4))]
print('DECISIVE: N = 15: P_crt (rho_{3,2} (x) rho_{5,2}) P_crt^T = rho_{15,1} on L, S_inv, C: %s; U_2 rho_{15,1} U_2^T = rho_{15,4} on L, S_inv, C: %s (with U_2^T ... U_2: %s)'
      % (crt, sc, sc_inv))
ok['CRT'] = all(crt) and (all(sc) or all(sc_inv))
print('NOT COMPUTED: the "min split chiral moment 6", which the card does not define')
print('RESULT:', ', '.join('%s %s' % (k, 'holds' if v else 'fails') for k, v in ok.items()))
sys.exit(0 if all(ok.values()) else 1)
