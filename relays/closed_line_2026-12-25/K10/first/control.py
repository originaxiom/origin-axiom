"""A control that must fail: decisive.py with the permanent planted in place of the determinant (it does not turn with the frame, so five ticks no longer gives 0). Exits 1 when that is caught."""
import pathlib, subprocess, sys
r = subprocess.run([sys.executable, '-B', 'decisive.py', 'planted'], cwd=pathlib.Path(__file__).resolve().parent, capture_output=True, text=True)
print('control: with the permanent planted the decisive script says: %s' % r.stdout.strip().splitlines()[-1]); sys.exit(1 if r.returncode == 1 and 'NO' in r.stdout.splitlines()[-1] else 0)
