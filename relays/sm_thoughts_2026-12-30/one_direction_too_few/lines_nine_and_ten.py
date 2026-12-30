"""Matter of lines 9 and 10 counted on a closed space of four directions, net of one hand; exact.   python3 lines_nine_and_ten.py
A spin that hears E: integral of (1 - p1/24) ch(E); own spin of the two hands: ch = 2 + (p1 +- 2 e)/4; a direction: ch = 4 + p1."""
from fractions import Fraction as Q
def net(p1, e, own, direction):
    r, c = Q(1), Q(0)                                                                       # rank and second part of ch(E)
    def times(r2, c2):
        nonlocal r, c; r, c = r * r2, c * r2 + r * c2
    if own == "both": times(Q(4), Q(p1, 2))
    if own == "one": times(Q(2), Q(p1 + 2 * e, 4))
    if own == "other": times(Q(2), Q(p1 - 2 * e, 4))
    if direction: times(Q(4), Q(p1))
    return c - r * Q(p1, 24)
for name, p1, e in (("K3", -48, 24), ("folded once", -24, 12), ("folded twice", -12, 6)):
    print(name, "| a spin alone", net(p1, e, "", 0), "| own spin beside", net(p1, e, "both", 0), "( by its hands", net(p1, e, "one", 0), "and", net(p1, e, "other", 0), ") | and a direction", net(p1, e, "both", 1))
# known answers, so that it can fail: the four-sphere (p1 0, e 2) and the complex projective plane (p1 3, e 3)
print("four-sphere: signature", net(0, 2, "both", 0), "= 0; projective plane: signature", net(3, 3, "both", 0), "= 1; plane, a spin alone", net(3, 3, "", 0), "is no whole number, as it has no spin")
print("a three anywhere:", any(abs(net(p1, e, o, d)) == 3 for _, p1, e in (("", -48, 24), ("", -24, 12), ("", -12, 6)) for o in ("", "both", "one", "other") for d in (0, 1)))
