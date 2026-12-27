"""After the cold reading: (1) all ways this time, against the exact counts; (2) what a history adds: chance pairs;
(3) plain ways if the hole is not a point; (4) the four directions under an odd act; (5) letters in four dimensions alone."""
import json, os, itertools, random
from collections import Counter
from four_directions import *
from by_numbers import run
exact = {json.loads(s)['ring']: json.loads(s)['others'] for s in open(os.path.join(here, "..", "chat1_2026-12-26_a178", "run2_full.txt")) if s.startswith('{')}
t = Counter(); short = []; total = 0
for w, n in exact.items():
    if len(w.rstrip('p')) > 6: continue
    ways = solve(w, 700)
    if len(ways) < n: ways = solve(w, 6000)
    if len(ways) != n: short.append(w)
    for v in ways: a, b = pair(*v); m = [four(a), four(b)]; k, null = pieces(m); t[(own_mirror(v), tuple(signs(m, null)))] += 1; total += 1
print("(1) ways", total, "exact", sum(n for w, n in exact.items() if len(w.rstrip('p')) <= 6), "short", short, dict(t))
rng = np.random.default_rng(5); c = Counter()
for _ in range(500):
    g = []
    for _ in range(2): m = rng.normal(size=(2, 2))+1j*rng.normal(size=(2, 2)); g.append(four(m/np.sqrt(np.linalg.det(m)+0j)))
    k, null = pieces(g); c[tuple(signs(g, null))] += 1
print("(2) 500 pairs by chance, no history:", dict(c))
for v in ((3, 1.5, 3), (-1, .5, -1)):
    v = np.array(v, dtype=complex)
    print("(3) left alone by l r or r l, all plain:", v.real, np.allclose(run('lr', v), v) or np.allclose(run('rl', v), v), " loop:", round((v@v-v.prod()-2).real, 3))
def sums(N):
    random.seed(N); x = [random.randint(-9, 9) for _ in range(N-1)]; x.append(-sum(x))
    ch = [sum(c) for r in range(0, N+1, 2) for c in itertools.combinations(x, r)]
    hand = Counter(ch) != Counter(-q for q in ch); return hand, sum(q**3 for q in ch) == 0 and sum(ch) == 0
print("(5) four dimensions alone, one hand put in on the products of an even number of letters: letters, told from its opposite, sums vanish")
for N in range(2, 9): print("   ", N, *sums(N))
