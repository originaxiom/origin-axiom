#!/usr/bin/env python3
"""List B of card CHAT1_M197: in how many made-up worlds does at least one of the other ties hold? Nothing measured."""
import numpy as np, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "chat1_2026-12-30_a192"))
import control as k
rng, c, lu = k.rng, k.c, k.lu; rng.bit_generator.state = np.random.default_rng(197).bit_generator.state
M = 60000
def D(n): e = lu(1e-5, .3, n)[:, None, None]; return 1 + e * c(n), 1 + e * c(n)
def G(n): A = k.haar(n) @ (k.weights(n)[:, :, None] * k.haar(n)); return A, A + lu(1e-5, .3, n)[:, None, None] * c(n) / 3
laws = {n: (lambda n=n: k.law(n, M)) for n in ("W", "F", "F5", "S", "S5", "A", "X")}; laws["D"] = lambda: D(M); laws["G"] = lambda: G(M)
def numbers(Yu, Yd):
    U, u, _ = np.linalg.svd(Yu); W, d, _ = np.linalg.svd(Yd); V = abs(np.einsum('nji,njk->nik', U.conj(), W))
    turn = np.stack([np.hypot(V[:, 0, 1], V[:, 0, 2]), V[:, 0, 1], V[:, 1, 2]], 1)   # T; the heaviest into the second; the second into the third
    return turn, d, u
print("share of worlds, in a hundred, in which at least one tie holds (each with an R of its own, a band of two in all)")
print("worlds: all three light things between 1/2 and 10^-6; e-kinds drawn anew by the same law")
print(f"{'law':4s}{'worlds':>8s} | T beside L alone | T beside d-kinds only (9) | T, all 27 | three turnings, all 81 | T within 1/3..3 of one of the 27, all R = 1")
for name, f in laws.items():
    turn, d, u = numbers(*f()); e = numbers(*f())[1]
    light = np.concatenate([np.stack([x[:, 2] / x[:, 0], x[:, 1] / x[:, 0], x[:, 2] / x[:, 1]], 1) for x in (d, e, u)], 1)
    s = ((light > 1e-6) & (light < .5)).all(1); turn, light = np.log(turn[s]), np.log(light[s])
    things = np.concatenate([p * light for p in (1, .5, 2)], 1)                            # 27; number 0 is L of the d-kinds
    diff = turn[:, :, None] - things[:, None, :]; out = np.zeros(4); d9 = [0, 1, 2, 9, 10, 11, 18, 19, 20]
    for _ in range(200):
        R = rng.uniform(np.log(.1), np.log(3), (3, 27)); ok = abs(diff - R) < np.log(2) / 2
        out += [ok[:, 0, 0].mean(), ok[:, 0, d9].any(1).mean(), ok[:, 0].any(1).mean(), ok.any((1, 2)).mean()]
    print(f"{name:4s}{s.sum():8d} | {out[0]/2:16.1f} | {out[1]/2:25.0f} | {out[2]/2:9.0f} | {out[3]/2:22.0f} | {100*(abs(diff[:, 0]) < np.log(3)).any(1).mean():6.0f}")
