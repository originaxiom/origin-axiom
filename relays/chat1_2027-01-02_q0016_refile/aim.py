"""Where to aim: the share of draws with t <= S in the conjugate reading, on seeds of its own. Exploration, nothing decisive."""
import importlib.util, numpy as np
sp = importlib.util.spec_from_file_location("m", __file__.replace("aim.py", "m3_two_readings.py")); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
def draw(rng, n, hl, hh, sl, sh, wl, wh):
    G, P, null = m.tools(rng); unit = lambda x: x/np.linalg.norm(x, axis=1)[:, None]
    wu = unit(G(n, 2)); wd = unit(wu+P(n, wl, wh)[:, None]*G(n, 2)); perp = lambda w: np.stack([-w[:, 1].conj(), w[:, 0].conj()], 1)
    Ms = []
    for w in (wu, wd):
        p = unit(G(n, 2)); Ms.append(p[:, :, None]*w[:, None, :]+rng.uniform(sl, sh, n)[:, None, None]*perp(p)[:, :, None]*perp(w)[:, None, :]*np.exp(2j*np.pi*rng.uniform(size=n))[:, None, None])
    return null(n, hl, hh), *Ms
for par in ((-3, 0, 0, 1, -3, 0), (-3, -1, 0, 1, -3, 0), (-3, 0, .5, 1, -3, 0), (-2, .3, .3, 1, -3, -1), (-3, -.5, .7, 1, -3, -.5), (-3, -.5, 0, .5, -3, -.5), (-3, -1, .9, 1, -3, -1)):
    s = draw(np.random.default_rng(1), 100000, *par); r, F, t, S, a = m.evaluate(*s, False); k = (t <= S) & (S > 0)
    print(par, "share with t <= S", round(float(k.mean()), 4), "; least rho/F there", round(float((r[k]/F[k]).min()), 2) if k.any() else None, "; largest F there", round(float(F[k].max()), 4) if k.any() else None)
