"""THE_NEUTRAL_ONES_TOO.md: tables of e and of the neutral ones with the charge of M151 (label 1/2: + 1, label 3/2: - 1), the N's own weights M1 (size) and M3 (both bendings), and what two differences add.  The whole table of L and N is taken apart, not the rule for the light ones.  Rows: L's step, L's two bendings; columns: size, two bendings.     python3 leptons.py"""
import numpy as np
rng = np.random.default_rng(1229); cx = lambda *n: rng.normal(size=n) + 1j * rng.normal(size=n)
def draw(real=False): f = (lambda *n: rng.normal(size=n).astype(complex)) if real else cx; return dict(p=f(2), c=5 * f(2), B=f(2, 2), s=f(1)[0])
def table(t, X, qq): M = np.zeros((3, 3), complex); M[0, 0], M[0, 1:], M[1:, 0], M[1:, 1:] = t["s"] * qq, t["p"], X * t["c"], X * qq * t["B"]; return M
def light(D, N, v=1e-3):
    """the three light ones out of the whole table (0 vD; vD^T N) by its singular values, not squared: their parts in L, the heaviest last, and their weights over v v"""
    x, m, _ = np.linalg.svd(np.block([[np.zeros((3, 3)), v * D], [v * D.T, N]])); return x[:3, ::-1][:, :3], m[::-1][:3] / v ** 2
def by_rule(D, N): n = -D @ np.linalg.solve(N, D.T); x, s, _ = np.linalg.svd(n); return x[:, ::-1], s[::-1], n
def turning(te, tn, X, qq, M1, M3, eps=0.):
    N = np.diag([M1, M3, M3]).astype(complex); N[0, 1] = N[1, 0] = eps; ue, _, _ = np.linalg.svd(table(te, X, qq)); x, m, n = by_rule(table(tn, X, qq), N); a = np.sort(np.abs(ue[:, 0].conj() @ x)); return np.hypot(a[0], a[1]), m, n, ue, x
if __name__ == "__main__":
    sets = [(draw(), draw()) for _ in range(400)]; X = .003
    print("the heavy L's turning: the root of what it has not on the neutral one that has most of it")
    print("no differences, M3/M1 at random over six powers of ten: at most %.0e; the lightest over the heaviest at most %.0e" % tuple(np.max([(r[0], r[1][0] / r[1][2]) for r in (turning(*s, X, 0., 10 ** rng.uniform(-3, 3), 1.) for s in sets)], axis=0)))
    # the whole table against the rule, a few
    bad = 0
    for s in sets[:60]:
        N = np.diag([1., 1.7, 1.7]).astype(complex); D = table(s[1], .1, .1); V, m = light(D, N); x, mr, _ = by_rule(D, N); bad = max(bad, np.abs(m / mr - 1).max(), max(1 - abs(np.vdot(V[:, i], x[:, i])) / np.linalg.norm(V[:, i]) for i in range(3)))
    print("the whole six by six table against the rule for the light ones, 60 draws: weights and vectors agree to %.0e" % bad)
    worst = 0
    for s in sets[:60]: r = 10 ** rng.uniform(-2, 2); V, m = light(table(s[1], X, 0.), np.diag([1., r, r]).astype(complex)); ue = np.linalg.svd(table(s[0], X, 0.))[0]; a = np.sort(np.abs(ue[:, 0].conj() @ V)); worst = max(worst, np.hypot(a[0], a[1]))
    print("no differences, the heavy L's turning straight from the whole table: at most %.0e" % worst)
    print("with differences, X %.3f: the turning, middle of 400 (nine in ten below)" % X)
    for qq in (3e-2, 1e-2, 3e-3, 1e-3, 1e-4):
        print("   q q %.0e, q q over X %.2f | " % (qq, qq / X) + "  ".join("M3/M1 %.0e: %.4f (%.3f)" % (r, *np.quantile([turning(*s, X, qq, 1., r)[0] for s in sets], (.5, .9))) for r in (1e-2, 1., 1e2, 1e4, 1e5, 1e6)))
    same = lambda t: abs(np.sum(t["p"] ** 2)) / X ** 2 / np.linalg.norm(t["c"]) ** 2                                  # the M3/M1 for which the step's neutral state and the second one weigh the same
    print("two light ones alike: M3/M1 is set to f times what makes them so; the turning, middle of 400: " + " | ".join("q q over X %.2f: %s" % (qq / X, ", ".join("f %.2f: %.3f" % (f, np.median([turning(*z, X, qq, 1., f * same(z[1]))[0] for z in sets])) for f in (.5, .9, .99, 1., 1.01, 1.1, 2.))) for qq in (1e-3, 1e-4)))
    print("control, no differences, a size joined with a bending in the N's own weights by eps, M3 = M1: %s" % ", ".join("eps %.0e: %.4f" % (e, np.median([turning(*s, X, 0., 1., 1., e)[0] for s in sets])) for e in (.3, .1, .03)))
    print("   the same with M3/M1 = 1e5: %s" % ", ".join("eps/M3 %.0e: %.4f" % (e, np.median([turning(*s, X, 0., 1., 1e5, e * 1e5)[0] for s in sets])) for e in (1e-3, 1e-4, 1e-5)))
