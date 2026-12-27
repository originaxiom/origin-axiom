/* the same with a coin: all words of n letters, each with the root of its chance by the coin, 2^(-n/2); a history counts once (1/n over its beginnings) times its size; by bins of size */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(int c, char **v) {
  int N = atoi(v[1]); const double B = 2000; int nb = (int)(B * 2.2 * N * 0.4813) + 10; double *H = calloc(nb, sizeof(double));
  for (int n = 2; n <= N; n++) { double w = cos(M_PI * n / (2.0 * (N + 1))); w = w * w * pow(2, -0.5 * n) / n;
    for (unsigned long m = 1; m < (1UL << n) - 1; m++) { double a = 1, b = 0, g = 0, d = 1; for (int i = 0; i < n; i++) { if ((m >> i) & 1) { b += a; d += g; } else { a += b; g += d; } } double l = 2 * acosh((a + d) / 2); H[(int)(l * B)] += w * l; } }
  for (int i = 0; i < nb; i++) if (H[i]) printf("%.6f %.10f\n", (i + .5) / B, H[i]); return 0;
}
