"""a law with complex numbers, solved as one with real ones, twice as large. With pypardiso where it is there (a second for the finer cut), else with scipy (much slower; the coarse cut only)"""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
try: from pypardiso import PyPardisoSolver
except Exception: PyPardisoSolver = None
class Fast:
    def __init__(s, A):
        A = A.tocsr(); s.n = A.shape[0]
        if PyPardisoSolver is None: s.lu = sla.splu(A.tocsc(), permc_spec="MMD_AT_PLUS_A", options=dict(SymmetricMode=True), diag_pivot_thresh=.01); return
        s.M = sp.bmat([[A.real, -A.imag], [A.imag, A.real]]).tocsr(); s.M.sort_indices(); s.s = PyPardisoSolver(mtype=11); s.s.factorize(s.M)
    def solve(s, b):
        b = np.asarray(b)
        if PyPardisoSolver is None: return s.lu.solve(b.astype(complex))
        x = s.s.solve(s.M, np.asfortranarray(np.concatenate([b.real, b.imag]))); return x[:s.n] + 1j * x[s.n:]
    def free(s):
        if PyPardisoSolver is not None: s.s.free_memory(everything=True)
