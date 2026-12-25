"""2026-12-23 (main's M139; register row P-885): scripts/waves/flow.py, a second route to the flow of a wave on the figure-eight.

B2037's flow is the flux of the wave's current through the fibre, over its norm; B2037 sums it over the faces of two ideal
tetrahedra and has it in closed form, 1.3873960. The tool here integrates over the Ford domain of the one cusp, with B2037's
code unread. Held here: the closed form, on a wave found from the symmetry alone; the domain, by its volume; the answer's
independence of every choice made (the bundle's basis, the words of the faces, the combination of several waves); a wave in
a bundle that is not abelian (B2040's); and that what is not a wave is refused. No data."""
import importlib.util
import json
import math
import pathlib
import subprocess
import sys

import numpy as np
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
TOOL = ROOT / "scripts" / "waves" / "flow.py"
spec = importlib.util.spec_from_file_location("wave_flow_for_m139", TOOL)
F = importlib.util.module_from_spec(spec)
sys.dont_write_bytecode = True
spec.loader.exec_module(F)

VOLUME = 2.029883212819307                                             # the figure-eight's
CLOSED = 3 * math.gamma(1 / 3) ** 6 / (8 * 2 ** (2 / 3) * math.pi ** 3 * VOLUME)       # B2037's closed form


def _law(wave, w):
    """what the section law under the word w leaves over, at points of w's own hemisphere"""
    g = F.word(w)
    x, y, _ = F.hexagon(3)
    z, t = -g[1, 1] / g[1, 0] + x + 1j * y, np.sqrt(1 - x * x - y * y)
    z1, t1 = F.move(g, z, t)
    turned = np.einsum("de,pst,pet->pds", F.word(w, wave.images), F.rotation(g, z, t), wave.u(z, t) * t[:, None, None])
    return (wave.u(z1, t1) * t1[:, None, None] - turned).ravel()


@pytest.fixture(scope="module")
def first():
    """the terms of the first wave: t sum of phi(x) (x, conj x) exp(...) over Z[w], phi an odd function on Z[w]/4. The six
    values of phi are found as the one solution of the section law, no table of them read"""
    reps = [(p, q) for p in range(4) for q in range(4) if (p, q) < ((-p) % 4, (-q) % 4)]
    assert len(reps) == 6

    def terms(phi):
        value = dict(zip(reps, phi))
        out = []
        for p in range(-10, 11):
            for q in range(-10, 11):
                r, m = (p % 4, q % 4), ((-p) % 4, (-q) % 4)
                v = value.get(r, 0) - value.get(m, 0)
                if (p, q) > (0, 0) and abs(v) > 1e-12 and p * p - p * q + q * q <= 60:
                    x = p + q * F.W
                    out.append((1j * math.pi * np.conj(x) ** 2 / (2 * math.sqrt(3)), [v * x]))
        return out
    rows = []
    for i in range(6):
        wave = F.Wave([[1]], [[1]], terms([j == i for j in range(6)]))
        along = np.array([0.1 + 0.2j, -0.2 + 0.9j, 0.3 - 0.4j]), np.full(3, 0.9)
        shifted = (wave.u(along[0] + 1, along[1]) - wave.u(*along)).ravel()
        rows.append(np.concatenate([_law(wave, w) for _, w in F.FACES] + [shifted]))
    _, s, vh = np.linalg.svd(np.array(rows).T, full_matrices=False)
    assert s[-1] < 1e-10 * s[0] < s[-2]                                  # one wave, and only one
    phi = vh[-1].conj()
    return terms(phi / phi[np.argmax(abs(phi))])


def other_hand(terms):
    """the same wave's charge conjugate, i sigma_2 conj(Psi), in the same form"""
    return [(-k, np.conj(c) * np.conj(-1j * k / abs(k))) for k, c in terms]


def test_the_domain_is_the_figure_eight_s():
    x, y, wt = F.hexagon(16)
    assert abs(4 * float((wt / (2 * (1 - x * x - y * y))).sum()) - VOLUME) < 1e-12
    assert abs(float(wt.sum()) - math.sqrt(3) / 2) < 1e-14                  # and one period of the cusp is four hexagons
    centres = [F._in_cell(c) for c, _ in F.FACES]
    assert min(abs(a - b) for i, a in enumerate(centres) for b in centres[:i]) > 0.99
    pairs = F.partners(F.FACES)
    assert [pairs[i] for i in pairs] == [0, 1, 2, 3] and all(i != j for i, j in enumerate(pairs))      # paired, two and two
    for c, w in F.FACES:                                                    # each face goes onto a unit hemisphere
        z, t = F.move(F.word(w), c + 0.2 + 0.1j, math.sqrt(1 - 0.05))
        g = F.word(w)
        assert abs(abs(z - g[0, 0] / g[1, 0]) ** 2 + t * t - 1) < 1e-12


def test_the_first_wave_s_flow_is_the_closed_form(first):
    got = F.flow([[1]], [[1]], first)
    assert abs(CLOSED - 1.3873960) < 5e-8                                   # B2037's number
    assert abs(got["flow"] - CLOSED) < 1e-12, got
    assert max(got["misses"].values()) < 1e-10
    back = F.flow([[1]], [[1]], other_hand(first))
    assert abs(back["flow"] + CLOSED) < 1e-12 and abs(back["norm"] - got["norm"]) < 1e-12      # the other hand, the other sign
    assert abs(F.flow([[1]], [[1]], [(k, [2j * c[0]]) for k, c in first])["flow"] - CLOSED) < 1e-12


def test_the_flow_does_not_depend_on_the_words_chosen_for_the_faces(first, monkeypatch):
    lw = F.longitude_word()
    for before in ("a", "AA", lw, lw + "a"):
        faces = [(c, before + w) for c, w in F.FACES]                     # the same face, carried on by a move of the cusp
        monkeypatch.setattr(F, "FACES", faces)
        assert abs(F.flow([[1]], [[1]], first)["flow"] - CLOSED) < 1e-12, before
        monkeypatch.undo()


def test_several_waves_and_a_turned_basis(first):
    rng = np.random.default_rng(3)
    u, _ = np.linalg.qr(rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)))
    left = [(k, u @ [c[0], 0]) for k, c in first]
    right = [(k, u @ [0, c[0]]) for k, c in other_hand(first)]
    turned = lambda s: [(k, s * np.asarray(c)) for k, c in right]
    one = np.eye(2)
    for angle in (0.3, 1.1):
        mixed = [(k, math.cos(angle) * c) for k, c in left] + turned(math.sin(angle))
        assert abs(F.flow(one, one, mixed, n=12)["flow"] - math.cos(2 * angle) * CLOSED) < 1e-11
    # in one line bundle the two hands' currents have cross terms; the flows of the pair do not see the basis
    a, b = first, other_hand(first)
    mix = lambda p, q: [(k, [p * c[0]]) for k, c in a] + [(k, [q * c[0]]) for k, c in b]
    norm = F.flow([[1]], [[1]], first)["norm"]
    for m in (np.eye(2), np.array([[1, 0.4j], [0.3 + 0.2j, 1]])):         # the second basis is not orthogonal
        values, f, g = F.flows([[1]], [[1]], [mix(*row) for row in m], n=10)
        assert abs(values - [-CLOSED, CLOSED]).max() < 1e-9
        assert abs(g - norm * m.conj() @ m.T).max() < 1e-9                 # the two hands are orthogonal, of one norm
        assert abs(f - norm * CLOSED * m.conj() @ np.diag([1, -1]) @ m.T).max() < 1e-9


SECOND = """
import glob, json, sys
for arc in ("B2035", "B2038", "B2040"):
    sys.path.insert(0, glob.glob("frontier/%s_*/verification" % arc)[0])
from table import T2, scale
from twelfth import coefficient
pair = lambda v: [complex(v).real, complex(v).imag]
R = scale(T2, -1)
print(json.dumps({"a": [[pair(v) for v in r] for r in R["a"]], "b": [[pair(v) for v in r] for r in R["b"]], "c": [
    [j, x, y, pair(coefficient(x, y))] for j, s in enumerate((-1, 1)) for x in range(-26, 27) for y in range(-14, 15, 2)
    if (x - s) % 6 == 0 and x * x + 3 * y * y <= 600]}))
"""


@pytest.fixture(scope="module")
def second():
    """B2040's coefficients and B2038's bundle, read in a process of their own: the arcs' modules have common names, and stay out
    of this one (main's M96)"""
    r = subprocess.run([sys.executable, "-B", "-c", SECOND], cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-500:]
    return json.loads(r.stdout)


def test_b2040_s_wave_in_the_doublet_of_2t_has_no_current_so_no_flow(second, monkeypatch):
    """a bundle that is not abelian: B2040's coefficients, the two parts' ratio found from the section law"""
    a, b, _ = F.read(dict(second, terms=[]))
    lw = F.longitude_word()
    _, v = np.linalg.eig(a + 0.314159 * F.word(lw, {"a": a, "b": b, "A": np.linalg.inv(a), "B": np.linalg.inv(b)}))
    part = [[], []]
    for j, x, y, c in second["c"]:
        k = complex(x, y * math.sqrt(3)) * math.pi / 3
        if abs(complex(*c)) > 1e-9:
            part[j].append((k, complex(*c) / abs(k) ** 0.5 * v[:, j]))
    _, s, vh = np.linalg.svd(np.array([np.concatenate([_law(F.Wave(a, b, p), w) for _, w in F.FACES]) for p in part]).T,
                             full_matrices=False)
    assert s[1] < 1e-8 * s[0]
    wave = [(k, vh[1].conj()[j] * q) for j, p in enumerate(part) for k, q in p]
    got = F.flow(a, b, wave)
    assert got["rank"] == 2 and got["misses"]["section"] < 1e-7 and abs(got["flow"]) < 1e-9, got
    # the doublet and the spinor together carry a real structure (B2038) and the wave is the only one, so it is real, and the
    # current of a real wave vanishes at every point
    z, t = np.array([0.1 + 0.3j, 0.45 + 1.2j, -0.2 + 2.6j]), np.array([0.9, 1.1, 0.95])
    u = F.Wave(a, b, wave).u(z, t)
    assert (np.linalg.norm(F.current(u), axis=1) < 1e-9 * (abs(u) ** 2).sum((1, 2))).all()
    # one part alone, or the wrong spin structure, is no section
    for bundle, terms in (((a, b), [(k, vh[1].conj()[0] * q) for k, q in part[0]]), ((-a, -b), wave)):
        with pytest.raises(F.NotAWave):
            F.flow(*bundle, terms)
    # the partners' check is one of its own: with the phases scrambled the four faces still total zero, and the partners do not
    # give back what they take, so the series is refused even with the section law passed over
    rng = np.random.default_rng(1)
    scrambled = [(k, np.exp(6j * rng.uniform()) * q) for k, q in wave]
    out = F.integrals(F.Wave(a, b, scrambled), 10)["out"]
    assert abs(sum(out)) < 1e-12 and max(map(abs, out)) > 1e-3 * got["norm"]
    monkeypatch.setattr(F.Wave, "section_miss", lambda self, n=6: 0.0)
    with pytest.raises(F.NotAWave, match="does not come back by its partner"):
        F.flow(a, b, scrambled)


def test_what_is_not_a_wave_is_refused(first):
    k0, c0 = first[0]
    small = max(first, key=lambda t: -abs(t[0]))
    broken = [(k, [1.001 * c[0]] if k == small[0] else c) for k, c in first]
    for a, b, terms, words in (
            ([[1]], [[1]], broken, "not a section"),
            ([[1]], [[1]], [small], "not a section"),
            ([[-1]], [[-1]], first, "not an eigenvector"),
            ([[1]], [[1]], first + [(k0 * 1.01, c0)], "not an eigenvector"),
            ([[1.01]], [[1]], first, "not unitary"),
            ([[1]], [[1]], first + [(0, [1])], "frequency zero"),
            (np.eye(2), np.eye(2), first, "the bundle's rank, 2"),
            ([[1, 0]], [[1, 0]], first, "not square")):
        with pytest.raises(F.NotAWave, match=words):
            F.flow(a, b, terms)
    with pytest.raises(F.NotAWave, match="quadrature is not fine enough"):
        F.flow([[1]], [[1]], first, n=5, tol=1e-9)


def test_the_command_reads_a_file_and_says_what_it_checked(first, tmp_path):
    pair = lambda v: [complex(v).real, complex(v).imag]
    f = tmp_path / "wave.json"
    run = lambda *a: subprocess.run([sys.executable, "-B", str(TOOL), *a], capture_output=True, text=True)
    f.write_text(json.dumps({"a": [[1]], "b": [[[1, 0]]], "terms": [[pair(k), [pair(v) for v in c]] for k, c in first]}))
    r = run(str(f))
    assert r.returncode == 0 and r.stdout.startswith("flow 1.3873959736, norm "), r.stdout + r.stderr
    assert "partners" in r.stdout
    f.write_text(json.dumps({"a": [[-1]], "b": [[-1]], "terms": [[pair(k), [pair(v) for v in c]] for k, c in first]}))
    r = run(str(f))
    assert r.returncode == 1 and r.stdout.startswith("refused: a term is not an eigenvector") and not r.stderr
    f.write_text("{")
    assert run(str(f)).returncode == 1 and run().returncode == 1 and "THE ROUTE" in run().stdout


def test_the_wave_tools_find_their_neighbour_by_its_path():
    """found 2026-12-25 by the closed line's session: tests/test_b540.py puts another arc's flow.py on the path first, and the wave tools' bare `import flow` took it;
    the whole suite then stopped at collection. The tools must hold their own module whatever is called `flow` already."""
    import subprocess, sys, pathlib
    root = pathlib.Path(__file__).resolve().parents[1]
    code = ("import sys, types; sys.modules['flow'] = types.ModuleType('flow'); sys.path.insert(0, 'scripts/waves'); import bundles, zero_modes; "
            "assert hasattr(bundles.F, 'LONGITUDE') and hasattr(zero_modes.F, 'LONGITUDE'); print('ok')")
    r = subprocess.run([sys.executable, "-B", "-c", code], capture_output=True, text=True, cwd=root); assert r.stdout.strip() == "ok", r.stderr[-600:]
