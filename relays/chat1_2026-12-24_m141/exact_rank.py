"""Card M141, after the referee: are the linear conditions of the certificate consistent, exactly? Turn the second member by the phase that makes the pair's vector (1, 1, ..., 1).
Then the conditions have whole-number coefficients, and right-hand sides in the span of c1 = cos 15, s1 = sin 15, g. Exact ranks over the rationals.   python3 exact_rank.py   (python-flint)"""
import flint
src = open(__file__.replace("exact_rank.py", "m141_check.py")).read(); i = src.index("class Words:"); j = src.index("def coeffs("); exec(src[i:j]); k = src.index("W = Words.ball(2)"); l = src.index("def bound(g)"); exec(src[k:l])
n = len(W); N = 2*n; ix = [(i, j, r) for i in range(N) for j in range(i, N) for r in ((0,) if i == j else (0, 1))]; pos = {q: t for t, q in enumerate(ix)}
# H in this basis: diagonal z u^-1 e + adjoint, off the diagonal g (u^-1 + e u^-1 e); z = c1 + i s1. A right-hand side is a vector (c1, s1, g), real part and imaginary part apart
rhs = {}
def add(h, i, j, re, im): a = rhs.setdefault((Words.red(h), i, j), [[0, 0, 0], [0, 0, 0]]); a[0] = [x+y for x, y in zip(a[0], re)]; a[1] = [x+y for x, y in zip(a[1], im)]
for i in (0, 1): add("ve", i, i, (-1, 0, 0), (0, -1, 0)); add("eu", i, i, (-1, 0, 0), (0, 1, 0)); add("", i, i, (2, 0, 2), (0, 0, 0))
for h in ("v", "eve"): add(h, 0, 1, (0, 0, -1), (0, 0, 0))
for h in ("u", "eue"): add(h, 1, 0, (0, 0, -1), (0, 0, 0))
rows, right = [], []
def put(pairs, r):
    re, im = [0]*len(ix), [0]*len(ix)
    for i, j in pairs:
        if i == j: re[pos[(i, i, 0)]] += 1; continue
        a, b = min(i, j), max(i, j); re[pos[(a, b, 0)]] += 1; im[pos[(a, b, 1)]] += 1 if i < j else -1
    rows.extend([re, im]); right.extend([r[0], r[1]])
for h, l in GR.items():
    for i in (0, 1):
        for j in (0, 1): put([(2*a+i, 2*b+j) for a, b in l], rhs.get((h, i, j), [[0, 0, 0], [0, 0, 0]]))
for i in range(N): put([(i, j) for j in range(N)], [[0, 0, 0], [0, 0, 0]])
A = flint.fmpz_mat(rows); B = flint.fmpz_mat([r+q for r, q in zip(rows, right)]); print("conditions %d, unknowns %d; rank %d; rank with the right-hand sides (three columns, for cos 15, sin 15 and g) added: %d; consistent for every g: %s" % (len(rows), len(ix), A.rank(), B.rank(), A.rank() == B.rank()))
