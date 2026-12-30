"""M186, against my own section 6: which of the 24 come back as they were round one piece of the line, and which round every piece?   python3 round_all_pieces.py"""
import itertools
import numpy as np
mirror = lambda c: np.array([[1. if (2 * c - j) % 5 == i else 0. for j in range(5)] for i in range(5)])                                 # the piece of kind c: it leaves c and exchanges two pairs
def stay(ms):
    """ways to turn five letters into one another (24, without the common one) that go with all these"""
    A = np.vstack([np.kron(m, np.eye(5)) - np.kron(np.eye(5), m.T) for m in ms]); return 25 - np.linalg.matrix_rank(A) - 1
print("round one piece: %d of 24 | round two unlike pieces: %d | round all five: %d" % (stay([mirror(0)]), stay([mirror(0), mirror(1)]), stay([mirror(c) for c in range(5)])))
even = [c for n in (0, 2, 4) for c in itertools.combinations(range(5), n)]                                                                # a family: products of an even number of letters
def on_family(m): return np.array([[np.linalg.det(m[np.ix_(a, b)]) if len(a) == len(b) and len(a) else float(a == b) for b in even] for a in even])
P = sum(on_family(np.linalg.matrix_power(mirror(1) @ mirror(0), k) @ (mirror(0) if r else np.eye(5))) for k in range(5) for r in (0, 1)) / 10
print("of a family of 16 round one piece %d come back as they were, round all pieces %d" % (round((16 + np.trace(on_family(mirror(0)))) / 2), round(np.trace(P))))
