"""K3, the hostile reader: what the two decisive scripts and the two controls can and cannot catch.

Reads and runs (and changes nothing in) ../first/decisive.py, ../first/control.py, ../second/decisive.py,
../second/control.py. No file is written in those folders: python is started with -B.

1. Both decisive scripts are run; exit status and the hash of what they print, against the kept outputs.
2. Both controls are run; the exit status must be 1.
3. first/decisive.py prints its results and asserts only its method. Here its bundles are handed over with the names
   V and S exchanged (so that the line "V" is computed with T -> +C and the line "S" with T -> -C) and nothing else
   changed. If the script's own tests still pass, its exit status says nothing about the table.
4. second/control.py plants "the closing relation left out". Here the planted run is made and the lines that still
   hold under the planted error are listed: a control cannot fail on those.

    python3 own_controls.py > own_controls_out.txt        (about half a minute)
"""
import hashlib
import importlib.util
import os
import pathlib
import subprocess
import sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
K3 = HERE.parent


def run(folder, script, *args):
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")          # the scripts' own child processes write no bytecode either
    r = subprocess.run([sys.executable, "-B", str(K3 / folder / script), *args], capture_output=True, text=True,
                       cwd=str(K3 / folder), env=env)
    return r.returncode, r.stdout


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def main():
    bad = 0
    print("1. the decisive scripts")
    for folder in ("first", "second"):
        code, out = run(folder, "decisive.py")
        kept = (K3 / folder / "decisive_out.txt").read_text(encoding="utf-8")
        same = out == kept
        bad += (code != 0) or (not same)
        print("   %s/decisive.py: exit %d; %d lines; what it prints is the kept decisive_out.txt, byte for byte: %s; SHA-256 of the script %s..., of the output %s..."
              % (folder, code, len(out.splitlines()), same, sha((K3 / folder / "decisive.py").read_text(encoding="utf-8")), sha(out)))
    print("2. the controls")
    for folder in ("first", "second"):
        code, out = run(folder, "control.py")
        bad += code != 1
        print("   %s/control.py: exit %d; last line: %s" % (folder, code, out.strip().splitlines()[-1]))

    print("3. first/decisive.py with the names V and S exchanged")
    spec = importlib.util.spec_from_file_location("first_decisive", K3 / "first" / "decisive.py")
    d = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(d)
    d.REACH_ADDS = d.MAX_ADDS
    sound, sound_faults, _ = d.compute()
    original = d.bundles

    def exchanged(run_name, c):
        b = original(run_name, c)
        b["V"], b["S"] = b["S"], b["V"]
        return b
    d.bundles = exchanged
    lines, faults, _ = d.compute()
    d.bundles = original
    tick_sound = " ".join(next(x for x in sound if x.startswith("run F ")).split())
    tick_wrong = " ".join(next(x for x in lines if x.startswith("run F ")).split())
    print("   sound:     %s   (tests of the method that failed: %d)" % (tick_sound, len(sound_faults)))
    print("   exchanged: %s   (tests of the method that failed: %d)" % (tick_wrong, len(faults)))
    print("   lines that differ from the sound ones: %d of %d; the exit status the script would give: %d"
          % (sum(1 for x, y in zip(sound, lines) if x != y), len(sound), 1 if faults else 0))

    print("4. second/decisive.py with its control's planted error (the closing relation left out)")
    code, out = run("second", "decisive.py", "--plant", "open")
    dec = [x for x in out.splitlines() if x.startswith("DECISIVE:")]
    hold = [x for x in dec if not x.endswith("DOES NOT HOLD")]
    print("   exit %d; lines: %d; that do not hold: %d; that still hold: %d" % (code, len(dec), len(dec) - len(hold), len(hold)))
    for x in hold:
        print("   still holds: " + x[:150])
    print("")
    print("faults of this script (a decisive script that does not reproduce, a control that does not exit 1): %d" % bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
