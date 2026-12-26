"""M136: the even shapes of histories with an ever longer row of one add, L^k F L F F F F, by carrying the known ones on (relays/sm_thoughts_2026-12-24/one_alone.py has k = 1 and 2). Seen from the end of the row the shapes hardly change: the ring that the add leaves alone has length + i turning = 2 pi i over (k + c), c nearly the same for all k, and the other two traces go to their limits like its square. Every shape is then solved again and has to be a cell whose walls fit.
python3 shapes_of_rows.py 7      prints the traces at the start of the row, the volume of the double run and the ring's length and turning; the shapes go to rows.json"""
import sys, json, itertools
import numpy as np
import one_alone as O
TAIL = "FLFFFF"
def at_the_end(k, X): A, B = O.pages("L" * k, *O.pair(X))[-1]; return np.trace(A), np.trace(B), np.trace(A @ B)
def at_the_start(k, E):
    A, B = O.pair(E); Ai = np.linalg.inv(A); S = B @ np.linalg.matrix_power(Ai, k); return np.trace(A), np.trace(S), np.trace(A @ S)
def ring(x): l = 2 * np.arccosh(-x / 2 + 0j); l = l if l.real > 0 else -l; return l if l.imag > 0 else l.conjugate()                  # tr A = -2 cosh(length / 2)
if __name__ == "__main__":
    top = int(sys.argv[1]); X = {}; sg = {}
    for k, r in ((1, "LFLFFFF"), (2, "LLFLFFFF")): x, sg[k] = O.FOUND[r]; X[k], _ = O.polish(r, np.array(x), sg[k])
    for k in range(1, top + 1):
        run = "L" * k + TAIL
        if k > 2:
            c = lambda q: 2j * np.pi / ring(at_the_end(q, X[q])[0]) - q; cc = c(k - 1) + (c(k - 1) - c(k - 2)) * .5; lam = 2j * np.pi / (k + cc); E1, E2 = at_the_end(k - 2, X[k - 2]), at_the_end(k - 1, X[k - 1]); u = lambda q, d: 1 / (q + d) ** 2; w = (u(k, cc) - u(k - 1, c(k - 1))) / (u(k - 2, c(k - 2)) - u(k - 1, c(k - 1))); a = -2 * np.cosh(lam / 2); a = a if (a.imag > 0) == (E2[0].imag > 0) else a.conjugate(); guess = (a, E2[1] + w * (E1[1] - E2[1]), E2[2] + w * (E1[2] - E2[2])); done = False; rng = np.random.default_rng(k)
            for i in range(240):
                e = np.array(guess) + (0 if i < 4 else .002 * i * (rng.normal(size=3) + 1j * rng.normal(size=3))); s = list(itertools.product((1, -1), repeat=2))[i % 4]
                try: Y, off = O.polish(run, np.array(at_the_start(k, e)), s)
                except Exception: continue
                if off > 1e-9 or np.abs(np.array(at_the_end(k, Y)) - guess).max() > .5: continue
                X[k], sg[k] = Y, s; done = True; break
            if not done: print(k, "not found"); break
        D = O.cell(run, X[k], sg[k], reach=5.0)
        if D is None: print(k, "no cell"); break
        l = ring(at_the_end(k, X[k])[0]); print("%2d L's, trace %3d | walls fit to %.0e, %d of them | volume %.4f | the ring: length %.5f, turning %.2f degrees | c = %s" % (k, O.trace(run), O.pairs_well(D), len(D["elems"]), O.volume(D, 400000)[0], l.real, np.degrees(l.imag), np.round(2j * np.pi / l - k, 3)), flush=True); json.dump({"L" * q + TAIL: [[[float(z.real), float(z.imag)] for z in X[q]], [int(v) for v in sg[q]]] for q in X}, open("rows.json", "w"))
