"""WHAT_GIVES_MASS_ON_ONE_PAGE.md, B: what main counted on three ticks with a sign that two letters carry, counted on every closed odd history, from the words alone. A thing that is light sits on a closed form: a number (without a sign: one, with a sign: none), a step (without: b1, with: by the words), a double step (as many as steps), a volume (as a number). The turn keeps what the letters, the degree and the hand allow. No data. python3 on_every_history.py [longest run]"""
import contextlib
import io
import itertools
import sys
argv, sys.argv = sys.argv, sys.argv[:1] + ["3"]
with contextlib.redirect_stdout(io.StringIO()):
    from closed_steps import after, matrix, steps
sys.argv = argv
longest = int(sys.argv[1]) if len(sys.argv) > 1 else 11
def forms(run, sg):
    """closed forms of degree 0, 1, 2, 3 with these signs"""
    s = -1 in sg; b1 = steps(run, sg); return [0 if s else 1, b1, b1, 0 if s else 1]
weak = lambda x: x in (3, 4)
seen = {}
for n in range(1, longest + 1):
    for w in itertools.product("LF", repeat=n):
        w = "".join(w)
        if w.count("F") % 2 == 0 or w != min(w[i:] + w[:i] for i in range(n)): continue
        a, b, c, d = matrix(w)
        if (a + d) % 2: continue
        for sg in ((1, -1), (-1, 1), (-1, -1)):
            if after(w, sg) != sg: continue
            plain, signed = forms(w, (1, 1)), forms(w, sg)
            # sm2's doublet (P-944): a force of six letters; the turn takes five of them to minus themselves and leaves the sixth; it takes a step to minus itself
            force = triple = doublet = 0
            for i, j in itertools.product(range(6), repeat=2):
                f = signed if weak(i) != weak(j) else plain; t = -1 if (i == 5) != (j == 5) else 1
                if t == 1: force += f[0]
                else: triple += f[1] * (not (weak(i) or weak(j))); doublet += f[1] * (weak(i) or weak(j))
            # main's list (B2101): a letter goes to k letters on a form of degree p, kept if p + k is odd; a force on a number for k = 1, scalars on odd degree for k = 0, 2, 4, without what only counts letters
            f24 = sum((signed if weak(i) != weak(j) else plain)[0] for i, j in itertools.product(range(5), repeat=2)) - 1; on = {1: 0, 3: 0}
            for k in (0, 2, 4):
                for i in range(5):
                    for P in itertools.combinations(range(5), k):
                        f = signed if (weak(i) + sum(map(weak, P))) % 2 else plain
                        for p in (1, 3): on[p] += f[p]
                # what is a letter with a thing of k - 1 letters beside, letter for letter the same, is no change of its own kind: taken off below
                if k:
                    for P in itertools.combinations(range(5), k - 1):
                        f = signed if sum(map(weak, P)) % 2 else plain
                        for p in (1, 3): on[p] -= f[p]
            key = (force - 1, doublet // 2, triple // 2, f24, on[1], on[3]); seen[key] = seen.get(key, 0) + 1
print("closed odd histories to %d moves, every sign that the turn keeps:" % longest)
for k, m in seen.items(): print("  %d signs: six letters: %d forces, %d real numbers in doublets, %d in coloured triples | the list of B2101: %d forces, scalars %d on a step and %d on the volume, together %d" % ((m, k[0], 2 * k[1], 2 * k[2]) + k[3:] + (k[4] + k[5],)))
