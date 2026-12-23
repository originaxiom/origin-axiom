"""Card W-G4, step 3: level 8's census (main's B2046) set beside LIST A.   python3 level8_match.py <B2046's verification folder>
The bundles are matched by the traces of thirteen words, from B2046's matrices (reps.npz); level 4's six by B2046's own dictionary."""
import sys, json, os, io, contextlib, tempfile
from fractions import Fraction as Fr
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); V = sys.argv[1]; J = json.load(open(os.path.join(HERE, "irreps.json"))); A = {tuple(x) for k, v in json.load(open(os.path.join(HERE, "list_A.json")))["bundles"].items() if not k.startswith("level 16") for x in v}
ns = {"__name__": "x", "__file__": os.path.join(tempfile.mkdtemp(), "x.py")}; arg = sys.argv; sys.argv = ["x"]                      # the walls' script, for characters on more words; it writes to a scratch folder
with contextlib.redirect_stdout(io.StringIO()): exec(compile(open(os.path.join(HERE, "wg4_walls.py")).read(), "wg4_walls.py", "exec"), ns)
sys.argv = arg; W = J["words"][:13]+["aaa", "bbb", "aabbb", "aaabbb", "aaaaab", "abbab", "aaaaabbbb", "aaabaabbb"]; rg = __import__("random").Random(8)
def conj(): u = "".join(rg.choice("abAB") for _ in range(rg.randrange(6))); return u+rg.choice(["aaaa", "bbbb", "AAAA", "BBBB"])+u[::-1].swapcase()
W += ["".join(conj() for _ in range(rg.randrange(1, 4)))+rg.choice(["", "", "abABa"[:3]*2, "aaBBaa"]) for _ in range(150)]                 # words in the deep part of the group, where characters of large dimension live
om = np.exp(2j*np.pi/3); ex = [sum(1 if c in "ab" else -1 for c in w) for w in W]
q = lambda t: np.array([[t[0]+1j*t[1], t[2]+1j*t[3]], [-t[2]+1j*t[3], t[0]-1j*t[1]]])/2
import itertools
inv = np.linalg.inv; wd = lambda w, D: np.linalg.multi_dot([np.eye(len(D["a"]))]*2+[D[c] for c in w]) if w else np.eye(len(D["a"]))
D = lambda a, b: {"a": a, "b": b, "A": inv(a), "B": inv(b)}
T = next(D(q(x), q(y)) for x, y in itertools.product(itertools.product((-1, 1), repeat=4), repeat=2) if x[0] == y[0] == -1 and x != y and np.abs(wd("abABa", D(q(x), q(y)))-wd("bABab", D(q(x), q(y)))).max() < 1e-9)
two = np.array([np.trace(wd(w, T)) for w in W]); base = {"1": np.ones(len(W)), "2": two, "3": two*two-1}; F = lambda f: base[f[0]]*np.array([om**(f.count("'")*e) for e in ex])
def chars(e):
    psi, pts, first, S = ns["ORB"][e["orbit"]]; loc = np.full(320, -1); loc[S] = np.arange(len(S)); Y = ns["mul"](ns["mul"](ns["LI"][first][:, None], np.array([ns["word"](w) for w in W])[None]), ns["LIFT"][first][:, None]); h = loc[ns["idx"](Y)]; Q = e["Q"]; P_ = Q@Q.conj().T; k = np.arange(len(S)); LS = ns["LIFT"][S]; pr = loc[ns["PROD"][np.ix_(S, S)]]
    val = lambda A: 1j**((ns["coord"](A)@psi) % 4); al = val(ns["mul"](ns["mul"](LS[:, None], LS[None]), ns["LI"][S][pr])); tr = np.array([np.sum(al[g]*P_[k, pr[g]]) for g in k]); return np.where(h >= 0, val(ns["mul"](ns["LI"][S][np.maximum(h, 0)], Y))*tr[np.maximum(h, 0)], 0).sum(0)
E = [({"name": e["name"]}, chars(e)) for e in ns["IR"] if e["level"] <= 8]; assert all(np.abs(c[:13]-np.array([complex(*z) for z in x["traces"]])).max() < 1e-5 and x["name"] == n["name"] for (n, c), x in zip(E, J["irreps"]))
def find(f, tr):
    d = sorted((np.abs(F(f)*t-tr).max(), x["name"]) for x, t in E); assert d[0][0] < 1e-4 < 1e-2 < d[1][0], (f, d[:2]); return d[0][1]
R = np.load(os.path.join(V, "reps.npz")); NAME = {}
for k in R.files: f, i = k.split("|"); a, b = R[k]; NAME[f, int(i)] = find(f, np.array([np.trace(wd(w, D(a, b))) for w in W]))
wav = json.load(open(os.path.join(V, "builder_m141", "waves.json"))); held = {}
for c in wav["circles"]:
    for x in c:
        if x["waves"]: held[x["family"], x["number"]] = (x["waves"], x["held"], c.index(x))
lone = [k for k, v in held.items() if v[0] == 1]; prot = {k for k, v in held.items() if v[1]}; print("census: bundles with waves %d, held under the turn %d" % (len(held), len(prot)))
by = {f: sorted(k for k in prot if k[0][0] == f) for f in "123"}; print("held, by F:", {f: len(v) for f, v in by.items()}); info = {x["name"]: x for x in J["irreps"]}
print("matched by matrices:", {("%s x %d" % k): "E %s (dim %d)" % (n, info[n]["dim"]) for k, n in NAME.items()})
inA = {k: (k[0], NAME[k]) in A for k in NAME if k in prot and k[0][0] == "2"}; print("\nheld doublets new at level 8 and in LIST A:", inA)
new = {x for x in A if x[1].startswith("8.")}; got = {(k[0], NAME[k]) for k in NAME if k in prot}
print("LIST A at level 8, new: %d; of them held: %d; held doublets not in the list: %d" % (len(new), len(new & got), sum(not v for v in inA.values())))
tw = lambda n: info[n]["twists"]; fams = {}
for f, n in sorted(new): fams.setdefault(min(tw(n)), []).append((f, n))
for k, v in fams.items(): x = info[v[0][1]]; print("  family of E %s: dim %d; %s; %s" % (k, x["dim"], ", ".join("%s x %s" % y for y in v), "HELD" if set(v) <= got else "not held" if not set(v) & got else "partly held"))
half = Fr(1, 2)
def walls(f, n):
    l0 = half if f[0] == "2" else 0; X = {"1": [0], "2": [Fr(1, 3), -Fr(1, 3)], "3": [0, Fr(1, 3), -Fr(1, 3)]}[f[0]]; o = {}
    for t, l, m in info[n]["parts"]:
        if (Fr(l)+l0) % 1 == half:
            for x in X: w = (-Fr(t)-x-Fr(f.count("'"), 3)) % 1; w = w if w <= half else w-1; o[w] = o.get(w, 0)+m
    return {str(w): o[w] for w in sorted(o)}
print("\nwalls of the held bundles matched by matrices, x between -1/2 and 1/2")
for k in sorted(NAME): print("  %-3s x %3d = E %-6s dim %2d: %s %s" % (*k, NAME[k], info[NAME[k]]["dim"], walls(k[0], NAME[k]), "held" if k in prot else "(control, leaves)"))
print("\nthe circles of the census that hold a wave, twelve turns from the first: number of waves, h = held")
for c in wav["circles"]: print("  ", " ".join("%s:%d=%d%s" % (x["family"], x["number"], x["waves"], "h" if x["held"] else "") for x in c))
