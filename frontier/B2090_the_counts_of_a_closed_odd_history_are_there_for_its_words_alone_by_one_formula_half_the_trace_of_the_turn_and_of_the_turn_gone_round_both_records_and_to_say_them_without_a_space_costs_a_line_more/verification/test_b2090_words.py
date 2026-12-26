"""B2090: the program; the loop and an odd run, letter by letter; the formula by hand for one number; planted errors; the seal."""
import hashlib, pathlib, subprocess, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8')
import counts_from_words as c
def test_the_program():
    r = subprocess.run([sys.executable, '-B', str(HERE/'counts_from_words.py')], capture_output=True, text=True, timeout=600); assert r.returncode == 0 and r.stdout == (HERE/'counts_from_words_out.txt').read_text(encoding='utf-8') and r.stdout.count(' 0 against') == 2
def test_the_loop():
    """in the free words: a swap takes a b a^-1 b^-1 to its opposite, an add (b to b a) leaves it"""
    def red(w):
        o = []
        for x in w: o.pop() if o and o[-1] == -x else o.append(x)
        return o
    put = lambda im: red([y for x in (1, 2, -1, -2) for y in (im[x] if x > 0 else [-z for z in reversed(im[-x])])]); assert put({1: [2], 2: [1]}) == [2, 1, -2, -1] and put({1: [1], 2: [2, 1]}) == [1, 2, -1, -2]
def test_by_hand():
    """one number: T is 1 on the start; on steps and rules the trace of the run on the records; on the last rung -(-1): so (1 - t + t + 1)/2 = 1, for the tick with t = 1"""
    A, B, J = c.words('LP', c.one, c.one); assert np.trace(J) % c.P == 1 and c.ladder('LP', c.one, c.one, c.one) == ((1, 0, 0, 0), 1, 1) and c.ladder('LP', c.one, c.one, -c.one) == ((0, 0, 0, 1), -1, -1)
def test_not_kept_and_even():
    """numbers that the run does not keep are refused; an even run has no net"""
    assert c.ladder('LP', np.array([[c.P - 1]]), c.one, c.one) is None and all(c.ladder(w, c.one, c.one, c.one)[1:] == (0, 0) for w in c.runs(6, 0))
def test_three_and_the_seal():
    x = c.ladder('LPLPLP', np.diag([1, -1, -1]), np.diag([-1, 1, -1]), -np.eye(3, dtype=np.int64)); assert x == ((0, 3, 0, 0), -3, -3); h = '30ce0631f65ab6ef9fc47d4dea388d332f30f5c2955db0fc933d31df80f52fd1'
    assert hashlib.sha256((HERE/'sealed'/'WITHOUT_A_SPACE.md').read_bytes()).hexdigest() == h and h in PAGE
