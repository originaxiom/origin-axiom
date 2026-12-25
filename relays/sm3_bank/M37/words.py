"""words, runs and the lift with h(l) = l^-1"""
def red(w):
    o = []
    for x in w:
        if o and o[-1] == -x: o.pop()
        else: o.append(x)
    return tuple(o)
inv = lambda w: tuple(-x for x in reversed(w))
def app(f, w):
    o = []
    for x in w: o += f[x] if x > 0 else inv(f[-x])
    return red(o)
L = {1: (1, 2), 2: (2,)}; LP = {1: (2, 1), 2: (1,)}
comp = lambda f, g: {k: app(f, g[k]) for k in (1, 2)}
l = (1, 2, -1, -2)
def lift(bits):
    f = {1: (1,), 2: (2,)}
    for b in bits: f = comp(f, LP if b else L)
    w = app(f, l); c = []
    while w[0] == -w[-1]: c.append(w[0]); w = w[1:-1]
    g = tuple(c)
    while w != inv(l): g += (w[0],); w = w[1:] + (w[0],)
    h = {k: red(inv(g) + f[k] + g) for k in (1, 2)}
    assert app(h, l) == inv(l)
    return h
PAR = [(1, -1), (-1, 1), (-1, -1)]
TAB = {(1, 2): (1, 3), (2, 3): (1, 1), (3, 1): (1, 2), (2, 1): (-1, 3), (3, 2): (-1, 1), (1, 3): (-1, 2)}
def mul(p, q):
    s = p[0] * q[0]
    if p[1] == 0: return s, q[1]
    if q[1] == 0: return s, p[1]
    if p[1] == q[1]: return -s, 0
    t = TAB[p[1], q[1]]; return s * t[0], t[1]
def rho(w):
    r = (1, 0)
    for x in w: r = mul(r, (1, x) if x > 0 else (-1, -x))
    return r
