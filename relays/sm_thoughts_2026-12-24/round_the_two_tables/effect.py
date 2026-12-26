"""what the going round does to the sentence: the rho that masses and shares name, off by how many times a strength over 4 pi. The law's numbers are drawn at random"""
import sys, pickle, numpy as np
from how_sharp import named
def finite(z, use):
    """tables d and e without the logarithm at the two points: fitted over the cuts, the slope known"""
    ts = np.array(z["ts"]); k = [i for i, t in enumerate(ts) if t in use] if use else range(len(ts)); td, cd, _ = z["out"]["d"]; te, ce, _ = z["out"]["e"]; return td, te, cd, ce, ts
def shift(td, te, dd, de, wide, K=4000, X=1e-4, seed=1, differences=False):
    """dd, de: corrections to the two tables. Returns the named rho's log over X"""
    rng = np.random.default_rng(seed); y = lambda: 10 ** rng.uniform(-wide, 0, K) * np.exp(2j * np.pi * rng.uniform(size=K)); y1, y2, y3, y4 = y(), y(), y(), y(); y1e = y() if differences else y1; Md, Me = np.zeros((K, 3, 3), complex), np.zeros((K, 3, 3), complex); a, b = td + X * dd, te + X * de
    Md[:, 0, 0] = y1 * a[0, 0]; Md[:, 0, 1:] = y2[:, None] * a[1:, 0]; Md[:, 1:, 0] = y3[:, None] * a[0, 1:]; Md[:, 1:, 1:] = y4[:, None, None] * a[1:, 1:].T; Me[:, 0, 0] = y1e * b[0, 0]; Me[:, 0, 1:] = y3[:, None] * b[0, 1:]; Me[:, 1:, 0] = y2[:, None] * b[1:, 0]; Me[:, 1:, 1:] = y4[:, None, None] * b[1:, 1:]
    U, x, _ = np.linalg.svd(Md); l = np.linalg.svd(Me, compute_uv=False); r = named(x[:, ::-1] ** 2, np.abs(U[:, 0, ::-1]) ** 2, l[:, ::-1] ** 2); v = np.log(np.where(np.isfinite(r), r, 1e300)); i = np.argmin(np.abs(v), 1); return v[np.arange(K), i] / X
