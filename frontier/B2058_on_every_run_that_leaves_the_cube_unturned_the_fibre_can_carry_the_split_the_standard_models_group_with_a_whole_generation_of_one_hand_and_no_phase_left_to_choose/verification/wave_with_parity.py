"""P-895: the wave equation with the parity on the fibre. On L P L P L P the bundle R x chi (chi one of the three sign characters) with T acting by e(theta) U is solved directly, and the hand is read off
the solution as in B2056's wave_hands.py; theta = 1/5 and 2/5 are what the five pieces of a generation ask when T is SU(5)'s centre element phi = 1/5. No index theorem. No data.
    python3 wave_with_parity.py [WORD] [PROCESSES]"""
import importlib.util, multiprocessing as mp, pathlib, sys
import numpy as np
H = pathlib.Path(__file__).resolve().parent
def load():
    f = sorted(H.parents[1].glob("B2056_*/verification/wave_hands.py")) + [H.parents[1] / "b2056" / "verification" / "wave_hands.py"]
    s = importlib.util.spec_from_file_location("b2056_wave_hands", f[0]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
wh = load(); _run = {}
def job(a):
    word, chi, th = a
    if word not in _run: _run[word] = (wh.sr.Run(word), wh.turn_matrix(word))
    keep = wh.cp.qi, wh.cp.qj
    try: wh.cp.qi, wh.cp.qj = keep[0] * np.exp(1j * np.pi * chi[0]), keep[1] * np.exp(1j * np.pi * chi[1]); U = keep_lift(word, keep); return chi, th, solve(word, th, U)
    finally: wh.cp.qi, wh.cp.qj = keep
def keep_lift(word, keep):                            # U from the common point itself: on an unturned run it is +-1 and serves every chi
    q = wh.cp.qi, wh.cp.qj; wh.cp.qi, wh.cp.qj = keep
    try: return wh.cp.lift(word)
    finally: wh.cp.qi, wh.cp.qj = q
def solve(word, th, U):
    old = wh.cp.lift; wh.cp.lift = lambda w: U
    try: return wh.hand(*_run[word], th)
    finally: wh.cp.lift = old
def main():
    word = sys.argv[1] if len(sys.argv) > 1 else "LPLPLP"; procs = int(sys.argv[2]) if len(sys.argv) > 2 else 4; CHI = [(0, 0), (1, 0), (0, 1), (1, 1), (0.5, 0)]; TH = (0.2, 0.4, 0.6, 0.8); tasks = [(word, c, t) for c in CHI for t in TH]
    with mp.get_context("spawn").Pool(procs) as p: got = {(c, t): g for c, t, g in p.imap_unordered(job, tasks, chunksize=max(1, len(tasks) // procs))}
    worst = 0.0
    for c in CHI:
        out = []
        for t in TH: s0, s1, m, far = got[c, t]; ok = s0 < 1e-2; worst = max(worst, abs(abs(m) - 1), abs(m.imag), far) if ok else worst; out.append("theta = %.1f: %s (angle %.0e, next %.2f)" % (t, ("+" if m.real > 0 else "-") if ok else "no wave", s0, s1))
        print("%s, chi = %s: %s" % (word, c if c[0] != 0.5 else "a -> i, which the run does not keep (a control)", "; ".join(out)))
    print("m psi = +-psi to %.0e" % worst)
if __name__ == "__main__":
    main()
