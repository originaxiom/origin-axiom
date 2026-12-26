/* crossings of all pairs of rings of the free group on a, b (letters 0 a, 1 b, 2 A, 3 B, in the order round the surface's hole). Two lifts are taken once for each common stretch. */
static int cyc(int x, int y, int z) { return ((y - x) & 3) < ((z - x) & 3); }
static int one(const signed char *u, int n, const signed char *v, int m) {
    int tot = 0; signed char w[256];
    for (int sense = 0; sense < 2; sense++) {
        for (int j = 0; j < m; j++) w[j] = sense ? (v[m - 1 - j] ^ 2) : v[j];
        for (int i = 0; i < n; i++) { int p = u[(i + n - 1) % n] ^ 2, r = u[i];
            for (int j = 0; j < m; j++) { int q = w[(j + m - 1) % m] ^ 2, s = w[j];
                if (p == q) continue;
                if (r != s) { if (!sense && p != s && q != r) tot += cyc(p, q, r) != cyc(p, s, r); continue; }
                int a = i, b = j, k = 0, lim = n * m + n + m, last = r;
                do { last = u[a]; if (++a == n) a = 0; if (++b == m) b = 0; k++; } while (u[a] == w[b] && k <= lim);
                if (k > lim) continue;
                int l = last ^ 2; tot += cyc(r, p, q) == cyc(l, u[a], w[b]); } } }
    return tot; }
void row(const signed char *W, const int *off, const int *len, int N, int i0, int i1, float *out) {
    for (int i = i0; i < i1; i++) for (int j = 0; j < N; j++) out[(long)(i - i0) * N + j] = (float) one(W + off[i], len[i], W + off[j], len[j]); }
