"""B2058's checks: the sealed result byte for byte; the background, its group and its hands on the unturned runs to size 9, a run that turns the cube refused; the doublet times a parity; the smallest run's whole list;
the family triplet's index; the wave equation by its output."""
import hashlib
import importlib.util
import pathlib
import re

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent


def load(name):
    s = importlib.util.spec_from_file_location("b2058_" + name, HERE / (name + ".py")); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


sf, sr = load("split_on_the_fibre"), load("smallest_run")
cp, inv = sf.cp, np.linalg.inv


def test_the_sealed_result():
    assert hashlib.sha256((HERE / "sealed" / "THE_SPLIT_ON_THE_FIBRE.md").read_bytes()).hexdigest() == "be2354e0fde4984058f775a96dca95599685c25b45a5f9fca1d07e471e7327b1"


def parities_kept(word):
    (_, ca), (_, cb) = sf.fibre_images(word); return [chi for chi in ((1, 0), (0, 1), (1, 1)) if (ca @ np.array(chi) - chi[0]) % 2 == 0 and (cb @ np.array(chi) - chi[1]) % 2 == 0]


def test_which_runs_keep_the_parities():
    for n, w in sf.runs(9):
        t = round(abs(np.trace(cp.lift(w)).real), 6)
        assert len(parities_kept(w)) == {2.0: 3, 1.0: 0, round(2 ** 0.5, 6): 1}.get(t, len(parities_kept(w)))                      # no turn: all three; a third: none; a quarter: one
    assert parities_kept("LPLPLP") and not parities_kept("LP")                                                                     # the smallest run refused is the first of all


def test_the_group_and_the_hands():
    one = np.exp(2j * np.pi * -2 / 5) * np.eye(5); P = sf.P5
    assert sf.unbroken([one]) == 24 and sf.unbroken([one, P]) == 12 and sf.unbroken([np.exp(2j * np.pi * -2 * 0.22) * np.diag([1, 1, 1, 0, 0]) + np.exp(2j * np.pi * 3 * 0.22) * np.diag([0, 0, 0, 1, 1])]) == 12
    for k, want in ((1, {2}), (4, {-2}), (2, {2, -2}), (3, {2, -2})):
        z = np.exp(2j * np.pi * (-2 * k) / 5) * np.eye(5); got = {sf.hand(np.eye(2) * v) for c, v in zip(sf.SUB, sf.wedge(z)) if len(c) in (2, 4)}; assert got == want
    q = {(1, 0): cp.qj, (0, 1): cp.qi, (1, 1): cp.qi @ cp.qj}                                                                       # the quaternion unit that carries the doublet times chi back to the doublet
    for chi, u in q.items():
        assert np.allclose(u @ cp.qi @ inv(u), cp.qi * (-1) ** chi[0]) and np.allclose(u @ cp.qj @ inv(u), cp.qj * (-1) ** chi[1])


def test_the_smallest_run():
    assert sr.group_order("LPLPLP") == 8 and sr.group_order("LP") == 1 and len(sr.quaternion_group()) == 8
    B = sr.backgrounds(); assert len(B) == 20 and [r for r in B if sr.left(r)[0] == [3, 2] and r[4] == 0] == [(3, 0, 0, 2, 0), (3, 0, 2, 0, 0), (3, 2, 0, 0, 0)]


def test_the_triplet():
    units = [cp.qi, cp.qj, cp.qi @ cp.qj]; ad = lambda g: np.array([[np.trace(a.conj().T @ g @ b @ inv(g)).real / 2 for b in units] for a in units])
    A, B = np.kron(cp.qi, ad(cp.qi)), np.kron(cp.qj, ad(cp.qj)); assert np.allclose(A @ B @ inv(A) @ inv(B), -np.eye(6)) and np.allclose(ad(cp.qi), np.diag([1, -1, -1]))
    for y in (1, -4, 2, 6, -3): assert int(np.sign((np.exp(2j * np.pi * y / 5) * np.linalg.eigvals(np.kron(np.eye(2), ad(np.eye(2))))).imag).sum()) == 6


def test_the_outputs():
    t = (HERE / "split_on_the_fibre_out.txt").read_text(); assert "13 leave the cube unturned, 205 do not" in t
    assert "phi = 1/5, the fibre carries the parity (any of the three): 12 of SU(5)'s 24 left; S: Q +2, u +2, d +2, e +2, L +2, nu wall" in t
    w = (HERE / "wave_with_parity_out.txt").read_text().splitlines(); good = [l for l in w if "a control" not in l and l.startswith("LPLPLP")]; assert len(good) == 4
    for l in good: assert re.findall(r"theta = 0\.\d: ([+-]) ", l) == ["+", "+", "-", "-"]
    assert sum("a control" in l and l.count("no wave") == 4 for l in w) == 1 and float(re.search(r"to ([0-9.e-]+)$", w[-1]).group(1)) < 1e-5


def test_the_unturned_runs_are_one_class():
    uc = load("unturned_class"); C = uc.classes(); ker = {(k[0], k[2]) for k in C if k[1] == uc.turn(np.eye(2))}; assert len(C) == 48 and ker == {((1, 0, 0, 1), 1), ((1, 2, 2, 3), -1)}
    n, cusp, order2, order3, mirror = uc.surface(); assert (n, cusp, set(order2), set(order3), set(mirror)) == (24, [4] * 6, {2}, {3}, {2})


def test_the_count_on_every_run():
    mb = load("more_backgrounds"); got = {}
    for n, w in sf.runs(9):
        if abs(abs(np.trace(cp.lift(w))) - 2) > 1e-9: continue
        (_, ca), (_, cb) = sf.fibre_images(w); d, X = mb.solutions(ca, cb); split = [x for x in X if any((5 * y) % 1 for y in x)]; got.setdefault(n, []).append(len(split))
        assert d == len(X) == int(ca[0] + cb[1]) and d % 4 == 0 and sum(all((2 * y) % 1 == 0 for y in x) for x in split) == 3
    assert got[3] == [3] and got[7] == [11] and (min(got[9]), max(got[9]), len(got[9])) == (35, 75, 4)                              # agy-exp's table, M93
    assert "size 13: 28 unturned runs; backgrounds that leave S(U(3) x U(2)), for each choice of T: from 75 to 307" in (HERE / "more_backgrounds_out.txt").read_text()
