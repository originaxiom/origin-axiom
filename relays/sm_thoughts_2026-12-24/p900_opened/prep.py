# the 24 states, the moves on them, and the three integer cocycles: H^1 of the group of the runs that leave the cube unturned
import itertools, json
import numpy as np, sympy as sp
s = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)]; dot = lambda v: sum(x * m for x, m in zip(v, s))
def triple(A):                                                    # v_a . v_c = 0, v_b . v_c = -1/2, v_a . v_b = -cos A
    va, vc = np.array([1., 0, 0]), np.array([0, 1., 0]); x, y = -np.cos(A), -.5; return va, np.array([x, y, np.sqrt(1 - x * x - y * y)]), vc
va, vb, vc = triple(np.pi / 4); g = {"a": dot(va), "b": dot(vb), "c": dot(vc)}
def key(u):                                                       # up to a scalar of modulus 1
    i = np.argmax(abs(u.ravel()) > .3); return tuple(np.round(u.ravel() / (u.ravel()[i] / abs(u.ravel()[i])), 5) + 0.)
st = [np.eye(2, dtype=complex)]; ix = {key(st[0]): 0}
for u in st:
    for r in "abc":
        w = u @ g[r]
        if key(w) not in ix: ix[key(w)] = len(st); st.append(w)
assert len(st) == 24; to = {r: [ix[key(u @ g[r])] for u in st] for r in "abc"}
var = {(i, r): n for n, (i, r) in enumerate(itertools.product(range(24), "abc"))}; rows = []
for (i, r), n in var.items():
    row = [0] * 72; row[n] += 1; row[var[(to[r][i], r)]] += 1; rows.append(row)                                      # a reflection twice is nothing
for word in ("acac", "bcbcbc"):
    for i in range(24):
        row = [0] * 72; j = i
        for r in word: row[var[(j, r)]] += 1; j = to[r][j]
        assert j == i; rows.append(row)
tree, seen, todo = [], {0}, [0]
while todo:
    i = todo.pop()
    for r in "abc":
        if to[r][i] not in seen: seen.add(to[r][i]); todo.append(to[r][i]); row = [0] * 72; row[var[(i, r)]] = 1; rows.append(row)     # gauge: 0 on a tree
N = sp.Matrix(rows).nullspace(); assert len(N) == 3; B = sp.Matrix.hstack(*N).T; B = B * sp.ilcm(*[x.q for x in B])
def val(word, i, C):                                             # the cocycle along a word from state i
    out = [0] * C.rows; j = i
    for r in word: out = [o + C[k, var[(j, r)]] for k, o in enumerate(out)]; j = to[r][j]
    return out, j
# in the tree's gauge the value on an edge is the value of the closed loop through it, so the columns of B span the values of all closed loops
from sympy.matrices.normalforms import hermite_normal_form
H = hermite_normal_form(sp.Matrix(B)); assert H.shape == (3, 3); C = H.inv() * B; assert all(x.q == 1 for x in C)      # now every closed loop has integer values, and they span Z^3
L4 = [tuple(int(x) for x in val("ba" * 4, i, C)[0]) for i in range(24)]; print("values of L^4 at the 24 states:", sorted(set(L4)))
odd = sorted({tuple(int(x) for x in val(w, 0, C)[0]) for w in itertools.product("abc", repeat=9) if val(w, 0, C)[1] == 0 and any(val(w, 0, C)[0])})[:8]
if __name__ == "__main__": print("some odd closed runs (nine reflections):", odd)
json.dump(dict(to=to, C=[[int(C[k, n]) for n in range(72)] for k in range(3)]), open("cocycle.json", "w"))
with open("tables.h", "w") as f:
    step = lambda word, i: val(word, i, C)
    f.write("static const int NL[24]={%s};\n" % ",".join(str(step("ba", i)[1]) for i in range(24))); f.write("static const int NP[24]={%s};\n" % ",".join(str(to["c"][i]) for i in range(24)))
    for nm, w in (("ZL", "ba"), ("ZP", "c"), ("Z4", "ba" * 4)): f.write("static const int %s[24][3]={%s};\n" % (nm, ",".join("{%s}" % ",".join(str(int(x)) for x in step(w, i)[0]) for i in range(24))))
