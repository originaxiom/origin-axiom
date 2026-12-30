"""A207: point (5) of remake.py again. There e was put between two different words as if it stayed e; on two words the table
that arrives is the sum over the places of W_t^T e W'_t. Both ways are printed; the reader had 1.50 and 5.7."""
import numpy as np
L, R = np.array([[1, 1], [0, 1.]]), np.array([[1, 0], [1, 1.]]); e = np.array([[0, 1], [-1, 0.]])
def run(w):
    out = [np.eye(2)]
    for c in w: out.append((L if c == 'L' else R)@out[-1])
    return out
def half(G): u, v = np.linalg.eigh(G); return v@np.diag(u**-.5)@v.T
def rat(a, T, b): s = np.linalg.svd(half(a)@T@half(b))[1]; return s[0]/s[1]
for w, w2 in (('LRLLRLR', 'LRLLRRL'), ('LRLLRLR', 'LRLLRLL')):
    for name, f in (('letters from the left', lambda z: z), ('read the other way', lambda z: z[::-1])):
        A, B = run(f(w)), run(f(w2)); a, b = sum(V.T@V for V in A), sum(V.T@V for V in B)
        g = np.linalg.inv(a)*np.sqrt(np.linalg.det(a))@b/np.sqrt(np.linalg.det(b)); d = np.arccosh(np.trace(g)/2)
        print(w, w2, name, ': e kept', round(rat(a, 8*e, b), 3), ' by the formula', round(np.exp(d), 3), ' the true sum', round(rat(a, sum(x.T@e@y for x, y in zip(A, B)), b), 3))
