"""B2138: not all can grow, by hand; one way that no wall meets; the shares and the control; and the page."""
import pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8"); sys.path.insert(0, str(HERE))
import ours_grow as O


def test_not_all_can_grow():
    """none below nothing, sum 1: the sum of squares is below 1 but for a single 1"""
    rng = np.random.default_rng(1); p = rng.random((2000, 6)); p /= p.sum(1, keepdims=True); assert (np.sum(p * p, 1) < 1).all()
    q = O.draw(200000, 3); assert np.allclose(q.sum(1), 1) and np.allclose((q * q).sum(1), 1) and (q.min(1) < 1e-9).all()


def test_a_way_that_no_wall_meets():
    d = np.sqrt(1.01); p = np.array([.4, .4, .4, (d - .1) / 2, -.1, (-d - .1) / 2]); assert abs(p.sum() - 1) < 1e-12 and abs((p * p).sum() - 1) < 1e-12 and O.quiet(p[None])[0]
    q = O.draw(300000, 3); g = q[O.quiet(q)]; assert len(g) > 20000 and (g[:, :3] > 0).all() and (g[:, 3:] < 0).any(1).all() and not (g[:, 3:] < 0).all(1).any()


def test_the_control_and_the_scalar():
    q = O.draw(300000, 3); n = q[O.quiet(q, force=False)]; assert 0.2 < (n[:, :3] > 0).all(1).mean() < 0.35
    q = O.draw(300000, 3, 1); g = q[O.quiet(q)]; assert (g[:, :6] > 0).all(1).any()


def test_the_page():
    for w in ("half a reason", "In that formula there is no length", "what brings it to rest", "Read by nobody yet", "0 of 19"): assert w in PAGE, w
