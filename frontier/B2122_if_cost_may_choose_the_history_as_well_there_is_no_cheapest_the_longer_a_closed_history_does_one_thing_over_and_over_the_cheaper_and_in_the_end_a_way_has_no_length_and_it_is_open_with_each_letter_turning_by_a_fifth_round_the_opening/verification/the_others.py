"""B2122's weakest step: what all the OTHER closed ways of a history with a long row are worth, beside the short one and what it does over and over. SnapPy's ways up to a length CUT, the phases of the best sharing left out (only sizes: |f| and |m| at their greatest),
so a bound from above on what the others can do.   python3 the_others.py TAIL CUT k..."""
import math, pathlib, sys, warnings; warnings.filterwarnings("ignore")
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import longer_rows as R
import snappy
tail, cut = sys.argv[1], float(sys.argv[2])
for k in map(int, sys.argv[3:]):
    run = "L" * k + tail; M = snappy.Manifold("b++" + R.twice(run)); M.dehn_fill((0, 1)); done = False
    for _ in range(12):
        try: N = snappy.Manifold(M); D = N.dirichlet_domain(); sp = D.length_spectrum_dicts(cut); done = True; break
        except Exception: M.randomize()
    if not done: print(run, "no domain"); continue
    ways = [(complex(s["length"]).real, abs(complex(s["length"]).imag), s["multiplicity"] if "multiplicity" in s.keys() else 1) for s in sp]; l0, x0, _ = min(ways); rest = 0.0; n = 0; short = None
    for l, x, m in ways:
        if any(abs(l - j * l0) < 1e-4 * j for j in range(1, 400)) and l < 60 * l0 and abs(((x - round(l / l0) * x0 + math.pi) % (2 * math.pi)) - math.pi) < 1e-2 or any(abs(l - j * l0) < 2e-4 * j and min(abs(math.remainder(j * x0 - x, 2 * math.pi)), abs(math.remainder(j * x0 + x, 2 * math.pi))) < 0.02 for j in range(1, 60)): continue
        n += m; short = min(short or 9, l); w = 24 * math.sqrt(math.pi) / l**5 * l / (2 * math.sqrt(4 * math.pi) * (math.cosh(l) - math.cos(x))); rest += 2 * m * w * (24 * abs(R.f(l, x)) + 64 * abs(R.m(l, x)))
    q = R.trace(run); print("%-14s short way %.4f worth %.2e | the %4d others up to %.1f: the shortest %.3f, at the very most %.2e together" % (run, l0, R.worth(l0, x0, R.even(q), q), n, cut, short, rest), flush=True)
