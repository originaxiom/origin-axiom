"""B2130, section 3 as corrected: three plain copies, all turnings of three among them, and each block of a family free to turn as the others or the opposite way.  Whole numbers.   python3 copies.py"""
import itertools
CASES = (("one force of the letters, blocks of 10, 5 and 1", (10, 5, 1)), ("the same without the neutral state", (10, 5)), ("the larger force, one block of 16", (16,)),
         ("the three known forces, blocks of 6, 3, 3, 2, 1 and the neutral 1", (6, 3, 3, 2, 1, 1)), ("the same without the neutral state", (6, 3, 3, 2, 1)))
def ways(blocks): return [s for s in itertools.product((1, -1), repeat=len(blocks)) if s[0] == 1 and sum(a * b for a, b in zip(s, blocks)) == 0]
if __name__ == "__main__":
    for name, blocks in CASES:
        w = ways(blocks); print("%s: %s" % (name, "no way for the third powers to vanish; the least that is left is %d times that of one three" % min(abs(sum(a * b for a, b in zip(s, blocks))) for s in itertools.product((1, -1), repeat=len(blocks))) if not w else "vanishes, blocks turning %s" % w))
