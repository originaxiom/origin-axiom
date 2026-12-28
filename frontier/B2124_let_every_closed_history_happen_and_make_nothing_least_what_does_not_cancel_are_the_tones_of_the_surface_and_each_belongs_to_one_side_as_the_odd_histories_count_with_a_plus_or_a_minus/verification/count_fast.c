/* all closed histories of l and r (even and odd numbers of rows, in two columns), by their trace: W[t] = sum of 2/m over all rows a1..am with trace t; so each history counts once, a repeated one by its part */
#include <stdio.h>
#include <stdlib.h>
int main(int c, char **v) {
  long T = atol(v[1]); double *W = calloc(2 * T + 2, sizeof(double)); static long a[80], b[80], g[80], d[80], k[80]; int n = 0; a[0] = d[0] = 1;
  while (n >= 0) {
    k[n]++; long x = a[n] * k[n] + b[n], y = a[n], z = g[n] * k[n] + d[n], w = g[n];
    if (x + w > T) { n--; continue; }
    int m = n + 1; W[(m & 1) ? T + 1 + x + w : x + w] += 2.0 / m;
    if (m < 78) { n++; a[n] = x; b[n] = y; g[n] = z; d[n] = w; k[n] = 0; }
  }
  for (long t = 1; t <= T; t++) printf("%ld %.10f %.10f\n", t, t > 2 ? W[t] : 0.0, W[T + 1 + t]); return 0;
}
