/* sums over the group for one pair of places: for each g with g w within reach of x (but the straight one) the relative frame R = Fx^-1 g Fw, and for each time the force's kernels, plain and with the sign.
   tables: tab[t][q][i], q = 0 k0, 1 k0', 2 A, 3 B, 4 -(A' + A th - B/sh), 5 and 6 curl curl on U and on n q ; r = i*dr. out[n][t][sort][34]: k0, dx k0 (3), dw k0 (3), K1_ij (9), curl_x K1_ij (9), curl curl K1_ij (9). gcc -O3 -march=native -fopenmp -shared -fPIC */
#include <math.h>
#include <string.h>
void sums(int n, const double *Fx, const double *Fw, const double *r1, int ng, const double *g, const double *chi, const double *cw, int nt, const int *pick, int nr, double dr, const double *tab, double reach, double *out) {
#pragma omp parallel for schedule(dynamic, 8)
  for (int k = 0; k < n; k++) { const double *X = Fx + 16 * k, *Y = Fw + 16 * k; double *o = out + (long)k * nt * 68; memset(o, 0, nt * 68 * sizeof(double)); double cr = cosh(reach), c1 = cosh(r1[k]);
    for (int e = 0; e < ng; e++) { const double *G = g + 16 * e; double v[4]; for (int m = 0; m < 4; m++) v[m] = G[4 * m] * Y[0] + G[4 * m + 1] * Y[4] + G[4 * m + 2] * Y[8] + G[4 * m + 3] * Y[12];
      double R00 = X[0] * v[0] - X[4] * v[1] - X[8] * v[2] - X[12] * v[3]; if (R00 > cr) continue; double H[16], R[16];
      for (int m = 0; m < 4; m++) for (int j = 0; j < 4; j++) H[4 * m + j] = G[4 * m] * Y[j] + G[4 * m + 1] * Y[4 + j] + G[4 * m + 2] * Y[8 + j] + G[4 * m + 3] * Y[12 + j];
      for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) { double s = -X[i] * H[j] + X[4 + i] * H[4 + j] + X[8 + i] * H[8 + j] + X[12 + i] * H[12 + j]; R[4 * i + j] = i ? s : -s; }
      double sh = sqrt(R00 * R00 - 1), r = log(R00 + sh); if (fabs(R00 - c1) < 1e-7 * c1 && fabs(R[12] - sh) < 1e-6 * sh && R[5] > 1 - 1e-6) continue;
      double nn[3], q[3], U[9], nU[9]; for (int i = 0; i < 3; i++) { nn[i] = R[4 * (i + 1)] / sh; q[i] = R[i + 1] / sh; } for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) U[3 * i + j] = R[4 * (i + 1) + j + 1] - R[4 * (i + 1)] * R[j + 1] / (1 + R00);
      for (int j = 0; j < 3; j++) { nU[j] = nn[1] * U[6 + j] - nn[2] * U[3 + j]; nU[3 + j] = nn[2] * U[j] - nn[0] * U[6 + j]; nU[6 + j] = nn[0] * U[3 + j] - nn[1] * U[j]; }
      double x = r / dr; int i0 = (int)x; if (i0 >= nr - 1) continue; double f = x - i0; double c = chi[e] * cw[k];
      for (int t = 0; t < nt; t++) { const double *T = tab + (long)pick[k * nt + t] * 7 * nr; double a[7]; for (int p = 0; p < 7; p++) a[p] = T[p * nr + i0] * (1 - f) + T[p * nr + i0 + 1] * f; double z[34]; z[0] = a[0]; for (int i = 0; i < 3; i++) { z[1 + i] = -a[1] * nn[i]; z[4 + i] = a[1] * q[i]; } for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) { z[7 + 3 * i + j] = a[2] * U[3 * i + j] + a[3] * nn[i] * q[j]; z[16 + 3 * i + j] = a[4] * nU[3 * i + j]; z[25 + 3 * i + j] = a[5] * U[3 * i + j] + a[6] * nn[i] * q[j]; }
        double *w = o + 68 * t; for (int p = 0; p < 34; p++) { w[p] += z[p]; w[34 + p] += c * z[p]; } } } } }
