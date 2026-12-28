"""B2118's lock: main's second computation gives its kept output and says what the page says; the control, with the sign taken off the heavy waves, fails as it must; the corner of A B - B A has no first order."""
import pathlib, subprocess, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")


def test_the_program_and_its_control():
    r = subprocess.run([sys.executable, "-B", str(HERE / "what_mixes_them.py")], capture_output=True, text=True, timeout=300); assert r.returncode == 0, r.stderr[-600:]
    kept = (HERE / "what_mixes_them_out.txt").read_text(encoding="utf-8"); part = lambda s: s.split("5. the tables")[0]; assert part(r.stdout) == part(kept)
    c = subprocess.run([sys.executable, "-B", str(HERE / "what_mixes_them.py"), "--control"], capture_output=True, text=True, timeout=300); assert c.returncode == 1 and "the loop is nothing: True" in c.stdout
    assert "13.7504" in PAGE and "| with one step | 0 | 12 t | - 12 t |" in PAGE and "| with two steps | 0 | - 20 t | 20 t |" in PAGE and "- 1/2, - 1 and - 3/2 for d, u and e" in PAGE


def test_the_corner_has_no_first_order():
    rng = np.random.default_rng(3); H = lambda: (lambda x: x + x.conj().T)(rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)))
    for _ in range(20):
        A0, B0 = H(), H(); A0[2, :2] = A0[:2, 2] = B0[2, :2] = B0[:2, 2] = 0; A1, B1 = H(), H(); C1 = A0 @ B1 - B1 @ A0 + A1 @ B0 - B0 @ A1; assert abs(C1[2, 2]) < 1e-12 and abs((A0 @ B0 - B0 @ A0)[2]).max() < 1e-12


def test_a_label_that_nothing_hears_keeps_them_apart():
    """theorem 1 on three ticks: a scalar acts on forms and letters only; the constant waves with their labels, all tables diagonal"""
    rng = np.random.default_rng(1); forms = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)]; sign = lambda f, i: (-1)**(sum(f) - f[i])          # the record that keeps step i turns the two others
    label = lambda j, i: 1 if j == i else -1
    for s in ((1, 1, 1), (1, -1, -1)):                          # the sign that the letters bring for each record
        W = [(f, j) for f in forms for j in range(3) if sum(f) % 2 == 1 and all(sign(f, i) * label(j, i) * s[i] == 1 for i in range(3))]; assert sorted(j for _, j in W) == [0, 1, 2]
    phi = rng.normal(size=(8, 8)); M = np.array([[phi[forms.index(f), forms.index(g)] * (j == k) for g, k in [(f2, j2) for f2 in forms for j2 in range(3)][:24]] for f, j in [(f1, j1) for f1 in forms for j1 in range(3)]]); assert M.shape == (24, 24)
    at = {fj: n for n, fj in enumerate((f, j) for f in forms for j in range(3))}; heard = np.kron(phi, rng.normal(size=(3, 3)))          # the control: a law that hears the label
    light = {s: [at[f, j] for f in forms for j in range(3) if sum(f) % 2 == p and all(sign(f, i) * label(j, i) * s[i] == 1 for i in range(3))] for s, p in (((1, 1, 1), 1), ((1, -1, -1), 1))}
    for W in light.values():
        T, C = M[np.ix_(W, W)], heard[np.ix_(W, W)]; off = lambda x: abs(x - np.diag(np.diag(x))).max(); assert len(W) == 3 and off(T) == 0 and abs(np.diag(T)).min() > 0 and off(C) > 1e-3


def test_the_page_says_what_it_does_not_say():
    assert "**Nothing here is laid beside a measured number, and whether nature has this order is not asked.**" in PAGE.replace("*Nothing", "**Nothing", 0) or "Nothing here is laid beside a measured number" in PAGE
    assert "an* if" in PAGE and "0 of 19" in PAGE and "sm3's results" in PAGE and "Kobayashi and Maskawa, 1973" in PAGE


def test_the_plate():
    import importlib.util                                      # by its own name, and the picture is what the program draws
    s = importlib.util.spec_from_file_location("b2118_plate", HERE / "plate_order.py"); q = importlib.util.module_from_spec(s); s.loader.exec_module(q)
    assert (HERE.parent / "figures" / "in-which-order-they-mix.svg").read_text(encoding="utf-8") == q.svg() + "\n" and "figures/in-which-order-they-mix.svg" in PAGE
    none, (third, two), loop, power = q.kept(); assert none == 0 and third < 1e-12 and two > 1 and loop == [0.0, -12.0, 12.0] and power == [2.0]*10
