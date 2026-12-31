"""Which of the 65 evenly curved closed runs with a trace up to 60 have a closed flat sheet through the line of the rim (as far as is seen within reach)?   python3 survey.py part of reach"""
import sys
import sheets as S
part, of, reach = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]); seen = {}
for r in S.SHAPES:
    least = min(q[i:] + q[:i] for q in (r, r[::-1]) for i in range(len(r))); seen.setdefault(least, r)
for r in sorted(seen, key=lambda r: (S.O.trace(S.letters(r)), r))[part::of]:
    R = S.Room(r, reach); q = R.sheets(7); print("%-14s t=%-2d size %.2f: %s" % (",".join(map(str, r)), R.t, S.SHAPES[r][1], "; ".join("%.0f%s" % (s["area"], " ONE-SIDED" if s["sides"] else "") for s in q) if q else "none"), flush=True)
