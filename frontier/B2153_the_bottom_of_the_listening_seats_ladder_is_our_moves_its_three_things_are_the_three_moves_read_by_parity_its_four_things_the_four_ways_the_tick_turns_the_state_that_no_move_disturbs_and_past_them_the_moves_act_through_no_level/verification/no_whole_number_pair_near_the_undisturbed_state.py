"""The web seat's A218 (relays/CHAT1_TO_CC_2027-01-01_A218_ONE_LAW_AND_A_BLIND_CENTRE.md @ 238d83b41), its point 3, made again by main:
the state that no move disturbs has all three traces nought (of A, of B, of A B).  A pair is NEAR it, in the web seat's sense, when all three traces are
divisible by four.  Said: no pair of 2 x 2 matrices of whole numbers and determinant one is near it.  That is a statement modulo four, and it is tried in full:
all pairs of matrices of determinant one modulo 4.
python3 no_whole_number_pair_near_the_undisturbed_state.py [plant]     the plant asks only that the three traces be even, and must fail"""
import itertools, sys
N, ASK = 4, (2 if "plant" in sys.argv else 4)
SL = [m for m in itertools.product(range(N), repeat=4) if (m[0] * m[3] - m[1] * m[2]) % N == 1]
mul = lambda a, b: ((a[0] * b[0] + a[1] * b[2]) % N, (a[0] * b[1] + a[1] * b[3]) % N, (a[2] * b[0] + a[3] * b[2]) % N, (a[2] * b[1] + a[3] * b[3]) % N)
tr = lambda a: (a[0] + a[3]) % ASK
if __name__ == "__main__":
    hits = sum(1 for a in SL for b in SL if tr(a) == 0 and tr(b) == 0 and tr(mul(a, b)) == 0)
    print("matrices of determinant one modulo %d: %d; pairs: %d; pairs with all three traces divisible by %d: %d" % (N, len(SL), len(SL) ** 2, ASK, hits))
    print("no pair of whole-number matrices is near the state that no move disturbs" if hits == 0 else "NOT SO"); sys.exit(0 if hits == 0 else 1)
