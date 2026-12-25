"""K3, the second computation: the failing control. One planted error is put into decisive.py's run: the closing
relation T^(2n) = 1 is left out of every group (python3 decisive.py --plant open), so that the open run is computed
where the closed one is claimed. The trivial line then has dimension 1 and not 0, the abelianisation is infinite, and
the filed table is not found again.
Exit 1, with a last line opening "CONTROL FAILS:", when the claim does not come out (as it must not); exit 0 when it
does come out (the control would then be worthless); exit 3 for a run that did not complete."""
import pathlib
import subprocess
import sys

here = pathlib.Path(__file__).resolve().parent
r = subprocess.run([sys.executable, str(here / "decisive.py"), "--plant", "open"], capture_output=True, text=True)
lines = r.stdout.strip().splitlines()
if r.returncode not in (0, 1) or not lines or not lines[-1].startswith("RESULT:"):
    print("CONTROL INVALID: the run did not complete")
    sys.exit(3)
bad = [x for x in lines if x.startswith("DECISIVE:") and x.endswith("DOES NOT HOLD")]
print("planted error: the relation T^(2n) = 1 left out of every group")
print("lines of decisive.py that do not hold with it: %d of %d" % (len(bad), sum(1 for x in lines if x.startswith("DECISIVE:"))))
for x in bad[:3]:
    print("   " + x[:150])
if r.returncode == 0:
    print("CONTROL DID NOT FAIL: the claim comes out with the closing relation left out")
    sys.exit(0)
print("CONTROL FAILS: as it must, without T^(2n) = 1 the filed table is not found again")
sys.exit(1)
