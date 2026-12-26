"""FOUR_OF_US.md, section 3: sm2's doublet, the force of six letters seen along the history. Which kinds of matter does it give a mass, if matter is the even products of six letters, and if it is the odd ones? Exact. No data. python3 six_letters.py"""
import itertools
colour, weak, six = (0, 1, 2), (3, 4), 5
def kind(P):
    """a product of six letters: its place among the five, and its hand; the turn takes the five over and leaves the sixth, so the hand is the parity among the five"""
    five = tuple(x for x in P if x != six); c, w = sum(x in colour for x in five), sum(x in weak for x in five); left = len(five) % 2 == 0
    name = {(0, 0): "neutral", (1, 1): "Q", (2, 0): "u", (0, 2): "e", (2, 2): "d", (3, 1): "L"}
    return name[(c, w)] if left else name[(3 - c, 2 - w)] + " (seen as its opposite)"                                     # an odd product is the opposite of the even one that completes it
def meets(half):
    """the doublet takes a weak letter for the sixth: who is joined to whom"""
    out = set()
    for n in range(half, 7, 2):
        for P in itertools.combinations(range(6), n):
            for a in weak:
                if a in P and six not in P: R = tuple(sorted(set(P) - {a} | {six})); out.add(tuple(sorted((kind(P).split(" ")[0], kind(R).split(" ")[0]))))
    return sorted(out)
for half, word in ((0, "even"), (1, "odd")):
    S = [kind(P).split(" ")[0] for n in range(half, 7, 2) for P in itertools.combinations(range(6), n)]; count = {k: S.count(k) for k in dict.fromkeys(S)}
    print("%s products of six letters: %d, as states of the five, each with its opposite: %s | the doublet joins: %s" % (word, len(S), {k: v // 2 for k, v in count.items()}, ", ".join(" with ".join(x) for x in meets(half))))
