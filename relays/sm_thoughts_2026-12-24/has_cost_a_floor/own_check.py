import sys, json
sys.path[:0] = ["../without_the_waves", ".."]
import one_alone as O, cell_sharp as C
run, longest = sys.argv[1], sys.argv[2]; Z, sg = json.load(open("../without_the_waves/shape_%s.json" % run)); O.FOUND[run] = ([complex(*z) for z in Z], tuple(sg)); O.cell = lambda r, X, s, *a, **k: next(D for D in (C.cell(r, X, s, q, short=3.2, say=lambda *a, **k: None) for q in (4.8, 5.4, 6.)) if D)
sys.argv = ["sign_worth.py", run, longest]; exec(open("sign_worth.py").read())
