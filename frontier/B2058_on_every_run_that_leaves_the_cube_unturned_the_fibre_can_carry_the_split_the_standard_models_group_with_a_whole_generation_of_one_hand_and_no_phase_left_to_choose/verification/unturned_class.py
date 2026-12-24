"""B2058, section 7: the runs that leave the cube unturned are one class that the moves define: the kernel of their action on the common point. No data.
Checked: the kernel in GL(2, Z)/+-1 has index 24 and is told by the matrix modulo 4; the surface it leaves of the half plane is the projective plane with three punctures, one over each parity.
    python3 unturned_class.py"""
import numpy as np
qi, qj = np.diag([1j, -1j]), np.array([[0, 1], [-1, 0]], complex); I2 = np.eye(2, dtype=complex); uL, uP = (I2 + qi) / np.sqrt(2), (qi + qj) / np.sqrt(2)
mat = lambda x, y, n: tuple(v % n for v in (x[0] * y[0] + x[1] * y[2], x[0] * y[1] + x[1] * y[3], x[2] * y[0] + x[3] * y[2], x[2] * y[1] + x[3] * y[3]))
up_to_sign = lambda x, n: min(x, tuple(-v % n for v in x))
PAULI = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
turn = lambda U: tuple(int(round(np.trace(a @ U @ b @ U.conj().T).real / 2)) for a in PAULI for b in PAULI)
def classes(n=4):
    """every (matrix modulo n up to sign, turn of the cube, determinant) that words in the moves reach"""
    G = [((1, 1, 0, 1), uL, 1), ((0, 1, 1, 0), uP, -1)]; one = ((1, 0, 0, 1), I2, 1); key = lambda m: (up_to_sign(m[0], n), turn(m[1]), m[2]); seen = {key(one): one}; fr = [one]
    while fr:
        nx = []
        for m in fr:
            for g in G:
                q = (mat(m[0], g[0], n), m[1] @ g[1], m[2] * g[2]); k = key(q)
                if k not in seen: seen[k] = q; nx.append(q)
        fr = nx
    return list(seen)
def surface():
    """cusps and cone points of the half plane modulo the kernel K, from the action on the 24 cosets: the moves act on them as on the cube's 24 turns"""
    T = sorted({k[1] for k in classes()}); act = lambda U: {t: tuple((np.array(turn(U)).reshape(3, 3) @ np.array(t).reshape(3, 3)).ravel()) for t in T}
    def cycles(p):
        left, out = set(T), []
        while left:
            t = left.pop(); c = [t]; u = p[t]
            while u != t: c.append(u); left.discard(u); u = p[u]
            out.append(len(c))
        return sorted(out)
    uR = uP @ uL @ np.linalg.inv(uP); S = uL @ np.linalg.inv(uR) @ uL; return len(T), cycles(act(uL)), cycles(act(S)), cycles(act(uL @ np.linalg.inv(uR))), cycles(act(uP)) + cycles(act(uP @ S))
def main():
    C = classes(); T = {k[1] for k in C}; ker = sorted((k[0], k[2]) for k in C if k[1] == turn(I2)); assert len({(k[0], k[2]) for k in C}) == len(C)
    print("the moves turn the cube in %d ways; the matrix modulo 4 and the determinant decide which" % len(T)); print("unturned: modulo 4, up to sign: %s" % ", ".join("%s with determinant %+d" % x for x in ker))
    n, cusp, order2, order3, mirror = surface(); assert set(order2) == {2} and set(order3) == {3} and set(mirror) == {2}                  # nothing but the identity fixes a coset: no cone point, no mirror
    k = len(cusp); chi = -n / 12; print("the surface: %d triangles of the moves and the swap; punctures: %d cycles of L of length 4, two sheets of one puncture each: %d; no cone point and no mirror (both kinds tried); Euler number %.0f" % (n, k, k // 2, chi))
    assert k == 6 and chi == -2; print("not orientable, 3 punctures, Euler number -2: the projective plane with three punctures; over the parities: %s" % sorted({up_to_sign(tuple(v % 2 for v in c), 2) for c in ((1, 0), (0, 1), (1, 1))}))
if __name__ == "__main__":
    main()
