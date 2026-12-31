"""B2144, section 4: matter with a true direction on the runs 1, 1, m-1 (three ticks and further adds at one place), closed with the turn done twice nothing.
B2080, Theorem 1: the space is a line times a surface; on the round picture the surface has two half-turns (T and its like, which turn the line round) and two m-th turns (x and its opposite), and a mirror that changes the two halves.
A phase that the run keeps is the same on both records, chi(x) = chi(y) = e(k/m), and x m times over is the line, which hears nothing.  Light things are the still waves that T leaves as they are; the hand goes by the degree.
Counted by Riemann and Roch, exact.  No length, no data."""
from fractions import Fraction as Q
def sections(power, m, k, sign):
    """how many holomorphic waves of the kind K^power there are, with the phase k/m at the one m-th turn and - k/m at the other, and with a sign or none at the two half-turns"""
    deg = power * (Q(-2) + 2 * Q(1, 2) + 2 * (1 - Q(1, m)))
    at = lambda n, s: Q((- power - s) % n, n)                                      # the least order that a wave with this phase must have there
    d = deg - at(m, k) - at(m, -k) - 2 * at(2, sign); assert d.denominator == 1; return max(0, int(d) + 1) if (power, k, sign) != (1, 0, 0) else 0
def light(m, k):
    """(degree one or three: the one hand, degree nought or two: the other), and what they are"""
    one, other = [], []
    if k % m == 0: one += ["the line's length", "the surface's size"]              # still functions: dt by the line, and the measure on the surface
    one += ["bending"] * sections(2, m, k, 0); other += ["bending that turns over, with the line"] * sections(2, m, k, 1)
    one += ["a step read as a direction, with the line"] * sections(1, m, k, 1); other += ["a step read as a direction"] * sections(1, m, k, 0)
    one += ["a step with the line's direction"] * sections(1, m, k, 1); other += ["a step with the line's direction, with the line"] * sections(1, m, k, 0)
    return one, other
if __name__ == "__main__":
    for m in range(3, 25):
        for k in range(m):
            a, b = light(m, k); assert len(a) - len(b) == 3, (m, k, a, b)
    print("every m from 3 to 24 and every phase k/m: the one hand less the other is three")
    for m, k in ((6, 0), (6, 2), (12, 4), (18, 6)): a, b = light(m, k); print("rows 1, 1, %d, %s: %d of the one hand, %d of the other:" % (m - 1, "no phase" if k == 0 else "a cube root", len(a), len(b)), a, "|", b)
    print("phases with a pair beside the three:", {m: [k for k in range(m) if light(m, k)[1]] for m in range(3, 13)})
