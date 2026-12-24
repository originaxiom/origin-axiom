"""The rule at the common point against the solver, on every closed run up to a size, round the circle of turns. No data.
    python3 solve_all.py SMALLEST LARGEST TURNS PROCESSES [DIGITS]     DIGITS: modes are kept down to 10^-DIGITS at the lowest points"""
import sys, time, multiprocessing as mp, numpy as np
import solve_run as sr, common_point as cp
def job(a):
    m, ths, digits = a; w = "".join("L" * x + "P" for x in m); t = time.time()
    try:
        r = sr.Run(w, digits=digits); out = [(th, *r.angles(th)) for th in ths]
    except Exception as e: return m, None, repr(e)[:110], time.time() - t
    return m, [(th, s, sh[1]) for th, s, sh in out], "", time.time() - t
if __name__ == "__main__":
    lo, hi, n, procs = (int(x) for x in sys.argv[1:5]); digits = float(sys.argv[5]) if len(sys.argv) > 5 else 5.5; t0 = time.time(); ms = [m for k in range(lo, hi + 1) for m in sorted({min(c[i:] + c[:i] for i in range(len(c))) for q in range(1, k + 1, 2) for c in cp.compositions(k, q)})]
    ths = [(i + 0.5) / (2 * n) for i in range(n)]; tasks = [(m, ths[j::4], digits) for m in reversed(ms) for j in range(4)]; res = {m: [] for m in ms}; note = {}
    with mp.get_context("spawn").Pool(procs) as pool:
        for m, out, e, sec in pool.imap_unordered(job, tasks):
            if out is None: note[m] = e
            else: res[m] += out
    tot = alike = 0
    for m in ms:
        w = "".join("L" * x + "P" for x in m); b = np.arccos(min(1, abs(np.trace(cp.lift(w))) / 2)) / 2 / np.pi; rows = sorted(res[m], key=lambda o: o[0])
        if len(rows) < n: print("%-12s not solved: %s" % (w, note.get(m))); continue
        got = [s[0] < 1e-2 for _, s, _ in rows]; want = [abs(th - 0.25) < 0.25 - b for th, _, _ in rows]; ok = sum(g == h for g, h in zip(got, want)); tot += n; alike += ok
        ins, outs = [s[0] for (_, s, _), h in zip(rows, want) if h], [s[0] for (_, s, _), h in zip(rows, want) if not h]
        print("%-12s share by the rule %.3f, found %.3f; alike %d of %d; least angle inside <= %s, outside >= %s; the second >= %.2f; %d modes" % (w, 1 - 4 * b, sum(got) / n, ok, n, "%.0e" % max(ins) if ins else "-", "%.2f" % min(outs) if outs else "-", min(s[1] for _, s, _ in rows), rows[0][2]))
    print("rule and solver alike at %d of %d turns; %d runs solved of %d; %.0f s" % (alike, tot, tot // n, len(ms), time.time() - t0))
