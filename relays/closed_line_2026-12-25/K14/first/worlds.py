"""K14 (d). Every world that can be written with one step for the families and one for the letters of charge, from the sets that PLAN_K14.md fixed. Dimensions by B2082, theorem 1. No data.    python3 worlds.py [planted]"""
import itertools, sys
from collections import Counter
from math import factorial
PLANT = len(sys.argv) > 1
def sets(n): return {'nothing': 1, 'the letters': n, 'the kinds': n + 1, 'the classes': 2**n, 'the signs': 2**n - 1, 'the ways of reading': 2, 'the ways round': 2 if n >= 2 else 1, 'the orders': factorial(n + 1)}
def dims(N): return None if N == 3 else ('endless' if N % 2 == 0 or N == 1 else [4*j for j in range(1, (N - 3)//2 + 1)])
if __name__ == '__main__':
  S = sets(2); print('the sets for two letters: %s' % S); charge = [((x,), (S[x],)) for x in S] + [((x, y), tuple(sorted((S[x], S[y]), reverse=True))) for x, y in itertools.combinations(S, 2)]
  pages = [(f, S[f], c, q) for f in S for c, q in charge]; print('pages: %d for the families times %d for the letters, %d' % (len(S), len(charge), len(pages)))
  fam = Counter(S.values()); print('families, by one word each: %s' % dict(sorted(fam.items())))
  lett = Counter((sum(q), q if len(q) == 2 else 'not parted') for c, q in charge); live = {k: v for k, v in lett.items() if k[0] % 2 and k[0] >= 5}; print('letters with a hand and at least one number of dimensions (odd, five and more): %d of the %d ways' % (sum(live.values()), len(charge)))
  for (N, q), v in sorted(live.items(), key=str): print('   %2d letters, %-12s %d ways, further dimensions %s' % (N, q if q == 'not parted' else '%d and %d' % q, v, dims(N)))
  W = Counter((f, sum(q), q if len(q) == 2 else None) for _, f, c, q in pages if sum(q) % 2 and sum(q) >= 5); ours = (3 if not PLANT else 5, 5, (3, 2)); tot = sum(W.values())
  print('worlds that can be had: %d different ones, by %d pages; ours by %d of them (1 in %.1f)' % (len(W), tot, W[ours], tot/max(W[ours], 1)))
  for name, t in (('two families', (2, 5, (3, 2))), ('four families', (4, 5, (3, 2))), ('one family', (1, 5, (3, 2))), ('five letters as four and one', (3, 5, (4, 1))), ('seven letters as four and three', (3, 7, (4, 3))), ('seven letters as six and one', (3, 7, (6, 1)))): print('   %-34s %d pages' % (name, W[t]))
  print('the one formula, letters and kinds together, families the kinds: ' + '; '.join('n = %d: %d families, %d letters as %d and %d, dimensions %s' % (n, n + 1, 2*n + 1, n + 1, n, dims(2*n + 1)) for n in (1, 2, 3, 4)))
  ok = W[ours] > 0 and W[(2, 5, (3, 2))] >= W[ours]; print('DECISIVE: ours can be had, and two families as easily: %s' % ('yes' if ok else 'NO')); sys.exit(0 if ok else 1)
