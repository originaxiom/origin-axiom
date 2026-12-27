"""KEYS_AND_TEETH.md, section 3: the second tooth against the part of C that is a quarter turn (../once_round), for every key whose teeth are computed (needs SnapPy)"""
import sys, os, glob, json; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(here, "..", "once_round")); sys.path.insert(0, here)
import numpy as np, once_round as O, keys_and_teeth as K
def walk(run, c):
    """the run cut where the loop without the sign is the pivot's: the words between"""
    st = {(0, 1): "a", (1, 0): "b", (1, 1): "c"}[tuple(c)]; step = {"L": {"a": "a", "b": "c", "c": "b"}, "F": {"a": "b", "b": "c", "c": "a"}}; seq = []
    for m in run: seq.append((st, m)); st = step[m][st]
    i = next((i for i, (s, m) in enumerate(seq) if s == "a"), None)
    if i is None: return "never"
    seq = seq[i:] + seq[:i]; w = ""
    for s, m in seq: w += (" " if s == "a" and w else "") + m
    return w
best = {}
for f in sorted(glob.glob(os.path.join(here, "..", "without_the_waves", "numbers", "num_*.json")) + glob.glob(os.path.join(here, "numbers", "num_*.json"))):
    d = json.load(open(f)); l = f.split("_l")[-1].split(".")[0]; q = (int(l) if l.isdigit() else 13, "again" not in f); k = K.key(d["run"], tuple(int(x) for x in d["sign"]))
    if k[0] not in best or q > best[k[0]][0]: best[k[0]] = (q, d, k[1])
rows = []
for q, d, own in best.values():
    r = (d["s"] - np.sqrt(max(d["s"] ** 2 - 4 * d["d"], 0))) / (d["s"] + np.sqrt(max(d["s"] ** 2 - 4 * d["d"], 0))); e = min(abs(d["n"] / d["s"] - 1 / (1 + r)), abs(d["n"] / d["s"] - r / (1 + r))); c = tuple(int(x) for x in d["sign"]); C = O.solve(d["run"], c)["C"]; rows.append((own, e, d["run"], d["sign"], abs(C[0, 1] - C[1, 0]) / 2, abs(C[0, 0] + C[1, 1]) / 2, np.hypot((C[0, 0] - C[1, 1]) / 2, (C[0, 1] + C[1, 0]) / 2), walk(d["run"], c)))
for own, e, run, sg, q, t, u, w in sorted(rows): print("%-12s %s %s | second tooth off by %.4f | C: quarter turn %.6f, same %.4f, unlike %.4f | cut at the sign: %s" % (run, sg, "own reverse" if own else "           ", e, q, t, u, w), flush=True)
