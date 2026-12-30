"""B2131: the kept run again; the ring's worth by hand; main's 71 histories against the SM seat's; the counts of the table. (three_partings.py needs SnapPy and is not run here.)"""
import pathlib, re, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")
LINE = re.compile(r"(\S+)\s+volume (\S+) .*whole (\S+) \| two (\S+) \| four (\S+)")
ROW = [(m[1], *map(float, m.groups()[1:])) for m in map(LINE.match, (HERE / "all_71.txt").read_text(encoding="utf-8").splitlines()) if m]


def test_the_kept_run():
    r = subprocess.run([sys.executable, "-B", str(HERE / "which_has_a_floor.py")], capture_output=True, text=True, timeout=60); assert r.returncode == 0 and r.stdout == (HERE / "which_has_a_floor_out.txt").read_text(encoding="utf-8")


def test_the_ring_by_hand():
    """odd rounds: two letters, 5 (1 - 1) = 0; four, 5 (9 - 1) = 40. even rounds: 5 x 24 - 24 x 32 = - 648, with 1/2^7 before it"""
    z = sum(n**-7. for n in range(1, 60)); assert 5 * 24 - 24 * 32 == -648 and abs(-648 * z / 128 + 5.10) < .01 and abs(40 * z * 127 / 128 - 648 * z / 128 - 34.9) < .05


def test_gravitys_waves():
    """sm3's: 14 more on every round. odd rounds 14 with two letters, 54 with four; even rounds - 634"""
    z = sum(n**-7. for n in range(1, 60)); ring = lambda odd: z * (odd * 127 / 128 - 634 / 128); assert abs(ring(14) - 9.01) < .01 and abs(ring(54) - 49.03) < .02 and abs(ring(-634) + 639.3) < .1 and 7 * 4 // 2 == 14 and "SECTIONS 2 AND 3 HAVE FALLEN" in PAGE


def test_the_seats_list():
    first = lambda r: min(r[i:] + r[:i] for i in range(len(r)) if r[i - 1] == "F"); seat, mine = {}, {}
    for l in (HERE / "the_seats_71.txt").read_text(encoding="utf-8").splitlines():
        m = re.match(r"(\S+)\s.*worth ([-\d ]+)\|", l); seat[first(m[1])] = sorted(map(float, m[2].split()))
    for r, vol, whole, two, four in ROW: mine.setdefault(first(r), []).append(two - 1.456 * vol)          # a place's own part, which the seat has with it
    assert len(mine) == 71 and mine.keys() == seat.keys()
    for k in seat: assert len(mine[k]) == len(seat[k]) and all(abs(x - y) <= max(15, .002 * abs(x)) for x, y in zip(sorted(mine[k]), seat[k])), k


def test_the_table():
    assert len(ROW) == 93 and sum(four > max(whole, two) for _, _, whole, two, four in ROW) == 88 and sum(two > whole for _, _, whole, two, _ in ROW) == 84
    assert max(x[3] for x in ROW) == 55264 and max(x[2] for x in ROW) == 3847
    best = [max(x[4] for x in ROW if max(map(len, x[0].split("F"))) == k) for k in range(1, 8)]; assert best == sorted(best) and best[-1] > 1e8


def test_with_a_shortest_length_two_never_wins():
    rows = [[tuple(map(float, x.split())) for x in l.split("|")[1:]] for l in (HERE / "with_a_shortest_length_71.txt").read_text(encoding="utf-8").splitlines()]
    assert len(rows) == 93 and all(len(r) == 8 for r in rows)
    best = [tuple(max(r[i][j] for r in rows) for j in range(3)) for i in range(8)]                      # none, two, four, for 0.003, .05, .1, .15, .2, .3, .4, .5
    assert best[0][:2] == (3847, 55264) and best[2] == (3847, 24358, 249398) and best[6] == (517, 232, 468) and best[7] == (222, 91, 173)
    assert all(c[1] < max(c) for r in rows for c in r)                                                 # history by history, and not only for the best (Review 104)
    assert all(b[1] < max(b) for b in best) and [max(range(3), key=lambda j: b[j]) for b in best] == [2, 2, 2, 2, 2, 2, 0, 0]


def test_the_page():
    for s in ("It hangs on no fine number.", "shorter than the shortest length", "Two is never the cheapest, whatever is put in.", "That line 14 has gone.", "attacked", "0 of 19"): assert s in PAGE, s
