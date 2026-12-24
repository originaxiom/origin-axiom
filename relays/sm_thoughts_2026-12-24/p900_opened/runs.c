// sum over all closed runs with an odd number of swaps: cyclic sequences a_1 .. a_k, k odd, each run once by the weight l / k over all sequences
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include "tables.h"
#define NA 7
#define NF 10
#define NT 5
static const double TAU[NT] = {3, 4, 5, 6, 7};
static double AA[NA]; static double complex UL[NA][2][2], UP[2][2]; static double TH[NF][3]; static long T;
typedef struct { double A[NT][NA], X[NT][NF], S[NT]; long n, nu; } acc;
static void mul(double complex r[2][2], double complex a[2][2], double complex b[2][2]) { for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) r[i][j] = a[i][0] * b[0][j] + a[i][1] * b[1][j]; }
static double complex PW[NA][4096][2][2];                       // u_L^a u_P for a < 4096
static void digit(int A, long a, double complex out[2][2]) { if (a < 4096) { for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) out[i][j] = PW[A][a][i][j]; return; }
  // u_L is cos A + i sin A n.sigma: powers in closed form
  double c = cos(AA[A] * a), s = sin(AA[A] * a) / sin(AA[A]); double complex P[2][2]; for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) P[i][j] = (UL[A][i][j] - (i == j) * cos(AA[A])) * s + (i == j) * c; mul(out, P, UP); }
static void leaf(acc *r, double x, double w, int k, double complex U[NA][2][2], int st[24], int z[24][3]) {
  double t = x + w; double l = 2 * asinh(t / 2), c = 2 / sqrt(t * t + 4) / k / M_PI, e[NT]; for (int q = 0; q < NT; q++) e[q] = c * exp(-l * l / 4 / TAU[q]); r->n++;
  for (int A = 0; A < NA; A++) { double tr = cimag(U[A][0][0] + U[A][1][1]); for (int q = 0; q < NT; q++) r->A[q][A] += tr * e[q]; }
  if (st[0] == 0) { r->nu++; double sg = cimag(U[0][0][0]) > 0 ? 1 : -1; for (int q = 0; q < NT; q++) r->S[q] += sg * 24 * e[q];
    for (int f = 0; f < NF; f++) { double s = 0; for (int i = 0; i < 24; i++) s += cos(2 * M_PI * (TH[f][0] * z[i][0] + TH[f][1] * z[i][1] + TH[f][2] * z[i][2])); for (int q = 0; q < NT; q++) r->X[q][f] += sg * s * e[q]; } } }
static void go(acc *r, double x, double y, double zz, double w, int k, double complex U[NA][2][2], int st[24], int z[24][3], long amin, long amax) {
  // the matrix so far is [[x, y], [zz, w]]; append one digit a: [[x a + y, x], [zz a + w, zz]]
  for (long a = amin; a <= amax; a++) {
    double nx = x * a + y, ny = x, nz = zz * a + w, nw = zz; if (nx > T) break;
    double complex V[NA][2][2]; for (int A = 0; A < NA; A++) { double complex D[2][2]; digit(A, a, D); mul(V[A], U[A], D); }
    int s2[24], z2[24][3]; long q4 = a / 4; int r4 = a % 4;
    for (int i = 0; i < 24; i++) { int s = st[i], v[3] = {z[i][0], z[i][1], z[i][2]}; for (int c = 0; c < 3; c++) v[c] += q4 * Z4[s][c]; for (int m = 0; m < r4; m++) { for (int c = 0; c < 3; c++) v[c] += ZL[s][c]; s = NL[s]; } for (int c = 0; c < 3; c++) v[c] += ZP[s][c]; s2[i] = NP[s]; for (int c = 0; c < 3; c++) z2[i][c] = v[c]; }
    if (k % 2 == 0 && nx + nw <= T) { // now k + 1 digits, odd
      int closed = 1; for (int i = 0; i < 24; i++) closed &= s2[i] == i; int save = s2[0]; if (!closed && s2[0] == 0) { fprintf(stderr, "not normal\n"); exit(1); } leaf(r, nx, nw, k + 1, V, s2, z2); s2[0] = save; }
    go(r, nx, ny, nz, nw, k + 1, V, s2, z2, 1, T); } }
int main(int c, char **v) { T = atol(v[1]); FILE *f = fopen("input.txt", "r"); double re, im;
  for (int A = 0; A < NA; A++) { if (fscanf(f, "%lf", &AA[A]) != 1) return 1; for (int i = 0; i < 4; i++) { if (fscanf(f, "%lf %lf", &re, &im) != 2) return 1; UL[A][i / 2][i % 2] = re + I * im; } }
  static double complex UPA[NA][2][2]; for (int i = 0; i < 4; i++) { if (fscanf(f, "%lf %lf", &re, &im) != 2) return 1; UP[i / 2][i % 2] = re + I * im; } for (int k = 0; k < NF; k++) for (int j = 0; j < 3; j++) if (fscanf(f, "%lf", &TH[k][j]) != 1) return 1; (void)UPA;
  for (int A = 0; A < NA; A++) { double complex P[2][2] = {{1, 0}, {0, 1}}, Q[2][2]; for (int a = 0; a < 4096; a++) { mul(PW[A][a], P, UP); mul(Q, P, UL[A]); for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) P[i][j] = Q[i][j]; } }
  acc tot = {0};
  #pragma omp parallel for schedule(dynamic, 1)
  for (long a1 = 1; a1 <= T; a1++) { acc r = {0}; double complex U[NA][2][2]; for (int A = 0; A < NA; A++) for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) U[A][i][j] = i == j; int st[24], z[24][3] = {{0}}; for (int i = 0; i < 24; i++) st[i] = i; go(&r, 1, 0, 0, 1, 0, U, st, z, a1, a1);
    #pragma omp critical
    { double *a = (double *)&tot, *b = (double *)&r; for (size_t i = 0; i < (NT * (NA + NF + 1)); i++) a[i] += b[i]; tot.n += r.n; tot.nu += r.nu; } }
  printf("sequences %ld, unturned %ld\n", tot.n, tot.nu); for (int q = 0; q < NT; q++) { printf("tau %.1f |", TAU[q]); for (int A = 0; A < NA; A++) printf(" %8.5f", tot.A[q][A]); printf(" | X, no phase %8.5f | X with phases", tot.S[q]); for (int k = 0; k < NF; k++) printf(" %8.5f", tot.X[q][k]); printf("\n"); } }
