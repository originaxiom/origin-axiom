"""B2042: every configuration of the arc, run with cm_waves.py, four at a time; writes cm_run.txt. About five minutes."""
import os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = [("the validation: the twelfth roots, m = 2 sqrt-3", "-1 1 1 1 6,12"), ("the validation, loxodromic", "-1 1 1 1 12 12"),
        ("sqrt2 (d = 2), m = 4", "2 2 0 1 4,8,16,32"), ("sqrt2, loxodromic", "2 2 0 1 32 12"),
        ("sqrt6 (d = -2), m = 4", "-2 2 0 1 4,8,16,32"), ("sqrt6, loxodromic", "-2 2 0 1 16 12")]
def one(r):
    name, args = r; out = subprocess.run([sys.executable, "-B", os.path.join(HERE, "cm_waves.py"), *args.split()], capture_output=True, text=True, env={**os.environ, "OMP_NUM_THREADS": "1"})
    return "## %s (cm_waves.py %s)\n%s%s" % (name, args, out.stdout, out.stderr[-500:])
if __name__ == "__main__":
    with ThreadPoolExecutor(4) as ex: res = list(ex.map(one, RUNS))
    open(os.path.join(HERE, "cm_run.txt"), "w").write("\n".join(res)); print("\n".join(res))
