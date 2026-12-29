"""M161, corrected: the same with gravity's own waves, 14 ways of standing in seven directions, 4 + 6 cos x + 4 cos x cos x on a way that turns by x, on every round, deaf to the letters (sm3, M104).  What the curving adds to their mass is left out; on a short ring it does nothing.
python3 with_gravity.py PART/PARTS OUT.json     |     python3 with_gravity.py best OUT.json ..."""
import sys, json
args = sys.argv[1:]; sys.argv = ["x", "none"]
import numpy as np, ring_and_length as R
Z = json.load(open("shapes.json"))
def waves(l0, x0):
    out = np.zeros(len(R.SHORT)); M = np.arange(1, int(9 / l0) + 2)
    for m in np.array_split(M, len(M) // 250 + 1):
        l, c = m * l0, np.cos(m * x0); b = l0 / (2 * (np.cosh(l) - c)); out += ((b * (4 + 6 * c + 4 * c * c))[:, None] * np.exp(-l[:, None] ** 2 / 4 / R.TS) / np.sqrt(4 * np.pi * R.TS) * R.DT).sum(0).reshape(len(R.SHORT), -1).sum(1)
    return out
def edge(r, odd, even): v, w = (R.u + 1) / 2, R.q / 2; m = np.arange(1, 200)[:, None]; return (np.where(m % 2 == 1, float(odd), float(even)) / m ** 2 * np.exp(-(m * r) ** 2 / 4 * v) * v ** 1.5 * w).sum() / np.sqrt(4 * np.pi)
if args[0] != "best":
    part, parts = map(int, args[0].split("/")); memo = {}; rows = []
    def of(l, x):
        k = round(l, 9), round(x, 9)
        if k not in memo: memo[k] = (R.ring(l, x), waves(l, x))
        return memo[k]
    for k in sorted(Z)[part::parts]:
        n = tuple(map(int, k.split())); hs = R.signs(n)
        if not hs: continue
        rr = [of(*r) for r in Z[k][:3]]; c = of(Z[k][3][0], 0.); g = sum(2 * r[1] for r in rr) + c[1]
        for h in hs: rows.append([k, h, [r[0] for r in Z[k][:3]], {law: list(map(float, sum(2 * R.worth(r[0], a, law) for r, a in zip(rr, h)) + R.worth(c[0], 0, law) + g)) for law in R.COUNT}, list(map(float, g))])
    json.dump(rows, open(args[1], "w"))
else:
    rows = [r for f in args[1:] for r in json.load(open(f))]; z7 = sum(n ** -7. for n in range(1, 400))
    print("the short ring, a growing number times: none %.1f, two %+.2f, four %+.1f" % tuple(z7 * (o * 127 / 128 + e / 128) for o, e in ((-634, -634), (14, -634), (54, -634))))
    for law, odd in (("two", 14), ("four", 54)): r = np.linspace(1.2, 7, 581); e = np.array([edge(x, odd, -634) for x in r]); i = e.argmax(); print("by hand, %s: top %.3f where the ring is %.2f a; nought at %.2f a" % (law, e[i], r[i], r[np.where((e[:-1] < 0) & (e[1:] >= 0))[0][0]]))
    print("%d signs on %d histories" % (len(rows), len({r[0] for r in rows})))
    for law in ("none", "two", "four"):
        for i, a in enumerate(R.SHORT): b = max(rows, key=lambda r: r[3][law][i]); print("%-4s  a = %-5g best: rows %-9s worth %10.4g, of it gravity's waves %9.3g   rings over a: %s" % (law, a, b[0], b[3][law][i], b[4][i], " ".join("%.2f" % (x / a) if a else "%.4f" % x for x in b[2])))
    for k in ("1 1 3", "1 1 5", "1 1 7"): b = next(r for r in rows if r[0] == k and all(r[1])); print("no shortest length, rows %s: two %.4g, four %.4g, none %.4g, gravity's waves alone %.4g" % (k, *(b[3][w][0] for w in ("two", "four", "none")), b[4][0]))
