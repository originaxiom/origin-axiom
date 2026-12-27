"""ONE_WAY.md, section 4: how many makes has a wave of matter of each sort? Matter: own spin 1/2, with a label of spin 1/2 or 3/2 (an own spin with a direction is both).
A make is a spin j that stands both in (own spin) x (label) and in the sort (j from s on). What it costs, squared: r r + (S + 1/2)^2 - s s, S the label's spin (the square of the motion of an own spin on a label S)."""
from fractions import Fraction as F
H = F(1, 2)
print("label   sort's spin   makes (spins j)   cost squared at r = 0")
tot = {}
for S in (H, 3 * H):
    for s in (0, 1, 2, 3):
        js = [j for j in (S - H, S + H) if j >= s]
        if js: print("%-7s %-13s %-17s %s" % (S, s, " ".join(map(str, js)), (S + H) ** 2 - s * s)); tot[s] = tot.get(s, 0) + len(js)
print("both labels together:", ", ".join("spin %d: %d" % x for x in tot.items()))
print("light (cost nought): label 1/2 with s = 1 (the closed step, one make); label 3/2 with s = 2 (a bending, one make); label 1/2 with s = 0 and r r = -1, which is the size")
