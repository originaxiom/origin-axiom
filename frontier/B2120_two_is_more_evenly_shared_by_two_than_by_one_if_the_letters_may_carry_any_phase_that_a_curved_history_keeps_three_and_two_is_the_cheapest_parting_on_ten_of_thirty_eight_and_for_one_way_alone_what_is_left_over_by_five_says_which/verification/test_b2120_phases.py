"""B2120's lock: for one way alone the most even sharing is the cheapest (every sharing, some n and turnings; and the proof's step, on numbers); the eight histories, one of them again; the whole numbers of the longest rows; the sealed page."""
import hashlib, itertools, math, pathlib, subprocess, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8"); sys.path.insert(0, str(HERE))
import one_way as W


def test_one_way_alone():
    for n in (7, 10, 13, 16, 22, 27, 32):
        K, a, b = W.sharings(n)
        for d in (0, 40, 80, 105):
            F, M = W.f(0.25, math.radians(d)), W.m(0.25, math.radians(d)); k = tuple(int(z) for z in K[int(np.argmax(np.round(F * a - 2 * M * b, 9)))]); assert W.even(n) in (k, tuple(sorted((n - z) % n for z in k)))
        assert W.parting(W.even(n)) == W.PART[n % 5]
    kept = (HERE / "one_way_out.txt").read_text(encoding="utf-8"); assert kept.count("the most even on 43 of 43") == 12 and "no phase: 43" in kept and "-11.0902" in kept


def test_the_step_of_the_proof():
    """moving one part from a letter that has two more than another makes the product of the cosines greater"""
    for n in (9, 14, 23):
        for k in itertools.combinations_with_replacement(range(-(n // 2) + 1, n // 2 + 1), 5):
            if sum(k) != n: continue
            P = lambda q: math.prod(2 * math.cos(math.pi * z / n) for z in q); hi, lo = max(k), min(k)
            if hi - lo >= 2: q = list(k); q.remove(hi); q.remove(lo); assert P(q + [hi - 1, lo + 1]) > P(k) - 1e-12


def test_the_whole_numbers():
    r = subprocess.run([sys.executable, "-B", str(HERE / "own_phases.py")], capture_output=True, text=True, timeout=120); assert r.returncode == 0 and r.stdout == (HERE / "own_phases_out.txt").read_text(encoding="utf-8")
    assert "by the trace 10 of 14, by the way's own phases 9 of 14" in r.stdout and "**On sm3's fourteen it is right on nine, and the trace on ten.**" in PAGE


def test_the_eight_histories_as_kept():
    kept = (HERE / "phases_again_out.txt").read_text(encoding="utf-8").splitlines(); assert len(kept) == 8
    want = {"FLFLFLLL": "4+1", "LLFFLFFF": "5 alike", "LLFLLFLF": "4+1", "FFFFFL": "4+1", "LFLFFFF": "5, no phase", "LLFLFFFF": "3+2", "LFLFLF": "5, no phase", "LFLFLFFF": "4+1"}
    for l in kept: assert l.split("cheapest ")[1].split("|")[0].strip() == want[l.split()[0]]
    r = subprocess.run([sys.executable, "-B", str(HERE / "phases_again.py")], capture_output=True, text=True, timeout=600); assert r.returncode == 0, r.stderr[-500:]          # the program itself, whole, on the lists of B2113
    head = lambda ls: [l.split("| behind it")[0] for l in ls]; assert head(r.stdout.splitlines()) == head(kept)
    row = next(l for l in kept if l.startswith("LLFLFFFF")); assert "has  8 phases" in row and "3+1+1 206" in row and "by 206 before the next" in PAGE


def test_the_seal():
    assert hashlib.sha256((HERE / "sealed/WHAT_IS_LEFT_OVER_PARTS_THE_LETTERS.md").read_bytes()).hexdigest() == "df83f4933419bb608d7c6caa4eccea7dd2700c0a107a0f96aff84ae2ad3048c5"
    assert "sm3's" in PAGE and "0 of 19" in PAGE and "**There is still no reason for three and two.**" in PAGE


def test_the_plate():
    import importlib.util                                      # by its own name, and the picture is what the program draws
    s = importlib.util.spec_from_file_location("b2120_plate", HERE / "plate_left_over.py"); q = importlib.util.module_from_spec(s); s.loader.exec_module(q)
    assert (HERE.parent / "figures" / "what-is-left-over-by-five.svg").read_text(encoding="utf-8") == q.svg() + "\n" and "figures/what-is-left-over-by-five.svg" in PAGE
    assert q.rule() == W.PART and [sorted(q.shared(n)) for n in range(5, 48)] == [sorted(W.even(n)) for n in range(5, 48)]
    assert sum(v for _, v in q.census()) == 38 and [v for _, v in q.census()] == [18, 10, 4, 4, 2]
