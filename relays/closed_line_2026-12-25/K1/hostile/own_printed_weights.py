"""K1, the hostile reading: can the second computation's certificates be tested from its kept outputs alone?

Its decisive_out.txt prints, for k = 6, 8, 10, 12, whole numbers on the edges (point, generator) of the stored action
and a closed path.  This file reads the stored tables (../second/gap_tables_out.txt) and those printed numbers
(../second/decisive_out.txt), and tests with code written here, using nothing of the second computation's code:
the three relators close at every point; the printed numbers sum to 0 round every relator at every point; the printed
path is closed at point 1 and its sum is the printed value, which is not 0.  Read only; standard library; exit 0 only
if all of that holds at the four k.
"""
import ast
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
SECOND = HERE.parent / "second"


def main():
    lines = (SECOND / "gap_tables_out.txt").read_text().splitlines()
    tables = {}
    for i, ln in enumerate(lines):
        if ln.startswith("TABLE") and "over=H" in ln:
            k = int(re.search(r"k=(\d+)", ln).group(1))
            tables[k] = {g: [int(x) - 1 for x in lines[i + 1 + j].split()[1:]] for j, g in enumerate("ABT")}
    pattern = re.compile(r"DECISIVE: \(a\) k = (\d+): INFINITE.*0 on the tree and (\[.*?\]) on the other edges.*"
                         r"is (-?\d+) on the loop (\w+)\.")
    good, seen = True, []
    for ln in (SECOND / "decisive_out.txt").read_text().splitlines():
        m = pattern.match(ln)
        if not m:
            continue
        k, value, loop = int(m.group(1)), int(m.group(3)), m.group(4)
        weight = {(c - 1, g): v for c, g, v in ast.literal_eval(m.group(2))}
        tab = tables[k]
        n = len(tab["A"])
        back = {g: [0] * n for g in "ABT"}
        for g in "ABT":
            for c, d in enumerate(tab[g]):
                back[g][d] = c

        def walk(c, word):
            s = 0
            for x in word:
                if x.isupper():
                    s += weight.get((c, x), 0)
                    c = tab[x][c]
                else:
                    c = back[x.upper()][c]
                    s -= weight.get((c, x.upper()), 0)
            return s, c
        rels = ["TAtab", "TBta", "T" * k]
        perms = all(sorted(tab[g]) == list(range(n)) for g in "ABT")
        closes = all(walk(c, r)[1] == c for r in rels for c in range(n))
        zero = all(walk(c, r)[0] == 0 for r in rels for c in range(n))
        got, end = walk(0, loop)
        ok = perms and closes and zero and end == 0 and got == value != 0
        good = good and ok
        seen.append(k)
        print("k = %2d: %2d points; three permutations: %s; relators close at every point: %s; the printed numbers sum to 0"
              " round every relator: %s; the path %s is closed at point 1: %s; its sum: %d (printed: %d)"
              % (k, n, perms, closes, zero, loop, end == 0, got, value))
    good = good and seen == [6, 8, 10, 12]
    print("the four printed certificates pass, read from the kept outputs alone: %s" % good)
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
