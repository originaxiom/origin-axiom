/* Odd histories: words u of n letters (0 = l, 1 = r); the ring is c = u, u changed (2n letters). M = crossings of c with a copy of itself = 2 (round + round backwards). One word for each history: the least of all starts of the ring. Only rings that are not another gone round 3, 5, .. times.
   For each n: a line for each M: how many histories, how many with even trace, the largest run seen, how many letters runs... gcc -O3 meet.c ; ./a.out n */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long U;
int main(int c, char **v) { int n = atoi(v[1]), N = 2 * n; U full = (n == 32) ? ~0ULL : ((1ULL << N) - 1), half = (1ULL << n) - 1; static long cnt[20000], ev[20000]; static U first[20000]; int top = 0;
  for (U u = 0; u < (1ULL << (n - 1)); u++) { /* the least start begins with l */
    U w = (u << n) | (~u & half); int ok = 1; U t = w; for (int i = 1; i < N && ok; i++) { t = ((t << 1) | (t >> (N - 1))) & full; if (t < w) ok = 0; else if (t == w) { ok = 0; } } if (!ok) continue; /* t == w: gone round more than once */
    static U rot[64], bak[64]; t = w; for (int i = 0; i < N; i++) { rot[i] = t; t = ((t << 1) | (t >> (N - 1))) & full; }
    U b = 0; for (int i = 0; i < N; i++) b |= (U)(!((w >> i) & 1)) << (N - 1 - i); t = b; for (int i = 0; i < N; i++) { bak[i] = t; t = ((t << 1) | (t >> (N - 1))) & full; }
    int M = 0; for (int i = 0; i < N; i++) if (!(rot[i] >> (N - 1) & 1)) for (int s = 0; s < 2; s++) { U *q = s ? bak : rot; for (int j = 0; j < N; j++) if (q[j] >> (N - 1) & 1) { U x = (rot[i] ^ q[j]) & (full >> 1); if (x && (rot[i] & (1ULL << (63 - __builtin_clzll(x))))) M++; } }
    M *= 2; int a = 1, d = 1, e = 0, f = 0; for (int i = n - 1; i >= 0; i--) { if ((u >> i) & 1) { a ^= e; f ^= d; } else { e ^= a; d ^= f; } } /* m = [[a, e], [f, d]] mod 2, then times the exchange: trace e + f */
    if (M < 20000) { if (!cnt[M]) first[M] = u; cnt[M]++; ev[M] += !((e ^ f) & 1); if (M > top) top = M; } }
  for (int m = 0; m <= top; m++) if (cnt[m]) { printf("%d %d %ld %ld ", n, m, cnt[m], ev[m]); for (int i = n - 1; i >= 0; i--) putchar((first[m] >> i) & 1 ? 'r' : 'l'); puts(""); } }
