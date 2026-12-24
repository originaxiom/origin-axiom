"""Every closed run with an odd number of swaps, as motions of ordinary flat space (main, 2026-12-24; exact; no data).
A, B are the half turns of the common point's cube with a shift each, T = -C with a shift w, C the turn of the cube the run gives. T x T^-1 = psi(x) is linear in the shifts. Statement: up to moving the origin, the solutions are told by the shift of l = [A, B], which is any vector kept by C (three-dimensional for a run
that leaves the cube unturned, one-dimensional otherwise), and l is a shift and not a turn. So there always is one, and in it the loop round both records is a step along the axis of the run's turn."""
import importlib.util, itertools, pathlib
import numpy as np, sympy as sp
H = pathlib.Path(__file__).resolve().parent
def load():
    f = sorted(H.parents[1].glob("B2053_*/verification/common_point.py")) + sorted(pathlib.Path("/Users/dri/origin-axiom/frontier").glob("B2053_*/verification/common_point.py"))
    s = importlib.util.spec_from_file_location("b2053_common_point", f[0]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
cp = load(); PAULI = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
def rot(U): return sp.Matrix(3, 3, lambda r, c: int(round((np.trace(PAULI[r] @ U @ PAULI[c] @ np.linalg.inv(U)) / 2).real)))
def mul(p, q): return (p[0] * q[0], p[0] * q[1] + p[1])
def inv(p): return (p[0].T, -p[0].T * p[1])
RA, RB = rot(cp.qi), rot(cp.qj); u, v, w = (sp.Matrix(sp.symbols('%s1:4' % x)) for x in 'uvw')
def ap(m, a, b): return {"L": (a, mul(b, a)), "R": (mul(a, b), b), "P": (b, a)}[m]                      # as in common_point.py
def solve(run):
    a, b, C = (RA, u), (RB, v), rot(cp.lift(run)); T = (-C, w)
    for m in run: a, b = ap(m, a, b)
    eq = list(mul(mul(T, (RA, u)), inv(T))[1] - a[1]) + list(mul(mul(T, (RB, v)), inv(T))[1] - b[1]); assert mul(mul(T, (RA, u)), inv(T))[0] == a[0]
    x = (*u, *v, *w); M = sp.Matrix([[sp.diff(e, y) for y in x] for e in eq]); N = M.nullspace(); l = mul(mul((RA, u), (RB, v)), mul(inv((RA, u)), inv((RB, v)))); assert l[0] == sp.eye(3)
    steps = sp.Matrix([list(l[1].subs(dict(zip(x, n)))) for n in N]); return C, len(N) - 3, steps       # three of the solutions only move the origin
if __name__ == "__main__":
    seen, table = set(), {}
    for size in range(1, 9):
        for bits in itertools.product((0, 1), repeat=size):
            k = min(bits[i:] + bits[:i] for i in range(size))
            if sum(bits) % 2 == 0 or (size, k) in seen: continue
            seen.add((size, k)); run = ''.join('L' + 'P' * x for x in bits); C, dim, steps = solve(run); fix = (C - sp.eye(3)).nullspace(); tr = C.trace(); name = {3: 'none', 1: 'a quarter', 0: 'a third', -1: 'a half'}[tr]
            assert dim == len(fix) == steps.rank() and all((C * steps.row(i).T - steps.row(i).T).is_zero_matrix for i in range(steps.rows)), run
            table.setdefault(name, [0, dim])[0] += 1; assert table[name][1] == dim
    print('odd runs up to 8 adds, one for each class: %d; dimension of the motions, origin apart, and the step of l along the axis of the turn:' % len(seen))
    for n in ('none', 'a quarter', 'a third', 'a half'): print('   the cube turned by %-9s: %3d runs, dimension %d' % (n, *table[n]))
    C, dim, steps = solve('LP'); print('the tick: turn', C.tolist(), '; one free length; l steps along', [list(steps.row(i)) for i in range(steps.rows) if any(steps.row(i))][0])
