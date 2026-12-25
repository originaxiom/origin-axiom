"""B2079, Theorem 1 b: a run that is its own reverse, taken backwards, keeps the closed two-sided space (the step that agy-002 found missing, M146).  Automorphisms of the free
group on the two records, exactly: a map is the images of a and b, and (f g)(x) = f(g(x)).      python3 reversal.py
Four identities carry it.  S undoes L exactly, S L S = L^-1, and turns P into H P, where H is the half-turn; L goes with H; P turns H into its inverse; and H twice is not nothing but
the full turn round the loop l = a b a^-1 b^-1.  For W = U U' with U and U' their own reverse put F = U S.  Then F W F^-1 = H^e W^-1, with e = 1 or -1 when the number of swaps is odd,
since the H's of two neighbouring swaps undo each other; and (H^e W^-1)^2 = H^e (W^-1 H^e W) W^-2 = W^-2, since an odd W turns H into its inverse.  For an even W none is left over from the start."""
from parity_rule import odd_runs, parts
def red(w):
    o = []
    for c in w:
        if o and o[-1] == c.swapcase(): o.pop()
        else: o.append(c)
    return ''.join(o)
def inv(w): return w[::-1].swapcase()
def app(f, w): return red(''.join(f[c] if c.islower() else inv(f[c.lower()]) for c in w))
def comp(*fs):
    r = {'a': 'a', 'b': 'b'}
    for f in reversed(fs): r = {x: app(f, r[x]) for x in 'ab'}
    return r
ONE, L, LI, P = {'a': 'a', 'b': 'b'}, {'a': 'a', 'b': 'ba'}, {'a': 'a', 'b': 'bA'}, {'a': 'b', 'b': 'a'}
S, H = {'a': 'baB', 'b': 'B'}, {'a': 'bAB', 'b': 'baBAB'}; HI = comp(P, H, P); LOOP = 'abAB'
def identities():
    return {'L and its inverse': comp(L, LI) == ONE, 'S twice is nothing': comp(S, S) == ONE, 'S L S = L^-1': comp(S, L, S) == LI, 'S P S = H P': comp(S, P, S) == comp(H, P), 'L goes with H': comp(L, H, LI) == H,
            'P turns H into its inverse': comp(H, HI) == ONE, 'H twice is the full turn round the loop': comp(H, H) == {x: red(inv(LOOP) + x + LOOP) for x in 'ab'}, 'H keeps the loop': app(H, LOOP) == LOOP}
def run(w): return comp(*[{'L': L, 'P': P}[c] for c in w])
def undone(w): return comp(*[{'L': LI, 'P': P}[c] for c in reversed(w)])
def kept(U, V):
    """does U S take W W, W = U V, to its inverse exactly?"""
    W = U + V; return comp(run(U), S, run(W), run(W), S, undone(U)) == comp(undone(W), undone(W))
if __name__ == '__main__':
    for k, v in identities().items(): print('%-42s %s' % (k, v))
    n = [(r, U, V) for k in range(3, 8) for r in odd_runs(k) for i in range(len(r.replace('F', 'LP'))) for U, V in parts((lambda w: w[i:] + w[:i])(r.replace('F', 'LP'))) if V]
    print('reversals of the odd runs of up to seven adds that keep the parities: %d, exact on %d' % (len(n), sum(kept(U, V) for _, U, V in n))); print('an even run, L P L with P:', kept('LPL', 'P'))
