"""Leave most of the rings out, by lot: do the others still say how large a ring is? All rings of l and r with a trace of at most X, and a third of them, and a tenth, taken by lot; crossings for a ring's size and theirs, for seven
rings (B2107, section 1; a cold reader of Review 102 had asked).     python3 none_matters.py [X]"""
import pathlib, random, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import counted as c
def lines(X=100, seed=1):
    R = c.rings(X); lot = random.Random(seed); out = []
    for name, T in (("all", R), ("a third by lot", lot.sample(R, len(R)//3)), ("a tenth by lot", lot.sample(R, len(R)//10)), ("all but one, the shortest", [r for r in R if r != 'lr'])):
        n = c.crossed(c.WHO, T); a = sum(map(c.size, T)); v = [n[w]/(c.size(w)*a) for w in c.WHO]; m = sum(v)/len(v); out.append("%-26s %5d rings: %s ; from the mean by %.1f in a hundred at the most" % (name, len(T), " ".join("%.4f" % x for x in v), 100*max(abs(x/m - 1) for x in v)))
    return out
if __name__ == "__main__": print("\n".join(lines(int(sys.argv[1]) if len(sys.argv) > 1 else 100)))
