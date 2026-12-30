"""B996, for every m (the builder, row 2627): two metallic words in three reach the whole of SL(2, 3), by m mod 3."""
import pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent


def test_every_m_goes_by_m_mod_three():
    r = subprocess.run([sys.executable, "-B", str(HERE / "b996_every_m.py")], capture_output=True, text=True, timeout=60); assert r.returncode == 0 and "m = 1..7, as B996 ran: 5 of 7 give 2T" in r.stdout
    sys.path.insert(0, str(HERE)); import b996_every_m as b
    assert [b.gen(m) for m in (1, 2, 3)] == [24, 24, 1] and all(b.gen(m) == b.gen(m % 3 + 3) for m in range(3, 40))
