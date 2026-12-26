"""K14: the two small functions of what_stands.py that recount.py uses as well."""
import numpy as np
K = ['a', 'b', '-']; swap = {'L': {'a': '-', '-': 'a', 'b': 'b'}, 'P': {'a': 'b', 'b': 'a', '-': '-'}}      # an add of a, and the exchange of the letters
def on_kinds(run):
    q = {k: k for k in K}
    for m in run: q = {k: swap[m][q[k]] for k in K}
    M = np.zeros((3, 3), dtype=np.int64)
    for k in K: M[K.index(q[k]), K.index(k)] = 1
    return M
def sgn(M): return int(round(np.linalg.det(M)))
