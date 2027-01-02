"""The search of EXPECT.md. Uses the definitions of m3_scope.py (restated here); descent by scipy's Nelder-Mead."""
import numpy as np, io, contextlib, sys, json
from scipy.optimize import minimize
sys.path.insert(0, __file__.rsplit("/", 2)[0]+"/chat1_2026-11-25_m3")
with contextlib.redirect_stdout(io.StringIO()):
    import m3_scope as M
print("as before:", {k: (v[0], float(v[1])) for k, v in M.res.items()})
def pack(h, A, B):
    z = np.concatenate([h/np.linalg.norm(h), (A/np.linalg.norm(A)).ravel(), (B/np.linalg.norm(B)).ravel()]); return np.concatenate([z.real, z.imag])
def unpack(x): z = x[:11]+1j*x[11:]; return z[:3], z[3:7].reshape(2, 2), z[7:].reshape(2, 2)
def margin(x, same):
    r, F, t, a = M.evaluate(*unpack(x), same); return r-F
M.rng = np.random.default_rng(20261125); keep = {False: [], True: []}
for n in range(M.N):
    s = M.sample(n % 6)
    for same in (False, True):
        r, F, t, a = M.evaluate(*s, same)
        if F > 0.002 and r-F < (0.02 if not same else 0.0): keep[same].append((r-F, pack(*s)))
rng = np.random.default_rng(7); out = {}
for same in (True, False):
    L = sorted(keep[same], key=lambda u: u[0]); start = [x for _, x in L[:200 if not same else 40]]
    M.rng = rng
    if not same:
        while len(start) < 400:
            s = M.sample(len(start) % 6)
            if M.evaluate(*s, same)[1] > 0.002: start.append(pack(*s))
    best = []
    for x in start:
        for _ in range(3): x = minimize(margin, x, args=(same,), method="Nelder-Mead", options=dict(maxiter=6000, maxfev=6000, xatol=1e-10, fatol=1e-12, adaptive=True)).x
        best.append((margin(x, same), x))
    best.sort(key=lambda u: u[0]); name = "(ii)" if same else "(i)"
    print(name, "starts", len(start), "; kept by margin", len(L), "; least margins after descent", [round(float(b[0]), 8) for b in best[:8]], "; below -1e-9:", sum(b[0] < -1e-9 for b in best), flush=True)
    for b in best[:3]: print("   rho, F, t, a:", [round(float(u), 8) for u in M.evaluate(*unpack(b[1]), same)], flush=True)
    out[name] = [list(map(float, b[1])) for b in best[:5]]
json.dump(out, open(__file__.replace("search.py", "search_best.json"), "w"))
