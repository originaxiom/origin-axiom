"""B2071's lock: each script gives its kept output, and the outputs say what the page says."""
import hashlib, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")
def same(n): r = subprocess.run([sys.executable, "-B", str(HERE / (n + ".py"))], capture_output=True, text=True, timeout=600); assert r.returncode == 0, r.stderr[-500:]; assert r.stdout == (HERE / (n + "_out.txt")).read_text(encoding="utf-8"); return r.stdout.splitlines()


def test_one_wave_on_every_odd_run():
    a = same("one_wave_every_run"); assert "123 cases" in a[0] and a[0].endswith("except: []") and "[(0, 0, 1, 0), (1, 0, 0, 0)]" in a[1]


def test_no_field_for_any_axis():
    a = same("no_field_any_axis"); assert len(a) == 8 and all("no anomaly: 1 ['no field, 15 hands']" in l for l in a[:7]) and a[7].endswith("1, and there T is 1 on the whole five: True")
    for l in a[:7]: n, closing, empty = l.split(":")[0].split()[-1], l.split(":")[1].split()[0], l.split()[-1]; assert "| %s | %s | **1, no field** | %s |" % ("none" if n == "1" else n, closing, empty) in PAGE


def test_a_direction():
    a = same("a_direction"); assert "[-3.0, -1.0, -1.0" in a[0] and a[1].endswith("[0, 3, 0, 0]; even less odd: -3") and a[2].endswith("[0, 1, 0, 0]; even less odd: -1")


def test_the_seal():
    assert hashlib.sha256((HERE / "sealed/MATTER_IS_THE_FORMS.md").read_bytes()).hexdigest() == "32ce175a5637b95f72bea2c5d5da279ca5fbb6864842ae32c4a71465d63e881b"


def test_the_proof_in_two_lines():
    a = same("two_lines"); assert a[0].endswith("6*(a5 - b45)") and a[1].endswith("14 ; what is left: all equal") and a[2].endswith(" 0") and a[3].endswith("exceptions: []")
