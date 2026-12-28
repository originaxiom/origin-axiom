"""M157: if the law is alike in all seven directions, does it turn space and label each by itself?  Everything from matrices: the seven-dimensional spin (8), seven directions, the label own spin x direction (6 = 1/2 + 3/2), the direction of what gives mass (3, one of the label).  Counted are the terms that no turn changes, for two sets of turns:
   seven:  the turns of all seven directions, which do nothing to the label; and the history's turn, which turns its three directions and the label
   both:   the turns of space-time; and the history's turn, both together only
python3 each_by_itself.py"""
import itertools
import numpy as np
s = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]; one = np.eye(2)
def kron(*x):
    r = np.eye(1)
    for m in x: r = np.kron(r, m)
    return r
# seven gammas on 2 x 2 x 2: directions 0-3 space-time (all alike here, a time changes no count), 4-6 the history; the last factor is the history's spin
g = [kron(s[0], s[k], one) for k in range(3)] + [kron(s[1], one, one)] + [kron(s[2], one, s[k]) for k in range(3)]
for a, b in itertools.combinations_with_replacement(range(7), 2): assert np.allclose(g[a] @ g[b] + g[b] @ g[a], 2 * (a == b) * np.eye(8))
def vec(a, b): m = np.zeros((7, 7), complex); m[a, b], m[b, a] = 1, -1; return m
PAIR = list(itertools.combinations(range(7), 2)); SPIN = {p: g[p[0]] @ g[p[1]] / 2 for p in PAIR}; VEC = {p: vec(*p) for p in PAIR}
sgn = -1 if np.allclose(SPIN[0, 1] @ g[1] - g[1] @ SPIN[0, 1], g[0]) else 1                                # so that both turn alike: [S_ab, g_c] = sum of g_d V_dc
for p in PAIR:
    for c in range(7): assert np.allclose(SPIN[p] @ g[c] - g[c] @ SPIN[p], sum(g[d] * VEC[p][d, c] for d in range(7)))
own = [(-1j / 2) * m for m in s]; E = np.zeros((3, 3, 3)); 
for i, j, k in itertools.permutations(range(3)): E[i, j, k] = np.linalg.det(np.eye(3)[[i, j, k]])
D3 = [-E[a].astype(complex) for a in range(3)]; LAB = [kron(own[a], np.eye(3)) + kron(one, D3[a]) for a in range(3)]                    # on the label, 6
HIST = [(5, 6), (6, 4), (4, 5)]
def pick(table, p): return table[p] if p in table else -table[p[1], p[0]]
def turned(a):                                                                                              # the history's turn about a, as it acts on spin and on seven directions, with the sign that fits the label's
    S, V = pick(SPIN, HIST[a]), pick(VEC, HIST[a]); f = 1 if np.allclose(V[4:, 4:], D3[a]) else -1; assert np.allclose(f * V[4:, 4:], D3[a]); return f * S, f * V
C = np.zeros((6, 6), complex); C = sum(-m @ m for m in LAB); w, U = np.linalg.eigh(C); half, three = U[:, np.abs(w - .75) < 1e-9], U[:, np.abs(w - 3.75) < 1e-9]; assert half.shape[1] == 2 and three.shape[1] == 4
# a set of turns: a list of (on spin, on seven directions, on the label, on the direction of K)
Z = (np.zeros((6, 6)), np.zeros((3, 3))); SEVEN = [(SPIN[p], VEC[p], *Z) for p in PAIR] + [(*turned(a), LAB[a], D3[a]) for a in range(3)]; FOUR = [(SPIN[p], VEC[p], *Z) for p in PAIR if max(p) < 4] + SEVEN[21:]
def closure(gens):
    B = []
    def add(m):
        v = m.ravel(); 
        for b in B: v = v - np.vdot(b, v) * b
        n = np.linalg.norm(v)
        if n > 1e-8: B.append(v / n); return True
        return False
    mats = [np.block([[a, np.zeros((8, 6))], [np.zeros((6, 8)), l]]) for a, _, l, _ in gens]; kept = [m for m in mats if add(m)]; i = 0
    while i < len(kept):
        for m in list(kept):
            c = kept[i] @ m - m @ kept[i]
            if add(c): kept.append(c / np.linalg.norm(c) if np.linalg.norm(c) else c)
        i += 1
    lab = [np.block([[np.zeros((8, 8)), np.zeros((8, 6))], [np.zeros((6, 8)), l]]) for l in LAB]; return len(B), all(np.linalg.norm(m.ravel() - sum(np.vdot(b, m.ravel()) * b for b in B)) < 1e-7 for m in lab)
def null(rows): G = sum(r.conj().T @ r for r in rows); v, V = np.linalg.eigh(G); return V[:, v < 1e-8]
def act(ops, dims):
    """the sum of the ops, each on its own factor"""
    r = 0
    for i, o in enumerate(ops): r = r + kron(*[o if j == i else np.eye(d) for j, d in enumerate(dims)])
    return r
def main():
    for name, gens in (("alike in all seven", SEVEN), ("only the history's turn, both together", FOUR)):
        n, lab = closure(gens); print("%s: %d turns by all their commutators; the label's turns alone among them: %s" % (name, n, "yes" if lab else "NO"))
        # matter's spin and label as one matrix M on 8 x 8 (bilinear psi-bar .. psi or psi .. psi) times a label matrix 6 x 6
        # 1. psi psi K, no difference: tensors T on spin x spin x label x label x 3, taken apart: spin x spin invariants under the four/seven first
        spin2 = lambda S: act([S, S], [8, 8]); four = [t for t in gens if not t[2].any()]; J = [t for t in gens if t[2].any()]
        base = null([spin2(t[0]) for t in four])                                                             # spin tensors that the turns which do nothing to the label leave alone
        k = base.shape[1]; lift = [base.conj().T @ spin2(t[0]) @ base for t in J]; swap = np.zeros((64, 64)); 
        for a in range(8):
            for b in range(8): swap[a * 8 + b, b * 8 + a] = 1
        sw = base.conj().T @ swap @ base; swl = np.zeros((36, 36)); 
        for a in range(6):
            for b in range(6): swl[a * 6 + b, b * 6 + a] = 1
        rows = [act([L, t[2], t[2], t[3]], [k, 6, 6, 3]) for L, t in zip(lift, J)]; whole = kron(sw, swl, np.eye(3)); N = null(rows + [whole + np.eye(k * 108)])      # matter anticommutes, letters alike: a minus for spin and label together
        g5 = np.linalg.multi_dot([g[0], g[1], g[2], g[3]]); g5 = g5 / np.sqrt((g5 @ g5)[0, 0] + 0j); left = (np.eye(8) + g5) / 2; PL = base.conj().T @ kron(left, left) @ base; n1 = np.linalg.matrix_rank(kron(PL, np.eye(108)) @ N, tol=1e-7) if N.shape[1] else 0
        which = {}
        for x, y, P in (("1/2 with 1/2", half, half), ("3/2 with 3/2", three, three), ("1/2 with 3/2", half, three)): Q = kron(PL, y.conj().T, P.conj().T, np.eye(3)); which[x] = int(np.linalg.matrix_rank(Q @ N, tol=1e-7)) if N.shape[1] else 0
        print("   matter twice and what gives mass, letters alike, for matter of one hand: %d %s" % (n1, which))
        # 2. psi-bar (one difference along the history) psi: tensors on 8 x 8* x (7 or 3 directions) x 6 x 6*
        bar = lambda m: -m.T; nd = 7 if gens is SEVEN else 3; dv = (lambda V: V) if nd == 7 else (lambda V: V[4:, 4:]); sp = lambda t: act([t[0], bar(t[0]), dv(t[1])], [8, 8, nd]); b2 = null([sp(t) for t in four]); k2 = b2.shape[1]; l2 = [b2.conj().T @ sp(t) @ b2 for t in J]; N2 = null([act([L, t[2], bar(t[2])], [k2, 6, 6]) for L, t in zip(l2, J)])
        # one hand with its own opposite: what is a mass for space-time (here psi-bar is the dual of psi); and only the differences along the history
        along = np.diag([0.] * (nd - 3) + [1.] * 3); PLL = b2.conj().T @ kron(left, left.T, along) @ b2; n2 = np.linalg.matrix_rank(kron(PLL, np.eye(36)) @ N2, tol=1e-7); w2 = {}
        for x, A, B in (("1/2 to 1/2", half, half), ("3/2 to 3/2", three, three), ("1/2 to 3/2", three, half), ("3/2 to 1/2", half, three)): w2[x] = int(np.linalg.matrix_rank(kron(PLL, A.conj().T, B.T) @ N2, tol=1e-7))
        print("   matter's motion along the history: %d %s" % (n2, w2))
        # 3. K* K with two differences; with the force's field; 4. the force by itself
        dirs = lambda t: dv(t[1]); K2 = null([act([t[3], t[3], dirs(t), dirs(t)], [3, 3, nd, nd]) for t in gens]).shape[1]
        asym = np.zeros((nd * nd, nd * nd)); 
        for a in range(nd):
            for b in range(nd): asym[a * nd + b, b * nd + a] = 1
        F1 = null([act([t[3], t[3], dirs(t), dirs(t)], [3, 3, nd, nd]) for t in gens] + [np.kron(np.eye(9), asym + np.eye(nd * nd))]).shape[1]
        two = null([asym7 + np.eye(49) for asym7 in [np.array([[1. if (a, b) == (d, c) else 0. for c in range(7) for d in range(7)] for a in range(7) for b in range(7)])]]); f2 = [two.conj().T @ act([t[1], t[1]], [7, 7]) @ two for t in gens]; m = two.shape[1]; FF = null([act([x, x], [m, m]) for x in f2] + [np.array([[1. if (a, b) == (d, c) else 0. for c in range(m) for d in range(m)] for a in range(m) for b in range(m)]) - np.eye(m * m)]).shape[1]
        print("   what gives mass, two differences%s: %d | with the force's field: %d | the force by itself: %d" % ("" if nd == 7 else " along the history", K2, F1, FF))
if __name__ == "__main__": main()
