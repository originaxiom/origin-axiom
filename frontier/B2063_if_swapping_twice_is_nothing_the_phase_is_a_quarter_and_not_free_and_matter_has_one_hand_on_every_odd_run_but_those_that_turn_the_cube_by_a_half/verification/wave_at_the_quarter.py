"""The wave equation at the moves' own phases, by main's solver (B2053's), the hand read off the solution (B2056's wave_hands.py). A state of the matter is the common point's doublet, with a parity of the counts on it where the split puts one (Q and L);
T acts by e(theta) times the lift in SU(2). theta = 1/4, 3/4: the swap squares to +1. theta = 0, 1/2: to -1. A parity the run does not keep is a control. No index theorem, no data.
    python3 wave_at_the_quarter.py [PROCESSES]"""
import importlib.util, multiprocessing as mp, pathlib, sys
H = pathlib.Path(__file__).resolve().parent
def load():
    f = sorted(H.parents[1].glob("B2058_*/verification/wave_with_parity.py")) + sorted(pathlib.Path("/Users/dri/origin-axiom/frontier").glob("B2058_*/verification/wave_with_parity.py"))
    s = importlib.util.spec_from_file_location("b2058_wave_with_parity", f[0]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
CASES = [("LP", (0, 0)), ("LLP", (0, 0)), ("LLP", (1, 0)), ("LLP", (0, 1)), ("LLP", (1, 1)), ("LLLP", (0, 0)), ("LPLPLP", (0, 0)), ("LPLPLP", (1, 0))]; TH = (0.25, 0.75, 0.0, 0.5)
def one(a):
    w, c, t = a; m = load(); return (w, c, t), m.job((w, c, t))[2]
if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 4; T = [(w, c, t) for w, c in CASES for t in TH]
    with mp.get_context("spawn").Pool(n) as p: got = dict(p.imap_unordered(one, T))
    for w, c in CASES:
        out = []
        for t in TH:
            s0, s1, m, far = got[w, c, t]; out.append("theta %.2f: %s" % (t, "%s, one wave (angle %.0e, next %.2f, m psi = +-psi to %.0e)" % ("+" if m.real > 0 else "-", s0, s1, max(abs(abs(m) - 1), abs(m.imag))) if s0 < 1e-2 else "no wave (least angle %.2f)" % s0))
        print("%-7s parity %s: %s" % (w, {(0, 0): "none", (1, 0): "of a", (0, 1): "of b", (1, 1): "of both"}[c], "; ".join(out)), flush=True)
