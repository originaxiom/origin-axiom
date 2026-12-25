"""K3, the hostile reader: the two blind tables and this folder's own, set against each other cell by cell.

Reads (and changes nothing in) ../first/h1_table.tsv, ../first/h0_table.tsv, ../second/h1_table.tsv,
../second/h0_table.tsv and this folder's own_h1_table.tsv, own_h0_table.tsv (written by own_affine.py).
The three tables name their columns differently and order them differently; the names are brought to one form
(W0, We, chi+(p,q), chi-(p,q), V, S, Vxchi(p,q), Sxchi(p,q)) and the first homology to a sorted list of prime powers.

    python3 compare_tables.py > compare_tables_out.txt
"""
import ast
import pathlib
import re
import sys

sys.dont_write_bytecode = True

HERE = pathlib.Path(__file__).resolve().parent
K3 = HERE.parent


def read(path):
    rows = [ln.split("\t") for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    return rows[0], rows[1:]


def column(name):
    m = re.fullmatch(r"chi(\d)(\d)([+-])", name)                # first: chi01+
    if m:
        return "chi%s(%s,%s)" % (m.group(3), m.group(1), m.group(2))
    m = re.fullmatch(r"chi\((\d),(\d)\)([+-])", name)           # second: chi(0,1)+
    if m:
        return "chi%s(%s,%s)" % (m.group(3), m.group(1), m.group(2))
    m = re.fullmatch(r"([VS])\*chi(\d)(\d)", name)              # first: V*chi01
    if m:
        return "%sxchi(%s,%s)" % (m.group(1), m.group(2), m.group(3))
    return name                                                  # W0, We, V, S, and the second's and own names


def prime_powers(text):
    out = []
    for d in (int(x) for x in re.findall(r"\d+", text.replace("Z/", ""))):
        p = 2
        while d > 1:
            q = 1
            while d % p == 0:
                d //= p
                q *= p
            if q > 1:
                out.append(q)
            p += 1
    return sorted(out)


def load(folder, prefix, which):
    head, body = read(K3 / folder / ("%s%s_table.tsv" % (prefix, which)))
    out = {}
    for row in body:
        rec = dict(zip(head, row))
        run = rec["run"].replace(" ", "")
        group = rec.get("ab") or rec.get("Gamma^ab") or rec.get("H1_invariants")
        cells = {column(k): v for k, v in rec.items() if k not in ("run", "turn", "class", "n", "ab", "Gamma^ab", "H1_invariants")}
        out[run] = {"n": rec["n"], "group": prime_powers(group), "cells": cells, "turn": rec.get("turn") or rec.get("class")}
    return head, out


def main():
    diffs = 0
    form = []
    for which in ("h1", "h0"):
        heads, tabs = {}, {}
        for folder, prefix in (("first", ""), ("second", ""), ("hostile", "own_")):
            heads[folder], tabs[folder] = load(folder, prefix, which)
        runs = list(tabs["first"])
        if which == "h1":
            form.append("the two blind tables list the same runs in the same order: %s" % (list(tabs["second"]) == runs))
            form.append("this folder's table lists the same runs, in the same order: %s" % (list(tabs["hostile"]) == runs))
        cells = same = 0
        for run in sorted(set().union(*[set(t) for t in tabs.values()])):
            recs = [tabs[f].get(run) for f in ("first", "second", "hostile")]
            if any(r is None for r in recs):
                diffs += 1
                print("%s: run %s is missing from a table" % (which, run))
                continue
            if len({r["n"] for r in recs}) != 1 or any(r["group"] != recs[0]["group"] for r in recs):
                diffs += 1
                print("%s: run %s: the axis or the first homology differ: %s" % (which, run, [(r["n"], r["group"]) for r in recs]))
            names = sorted(set().union(*[set(r["cells"]) for r in recs]))
            for name in names:
                vals = [r["cells"].get(name, "missing") for r in recs]
                cells += 1
                if len(set(vals)) == 1:
                    same += 1
                else:
                    diffs += 1
                    print("%s: run %s, %s: first %s, second %s, own %s" % (which, run, name, *vals))
        print("%s tables: %d runs; %d cells in each (the cells '-' among them); the same in all three: %d" % (which, len(runs), cells, same))
        if which == "h1":
            form.append("columns of the first: %s" % " ".join(heads["first"]))
            form.append("columns of the second: %s" % " ".join(heads["second"]))
    # the turn C of the cube, run by run, as each folder prints it (16 runs, the half turns among them)
    turn_of = {}
    for folder, name in (("first", "closed_run_h1_out.txt"), ("second", "closed_runs_out.txt")):
        got, run = {}, None
        for ln in (K3 / folder / name).read_text(encoding="utf-8").splitlines():
            m = re.match(r"run (\w+)", ln)
            if m:
                run = m.group(1)
            m = re.search(r"C = (\[\[.*?\]\])", ln)
            if m and run and run not in got:
                got[run] = ast.literal_eval(m.group(1))
        turn_of[folder] = got
    sys.path.insert(0, str(HERE))
    import own_affine as base
    turn_of["hostile"] = {r: base.setup(r)["C"] for r in base.necklaces(base.MAX_ADDS)}
    all_runs = sorted(turn_of["hostile"])
    same_c = sum(1 for r in all_runs if turn_of["first"].get(r) == turn_of["second"].get(r) == turn_of["hostile"][r])
    diffs += len(all_runs) - same_c
    print("the matrix C of the turn of the cube: %d odd runs of at most 6 adds; the same matrix in all three: %d" % (len(all_runs), same_c))
    turns = {run: (tabs["first"][run]["turn"], tabs["hostile"][run]["turn"]) for run in tabs["first"]}
    print("the turn of each run, first against own: the same on %d of %d (the second's tables have no such column)"
          % (sum(1 for a, b in turns.values() if a == b), len(turns)))
    print("differences of content: %d" % diffs)
    print("differences of form only:")
    for x in form:
        print("   " + x)
    return 1 if diffs else 0


if __name__ == "__main__":
    sys.exit(main())
