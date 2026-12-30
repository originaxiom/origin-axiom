"""R3b: three directions along which a force can point (ours) and three along which none can.  The ways to begin that no wall meets: p_i > 0 for ours; through two of ours 1 - p_i - p_j > 0;
gravity's own, for what hangs on ours alone, 1 + p_i - p_j - p_k > 0.  Drawn evenly from the sphere sum p = 1, sum p p + q q = 1.   No data."""
import numpy as np
rng = np.random.default_rng(3)
def draw(n, inner, scalars=0):
    N = 3 + inner; d = rng.normal(size=(n, N + scalars)); d[:, :N] -= d[:, :N].mean(1, keepdims=True); p = np.zeros((n, N + scalars)); p[:, :N] = 1. / N; return p + d * np.sqrt(1 - 1. / N) / np.linalg.norm(d, axis=1, keepdims=True)
def quiet(p, force=True):
    a = p[:, :3]; ok = np.ones(len(p), bool)
    for i in range(3):
        j, k = [x for x in range(3) if x != i]; ok &= 1 + a[:, i] - a[:, j] - a[:, k] > 0
        if force: ok &= (a[:, i] > 0) & (1 - a[:, j] - a[:, k] > 0)
    return ok
if __name__ == "__main__":
    for inner in (1, 2, 3, 4):
        p = draw(4_000_000, inner); q = p[quiet(p)]
        if not len(q): print("%d further, no plain scalar | no way at all that no wall meets" % inner); continue
        b = q[:, 3:3 + inner]; k = (b < 0).sum(1)
        print("%d further, no plain scalar | ways that no wall meets: %.4f of all | ours: all three grow in %.4f | of the further ones shrink: %s | at least one: %.6f | their volume shrinks: %.3f | the largest further one grows more slowly than every one of ours: %.3f" % (
            inner, len(q) / len(p), np.mean((q[:, :3] > 0).all(1)), " ".join("%d: %.3f" % (i, np.mean(k == i)) for i in range(inner + 1) if (k == i).any()), np.mean(k >= 1), np.mean(b.sum(1) < 0), np.mean(b.max(1) < q[:, :3].min(1))))
    p = draw(4_000_000, 3, 1); q = p[quiet(p)]; b = q[:, 3:6]; print("3 further and a plain scalar  | all six grow in %.3f of the ways: the reason is gone" % np.mean((b > 0).all(1)))
    p = draw(4_000_000, 3); g = quiet(p, force=False); q = p[g]; print("3 further, no force at all (control) | ours all grow in %.3f, at least one of the further ones shrinks in %.3f" % (np.mean((q[:, :3] > 0).all(1)), np.mean((q[:, 3:] < 0).any(1))))
