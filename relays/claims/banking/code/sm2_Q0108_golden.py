"""sm2 (fam1-v1-unset-05): recomputation of Q0108 from the card's definitions alone (numpy, scipy, standard library).
Run: python3 relays/claims/banking/code/sm2_Q0108_golden.py [--control]
The golden chain is built here from the card's rule in momentum sectors; nothing of the producer's or of main's code is used.
Control: H_c = +sum P_i (the other sign of the coupling) for G2, A1 and A3, and the last momentum sector dropped for G1."""
import sys, math
import numpy as np
import scipy.sparse as sps
import scipy.sparse.linalg as spl
CTRL = '--control' in sys.argv
phi = (1 + math.sqrt(5)) / 2
SGN = 1.0 if CTRL else -1.0          # H = SGN * sum_i P_i
ok = {}

def basis(N):
    """all cyclic labellings (bit i = l_i, 1 = tau) with no two cyclically adjacent 0s, sorted"""
    s = np.array([0, 1], dtype=np.int64); last = s.copy(); first = s.copy()
    for i in range(1, N):
        a = s | (1 << i)
        keep = last == 1
        b = s[keep]
        s = np.concatenate([a, b]); first = np.concatenate([first, first[keep]])
        last = np.concatenate([np.ones(len(a), dtype=np.int64), np.zeros(len(b), dtype=np.int64)])
    good = ~((first == 0) & (last == 0))
    return np.sort(s[good])

def rot(s, N, d):
    mask = (1 << N) - 1
    return ((s << d) | (s >> (N - d))) & mask if d else s

def rep_of(s, N):
    best = s.copy(); shift = np.zeros(len(s), dtype=np.int64)
    for d in range(1, N):
        t = rot(s, N, d); m = t < best
        best[m] = t[m]; shift[m] = d
    return best, shift          # rot(best, N, ?) ... s = rot(best, N, (N - shift) % N)

def period(r, N):
    p = np.full(len(r), N, dtype=np.int64)
    for d in range(N - 1, 0, -1):
        if N % d == 0:
            p[rot(r, N, d) == r] = d
    return p

a2, a32, a1 = phi ** -2, phi ** -1.5, phi ** -1
def applyP(st, am, i, N):
    """P_i on (states, amplitudes), the card's rule"""
    bl = (st >> ((i - 1) % N)) & 1; br = (st >> ((i + 1) % N)) & 1; c = (st >> i) & 1
    out_s, out_a = [], []
    m = (bl == 0) & (br == 0)
    out_s.append(st[m]); out_a.append(am[m])
    m = (bl == 1) & (br == 1)
    s0 = st[m] & ~(1 << i); s1 = st[m] | (1 << i); cm = c[m]; am_ = am[m]
    out_s += [s0, s1]
    out_a += [am_ * np.where(cm == 0, a2, a32), am_ * np.where(cm == 0, a32, a1)]
    return np.concatenate(out_s), np.concatenate(out_a)

def op_on(reps, N, which):
    """O|r> for the translation-invariant O: rows (input rep index), out states, amps"""
    idx = np.arange(len(reps)); allr, alls, alla = [], [], []
    for i in range(N):
        if which == 'H':
            terms = [[i]]; coef = SGN
        elif which == 'VY':
            terms = [[i + 1, i], [i, i + 1]]; coef = 1.0     # P_i P_{i+1}: P_{i+1} first, then P_i
        for t in terms:
            st = reps.copy(); am = np.ones(len(reps)); src = idx.copy()
            for site in t:
                n0 = len(st)
                st2, am2 = applyP(st, am, site % N, N)
                # track the source index through applyP
                bl = (st >> ((site - 1) % N)) & 1; br = (st >> ((site + 1) % N)) & 1
                m0 = (bl == 0) & (br == 0); m1 = (bl == 1) & (br == 1)
                src = np.concatenate([src[m0], src[m1], src[m1]]); st, am = st2, am2
            allr.append(src); alls.append(st); alla.append(coef * am)
    return np.concatenate(allr), np.concatenate(alls), np.concatenate(alla)

def sector(N, m, which=('H',), states=None):
    """the operators in the momentum sector k = 2 pi m / N"""
    st = basis(N) if states is None else states
    r, _ = rep_of(st, N); reps = np.unique(r); p = period(reps, N)
    keep = (m * p) % N == 0; reps, p = reps[keep], p[keep]
    k = 2 * np.pi * m / N
    mats = []
    for w in which:
        src, out, amp = op_on(reps, N, w)
        ro, sh = rep_of(out, N)
        j = np.searchsorted(reps, ro); j = np.clip(j, 0, len(reps) - 1); good = reps[j] == ro
        src, j, amp, sh = src[good], j[good], amp[good], sh[good]
        # out = rot(ro, N, (N - sh) % N): a shift by -sh of the rep
        val = amp * np.exp(-1j * k * sh) * np.sqrt(p[src] / p[j])
        A = sps.csr_matrix((val, (j, src)), shape=(len(reps), len(reps)))
        if m == 0 or 2 * m == N: A = A.real.tocsr()
        mats.append(A)
    return reps, p, mats

# ---------- G1: the sectors make the full spectrum at N = 10 and 12 ----------
g1 = {}
for N in (10, 12):
    st = basis(N); n = len(st)
    src, out, amp = op_on(st, N, 'H')
    j = np.searchsorted(st, out)
    Hf = sps.csr_matrix((amp, (j, src)), shape=(n, n)).toarray()
    full = np.sort(np.linalg.eigvalsh(Hf))
    parts = []
    for m in range(N - (1 if CTRL else 0)):
        _, _, (A,) = sector(N, m)
        A = A.toarray(); assert np.allclose(A, A.conj().T)
        parts.append(np.linalg.eigvalsh(A))
    parts = np.sort(np.concatenate(parts))
    g1[N] = (n, len(parts), len(parts) == n and np.allclose(parts, full, atol=1e-10))
print('DECISIVE: G1 (states, states over the momentum sectors, same spectrum): N = 10: %s, N = 12: %s' % (g1[10], g1[12]))
ok['G1'] = all(v[2] for v in g1.values())

def low(A, nev):
    if A.shape[0] <= 600:
        e, v = np.linalg.eigh(A.toarray()); return e[:nev], v[:, :nev]
    e, v = spl.eigsh(A, k=nev, which='SA', tol=1e-13, ncv=max(4 * nev, 40))
    o = np.argsort(e); return e[o], v[:, o]

# ---------- G2 at N = 30, and A1 over N = 12, 14, ..., 30 ----------
amp1 = {}; g2 = None; info2 = {}
for N in range(12, 31, 2):
    reps, p, (H0,) = sector(N, 0)
    e, v = low(H0, 4)
    nzero = np.array([N - bin(int(x)).count('1') for x in reps], dtype=float)     # V_mu is diagonal: the identity labels
    amp1[N] = abs(v[:, 1] @ (nzero * v[:, 0]))
    info2[N] = abs(v[:, 2] @ (nzero * v[:, 0]))
    if N == 30:
        _, _, (Hp,) = sector(N, N // 2)
        ep, _ = low(Hp, 2)
        g2 = ((e[2] - e[0]) / (e[1] - e[0]), (ep[0] - e[0]) / (e[1] - e[0]), len(reps), Hp.shape[0])
print('DECISIVE: G2 at N = 30 (k = 0 sector %d states, k = pi %d): (E_2 - E_0)/(E_1 - E_0) = %.6f, (E_pi,0 - E_0)/(E_1 - E_0) = %.6f'
      % (g2[2], g2[3], g2[0], g2[1]))
ok['G2'] = abs(g2[0] - 6) < 0.3 and abs(g2[1] - 3 / 8) < 0.03
def fit(dct):
    Ns = np.array(sorted(dct), dtype=float); y = np.log([dct[int(n)] for n in Ns])
    Amat = np.stack([np.ones_like(Ns), np.log(Ns), 1 / Ns, 1 / Ns ** 2], axis=1)
    c = np.linalg.lstsq(Amat, y, rcond=None)[0]
    return (1 - c[1]) / 2
h1 = fit(amp1)
print('DECISIVE: A1 h from |<1|V_mu|0>| on N = 12..30 (fit b + s ln N + c/N + d/N^2, h = (1 - s)/2): %.5f (|h - 1/10| = %.5f)' % (h1, abs(h1 - 0.1)))
print('   per size |<1|V_mu|0>|: %s' % {n: '%.8f' % a for n, a in amp1.items()})
ok['A1'] = abs(h1 - 0.1) < 0.01
h2 = fit(info2)
print('   information: h from |<2|V_mu|0>| by the same fit: %.5f (3/5 = 0.6)' % h2)

# ---------- A3: V_Y on levels 1..7, N = 12..22 ----------
a3 = {}; a3ok = True
for N in range(12, 23, 2):
    reps, p, (H0, VY) = sector(N, 0, which=('H', 'VY'))
    e, v = low(H0, 8)
    c = np.abs(v.T @ (VY @ v[:, 0]))
    a3[N] = ('below 1e-10' if max(c[1], c[2]) < 1e-10 else '%.3g' % max(c[1], c[2]), '%.3g' % max(c[3:8]))
    a3ok &= max(c[1], c[2]) < 1e-10 and max(c[3:8]) > 1e-6
print('DECISIVE: A3 (largest |<n|V_Y|0>| on n = 1, 2; largest on n = 3..7): %s' % a3)
ok['A3'] = bool(a3ok)
print('RESULT:', ', '.join('%s %s' % (k, 'holds' if v else 'fails') for k, v in ok.items()))
sys.exit(0 if all(ok.values()) else 1)
