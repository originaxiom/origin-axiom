/* A175, second run, longer rows: the first run had no lengths in it that test part (3). First letter a, without loss; with a third argument only the one length N. */
/* A175. Three rows x, y, z of letters (three letters at the most). For each two of them write the one first and then the other first, and see
   after how many letters the two writings differ. How late can the FIRST of the three pairs show?
   Expected before the run (by hand):
   (1) All three pairs cannot be as late as a pair can be by itself (all letters but two), except at the very beginning, a, b, c.
   (2) With lengths p <= q <= r, no two rows the same thing more or less often, the first pair shows after (p + q + r - 3)/2 letters at the latest,
       or after p + q - 2 if that is less (it is, once r is as long as p and q together).
   (3) Where (p + q + r - 3)/2 is reached with r < p + q - 1, all three pairs show at the same place, and the rows are those that come from a, b, c
       by writing one row before BOTH others, again and again.
   Output: for every length triple the latest place found, how many triples of rows reach it, how many of them show all three pairs at once. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int seen(const char *x, int p, const char *y, int q) {          /* xy against yx; -1 if they never differ */
    int n = p + q; for (int i = 0; i < n; i++) { char s = i < p ? x[i] : y[i - p], t = i < q ? y[i] : x[i - q]; if (s != t) return i; } return -1; }
int main(int c, char **v) {
    int N = atoi(v[1]), dump = c > 2; long broken = 0;
    for (int L = (c > 3 ? N : 3); L <= N; L++) {
        static int best[20][20]; static long cnt[20][20], once[20][20]; memset(best, -1, sizeof best); memset(cnt, 0, sizeof cnt); memset(once, 0, sizeof once);
        long T = 1; for (int i = 0; i < L; i++) T *= 3; T /= 3;
        char w[32]; long early = 0;
        for (long k = 0; k < T; k++) {
            long m = k; w[0] = 'a'; for (int i = 1; i < L; i++) { w[i] = 'a' + m % 3; m /= 3; }
            for (int p = 1; p <= L - 2; p++) for (int q = p; p + q < L; q++) { int r = L - p - q; if (r < q) continue;
                int A = seen(w, p, w + p, q), B = seen(w, p, w + p + q, r), C = seen(w + p, q, w + p + q, r); if (A < 0 || B < 0 || C < 0) continue;
                if (A == p + q - 2 && B == p + r - 2 && C == q + r - 2) early++;
                int f = A < B ? A : B; if (C < f) f = C;
                if (f > best[p][q]) { best[p][q] = f; cnt[p][q] = once[p][q] = 0; }
                if (f == best[p][q]) { cnt[p][q]++; if (A == B && B == C) { once[p][q]++;
                    if (dump && 2 * f == L - 3 && r < p + q - 1) printf("D %.*s %.*s %.*s\n", p, w, q, w + p, r, w + p + q); } } } }
        if (!dump) printf("letters together %d; all three pairs as late as a pair can be: %ld triples\n", L, early);
        for (int p = 1; p <= L - 2; p++) for (int q = p; p + q < L; q++) { int r = L - p - q; if (r < q) continue;
            int h = (L - 3) / 2, g = p + q - 2, e = h < g ? h : g; if (best[p][q] > e) broken++;
            if (!dump) printf("   %2d %2d %2d  latest %2d  expected at most %2d %s  triples %ld, all at once %ld\n", p, q, r, best[p][q], e, best[p][q] == e ? "=" : "<", cnt[p][q], once[p][q]); } }
    if (!dump) printf("later than expected: %ld length triples\n", broken); return 0; }
