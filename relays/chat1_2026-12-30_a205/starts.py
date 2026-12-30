"""A205, T4 to T6. Einstein's law for the closed room, empty and with matter alike everywhere (dust, light), from random
beginnings forward to the greatest size; and the share of starts from which nothing is made, turn by turn, backward."""
import numpy as np
from scipy.integrate import solve_ivp
rng = np.random.default_rng(1230)
# logs y of the lengths, d tau = dt/(abc); matter with p = g rho, rho = r0 exp(-(1+g) sum y); 8 pi G = 1
def rhs(T, y, r0, g):
    X = np.exp(2*y[:3]); V = np.exp(y[:3].sum()); s = (1-g)/2*r0*V**(1-g)
    return np.concatenate([y[3:], [((X[1]-X[2])**2-X[0]**2)/2+s, ((X[2]-X[0])**2-X[1]**2)/2+s, ((X[0]-X[1])**2-X[2]**2)/2+s]])
def con(y, r0, g):
    X = np.exp(2*y[:3]); V = np.exp(y[:3].sum()); p = y[3:]
    return p[0]*p[1]+p[1]*p[2]+p[2]*p[0]-(X@X-2*(X[0]*X[1]+X[1]*X[2]+X[2]*X[0]))/4-r0*V**(1-g)
def go(r0, g):
    for _ in range(50):
        y = np.concatenate([-np.sort(rng.uniform(2, 9, 3)), rng.normal(0, 1, 3)]); y[:3] = rng.permutation(y[:3])
        q = y[3]+y[4]
        if abs(q) < .2: continue
        y[5] = 0; y[5] = -con(y, r0, g)/q
        if y[3:].sum() > 0: break
    ev = lambda T, z, *k: z[3:].sum()
    ev.terminal = True; ev.direction = -1
    s = solve_ivp(rhs, (0, 1e5), y, args=(r0, g), method='DOP853', rtol=1e-10, atol=1e-10, events=ev)
    if s.status != 1: return None
    z = s.y[:, -1]; L = np.sort(np.exp(z[:3]-z[:3].max()))[::-1]
    return y, z, L, abs(con(z, r0, g))
def tri(y): L = np.sort(np.exp((y-y.max())/2))[::-1]; return L[0] <= L[1]+L[2]
for name, r0, g in (('empty', 0., 0.), ('dust', 1., 0.), ('light', 1., 1/3), ('dust, much', 100., 0.)):
    n = ok = okr = st = 0; big = 0
    for _ in range(300):
        r = go(r0, g)
        if r is None: continue
        y, z, L, e = r; n += 1; okr += L[0] <= L[1]+L[2]+1e-6; ok += tri(z[:3]); st += not tri(y[:3]); big = max(big, e)
    print(f'T4 {name:11s} runs that reached a greatest size {n}; there a <= b+c {okr}; sqrt rule {ok}; starts outside the sqrt rule {st}; law kept to {big:.0e}')
# T6 backward, empty room: how long sqrt(a) <= sqrt(b)+sqrt(c), between one turn and the next
def share(u, turns):
    den = 1+u+u*u; s = np.array([u/den, -(1+u)/den, -u*(1+u)/den]); pos = np.array([-1., -2., -3.]); T = 0; out = []; prev = None
    for k in range(turns):
        i = int(np.argmax(s)); dt = -pos[i]/s[i]; seg = 0.
        # sharp turns: within the straight stretch the longest changes at most once; half breadth in log a - log b is 2 sqrt(c/b)
        o = np.argsort(-pos); 
        if o[0] != i:
            j = o[0]; tt = (pos[j]-pos[i])/(s[i]-s[j]); at = pos+s*tt; r = 3-i-j
            seg = 2*2*np.exp((at[r]-at[i])/2)/(s[i]-s[j])
        pos = pos+s*dt; out.append((seg/dt, dt)); si = s[i]; s = s+2*si; s[i] = -si
    return out
for nm, u in (('golden', (1+5**.5)/2), ('two and two', 1+2**.5), ('a random one', 1.7320508+.317)):
    print('T6', nm, 'share of starts with nothing made, stretch by stretch:', ' '.join(f'{x[0]:.0e}' for x in share(u, 7)))
