/* Second look at reading 2 (added after run 2): words in L and R with trace <= T, by depth-first search, to larger T.
   gcc -O3 -march=native by_size.c -o by_size && ./by_size 12800
   Three countings: every word once; every closed word once (weight 1/length, runs counted around the circle); words by largest entry <= T. */
#include <stdio.h>
#include <stdlib.h>
typedef long long ll; static ll T; enum { K = 5 }; static ll Ts[K]; static double W1[K], Wn[K], C1[K], Cn[K], M1[K], Mn[K], words[K];
static void go(ll a, ll b, ll c, ll d, int first, int last, ll flen, int single, ll run, ll runs, ll ones, ll len) {
    /* first run closed iff single==0; ones counts closed runs of length one */
    if (a+d > T) return;
    if ((b == 0 && c > T) || (c == 0 && b > T)) return;
    if (len) {
        ll o = ones+(run == 1), n = runs; ll cn, co;
        if (single) { cn = 0; co = 0; }                                        /* one letter only: not a closed word with runs */
        else if (first == last) { cn = runs-1; co = ones-(flen == 1); if (flen+run == 1) co++; }
        else { cn = runs; co = o; }
        ll m = a > b ? a : b; if (c > m) m = c; if (d > m) m = d;
        for (int k = 0; k < K; k++) { if (a+d <= Ts[k] && (b*c > 0 || b+c <= Ts[k])) { W1[k] += o; Wn[k] += n; words[k] += 1; C1[k] += (double)co/len; Cn[k] += (double)cn/len; }
            if (m <= Ts[k]) { M1[k] += o; Mn[k] += n; } }
    }
    for (int x = 0; x < 2; x++) {
        ll na = a, nb = b, nc = c, nd = d; if (x == 0) { nb += a; nd += c; } else { na += b; nc += d; }
        if (!len) go(na, nb, nc, nd, x, x, 1, 1, 1, 1, 0, 1);
        else if (x == last) go(na, nb, nc, nd, first, last, single ? flen+1 : flen, single, run+1, runs, ones, len+1);
        else go(na, nb, nc, nd, first, x, flen, 0, 1, runs+1, ones+(run == 1), len+1);
    }
}
int main(int n, char **v) { T = atoll(v[1]); ll t = T; for (int k = K-1; k >= 0; k--) { Ts[k] = t; t /= 4; } go(1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0);
    for (int k = 0; k < K; k++) printf("T = %6lld: %12.0f words; share of ones: every word %.4f, every closed word once %.4f, by largest entry %.4f\n", Ts[k], words[k], W1[k]/Wn[k], C1[k]/Cn[k], M1[k]/Mn[k]); return 0; }
