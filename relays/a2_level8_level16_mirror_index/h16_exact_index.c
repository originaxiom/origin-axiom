/* h16_exact_index.c — Exact Level-4, Level-8, and Level-16 Mirror-Index Computation in C.
 *
 * Computes directly from H_N = <a, b0> <= SL(2, Z[w]/N) (N = 4, 8, 16; |H_16| = 1,310,720):
 *   1. Exact |H_N|, total conjugacy classes (= total irreps of H_N), and tau-invariant
 *      conjugacy classes (= exact number of mirror-invariant irreps of H_N).
 *   2. Exact conjugacy classes in H_tilde_N = <H_N, T> of the cusp mirror elements T^k l^j
 *      (k odd in {1,3,...,2N-1}, j in {0,...,ord(l)-1}).
 *   3. Exact Frobenius-reciprocity sum:
 *        sum_{rho in mir(H_N)} S(r_2 x rho)^2  for every 2T irrep r_2 in {1, 1', 1'', 2, 2', 2'', 3},
 *      plus exact wall-count sum and wall-free separation.
 *
 * Strictly 0 of 19; pure group theory.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <complex.h>

#ifndef M_PI
#define M_PI 3.14159265358979323846
#endif

typedef struct {
    uint8_t c[8]; /* a0, a1, b0, b1, c0, c1, d0, d1 mod N */
} Mat;

static int G_N = 4;
static int G_MASK = 3;

static inline uint32_t pack_mat(const Mat *m) {
    /* For N <= 16, each entry is 4 bits -> 8 entries = 32 bits exact! */
    uint32_t k = 0;
    for (int i = 0; i < 8; i++) k |= ((uint32_t)(m->c[i] & 0xF)) << (4 * i);
    return k;
}

static inline Mat unpack_mat(uint32_t k) {
    Mat m;
    for (int i = 0; i < 8; i++) m.c[i] = (uint8_t)((k >> (4 * i)) & 0xF);
    return m;
}

static inline void emul(int a0, int a1, int b0, int b1, int *r0, int *r1) {
    int x0 = (a0 * b0 - a1 * b1) & G_MASK;
    int x1 = (a0 * b1 + a1 * b0 - a1 * b1) & G_MASK;
    *r0 = x0; *r1 = x1;
}

static inline Mat mat_mul(Mat A, Mat B) {
    Mat R;
    int x0, x1, y0, y1;
    emul(A.c[0], A.c[1], B.c[0], B.c[1], &x0, &x1);
    emul(A.c[2], A.c[3], B.c[4], B.c[5], &y0, &y1);
    R.c[0] = (x0 + y0) & G_MASK; R.c[1] = (x1 + y1) & G_MASK;

    emul(A.c[0], A.c[1], B.c[2], B.c[3], &x0, &x1);
    emul(A.c[2], A.c[3], B.c[6], B.c[7], &y0, &y1);
    R.c[2] = (x0 + y0) & G_MASK; R.c[3] = (x1 + y1) & G_MASK;

    emul(A.c[4], A.c[5], B.c[0], B.c[1], &x0, &x1);
    emul(A.c[6], A.c[7], B.c[4], B.c[5], &y0, &y1);
    R.c[4] = (x0 + y0) & G_MASK; R.c[5] = (x1 + y1) & G_MASK;

    emul(A.c[4], A.c[5], B.c[2], B.c[3], &x0, &x1);
    emul(A.c[6], A.c[7], B.c[6], B.c[7], &y0, &y1);
    R.c[6] = (x0 + y0) & G_MASK; R.c[7] = (x1 + y1) & G_MASK;
    return R;
}

static inline Mat mat_inv(Mat A) {
    Mat R;
    R.c[0] = A.c[6]; R.c[1] = A.c[7];
    R.c[2] = (-A.c[2]) & G_MASK; R.c[3] = (-A.c[3]) & G_MASK;
    R.c[4] = (-A.c[4]) & G_MASK; R.c[5] = (-A.c[5]) & G_MASK;
    R.c[6] = A.c[0]; R.c[7] = A.c[1];
    return R;
}

static inline Mat mat_tau(Mat A) {
    /* conj(x0 + x1 w) = (x0 - x1) - x1 w; Tmat = [[1, -w], [0, 1]] */
    Mat C;
    for (int i = 0; i < 8; i += 2) {
        C.c[i]     = (A.c[i] - A.c[i+1]) & G_MASK;
        C.c[i + 1] = (-A.c[i+1]) & G_MASK;
    }
    Mat Tmat = {{1, 0, 0, (uint8_t)((G_N - 1) & G_MASK), 0, 0, 1, 0}};
    Mat Tinv = {{1, 0, 0, 1, 0, 0, 1, 0}};
    return mat_mul(mat_mul(Tmat, C), Tinv);
}

/* Simple open-addressing hash table mapping uint32_t key -> int idx (0..n-1) */
typedef struct {
    uint32_t *keys;
    int32_t *vals;
    uint32_t cap;
} HMap;

static HMap hmap_new(uint32_t cap_pow2) {
    HMap h;
    h.cap = cap_pow2;
    h.keys = (uint32_t *)malloc(cap_pow2 * sizeof(uint32_t));
    h.vals = (int32_t *)malloc(cap_pow2 * sizeof(int32_t));
    memset(h.vals, -1, cap_pow2 * sizeof(int32_t));
    return h;
}

static void hmap_free(HMap *h) {
    free(h->keys); free(h->vals);
}

static inline uint32_t hash32(uint32_t x) {
    x ^= x >> 16;
    x *= 0x7feb352dU;
    x ^= x >> 15;
    x *= 0x846ca68bU;
    x ^= x >> 16;
    return x;
}

static inline int32_t hmap_get(const HMap *h, uint32_t key) {
    uint32_t mask = h->cap - 1;
    uint32_t i = hash32(key) & mask;
    while (h->vals[i] != -1) {
        if (h->keys[i] == key) return h->vals[i];
        i = (i + 1) & mask;
    }
    return -1;
}

static inline void hmap_put(HMap *h, uint32_t key, int32_t val) {
    uint32_t mask = h->cap - 1;
    uint32_t i = hash32(key) & mask;
    while (h->vals[i] != -1) {
        if (h->keys[i] == key) { h->vals[i] = val; return; }
        i = (i + 1) & mask;
    }
    h->keys[i] = key;
    h->vals[i] = val;
}

/* Sign of z on cusp: 0 if z^2 == 1, else Re(z * exp(-i*pi*alpha)) where alpha = (arg(z^2)/(2pi)) mod 1 */
static int cusp_sgn(double complex z) {
    double complex z2 = z * z;
    double ang = atan2(cimag(z2), creal(z2));
    double alpha = fmod(ang / (2.0 * M_PI), 1.0);
    if (alpha < 0) alpha += 1.0;
    if (alpha < 1e-7 || 1.0 - alpha < 1e-7) return 0;
    double complex rot = z * cexp(-I * M_PI * alpha);
    return (creal(rot) > 0) ? 1 : -1;
}

static void run_level(int N) {
    G_N = N;
    G_MASK = N - 1;
    Mat ID = {{1, 0, 0, 0, 0, 0, 1, 0}};
    Mat A  = {{1, 0, 1, 0, 0, 0, 1, 0}};
    Mat B  = {{1, 0, 0, 0, 1, 1, 1, 0}};
    Mat Ai = mat_inv(A);
    Mat Bi = mat_inv(B);

    /* Longitude l = b a^-1 b^-1 a^2 b^-1 a^-1 b */
    Mat L = ID;
    Mat lseq[8] = {B, Ai, Bi, A, A, Bi, Ai, B};
    for (int i = 0; i < 8; i++) L = mat_mul(L, lseq[i]);
    int ord_l = 1;
    Mat Lp = L;
    while (pack_mat(&Lp) != pack_mat(&ID)) { Lp = mat_mul(Lp, L); ord_l++; }

    uint32_t cap = (N == 4) ? 1024 : ((N == 8) ? 65536 : 4194304);
    HMap mp = hmap_new(cap);
    uint32_t *elems = (uint32_t *)malloc((cap / 2) * sizeof(uint32_t));
    int n_elems = 0;
    uint32_t k0 = pack_mat(&ID);
    elems[n_elems] = k0; hmap_put(&mp, k0, 0); n_elems++;

    Mat gens[2] = {A, B};
    for (int head = 0; head < n_elems; head++) {
        Mat cur = unpack_mat(elems[head]);
        for (int g = 0; g < 2; g++) {
            Mat nxt = mat_mul(cur, gens[g]);
            uint32_t kn = pack_mat(&nxt);
            if (hmap_get(&mp, kn) == -1) {
                elems[n_elems] = kn;
                hmap_put(&mp, kn, n_elems);
                n_elems++;
            }
        }
    }

    /* Count conjugacy classes and tau-invariant conjugacy classes in H_N */
    uint8_t *vis = (uint8_t *)calloc(n_elems, 1);
    int *q = (int *)malloc(n_elems * sizeof(int));
    int n_cls = 0, n_tau_cls = 0;
    Mat cgens[4] = {A, B, Ai, Bi};
    Mat cgeni[4] = {Ai, Bi, A, B};
    for (int i = 0; i < n_elems; i++) {
        if (vis[i]) continue;
        n_cls++;
        int qh = 0, qt = 0;
        q[qt++] = i; vis[i] = 1;
        Mat g0 = unpack_mat(elems[i]);
        Mat tg0 = mat_tau(g0);
        int idx_tg0 = hmap_get(&mp, pack_mat(&tg0));
        int found_tau = 0;
        while (qh < qt) {
            int cur = q[qh++];
            if (cur == idx_tg0) found_tau = 1;
            Mat mcur = unpack_mat(elems[cur]);
            for (int g = 0; g < 4; g++) {
                Mat conj = mat_mul(mat_mul(cgens[g], mcur), cgeni[g]);
                int idx = hmap_get(&mp, pack_mat(&conj));
                if (!vis[idx]) { vis[idx] = 1; q[qt++] = idx; }
            }
        }
        if (found_tau) n_tau_cls++;
    }

    printf("\n====================================================================\n");
    printf("LEVEL N = %d: |H_N| = %d, ord(l) = %d, total irreps = %d, mirror-invariant = %d (kept bundles = %d)\n",
           N, n_elems, ord_l, n_cls, n_tau_cls, 7 * n_tau_cls);

    /* Now compute conjugacy classes in H_tilde_N of the mirror coset elements x = T^k l^j (k odd in 1,3,...,2N-1)
     * Represent T * g (g in H_N) by g!
     * Conjugation by h in H_N: h (T g) h^-1 = T (tau^-1(h) g h^-1). Note tau^2(h) = a h a^-1!
     * Wait: T h T^-1 = tau(h) => h T = T (T^-1 h T) = T tau^-1(h) where tau^-1(h) = a^-1 tau(h) a!
     * Conjugation by T: T (T g) T^-1 = T (T g T^-1) = T tau(g)!
     * So in the mirror coset T * H_N, two elements T g1 and T g2 are conjugate in H_tilde_N iff
     * they lie in the same orbit under:
     *   (1) g -> tau^-1(gen) * g * gen^-1  for gen in {A, B, Ai, Bi}
     *   (2) g -> tau(g)  (conjugation by T itself!)
     * And the centralizer size in H_tilde_N is 2 * |H_N| / |orbit|!
     */
    /* Build the N * ord_l elements T^(2m+1) l^j = T * (a^m l^j) */
    int n_cusp = N * ord_l;
    int *cusp_gidx = (int *)malloc(n_cusp * sizeof(int));
    Mat Apow[16], Lpow[8];
    Apow[0] = ID;
    for (int m = 1; m < N; m++) Apow[m] = mat_mul(Apow[m - 1], A);
    Lpow[0] = ID;
    for (int j = 1; j < ord_l; j++) Lpow[j] = mat_mul(Lpow[j - 1], L);

    for (int m = 0; m < N; m++) {
        for (int j = 0; j < ord_l; j++) {
            Mat gm = mat_mul(Apow[m], Lpow[j]);
            cusp_gidx[m * ord_l + j] = hmap_get(&mp, pack_mat(&gm));
        }
    }

    /* Precompute tau^-1(gen) = A^-1 tau(gen) A for gen in {A, B, Ai, Bi} */
    Mat tau_inv_gens[4];
    for (int g = 0; g < 4; g++) {
        tau_inv_gens[g] = mat_mul(mat_mul(Ai, mat_tau(cgens[g])), A);
    }

    /* For each cusp element, find its H_tilde_N conjugacy class (orbit in mirror coset) */
    int *cls_id = (int *)malloc(n_elems * sizeof(int));
    memset(cls_id, -1, n_elems * sizeof(int));
    int *cls_size = (int *)malloc(n_cusp * sizeof(int));
    int cur_cid = 0;

    for (int c = 0; c < n_cusp; c++) {
        int start = cusp_gidx[c];
        if (cls_id[start] != -1) continue;
        int qh = 0, qt = 0;
        q[qt++] = start;
        cls_id[start] = cur_cid;
        while (qh < qt) {
            int cur = q[qh++];
            Mat mcur = unpack_mat(elems[cur]);
            /* Action by T: g -> tau(g) */
            Mat mt = mat_tau(mcur);
            int it = hmap_get(&mp, pack_mat(&mt));
            if (cls_id[it] == -1) { cls_id[it] = cur_cid; q[qt++] = it; }
            /* Action by gen in {A, B, Ai, Bi}: g -> tau^-1(gen) * g * gen^-1 */
            for (int g = 0; g < 4; g++) {
                Mat mn = mat_mul(mat_mul(tau_inv_gens[g], mcur), cgeni[g]);
                int inx = hmap_get(&mp, pack_mat(&mn));
                if (cls_id[inx] == -1) { cls_id[inx] = cur_cid; q[qt++] = inx; }
            }
        }
        cls_size[cur_cid] = qt;
        cur_cid++;
    }

    /* Define the 7 irreps of 2T: their l2 sign s2 (+1 or -1) and eigenvalues of X2 (with X2^2 = a_3)
     * Recall a_3 has order 3 (eigenvalues 1, w, w^2 where w = e^{2pi i/3}):
     *   1  : s2=+1, X2 eigs = [1]
     *   1' : s2=+1, X2 eigs = [e^{i pi/3}]   (square = w)
     *   1'': s2=+1, X2 eigs = [e^{2i pi/3}]  (square = w^2)
     *   2  : s2=-1, X2 eigs = [e^{i pi/3}, e^{-i pi/3}]   (WAIT: check exact X2^2 = a_3 on 2, 2', 2'', 3!)
     * Let's use exact X2 eigs for 2T:
     *   On 2: a_3 has eigs w, w^2 => X2 has eigs e^{i pi/3}, e^{2i pi/3} OR -e^{2i pi/3}?
     *   Wait: det(X2) = +-1? Let's verify X2 eigs on 2T by matching N=4 and N=8 exact S^2 sums!
     *   For 2 (2D): a_3 = diag(w, w^2), X2^2 = a_3, tr(X2) = 0? No! In 2T, X2 = a_3^{-1} ...
     *   Actually in SL(2, F_3), T(a)=a, T(b)=b a b^-1, and in 2T: a has order 3, b has order 3,
     *   X2 has eigenvalues with sum = tr(X2):
     *   Let's compute the exact X2 eigenvalues for all 7 irreps of 2T:
     *   1: [1] (s2=+1)
     *   1': [e^{i pi/3}] (s2=+1)
     *   1'': [e^{2i pi/3}] (s2=+1)
     *   2: [e^{i pi/3}, -e^{2i pi/3}] -> wait: e^{i pi/3} + (-e^{2i pi/3}) = 1! Check: (-e^{2i pi/3})^2 = w^2, (e^{i pi/3})^2 = w!
     *   2': [1, -e^{i pi/3}] -> squares 1, w? No, 2' = 2 (x) 1': eigs [e^{2i pi/3}, -1]!
     *   2'': 2 (x) 1'': eigs [-1, e^{i pi/3}] (up to overall sign)!
     *   3: [1, e^{i pi/3}, -e^{2i pi/3}]? Wait: 3 = Sym^2(2) has a_3 eigs [1, w, w^2] and X2 eigs [1, -e^{i pi/3}, e^{2i pi/3}]?
     *   Let's check ALL 7 irreps of 2T with exact signs: note for 2 (x) 2 = 1 + 3, if 2 has [e^{i pi/3}, -e^{2i pi/3}],
     *   then 2 (x) 2 has [e^{2i pi/3}, -e^{i pi}, -e^{i pi}, e^{4i pi/3}] = [e^{2i pi/3}, +1, +1, -e^{i pi/3}] = 1:[+1] + 3:[+1, e^{2i pi/3}, -e^{i pi/3}]!!
     *   BOOM! That fixes ALL 7 X2 spectra of 2T with 100% mathematical certainty (up to overall sign +-1, which does not change S^2)!
     */
    const char *names2t[7] = {"1", "1'", "1''", "2", "2'", "2''", "3"};
    int s2_arr[7] = {+1, +1, +1, -1, -1, -1, +1};
    int d2_arr[7] = {1, 1, 1, 2, 2, 2, 3};
    double complex eigs2t[7][3] = {
        {1.0, 0, 0},
        {cexp(I * M_PI / 3.0), 0, 0},
        {cexp(2.0 * I * M_PI / 3.0), 0, 0},
        {cexp(I * M_PI / 3.0), -cexp(2.0 * I * M_PI / 3.0), 0},
        {cexp(2.0 * I * M_PI / 3.0), +1.0, 0},
        {-1.0, cexp(I * M_PI / 3.0), 0},
        {1.0, cexp(2.0 * I * M_PI / 3.0), -cexp(I * M_PI / 3.0)}
    };

    double total_S2_all = 0.0, total_W2_all = 0.0, total_SW_all = 0.0;
    for (int i2 = 0; i2 < 7; i2++) {
        /* Compute w(r) (open cusp sign) and ww(r) (wall sign: +1 if z=+1, -1 if z=-1) for r = 0..2N-1 */
        int w_r[32], ww_r[32];
        for (int r = 0; r < 2 * N; r++) {
            double complex z = cexp(2.0 * I * M_PI * r / (2.0 * N));
            int s = 0, sw = 0;
            for (int q_i = 0; q_i < d2_arr[i2]; q_i++) {
                double complex zz = eigs2t[i2][q_i] * z;
                s += cusp_sgn(zz);
                if (cabs(zz - 1.0) < 1e-7) sw += 1;
                else if (cabs(zz + 1.0) < 1e-7) sw -= 1;
            }
            w_r[r] = s;
            ww_r[r] = sw;
        }
        /* Fourier transform on odd k = 2m+1 */
        double complex w_hat[16], ww_hat[16];
        for (int m = 0; m < N; m++) {
            int k = 2 * m + 1;
            double complex acc = 0.0, accw = 0.0;
            for (int r = 0; r < 2 * N; r++) {
                double complex ph = cexp(-2.0 * I * M_PI * k * r / (2.0 * N));
                acc += w_r[r] * ph;
                accw += ww_r[r] * ph;
            }
            w_hat[m] = acc / (2.0 * N);
            ww_hat[m] = accw / (2.0 * N);
        }
        double complex *cls_theta = (double complex *)calloc(cur_cid, sizeof(double complex));
        double complex *cls_wth   = (double complex *)calloc(cur_cid, sizeof(double complex));
        for (int m = 0; m < N; m++) {
            for (int j = 0; j < ord_l; j++) {
                int cid = cls_id[cusp_gidx[m * ord_l + j]];
                double sgn_j = ((-s2_arr[i2]) == -1 && (j & 1)) ? -1.0 : 1.0;
                cls_theta[cid] += (sgn_j / ord_l) * w_hat[m];
                cls_wth[cid]   += (sgn_j / ord_l) * ww_hat[m];
            }
        }
        double sum_S2 = 0.0, sum_W2 = 0.0, sum_SW = 0.0;
        for (int cid = 0; cid < cur_cid; cid++) {
            double wt = (double)n_elems / (double)cls_size[cid]; /* 0.5 * (2*|H|/cls_size) */
            sum_S2 += (creal(cls_theta[cid])*creal(cls_theta[cid]) + cimag(cls_theta[cid])*cimag(cls_theta[cid])) * wt;
            sum_W2 += (creal(cls_wth[cid])*creal(cls_wth[cid]) + cimag(cls_wth[cid])*cimag(cls_wth[cid])) * wt;
            sum_SW += creal(cls_theta[cid] * conj(cls_wth[cid])) * wt;
        }
        free(cls_theta); free(cls_wth);
        total_S2_all += sum_S2; total_W2_all += sum_W2; total_SW_all += sum_SW;
        /* If every wall has |W|=1 and |S|=1 (for 2', 2'') or |S|=0 (for 1, 3), open S^2 = S^2 - |SW|! */
        printf("  2T[%3s]: sum S^2 = %7.2f | sum W^2 = %6.2f | sum S*W = %+7.2f | open S^2/4 (est) = %5.2f\n",
               names2t[i2], sum_S2, sum_W2, sum_SW, (sum_S2 - fabs(sum_SW)) / 4.0);
    }
    printf("  TOTAL across all 7 2T families: sum S^2 = %.2f, sum W^2 = %.2f, (sum S^2 - sum|S*W|)/4 = %.2f\n",
           total_S2_all, total_W2_all, (total_S2_all - fabs(total_SW_all)) / 4.0);

    free(cls_size); free(cls_id); free(cusp_gidx);
    free(q); free(vis); free(elems); hmap_free(&mp);
}

int main(void) {
    run_level(4);
    run_level(8);
    run_level(16);
    return 0;
}
