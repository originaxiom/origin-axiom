/* What is a meeting worth from far away?  Two wandering ways of n steps on the grid with d directions begin a distance of about sqrt(n) from one another (the second begins where a third way of n steps ends).
   Every time the one stands where the other has stood, any step of the one and any of the other, costs K.  Kept: the mean number of meetings M, and the mean of 1 - e^(-K M), what the meetings of two such ways are worth,
   for K = 0.1, 0.5, 2 and without end.  Data-free.     cc -O2 worth.c -o worth ; ./worth d n pairs seed */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
static uint64_t s[2];
static inline uint64_t rotl(uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static inline uint64_t rnd(void) { uint64_t a = s[0], b = s[1], r = a + b; b ^= a; s[0] = rotl(a, 24) ^ b ^ (b << 16); s[1] = rotl(b, 37); return r; }
#define SLOTS (1u << 20)
static uint64_t key[SLOTS]; static uint32_t cnt[SLOTS], stamp[SLOTS];
static uint64_t place(const int *x, int d) { uint64_t k = 0; for (int j = 0; j < d; j++) k = k * 1000003ull + (uint64_t)(x[j] + 500000); return k; }
static uint32_t find(uint64_t k, uint32_t t) { uint32_t h = (uint32_t)((k * 0x9E3779B97F4A7C15ull) >> 44); while (stamp[h] == t && key[h] != k) h = (h + 1) & (SLOTS - 1); return h; }
static void step(int *x, int d) { int a = (int)((rnd() >> 33) % (uint64_t)(2 * d)); x[a >> 1] += (a & 1) ? 1 : -1; }
int main(int c, char **v) {
    if (c < 5) return 2;
    int d = atoi(v[1]), n = atoi(v[2]); long pairs = atol(v[3]); s[0] = (uint64_t)atol(v[4]) * 0x9E3779B97F4A7C15ull + 1; s[1] = 0x1234567ull; for (int i = 0; i < 20; i++) rnd();
    double K[4] = {0.1, 0.5, 2.0, 1e9}, S[4] = {0}, S2[4] = {0}, mean = 0;
    for (long p = 1; p <= pairs; p++) {
        uint32_t t = (uint32_t)p; int x[6] = {0}, y[6] = {0}; double M = 0;
        for (int i = 0; i <= n; i++) { if (i) step(x, d); uint64_t k = place(x, d); uint32_t h = find(k, t); if (stamp[h] != t) { stamp[h] = t; key[h] = k; cnt[h] = 0; } cnt[h]++; }
        for (int i = 0; i < n; i++) step(y, d);
        for (int i = 0; i <= n; i++) { if (i) step(y, d); uint32_t h = find(place(y, d), t); if (stamp[h] == t) M += cnt[h]; }
        mean += M; for (int j = 0; j < 4; j++) { double w = M > 0 ? 1 - exp(-K[j] * M) : 0; S[j] += w; S2[j] += w * w; }
    }
    printf("%d %5d %8ld %8.5f |", d, n, pairs, mean / pairs);
    for (int j = 0; j < 4; j++) printf(" %.5f %.5f", S[j] / pairs, sqrt((S2[j] / pairs - S[j] / pairs * S[j] / pairs) / pairs));
    printf("\n"); return 0;
}
