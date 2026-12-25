"""B2084, section 3: what a closed hyperbolic history with no axis says of how its three waves of matter with a direction couple.  With w = y + i z for the two bendings, each of mean square one and at
right angles, C(y, z) = the mean of det(y h1 + z h2) = Re(a w^3 + b w^2 w*): |a|, |b| and the angle of a b*^3, up to its sign, are the history's own.  The waves are those of B2080's two_waves.py (sm3's
Theorem 2, main's program).  Floating point.     python3 the_volume_answers.py RUN L[,L] [across along]          (runs in L and F = L P)"""
import pathlib, sys, time
import numpy as np
sys.path.insert(0, str(next(pathlib.Path(__file__).resolve().parents[2].glob('B2080_*'))/'verification'))
from two_waves import Space, points, solve, tensor, up
def answer(sp, L, *grid):
    scale, s, N, nc, shape = solve(sp, L); keep = np.array([l >= 2 for l in range(L + 1) for m in range(-l, l + 1)]); u, q, _ = np.linalg.svd(np.where(keep[:, None], N[:6, :nc].T, 0), full_matrices=False)
    U, dV = points(sp, *grid); H = np.concatenate([tensor(L, scale, u[:, :2], up(U[k:k + 1500])) for k in range(0, len(U), 1500)]); vol = dV.sum(); ev, ew = np.linalg.eigh(np.einsum('n,nija,nijb->ab', dV, H, H)/vol); H = H @ (ew/np.sqrt(ev))
    c = np.array([(dV @ np.linalg.det(H @ np.array([np.cos(t), np.sin(t)])))/vol for t in 2*np.pi*np.arange(8)/8]); f = np.fft.fft(c)/4; a, b = f[3], f[1]          # c(t) = Re(a e^(3 i t) + b e^(i t))
    return dict(a=abs(a), b=abs(b), angle=abs(np.angle(a*np.conj(b)**3))/2/np.pi if min(abs(a), abs(b)) > 1e-4 else None, even=abs(f[0]) + abs(f[2]) + abs(f[4]), vol=vol, low=s[4:8])
if __name__ == '__main__':
    t0 = time.time(); run = sys.argv[1]; sp = Space(run); print('%s: volume %.6f, %d faces, radius %.3f' % (run, sp.V, len(sp.faces), sp.R), flush=True)
    for L in sys.argv[2].split(','):
        r = answer(sp, int(L), *map(int, sys.argv[3:5])); print('  L = %s | |a| %.5f | |b| %.5f | angle %s | volume by the points %.5f, singular values %s' % (L, r['a'], r['b'], '-' if r['angle'] is None else '%.4f of a circle' % r['angle'], r['vol'], ' '.join('%.0e' % v for v in r['low'])), flush=True)
