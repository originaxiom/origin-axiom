/* the classes of the mirror's coset G T, G the figure-eight's image in SL(2, O/N), N = 2^k >= 4, and how class sums of G act on them.
   An element M T is held as the matrix Y = M P, with g (M T) g^-1 = g Y conj(g)^-1 "o conj". Usage: twisted N OUT */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef struct { int x[4], y[4]; } M;                /* entries x + y w */
static int N, Q;                                      /* Q = N/4 */
static M mul(M a, M b) { M c; for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) { long x = 0, y = 0; for (int k = 0; k < 2; k++) {
  int p = a.x[2*i+k], q = a.y[2*i+k], r = b.x[2*k+j], s = b.y[2*k+j]; x += p*r - q*s; y += p*s + q*r - q*s; }
  c.x[2*i+j] = x & (N-1); c.y[2*i+j] = y & (N-1); } return c; }
static M conj_(M a) { for (int i = 0; i < 4; i++) { a.x[i] = (a.x[i] - a.y[i]) & (N-1); a.y[i] = (-a.y[i]) & (N-1); } return a; }
static M inv(M a) { M c = {{a.x[3], -a.x[1], -a.x[2], a.x[0]}, {a.y[3], -a.y[1], -a.y[2], a.y[0]}}; for (int i = 0; i < 4; i++) { c.x[i] &= N-1; c.y[i] &= N-1; } return c; }
static int key4(M a) { int k = 0; for (int i = 0; i < 4; i++) k = k*16 + (a.x[i]&3)*4 + (a.y[i]&3); return k; }
static M lift[320], liftinv[320]; static int where4[65536], n4;
static long idx(M g) { int h = where4[key4(g)]; if (h < 0) { fprintf(stderr, "outside G\n"); exit(1); } M u = mul(liftinv[h], g); long k = h; int e[3] = {0, 1, 2};
  for (int i = 0; i < 3; i++) { int x = u.x[e[i]] - (i == 0), y = u.y[e[i]]; k = k*Q + ((x & (N-1)) >> 2); k = k*Q + ((y & (N-1)) >> 2); } return k; }
static int uinv_x, uinv_y;
static void unit_inv(int x, int y) { /* 1/(x + y w) = (x - y - y w)/(x^2 - x y + y^2) */ int n = (x*x - x*y + y*y) & (N-1), r = 1; for (int i = 0; i < 6; i++) r = (r*(2 - n*r)) & (N-1); uinv_x = ((x-y)*r) & (N-1); uinv_y = (-y*r) & (N-1); }
static M elt(long k) { int v[6]; for (int i = 5; i >= 0; i--) { v[i] = (k % Q) * 4; k /= Q; } M u; u.x[0] = (1+v[0]) & (N-1); u.y[0] = v[1]; u.x[1] = v[2]; u.y[1] = v[3]; u.x[2] = v[4]; u.y[2] = v[5];
  int px = u.x[1]*u.x[2] - u.y[1]*u.y[2] + 1, py = u.x[1]*u.y[2] + u.y[1]*u.x[2] - u.y[1]*u.y[2]; unit_inv(u.x[0], u.y[0]); u.x[3] = (px*uinv_x - py*uinv_y) & (N-1); u.y[3] = (px*uinv_y + py*uinv_x - py*uinv_y) & (N-1); return mul(lift[k], u); }
static M word(const char *w, M a, M b) { M r = {{1,0,0,1},{0,0,0,0}}; for (; *w; w++) r = mul(r, *w=='a' ? a : *w=='b' ? b : *w=='A' ? inv(a) : inv(b)); return r; }
static int32_t *find_label(M *gen, int ng, int twist, long order, M Pi, M P, int *count, long **size, long **rep) {
  int32_t *lab = malloc(order*4); memset(lab, 255, order*4); long *stack = malloc(order*8); int n = 0; long *sz = calloc(200000, 8), *rp = calloc(200000, 8); M gi[8]; for (int i = 0; i < ng; i++) gi[i] = twist ? inv(conj_(gen[i])) : inv(gen[i]);
  for (long s = 0; s < order; s++) if (lab[s] < 0) { long top = 0, c = 0; stack[top++] = s; lab[s] = n; while (top) { long k = stack[--top]; c++; M g = elt(k); if (twist) g = mul(g, P);
      for (int i = 0; i < ng; i++) { M h = mul(mul(gen[i], g), gi[i]); if (twist) h = mul(h, Pi); long j = idx(h); if (lab[j] < 0) { lab[j] = n; stack[top++] = j; } } } sz[n] = c; rp[n] = s; if (++n >= 200000) exit(3); }
  free(stack); *count = n; *size = sz; *rep = rp; return lab; }
int main(int ac, char **av) { N = atoi(av[1]); Q = N/4; M a = {{1,1,0,1},{0,0,0,0}}, b = {{1,0,0,1},{0,0,N-1,0}}, P = {{1,1,0,1},{0,1,0,0}}, one = {{1,0,0,1},{0,0,0,0}}, Pi = inv(P); memset(where4, 255, sizeof where4);
  lift[0] = one; where4[key4(one)] = 0; n4 = 1; for (int i = 0; i < n4; i++) for (int s = 0; s < 2; s++) { M g = mul(lift[i], s ? b : a); if (where4[key4(g)] < 0) { where4[key4(g)] = n4; lift[n4++] = g; } }
  for (int i = 0; i < n4; i++) liftinv[i] = inv(lift[i]); long order = 320L*Q*Q*Q*Q*Q*Q; if (n4 != 320) return 2;
  for (long t = 1; t < order; t = t*7 + 3) if (idx(elt(t)) != t) { fprintf(stderr, "index\n"); return 4; }
  M gen[2] = {a, b}; int n; long *size, *rep; int32_t *lab = find_label(gen, 2, 1, order, Pi, P, &n, &size, &rep); long tot = 0; for (int i = 0; i < n; i++) tot += size[i];
  FILE *f = fopen(av[2], "w"); fprintf(f, "{\"N\": %d, \"order\": %ld, \"classes\": %d, \"sizes\": [", N, order, n); for (int i = 0; i < n; i++) fprintf(f, "%s%ld", i ? ", " : "", size[i]);
  #define LAB(Y) lab[idx(mul(Y, Pi))]
  fprintf(f, "], \"inverse\": ["); for (int i = 0; i < n; i++) { M Y = mul(elt(rep[i]), P); /* (Y o conj)^-1 = conj(Y^-1) o conj */ fprintf(f, "%s%d", i ? ", " : "", LAB(conj_(inv(Y)))); }
  M l = word("BabAAbaB", a, b); fprintf(f, "], \"T^c l^i\": ["); M Y = P; for (int c = 1; c < 24; c += 2) { M Z = mul(Y, conj_(l)); fprintf(f, "%s[%d, %d]", c > 1 ? ", " : "", LAB(Y), LAB(Z)); Y = mul(a, Y); }
  fprintf(f, "], \"actions\": {"); const char *ds[] = {"a", "aab", "aB", "ab", "aabb"}; int first = 1;
  int part = ac > 3 ? atoi(av[3]) : 0, parts = ac > 4 ? atoi(av[4]) : 1, sq = n < 48 ? n : 48, most = 5 + sq + 72;
  for (int di = part; di < most; di += parts) { /* five words; squares (Y o conj)^2 = Y conj(Y) of class representatives; products of two */
    char nm[48]; M d; if (di < 5) { d = word(ds[di], a, b); strcpy(nm, ds[di]); } else { int e = di - 5; long c = e < sq ? (long)e * n / sq : (7L*e + 1) % n, c2 = e < sq ? c : (13L*e + 5 + e/7) % n;
      M y = mul(elt(rep[c]), P), y2 = mul(elt(rep[c2]), P); d = mul(y, conj_(y2)); sprintf(nm, "%ld times %ld", c, c2); } long cap = 1L << 26, top = 0; long *st = malloc(cap*8); uint8_t *seen = calloc(order/8 + 1, 1); st[top++] = idx(d); seen[st[0]>>3] |= 1 << (st[0]&7); M ai = inv(a), bi = inv(b);
    long limit = 1500000; int over = 0; for (long h = 0; h < top && !over; h++) { M g = elt(st[h]); M nb[2] = {mul(mul(a, g), ai), mul(mul(b, g), bi)}; for (int i = 0; i < 2; i++) { long j = idx(nb[i]); if (!(seen[j>>3] >> (j&7) & 1)) { seen[j>>3] |= 1 << (j&7); st[top++] = j; if (top > limit) { over = 1; break; } } } }
    free(seen); if (!over) { fprintf(f, "%s\"%s\": {\"size\": %ld, \"rows\": [", first ? "" : ", ", nm, top); first = 0; long *row = malloc(n*8); for (int i = 0; i < n; i++) { memset(row, 0, n*8); M y = mul(elt(rep[i]), P); for (long h = 0; h < top; h++) row[LAB(mul(elt(st[h]), y))]++; fprintf(f, "%s[", i ? ", " : ""); for (int j = 0; j < n; j++) fprintf(f, "%s%ld", j ? "," : "", row[j]); fprintf(f, "]"); } fprintf(f, "]}"); free(row); } free(st); }
  fprintf(f, "}}\n"); fclose(f); printf("N %d order %ld (sum of classes %ld): %d classes of the mirror's coset\n", N, order, tot, n); return 0; }
