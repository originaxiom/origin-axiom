"""M146, first question: what the history does to the place where two of the three strengths meet, and what that does to rho. From the numbers g, h, m of where_the_sign_is_heard_run.txt; fractions from the charges. No measured number.     python3 column.py"""
import os, re
from fractions import Fraction as F
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sm_thoughts_2026-12-24", "where_the_sign_is_heard_run.txt")
heavy, letter, matter, slide = (5, 3, 2), (F(3, 10), F(1, 2), F(0)), (F(2, 5), F(2), F(1)), (F(41, 10), F(-19, 6), F(-7))
# what the history adds to 4 pi over the strength i, over X: 11/3 for each of the twelve that carry the sign, 1/3 for the letter, 4/3 for matter
part = lambda i, j: (F(11, 3) * (heavy[i] - heavy[j]), F(1, 3) * (letter[i] - letter[j]), F(4, 3) * (matter[i] - matter[j]))
pull = {(0, 2): 12}                                                                                             # rho moves by 12 X for each unit of log M
print("first and third: S1 - S3 = %s g + %s h + (%s) m; one unit of it moves log M by 1 over %s and rho by 12 over that, %s" % (*part(0, 2), 2 * (slide[0] - slide[2]), F(12) / (2 * (slide[0] - slide[2]))))
run = chi = None
for l in open(H):
    m = re.match(r"(\w+): volume", l); run = m.group(1) if m else run
    m = re.match(r"\s+the sign (\d\d)", l); chi = m.group(1) if m else chi
    m = re.search(r"the force g (\S+), the letter h (\S+), matter m (\S+), the shift N (\S+)", l)
    if m:
        g, h, mm, N = (float(x.strip(",")) for x in m.groups()); S = lambda i, j: sum(float(a) * b for a, b in zip(part(i, j), (g, h, mm))); size = lambda i, j: -S(i, j) / float(2 * (slide[i] - slide[j]))
        print("%-9s %s | S1 - S3 = %6.2f, so the column is %5.1f X | log M less the log of where the pairs meet, over X: first and third %+.2f, first and second %+.2f, second and third %+.2f" % (run, chi, S(0, 2), 12 / 22.2 * S(0, 2), size(0, 2), size(0, 1), size(1, 2)))
