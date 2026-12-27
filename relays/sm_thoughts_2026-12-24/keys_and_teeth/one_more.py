"""the own numbers of one more history, by the program of WITHOUT_THE_WAVES.md   python3 one_more.py RUN sign_a sign_b LMAX"""
import sys, os, json, runpy, shutil, glob, warnings; warnings.filterwarnings("ignore"); here = os.path.dirname(os.path.abspath(__file__)); run = sys.argv[1]; os.chdir(os.path.join(here, "..", "without_the_waves")); sys.path.insert(0, ".."); sys.path.insert(0, ".")
import one_alone as O
X, sg = json.load(open(os.path.join(here, "traces.json")))[run]; O.FOUND[run] = ([complex(*z) for z in X], tuple(sg)); cell = O.cell
O.cell = lambda run, X, sg: next((D for D in (cell(run, X, sg, r, c) for r, c in ((4.2, 60000), (4.8, 200000), (5.4, 500000), (6., 900000))) if D), None)          # more room if the cell does not close
before = set(glob.glob("num_*.json")); runpy.run_path("own_numbers.py", run_name="__main__"); os.makedirs(os.path.join(here, "numbers"), exist_ok=True)
for f in set(glob.glob("num_*.json")) - before: shutil.move(f, os.path.join(here, "numbers", f))
