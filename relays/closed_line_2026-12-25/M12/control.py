"""A control that must fail: ladder.py with T taking l to l, not to l turned round. Exits 1 when that is caught."""
import pathlib, subprocess, sys
r = subprocess.run([sys.executable, '-B', 'ladder.py', 'planted'], cwd=pathlib.Path(__file__).resolve().parent, capture_output=True, text=True); last = r.stdout.strip().splitlines()[-1]
print('control: ' + last.split(',')[-2].strip()[-3:] + ' is said when the error is planted'); sys.exit(1 if r.returncode == 1 and ' NO' in last else 0)
