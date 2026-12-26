import sys; sys.path.insert(0, "..")
import numpy as np, one_alone as O
ETA = O.ETA
from scipy.stats import qmc
def even_points(D, m, seed):
    '''points laid evenly in the cell (Sobol), 2^m thrown into the ball about it'''
    q = qmc.Sobol(3, seed=seed).random_base2(m); R = D["radius"]; grid = np.linspace(0, R, 8001); cum = (np.sinh(2 * grid) / 2 - grid) / 2; r = np.interp(q[:, 0] * cum[-1], cum, grid); z = 2 * q[:, 1] - 1; f = 2 * np.pi * q[:, 2]; h = np.sqrt(1 - z * z); X = np.column_stack([np.cosh(r), np.sinh(r) * h * np.cos(f), np.sinh(r) * h * np.sin(f), np.sinh(r) * z]); ok = np.ones(len(X), bool)
    for L, _ in D["elems"]: ok &= X @ ETA @ L[:, 0] >= X[:, 0] - 1e-12
    return 4 * np.pi * cum[-1] * ok.mean(), X[ok]
