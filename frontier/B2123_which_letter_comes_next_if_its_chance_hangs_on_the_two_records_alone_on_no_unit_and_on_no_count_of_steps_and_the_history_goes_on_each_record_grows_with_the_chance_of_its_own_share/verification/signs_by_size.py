"""B2123, section 4, the table's last column (R103-8, R104-9): of all closed odd histories up to a trace T, how many keep all three signs on the records, one, none?
A history is a closed row of numbers m1..mk, k odd, the adds between the exchanges; its table is the product of (0 1; 1 m).  All rows are walked but for their last
number, which is counted at one stroke; a row of k numbers weighs 1/k, so that a closed row counts once (one step done r times counts one r-th; there are few).
Exact but for that; both ways round are counted.     python3 signs_by_size.py T"""
import sys
T = int(sys.argv[1]) if len(sys.argv) > 1 else 4500


def kind(a, b, c, d): return 'none' if (a + d) % 2 else ('all' if b % 2 == 0 and c % 2 == 0 else 'one')


def count(T):
    out = {}; stack = [(0, 1, 0, 0, 1)]
    while stack:
        n, a, b, c, d = stack.pop()
        if n % 2 == 0:                                                      # one number more makes it odd: trace b + c + m d
            top = (T - b - c)//d
            if top >= 1:
                for m, how in ((1, (top + 1)//2), (2, top//2)):
                    if how: k = (n + 1, kind(b, a + m*b, d, c + m*d)); out[k] = out.get(k, 0) + how
        m = 1
        while True:
            x = (b, a + m*b, d, c + m*d)
            if x[1] + x[2] + x[3] > T: break
            stack.append((n + 1, *x)); m += 1
    s = {k: sum(v/n for (n, j), v in out.items() if j == k) for k in ('all', 'one', 'none')}; return s, sum(s.values())


if __name__ == '__main__':
    for t in sorted({300, T}):
        s, w = count(t); print('up to a trace of %d: about %d closed odd histories; all three signs kept %.4f, one %.4f, none %.4f' % (t, round(w), s['all']/w, s['one']/w, s['none']/w))
