"""THE_THREE_U_KINDS.md, section 1: every term without differences that a law can have at a place, with two tens and one letter with a direction. Matter there: a spin in space (1/2), an own spin (1/2), a direction (1): 12 parts. Two tens and a five do not change their sign, matter anticommutes, and so does the wide spin: what is left has to stay as it is when the two tens change places.
(a) the law hears no turn of the label by itself, nor of space by itself (premise 4 of WHAT_GIVES_MASS_ON_ONE_PAGE.md); (b) it hears no turn of both together only.   python3 which_terms.py"""
import itertools
import numpy as np
half = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]]) / 2; e = np.array([[[(i - j) * (j - k) * (k - i) / 2 for k in range(3)] for j in range(3)] for i in range(3)]); one = -1j * e                                        # directions: (one_i)_jk = - i e_ijk
kr = lambda *m: np.kron(np.kron(m[0], m[1]), m[2]); I2, I3 = np.eye(2), np.eye(3); s, t, v = (np.array([kr(*x) for x in y]) for y in ([(half[i], I2, I3) for i in range(3)], [(I2, half[i], I3) for i in range(3)], [(I2, I2, one[i]) for i in range(3)]))
J = t + v; S = s + J
def terms(gens):
    """all T[a, b, i] (matter, matter, the letter's direction) that none of the turns changes and that stays as it is when a and b change places"""
    n = 12; pairs = [(a, b) for a in range(n) for b in range(a, n)]; B = np.zeros((len(pairs) * 3, n, n, 3)); k = 0
    for a, b in pairs:
        for i in range(3): B[k, a, b, i] = B[k, b, a, i] = 1; k += 1
    B = B / np.sqrt((B ** 2).sum((1, 2, 3)))[:, None, None, None]; rows = [(np.einsum("ca,kcbi->kabi", G, B) + np.einsum("cb,kaci->kabi", G, B) + np.einsum("ij,kabj->kabi", L.T, B)).reshape(len(B), -1) for G, L in gens]; M = np.concatenate(rows, 1).T; u, x, vh = np.linalg.svd(M, full_matrices=False); null = vh[x < 1e-9].conj(); return [np.einsum("k,kabi->abi", c, B) for c in null]
def part(op, val):
    w, u = np.linalg.eigh(op); u = u[:, np.abs(w - val) < 1e-9]; return u @ u.conj().T
J2, S2 = sum(x @ x for x in J), sum(x @ x for x in S); P = {"size": part(J2, .75) @ part(S2, 0), "step": part(J2, .75) @ part(S2, 2), "3/2, a direction": part(J2, 3.75) @ part(S2, 2), "bending": part(J2, 3.75) @ part(S2, 6)}; assert abs(sum(np.trace(p).real for p in P.values()) - 12) < 1e-9
sort = {"size": "1/2", "step": "1/2", "3/2, a direction": "3/2", "bending": "3/2"}; Z = np.zeros((3, 3))
sep = [(s[i], Z) for i in range(3)] + [(J[i], one[i]) for i in range(3)]; both = [(S[i], one[i]) for i in range(3)]
for name, gens in (("(a) label and space each by itself", sep), ("(b) only both together", both)):
    T = terms(gens); print("%s: %d term%s" % (name, len(T), "" if len(T) == 1 else "s"))
    for x, y in itertools.combinations_with_replacement(P, 2):
        X = np.array([np.einsum("ca,cdi,db->abi", P[x], c, P[y]).ravel() for c in T]); r = np.linalg.matrix_rank(X, tol=1e-9); print("     %-17s with %-17s (%s with %s): %d%s" % (x, y, sort[x], sort[y], r, "   <- one sort with itself" if r and sort[x] == sort[y] else ""))
