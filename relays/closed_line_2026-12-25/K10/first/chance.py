"""K10: what would chance give? The same count of returning directions and strengths, with the history's own form c replaced by one drawn at random: A and B of sizes drawn evenly between 0 and
the largest seen on the list, and the angle 0 or half a turn (as a run that is its own reverse has it) or any. How often is the largest strength more than 10, 30, 100 times the least?
No data."""
import sys
import numpy as np
from coupling import returning
def form(A, B, delta):                                     # c = A cos(3t - delta) + B cos t as coefficients of y1^3, y1^2 y2, y1 y2^2, y2^3
    C, S = A*np.cos(delta), A*np.sin(delta); return np.array([C + B, 3*S, -3*C + B, -S])
if __name__ == '__main__':
    R = np.random.default_rng(1); n = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    for name, pick in (('angle 0 or half a turn', lambda: R.choice([0.0, np.pi])), ('any angle', lambda: R.uniform(0, 2*np.pi))):
        ratios, best, dirs = [], [], []
        for _ in range(n):
            d = returning(form(R.uniform(0, .125), R.uniform(0, .125), pick())); r = [o[1][0]/max(o[1][2], 1e-12) for o in d if o[0][0] < 1 - 1e-6]; ratios += r; best.append(max(r)); dirs.append(len(d))
        ratios, best = np.array(ratios), np.array(best)
        print('%-24s %d forms, returning directions beside the one along g: %d; largest over least strength above 10: %.0f %%, 30: %.0f %%, 100: %.0f %%; a form has one above 100 in %.0f %% of cases' % (name, n, len(ratios), *(100*np.mean(ratios > x) for x in (10, 30, 100)), 100*np.mean(best > 100)))
