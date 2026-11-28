#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): an independent recomputation for card Q0019 (a second computation of physical's C8 card). It
uses my own Q0008 module, sm2_Q0008_kernel.py beside it (which shares nothing with this card's producer or with physical's),
for the kernel counts, and adds what this card adds: the meridian-square phases on the 128, the central element (-1, -1),
and the surjective lifts of the figure-eight group onto BD_5. numpy and the standard library.

    python3 relays/claims/banking/code/sm2_Q0019_c8again.py            # the card's statements
    python3 relays/claims/banking/code/sm2_Q0019_c8again.py --control  # the sheet dropped: the joined kernel must be 8 again
"""
import importlib.util, itertools, pathlib, sys
import numpy as np

CONTROL = "--control" in sys.argv
spec = importlib.util.spec_from_file_location("k8", pathlib.Path(__file__).resolve().parent / "sm2_Q0008_kernel.py")
K = importlib.util.module_from_spec(spec); spec.loader.exec_module(K)

vm, vl = K.ONE, K.mul((K.P - 2, 0), K.D)                     # U(1) and Z U(-2d)
sign = K.spin_sign(); eps = -1 if (sign[0][1] // 2) % 2 == 1 else 1
g_per, g_anti, z00 = K.count(vm, vl, eps, False)
j_per, j_anti, _ = K.count(vm, vl, eps, not CONTROL)
print("DECISIVE: kernel (periodic, antiperiodic): geometric (%d, %d), with the sheet (%d, %d); zero spin weights of the 64: %d"
      % (g_per, g_anti, j_per, j_anti, z00))
# meridian-square phases on the 128, in 20ths: the odd-order lift's weight s gives zeta_5^s = e^(2 pi i 4s/20); j gives 5 or 15
sw = K.spin_weights(vm, vl)
ph_geo = sorted({(2 * 4 * sm) % 20 for sm, _ in sw})
ph_join = sorted({(2 * 4 * sm + 2 * c) % 20 for sm, _ in sw for c in (5, 15)})
print("   meridian-square phases on the 128 (mod 20): geometric %s, with the sheet %s" % (ph_geo, ph_join))
# (-1, -1): -1 of Spin(13) acts as -1 on the 64 and +1 on vectors; -1 of Spin(3) as -1 on the 2 and +1 on the 3
central = [1 * 1] * 120 + [(-1) * (-1)] * 128
print("   (-1, -1) on the 248: %s" % ("+1 on every weight" if all(c == 1 for c in central) else "not trivial"))
# BD_5 and the lifts
r, jm = K.r, K.jm
els = [np.linalg.matrix_power(r, a) @ np.linalg.matrix_power(jm, e) for a in range(5) for e in range(4)]
assert all(not np.allclose(els[i], els[k]) for i in range(20) for k in range(i))
def gen_size(gens):
    S = [np.eye(2)]; fr = [np.eye(2)]
    while fr:
        nx = []
        for A in fr:
            for g in gens:
                B = A @ g
                if not any(np.allclose(B, C) for C in S): S.append(B); nx.append(B)
        fr = nx
    return len(S)
mm = lambda A, B: A @ B
lifts = {1: 0, 3: 0}; long_ok = True; sq_ok = True
for (a, e), Y in itertools.product([(a, e) for a in range(5) for e in (1, 3)], els):
    X = np.linalg.matrix_power(r, a) @ np.linalg.matrix_power(jm, e)
    g = {"x": X, "y": Y}
    w = K.word(g, K.W, mm, np.linalg.inv, np.eye(2))
    if not np.allclose(w @ X, Y @ w): continue
    if gen_size([X, Y]) != 20: continue
    lifts[e] += 1
    L = K.word(g, K.LONG, mm, np.linalg.inv, np.eye(2))
    long_ok &= np.allclose(L, np.eye(2)); sq_ok &= np.allclose(X @ X, -np.eye(2))
print("DECISIVE: surjective lifts onto BD_5 with the meridian on r^a j: %d, on r^a j^-1: %d, together %d; longitude trivial %s, m^2 = -1 %s"
      % (lifts[1], lifts[3], lifts[1] + lifts[3], long_ok, sq_ok))
ok = ((g_per, g_anti, j_per, j_anti, z00) == (8, 0, 0, 0, 4) and ph_geo == [0, 4, 8, 12, 16] and ph_join == [2, 6, 10, 14, 18]
      and all(c == 1 for c in central) and lifts == {1: 20, 3: 20} and long_ok and sq_ok and eps == -1)
print("RESULT: the card's claim %s" % ("holds" if ok else "does not come out"))
sys.exit(0 if ok else 1)
