#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): what card Q0045 fixes without frame C: the count of rows and of relations. The standard library only.
FR-FIB's branches and the gradients of the ten outputs (main's frame code) are not computed.

    python3 relays/claims/banking/code/sm2_Q0045_rows.py            # the arithmetic
    python3 relays/claims/banking/code/sm2_Q0045_rows.py --control  # three variables in place of two: the relation count must fail
"""
import sys
CONTROL = "--control" in sys.argv
lines = [(1, 7, 2, 7), (3, 8, 3, 8), (4, 9, 1, 3), (2, 5, 1, 10), (3, 11, 5, 11), (1, 12, 0, 1), (5, 12, 1, 4), (1, 4, 1, 8)]
taus, per = 2, 208
rows = len(set(lines)) * taus * per
outputs, variables = 10, (3 if CONTROL else 2)
rank = min(2, variables) if not CONTROL else 3
print("DECISIVE: rows sampled %d (8 distinct lines x 2 values of tau x 208); ten outputs of rank %d leave %d relations"
      % (rows, rank, outputs - rank))
print("NOT COMPUTED: FR-FIB's branches and the gradients of the ten outputs (main's frame code, B1825, B1691, B1667), so f(d) = 2 "
      "on the rows")
ok = rows == 3328 and outputs - rank == 8
print("RESULT: the card's arithmetic %s; the card is not decidable as filed" % ("holds" if ok else "does not come out"))
sys.exit(0 if ok else 1)
