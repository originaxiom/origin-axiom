"""What only turns with the direction in which one goes is gone after one use of the rule; what the order alone can hear is not.   python3 turned.py m"""
import sys
import numpy as np, come_back as c
RINGS = ('llr', 'lllr', 'lllrr', 'llrlr', 'llrlrr', 'llrrlr')
def reads(w, m):
    """one where the last letters are w, and nought elsewhere"""
    return ((np.arange(1 << (m + 1)) & ((1 << len(w)) - 1)) == int(w.replace('l', '0').replace('r', '1'), 2))*1.0
def kinds(m): turns = lambda w: [w[k:] + w[:k] for k in range(len(w))]; return {'l dearer, r cheaper': reads('l', m) - reads('r', m), 'l l r l r r dearer, its reverse cheaper': sum(reads(w, m) for w in turns('llrlrr')) - sum(reads(w, m) for w in turns('llrrlr'))}
def back(m):
    f, B, st = c.fixed(m); out = {}
    for name, d in kinds(m).items(): new = c.once(d, f, m, B, st); out[name] = [(d[P].sum(), new[P].sum()) for P in (c.z.places(w, m) for w in RINGS)]
    return out
if __name__ == '__main__':
    print('%-42s' % '', ' '.join('%8s' % w for w in RINGS))
    for name, v in back(int(sys.argv[1])).items(): print('%-42s' % name, ' '.join('%8.4f' % a for a, b in v)); print('%-42s' % '   given back', ' '.join('%8.4f' % (b + 0.0 if abs(b) > 5e-7 else 0.0) for a, b in v), flush=True)
