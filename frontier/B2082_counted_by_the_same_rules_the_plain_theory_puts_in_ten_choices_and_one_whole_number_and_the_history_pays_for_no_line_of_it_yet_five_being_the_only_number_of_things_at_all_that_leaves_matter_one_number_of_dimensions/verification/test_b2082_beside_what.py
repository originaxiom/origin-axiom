"""B2082: the numbers of dimensions for every number of things, by the program and once more state by state; the page's tables; main's seal."""
import hashlib, itertools, pathlib, re, subprocess, sys
import pytest
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import beside_what as bw
PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8')
def run(*a): return subprocess.run([sys.executable, '-B', str(HERE/'beside_what.py'), *a], capture_output=True, text=True, timeout=600)
def test_the_program_and_its_control():
    r = run(); assert r.returncode == 0 and r.stdout == (HERE/'beside_what_out.txt').read_text(encoding='utf-8')
    assert run('--control').returncode == 1          # one state of the ten with the other hand
def states(n): return [s for k in range(0, n + 1, 2) for s in itertools.combinations(range(n), k)]
def by_states(n, D, hand=lambda s: 1):
    """no part of degree D/2 + 1, D/2 - 1, ... left, summed over the states themselves in whole numbers"""
    return not any(sum(hand(s)*sum(x[i] for i in s)**m for s in states(n)) for x in bw.points(n) for m in range(D//2 + 1, -1, -2))
def test_state_by_state():
    """Theorem 1 another way, up to eight things: only five leaves exactly one number of dimensions"""
    got = {n: [D for D in range(2, 17, 2) if by_states(n, D)] for n in range(1, 9)}
    assert got == {n: bw.told(n, 16) for n in got} and [n for n in got if len(got[n]) == 1] == [5] and got[5] == [4]
def test_a_field_along_the_history():
    """Theorem 2 in four dimensions, state by state: with k signs turned along the history; only for five things does nothing but no field stand"""
    got = {n: [k for k in range(0, n + 1, 2) if by_states(n, 4, lambda s: (-1)**sum(i < k for i in s))] for n in range(2, 9)}
    assert [n for n in got if got[n] == [0]] == [5] and got[3] == [] and got[7] == [0, 2] and all(got[n] == list(range(0, n + 1, 2)) for n in (2, 4, 6, 8))
def test_the_proof_leans_on_nothing_else():
    """the count told for every odd number is (N - 3)/2, and one only for five; for the spinors the same but for one thing"""
    assert all(len(bw.told(n, 4*n)) == (n - 3)//2 for n in range(3, 200, 2)) and [n for n in range(1, 200) if len(bw.told(n, 800)) == 1] == [5] == [n for n in range(1, 200) if len(bw.told_spin(n, 800)) == 1]
def test_the_twins():
    """ten lines with a twin and six without are the sixteen of the board as it stood, each once"""
    rows = re.findall(r'^\| (\d+) \| .* \| (E\d\d)', PAGE, re.M); twins = [e for _, e in rows]; assert [int(n) for n, _ in rows] == list(range(1, 11)) and len(set(twins)) == 10
    none = re.findall(r'\((E\d\d)\)', next(l for l in PAGE.splitlines() if l.startswith('**Six lines of the board have no twin:**'))); assert len(none) == 6 and sorted(twins + none) == ['E%02d' % i for i in range(1, 18) if i != 11]
def test_the_standard_models_own_table():
    assert bw.table(1) == bw.table(3) == 0 and all(bw.table(m) > 0 for m in [0, 2] + list(range(4, 40))) and sum(n for n, _ in bw.SM.values()) == 15
    assert not any(bw.sick(bw.LEAST)) and any(bw.sick(bw.LEAST[:-1])) and 'fourteen states feel all three forces' in PAGE
def test_the_seal():
    b = (HERE/'sealed'/'THE_SAME_COUNT_FOR_THE_PLAIN_THEORY.md').read_bytes(); h = hashlib.sha256(b).hexdigest(); assert h == '200b09849dfb33e8d651b13a87a87fe61b99318c13b280c8032476291e19105b' and h in PAGE and b'**Ten choices and one whole number.**' in b and '**Ten choices and one whole number.**' in PAGE
