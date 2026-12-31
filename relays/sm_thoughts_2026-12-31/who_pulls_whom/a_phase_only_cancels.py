"""WHO_PULLS_WHOM, section 3: in made-up closed rooms (points joined at random), a force that is parted by a phase never pulls more than one that is kept, also with the waves of matter laid in;
and so the doublet is tighter than its coloured partner.   python3 a_phase_only_cancels.py      --control: the kept force is given a phase as well"""
import sys
import numpy as np
BAD = "--control" in sys.argv; rng = np.random.default_rng(11); worst = [0., 0.]; lost = {2: 0, 3: 0}; n_rooms = 600; N = 26
for r in range(n_rooms):
    order = 2 + r % 2; W = np.triu(rng.random((N, N)) * (rng.random((N, N)) < .18), 1); W[np.arange(N - 1), np.arange(1, N)] += .3; P = np.exp(2j * np.pi * rng.integers(0, order, (N, N)) / order); m = 10 ** rng.uniform(-2, 1)
    def law(k): H = -(W * P ** k); H = H + H.conj().T; return H + np.diag((W + W.T).sum(1))
    pull = lambda k: np.linalg.inv(law(k) + m * np.eye(N)); low = lambda k: np.linalg.eigh(law(k))[1][:, 0]
    kept, parted = pull(1 if BAD else 0), pull(1); worst[0] = max(worst[0], (np.abs(parted) - kept.real).max())                      # from place to place: ways without and with the phase
    u, Q, e = low(2), low(1), low(0) if order == 3 else low(2); rho = lambda x: np.abs(x) ** 2                                        # a letter of the two carries the phase: Q once, u twice, e none (for a sign u and e are alike)
    J = lambda x, y: (rho(x) @ kept @ rho(y)).real; K = lambda f, g: f.conj() @ parted @ g; f, g = u.conj() * Q, Q * (e.conj() if order == 2 else e)
    worst[1] = max(worst[1], K(f, f).real / J(Q, u) - 1); D = 14 / 5 * J(Q, u) + 2 * K(f, f).real; T = np.linalg.eigvalsh(np.array([[14 / 5 * J(Q, Q), 2 * np.sqrt(2) * abs(K(f, g))], [2 * np.sqrt(2) * abs(K(f, g)), 4 / 5 * J(u, e)]]))[-1]
    lost[order] += D < T - 1e-12
print("%d rooms. From place to place the phase never helps: the largest overshoot is %.1e | with the waves laid in, exchange over direct less one is at most %.1e" % (n_rooms, worst[0], worst[1]))
print("rooms in which the coloured partner is tighter than the doublet: with a sign %d of %d, with a cube root %d of %d" % (lost[2], n_rooms // 2, lost[3], n_rooms // 2))
good = worst[0] < 1e-9 and worst[1] < 1e-9; print("so a phase only cancels:", "yes" if good else "no"); sys.exit(0 if good else 1)
