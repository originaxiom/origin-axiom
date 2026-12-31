"""P-1011 on runs beyond the table of 65 (EXPECT_FURTHER.md), with sheets.py and why_nought.py as they are.
python3 further_runs.py shapes run            the shape, by letting the closing angle grow (shapes65.py); kept in shapes_further.json
python3 further_runs.py noughts reach run     N just nought against the folds that the rim does not feel, over all kept phases
python3 further_runs.py single reach run [part of]      one-sided sheets; the phases deaf on them that are neither kept nor turned over; and with a part: main's count of the bendings at each phase of the room, sixty digits"""
import glob, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); what = sys.argv[1]
import sheets as S
name = sys.argv[2] if what == "shapes" else sys.argv[3]; r = tuple(int(c) for c in name.split(",")); store = os.path.join(HERE, "shapes_further.json")
if what == "shapes":
    import snappy
    import shapes65 as H
    v = float(snappy.ManifoldHP("b++" + "".join("LR"[i % 2] * n for i, n in enumerate(r + r))).volume()) / 2; X, sg, off, size = H.close(r, v); print(json.dumps(dict(run=r, X=[[float(c.real), float(c.imag)] for c in X], off=float(off), size=float(size / 2), open=v))); sys.exit()
for o in json.load(open(store)): S.SHAPES[tuple(o["run"])] = (o["X"], 2 * o["size"])
if what == "noughts": sys.argv = ["why_nought.py", "noughts", sys.argv[2], name]; exec(compile(open(os.path.join(HERE, "why_nought.py")).read(), "why_nought.py", "exec"))
else:
    R = S.Room(r, float(sys.argv[2])); t = R.t; kept = set(R.kept()); turned = {(x, y) for x in range(t) for y in range(t) if R.moved(x, y) == ((-x) % t, (-y) % t)}; folds = set(); thin = 9.; sh = R.sheets(); one_sided = [q for q in sh if q["sides"]]
    for q in one_sided:
        f = R.folder(q)
        for x in range(t):
            for y in range(t):
                if all((x * e[0] + y * e[1]) % t == 0 for e in q["holds"]) and (x, y) not in kept | turned: folds.add((x, y)); thin = min(thin, R.look(f(x, y), x, y)[0])
    print("%s t=%d closed sheets %s; with one side only %d, of size %s; deaf there and neither kept nor turned over: %d (least true part of these folds %.3f); moves %d, by the size of the room %.0f" % (name, t, " ".join("%.2f" % q["area"] for q in sh), len(one_sided), " ".join("%.2f" % q["area"] for q in one_sided), len(folds), thin, len(R.G), R.expected), flush=True)
    if len(sys.argv) > 5:
        import sixty_digits as D
        k, of = int(sys.argv[4]), int(sys.argv[5]); one = D.Room(r, [complex(*v) for v in S.SHAPES[r][0]]); todo = [(x, y) for x in range(t) for y in range(t) if not (2 * x > t or (2 * x in (0, t) and 2 * y > t)) and (x, y) not in kept | turned][k::of]; wrong, single, small, large = 0, 0, 0., 9.
        for x, y in todo:
            q4 = one.count(x, y); b = q4[0] - int(q4[2] > 1e-13); single += (1 if (x, y) in {(0, 0), (0, t // 2), (t // 2, 0), (t // 2, t // 2)} else 2) * (b == 1); wrong += (b == 1) != ((x, y) in folds) or b > 1
        print("%s part %d of %d: %d phases that are neither kept nor turned over, single bendings at %d of the room's phases, not as the folds say: %d" % (name, k, of, len(todo), single, wrong), flush=True)
