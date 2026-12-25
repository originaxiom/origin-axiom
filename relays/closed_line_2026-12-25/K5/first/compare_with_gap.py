"""K5, first computation: are the rows of TABLE 1 the same in the Python tables and in the second program's output?

Reads tables_out.txt (python3 tables.py) and gap_second_program_out.txt (gap -q gap_second_program.g) of this folder
and compares, group by group and index by index up to the second program's bound, the seven numbers of each row:
subgroups up to conjugacy, those that reverse orientation, and these with 0, 2, 4, 8 and six special points.
The two programs share the relators and the two words whose cycles count the special points; the enumerations and
the permutation actions are each program's own. Standard library only. Run:  python3 compare_with_gap.py
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROW = re.compile(r"^\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*$")


def rows_of(text, start_of_group):
    """the rows of the first table after each line that names a group"""
    out, name, live = {}, None, False
    for line in text.splitlines():
        m = start_of_group(line)
        if m:
            name, live = m, False
            out[name] = {}
        elif name and line.strip().startswith("index   all"):
            live = len(out[name]) == 0
        elif name and live:
            r = ROW.match(line)
            if r:
                out[name][int(r.group(1))] = tuple(int(x) for x in r.groups()[1:])
            else:
                live = False
    return out


def main():
    py = rows_of((HERE / "tables_out.txt").read_text(),
                 lambda s: s.strip("= ").strip() if s.startswith("=====") else None)
    gap = rows_of((HERE / "gap_second_program_out.txt").read_text(),
                  lambda s: s.split(":")[0] if "subgroups of index at most" in s else None)
    ok = True
    for name in gap:
        top = max(gap[name])
        mine = {i: r for i, r in py[name].items() if i <= top}
        same = mine == gap[name]
        ok = ok and same and len(mine) > 0
        print("%s: rows up to index %d: %d in the tables, %d in the second program; all seven numbers the same in every row: %s"
              % (name, top, len(mine), len(gap[name]), same))
        print("%s: summed over these rows (all, reversing, 0, 2, 4, 8, six): %s"
              % (name, [sum(r[k] for r in mine.values()) for k in range(7)]))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
