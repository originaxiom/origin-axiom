"""M117, Q3 and Q4: letters that two of matter and one scalar have together, in the two readings; and what is left of the counts"""
import itertools
matter = (0, 2, 4); name = {0: "1", 1: "5", 2: "10", 3: "10bar", 4: "5bar", 5: "1'"}
for reading, sc in (("first reading, a scalar is an even change: of a place it has an odd number of letters", (1, 3, 5)), ("second reading, a scalar changes the law: of a place it has an even number of letters", (0, 2, 4))):
    hit = sorted({(a, b, s) for a, b in itertools.combinations_with_replacement(matter, 2) for s in sc if a + b + s == 5}); print("volume and five letters,", reading + ":", [" ".join(name[v] for v in h) for h in hit] or "nothing couples")
for what, weights, stretch in (("this list: kinds 0 to 4", 5, 1), ("the plain theory's force and its 5: strength, step, length squared", 3, 0)): scal = 3 if "0 to 4" in what else 1; print("a weight for every kind, %s: %d weights, less %d for a stretch of the letters, and the force's angle: %d numbers" % (what, weights, stretch, weights - stretch + 1 - (0 if stretch else 1)))
