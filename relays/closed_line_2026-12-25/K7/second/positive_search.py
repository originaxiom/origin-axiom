"""The search behind the constants of closings.py. It uses random retriangulation, so it keeps NO output: it prints what it
finds, and closings.py holds what it found once, as signatures, and checks them.

 1. For each closing N whose SnapPy solution is not positively oriented: for the dual curves of N in SnapPy's order, the
    curve is drilled out, the old cusp is filled for good, the result is retriangulated at random 0, 1, 2, ... times, and
    the first one-cusped triangulation whose filling (1, 0) is positively oriented with the volume and homology of N is
    printed by its signature (with the cusp's framing).
    (SnapPy prints each dual curve with a complex length. Those numbers are not read by this script and were not used
    anywhere in this folder.)
 2. For each closing with volume 0: Regina's search over retriangulations for a triangulation Regina recognises: height 2
    for at most 60 seconds; if nothing is found, the smallest of 30 simplified triangulations, height 3 on two threads, for
    at most 7 minutes (it was needed on F F L L L L F L L L L, and took two minutes).
Run: python3 positive_search.py"""
import pathlib, sys, time, warnings
warnings.filterwarnings('ignore')
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import snappy
import closings as C

def positive(run):
    M, slope, length, N = C.closing(run)
    vol, hom = float(N.volume()), str(N.homology())
    if N.solution_type() == C.ALL_POSITIVE:
        return 'the bundle\'s own triangulation'
    curves = N.dual_curves(max_segments=8)
    for attempt in range(40):
        for i in range(len(curves)):
            try:
                Y = snappy.Manifold(N.drill(i, max_segments=8).filled_triangulation([0]))
                for _ in range(attempt):
                    Y.randomize()
                sig = Y.triangulation_isosig(decorated=True)
                W = snappy.Manifold(sig)
                W.dehn_fill((1, 0), 0)
            except Exception:
                continue
            if W.solution_type() == C.ALL_POSITIVE and abs(float(W.volume()) - vol) < 1e-8 and str(W.homology()) == hom:
                return sig
    return None

def recognised(run):
    import regina
    M, slope, length, N = C.closing(run)
    best = None
    for _ in range(30):
        T = regina.Triangulation3(regina.SnapPeaTriangulation(N._to_string()).filledAll())
        T.intelligentSimplify()
        if best is None or T.size() < best.size():
            best = regina.Triangulation3(T)
        N.randomize()
    st = regina.StandardTriangulation.recognise(best)
    if st is not None and st.manifold() is not None:
        return st.manifold().name(), best.isoSig()
    for height, threads, seconds in ((2, 1, 60), (3, 2, 420)):
        found, t0 = [], time.time()
        def visit(sig, tri):
            st = regina.StandardTriangulation.recognise(tri)
            if st is not None and st.manifold() is not None:
                found.append((st.manifold().name(), sig))
                return True
            return time.time() - t0 > seconds
        best.retriangulate(height, threads, visit)
        if found:
            return found[0]
    return None

if __name__ == '__main__':
    for run in C.RUNS:
        M, slope, length, N = C.closing(run)
        if abs(float(N.volume())) < 1e-3:
            print(run, 'volume 0; Regina:', recognised(run), flush=True)
        else:
            print(run, 'positively oriented:', positive(run), flush=True)
