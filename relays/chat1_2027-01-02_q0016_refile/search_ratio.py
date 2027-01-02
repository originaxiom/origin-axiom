"""Reading (i) again: the descent goes down on rho / F, with F kept above a bar."""
import numpy as np, importlib.util, time
from scipy.optimize import minimize
sp = importlib.util.spec_from_file_location("m3", __file__.replace("search_ratio.py", "m3_by_example.py")); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
def pack(h, A, B):
    z = np.concatenate([h/np.linalg.norm(h), (A/np.linalg.norm(A)).ravel(), (B/np.linalg.norm(B)).ravel()]); return np.concatenate([z.real, z.imag])
def un(x): z = x[:11]+1j*x[11:]; return z[:3], z[3:7].reshape(2, 2), z[7:].reshape(2, 2)
def goal(x, bar, alike):
    r, F, t, a = M.evaluate(*un(x), alike); return r/F if F > bar else 100+1000*(bar-F)+10*(1-a)
rng = np.random.default_rng(11)
for alike, bars, n in ((False, (0.005, 0.03), 60), (True, (0.03,), 6)):
    for bar in bars:
        t0 = time.time(); out = []; pool = []
        k = 0
        while len(pool) < 5*n:
            s = M.sample(rng, k % 6); k += 1; r, F, t, a = M.evaluate(*s, alike)
            if F > bar: pool.append((r/F, pack(*s)))
        pool.sort(key=lambda u: u[0])
        for _, x in pool[:n//2]+pool[n//2::max(1, (len(pool)-n//2)//(n-n//2))][:n-n//2]:
            for _ in range(2): x = minimize(goal, x, args=(bar, alike), method="Nelder-Mead", options=dict(maxiter=3000, maxfev=3000, adaptive=True)).x
            out.append((goal(x, bar, alike), x))
        out.sort(key=lambda u: u[0]); print("one Higgs alike" if alike else "the conjugate reading", "F above", bar, ":", len(out), "starts; least rho/F", [round(float(o[0]), 5) for o in out[:6]], "; rho, F, t, a", [round(float(u), 5) for u in M.evaluate(*un(out[0][1]), alike)], "; seconds", round(time.time()-t0), flush=True)
