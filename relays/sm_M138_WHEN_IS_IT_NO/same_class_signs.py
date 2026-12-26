"""the two signs with which i and j come back after a run (shared by same_class.py and unturned.py)"""
def q(a, b): w, x, y, z = a; p, i, j, k = b; return (w * p - x * i - y * j - z * k, w * i + x * p + y * k - z * j, w * j - x * k + y * p + z * i, w * k + x * j - y * i + z * p)
def signs(r):
    I, J = (0, 1, 0, 0), (0, 0, 1, 0); a, b = I, J
    for m in r: a, b = (a, q(b, a)) if m == "L" else (q(b, a), a)
    return tuple(1 if v == w else -1 for v, w in ((a, I), (b, J)))
