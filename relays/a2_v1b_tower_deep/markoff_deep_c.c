/*
 * markoff_deep_c.c — Multi-threaded C engine for Card A2-V1b (M96, 0 of 19).
 * Compile: cc -O3 -march=native -pthread -lm -o markoff_deep_c markoff_deep_c.c
 *
 * Modes:
 *   ./markoff_deep_c bfs <n> [threads]
 *       Full-orbit exact BFS from (1,1,1) on M_{3^n} (8 * 9^(n-1) vertices) up to n = 9 (344,373,768 pts).
 *       Verifies connectedness, cubic equation, bipartiteness, eccentricity, mean distance, and full shells.
 *   ./markoff_deep_c gauge <n> <mode: ha|hmix> <steps> <seed_mode: 0|1> [threads]
 *       Exact 9x-reduced new-fiber gauge operator H_a(n) (6/9 O(2)) or H_mix(n) (2/9 U(1)) on M_{3^(n-1)}
 *       up to n = 10 (half = 172,186,884, full orbit = 3,099,363,912 pts).
 *       Asserts exact Hermiticity/symmetry and outputs Lanczos tridiagonal (alphas, betas) for exact eigensolve.
 */

#include <assert.h>
#include <math.h>
#include <pthread.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

static double wall_sec(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (double)ts.tv_sec + 1e-9 * (double)ts.tv_nsec;
}

static uint64_t pow3_u64(int e) {
    uint64_t r = 1;
    for (int i = 0; i < e; i++) r *= 3;
    return r;
}

/* Encode (a, b, c) in M_{3^m} -> full index in [0, 8 * 9^(m-1)) */
static inline uint32_t encode_full(uint32_t a, uint32_t b, uint32_t c, int m) {
    uint32_t idx = (((a % 3) - 1) << 2) | (((b % 3) - 1) << 1) | ((c % 3) - 1);
    uint32_t ta = a / 3, tb = b / 3;
    for (int k = 1; k < m; k++) {
        idx = idx * 9 + 3 * (ta % 3) + (tb % 3);
        ta /= 3;
        tb /= 3;
    }
    return idx;
}

/* Encode (a, b) in V_+ or V_- of M_{3^m} -> half index in [0, 4 * 9^(m-1)) */
static inline uint32_t encode_half(uint32_t a, uint32_t b, int m) {
    uint32_t idx = (((a % 3) - 1) << 1) | ((b % 3) - 1);
    uint32_t ta = a / 3, tb = b / 3;
    for (int k = 1; k < m; k++) {
        idx = idx * 9 + 3 * (ta % 3) + (tb % 3);
        ta /= 3;
        tb /= 3;
    }
    return idx;
}

/* Decode full index in [0, 8 * 9^(m-1)) -> exact (a, b, c) mod 3^m via Hensel lift */
static inline void decode_full(uint32_t idx, int m, uint32_t *oa, uint32_t *ob, uint32_t *oc) {
    uint32_t digits[16];
    uint32_t tmp = idx;
    for (int k = m - 1; k >= 1; k--) {
        digits[k] = tmp % 9;
        tmp /= 9;
    }
    uint32_t a = ((tmp >> 2) & 1) + 1;
    uint32_t b = ((tmp >> 1) & 1) + 1;
    uint32_t c = (tmp & 1) + 1;
    uint64_t p = 3;
    for (int k = 1; k < m; k++) {
        uint32_t u = digits[k] / 3;
        uint32_t v = digits[k] % 3;
        uint64_t F = (uint64_t)a * a + (uint64_t)b * b + (uint64_t)c * c - 3ULL * (uint64_t)a * b * c;
        /* F is divisible by p; handle signedness safely via int64_t */
        int64_t Fs = (int64_t)F;
        int64_t q = (Fs / (int64_t)p) % 3;
        if (q < 0) q += 3;
        int64_t a3 = a % 3, b3 = b % 3, c3 = c % 3;
        int64_t w = ((q - a3 * (int64_t)u - b3 * (int64_t)v) * c3) % 3;
        if (w < 0) w += 3;
        a += (uint32_t)(p * u);
        b += (uint32_t)(p * v);
        c += (uint32_t)(p * (uint64_t)w);
        p *= 3;
    }
    *oa = a;
    *ob = b;
    *oc = c;
}

/* Decode half index in [0, 4 * 9^(m-1)) and parity (0 => abc=1 mod 3, 1 => abc=2 mod 3) -> exact (a, b, c) */
static inline void decode_half(uint32_t hidx, int parity, int m, uint32_t *oa, uint32_t *ob, uint32_t *oc) {
    uint32_t digits[16];
    uint32_t tmp = hidx;
    for (int k = m - 1; k >= 1; k--) {
        digits[k] = tmp % 9;
        tmp /= 9;
    }
    uint32_t a = ((tmp >> 1) & 1) + 1;
    uint32_t b = (tmp & 1) + 1;
    /* Want (a * b * c) % 3 == (parity == 0 ? 1 : 2) */
    uint32_t ab3 = (a * b) % 3;
    uint32_t target = (parity == 0) ? 1 : 2;
    uint32_t c = ((ab3 == target) ? 1 : 2);
    uint64_t p = 3;
    for (int k = 1; k < m; k++) {
        uint32_t u = digits[k] / 3;
        uint32_t v = digits[k] % 3;
        int64_t Fs = (int64_t)((uint64_t)a * a + (uint64_t)b * b + (uint64_t)c * c) - 3LL * (int64_t)a * (int64_t)b * (int64_t)c;
        int64_t q = (Fs / (int64_t)p) % 3;
        if (q < 0) q += 3;
        int64_t a3 = a % 3, b3 = b % 3, c3 = c % 3;
        int64_t w = ((q - a3 * (int64_t)u - b3 * (int64_t)v) * c3) % 3;
        if (w < 0) w += 3;
        a += (uint32_t)(p * u);
        b += (uint32_t)(p * v);
        c += (uint32_t)(p * (uint64_t)w);
        p *= 3;
    }
    *oa = a;
    *ob = b;
    *oc = c;
}

/* ======================== MODE 1: MULTI-THREADED EXACT FULL BFS ======================== */

typedef struct {
    int tid, nthreads, n;
    uint64_t mod;
    int8_t cur_d;
    const uint32_t *front;
    size_t f_start, f_end;
    int8_t *dist;
    uint32_t *local_next;
    size_t local_cap;
    size_t local_len;
    int odd_cycle_found;
    int cubic_err;
} bfs_arg_t;

static void *bfs_worker(void *vp) {
    bfs_arg_t *arg = (bfs_arg_t *)vp;
    int n = arg->n;
    uint64_t mod = arg->mod;
    int8_t cur_d = arg->cur_d;
    int8_t nxt_d = (int8_t)(cur_d + 1);
    int8_t *dist = arg->dist;
    uint32_t *lnext = arg->local_next;
    size_t lcap = arg->local_cap;
    size_t llen = 0;
    int odd = 0;
    int cerr = 0;

    for (size_t i = arg->f_start; i < arg->f_end; i++) {
        uint32_t u = arg->front[i];
        uint32_t a, b, c;
        decode_full(u, n, &a, &b, &c);
        int64_t chk = ((int64_t)a * a + (int64_t)b * b + (int64_t)c * c - 3LL * (int64_t)a * b * c) % (int64_t)mod;
        if (chk != 0) cerr++;

        int64_t a0s = (3LL * (int64_t)b * c - (int64_t)a) % (int64_t)mod; if (a0s < 0) a0s += (int64_t)mod;
        int64_t b1s = (3LL * (int64_t)a * c - (int64_t)b) % (int64_t)mod; if (b1s < 0) b1s += (int64_t)mod;
        int64_t c2s = (3LL * (int64_t)a * b - (int64_t)c) % (int64_t)mod; if (c2s < 0) c2s += (int64_t)mod;

        uint32_t vs[3];
        vs[0] = encode_full((uint32_t)a0s, b, c, n);
        vs[1] = encode_full(a, (uint32_t)b1s, c, n);
        vs[2] = encode_full(a, b, (uint32_t)c2s, n);

        for (int r = 0; r < 3; r++) {
            uint32_t v = vs[r];
            int8_t dv = __atomic_load_n(&dist[v], __ATOMIC_RELAXED);
            if (dv == -1) {
                int8_t expected = -1;
                if (__atomic_compare_exchange_n(&dist[v], &expected, nxt_d, 0, __ATOMIC_RELAXED, __ATOMIC_RELAXED)) {
                    if (llen == lcap) {
                        lcap = lcap * 2 + 1024;
                        lnext = (uint32_t *)realloc(lnext, lcap * sizeof(uint32_t));
                        assert(lnext != NULL);
                    }
                    lnext[llen++] = v;
                } else if (expected == cur_d) {
                    odd = 1;
                }
            } else if (dv == cur_d) {
                odd = 1;
            }
        }
    }
    arg->local_next = lnext;
    arg->local_cap = lcap;
    arg->local_len = llen;
    arg->odd_cycle_found = odd;
    arg->cubic_err = cerr;
    return NULL;
}

static int run_bfs(int n, int nthreads) {
    double t0 = wall_sec();
    uint64_t mod = pow3_u64(n);
    uint64_t N = 8;
    for (int k = 1; k < n; k++) N *= 9;

    int8_t *dist = (int8_t *)malloc(N);
    assert(dist != NULL);
    memset(dist, -1, N);

    uint32_t start = encode_full(1, 1, 1, n);
    assert(start == 0);
    dist[start] = 0;

    uint32_t *front = (uint32_t *)malloc(sizeof(uint32_t));
    front[0] = start;
    size_t flen = 1;

    uint64_t shells[128];
    int d = 0;
    shells[0] = 1;
    uint64_t visited = 1;
    double sum_dist = 0.0;
    int any_odd = 0;
    int any_cerr = 0;

    pthread_t *th = (pthread_t *)malloc((size_t)nthreads * sizeof(pthread_t));
    bfs_arg_t *args = (bfs_arg_t *)calloc((size_t)nthreads, sizeof(bfs_arg_t));
    for (int t = 0; t < nthreads; t++) {
        args[t].local_cap = 4096;
        args[t].local_next = (uint32_t *)malloc(args[t].local_cap * sizeof(uint32_t));
    }

    while (flen > 0) {
        int active = (flen < 4096) ? 1 : nthreads;
        for (int t = 0; t < active; t++) {
            size_t s = (flen * (size_t)t) / (size_t)active;
            size_t e = (flen * (size_t)(t + 1)) / (size_t)active;
            args[t].tid = t; args[t].nthreads = active; args[t].n = n; args[t].mod = mod;
            args[t].cur_d = (int8_t)d; args[t].front = front;
            args[t].f_start = s; args[t].f_end = e; args[t].dist = dist;
            args[t].local_len = 0; args[t].odd_cycle_found = 0; args[t].cubic_err = 0;
            if (active == 1) {
                bfs_worker(&args[t]);
            } else {
                pthread_create(&th[t], NULL, bfs_worker, &args[t]);
            }
        }
        size_t next_len = 0;
        for (int t = 0; t < active; t++) {
            if (active > 1) pthread_join(th[t], NULL);
            next_len += args[t].local_len;
            if (args[t].odd_cycle_found) any_odd = 1;
            any_cerr += args[t].cubic_err;
        }
        free(front);
        if (next_len == 0) break;
        d++;
        front = (uint32_t *)malloc(next_len * sizeof(uint32_t));
        assert(front != NULL);
        size_t off = 0;
        for (int t = 0; t < active; t++) {
            if (args[t].local_len > 0) {
                memcpy(front + off, args[t].local_next, args[t].local_len * sizeof(uint32_t));
                off += args[t].local_len;
            }
        }
        flen = next_len;
        shells[d] = (uint64_t)flen;
        visited += (uint64_t)flen;
        sum_dist += (double)d * (double)flen;
    }

    for (int t = 0; t < nthreads; t++) free(args[t].local_next);
    free(args); free(th); free(dist);

    assert(visited == N);
    assert(any_cerr == 0);
    double mean_d = sum_dist / (double)N;
    double dt = wall_sec() - t0;
    printf("BFS_RESULT n=%d markoff_mod=%llu trace_mod=%llu orbit_size=%llu visited=%llu ecc=%d mean_dist=%.8f bipartite=%d cubic_err=%d seconds=%.3f\n",
           n, (unsigned long long)mod, (unsigned long long)(3 * mod), (unsigned long long)N,
           (unsigned long long)visited, d, mean_d, any_odd ? 0 : 1, any_cerr, dt);
    printf("SHELLS");
    for (int k = 0; k <= d; k++) printf(" %llu", (unsigned long long)shells[k]);
    printf("\n");
    return 0;
}

/* ======================== MODE 2: MULTI-THREADED GAUGE LANCZOS (H_a, H_mix) ======================== */

typedef struct {
    int m;
    uint64_t mod_prev, mod;
    uint32_t half;
    uint32_t *p_j0, *p_j1, *p_j2;
    uint32_t *n_j0, *n_j1, *n_j2;
    uint8_t *p_pack, *n_pack; /* bits 0..1: d0; bits 2..3: m0; bits 4..5: m1 */
    double *vr, *vi;
    double *vpr, *vpi;
    double *wr, *wi;
    double *psir, *psii;
    int is_hmix;
    int seed_mode;
    double alpha, beta;
    int step_j;
} gauge_ctx_t;

typedef struct {
    gauge_ctx_t *ctx;
    int tid, nthreads;
    uint32_t start, end;
    int phase; /* 0=build, 1=check, 2=B_plus, 3=B_minus_and_alpha, 4=orth_and_norm, 5=scale, 6=init_seed */
    double partial_re;
    double partial_norm2;
    int errs;
} gworker_t;

static const double COS3[3] = {1.0, -0.5, -0.5};
static const double SIN3_POS[3] = {0.0, 0.86602540378443864676, -0.86602540378443864676};
static const double SIN3_NEG[3] = {0.0, -0.86602540378443864676, 0.86602540378443864676};

static void *gauge_worker(void *vp) {
    gworker_t *gw = (gworker_t *)vp;
    gauge_ctx_t *ctx = gw->ctx;
    uint32_t s = gw->start, e = gw->end;
    int m = ctx->m;
    uint64_t mp = ctx->mod_prev, mod = ctx->mod;

    if (gw->phase == 0) {
        /* Build neighbors & packed phases for BOTH V_+ (parity 0) and V_- (parity 1) */
        for (int parity = 0; parity < 2; parity++) {
            uint32_t *j0 = (parity == 0) ? ctx->p_j0 : ctx->n_j0;
            uint32_t *j1 = (parity == 0) ? ctx->p_j1 : ctx->n_j1;
            uint32_t *j2 = (parity == 0) ? ctx->p_j2 : ctx->n_j2;
            uint8_t *pk = (parity == 0) ? ctx->p_pack : ctx->n_pack;
            for (uint32_t i = s; i < e; i++) {
                uint32_t a, b, c;
                decode_half(i, parity, m, &a, &b, &c);
                int64_t r0 = (3LL * (int64_t)b * c - (int64_t)a) % (int64_t)mod; if (r0 < 0) r0 += (int64_t)mod;
                int64_t r1 = (3LL * (int64_t)a * c - (int64_t)b) % (int64_t)mod; if (r1 < 0) r1 += (int64_t)mod;
                uint32_t a0 = (uint32_t)((uint64_t)r0 % mp);
                uint32_t d0 = (uint32_t)((uint64_t)r0 / mp);
                uint32_t b1 = (uint32_t)((uint64_t)r1 % mp);
                uint32_t d1 = (uint32_t)((uint64_t)r1 / mp);
                j0[i] = encode_half(a0, b, m);
                j1[i] = encode_half(a, b1, m);
                j2[i] = encode_half(a, b, m); /* wait: c2 changes c, NOT a or b! So encode_half(a, b) is literally i!! */
                /* Wait: c2 flips parity (V_+ <-> V_-), keeping a and b identical, so its half-index in the OTHER half is literally i! */
                int m0 = (-(int)(a % 3) * (int)d0) % 3; if (m0 < 0) m0 += 3;
                int m1 = ((int)(b % 3) * (int)d1) % 3;
                pk[i] = (uint8_t)(d0 | (m0 << 2) | (m1 << 4));
            }
        }
    } else if (gw->phase == 1) {
        /* Exact involution/Hermiticity verification across ALL vertices */
        int errs = 0;
        for (uint32_t i = s; i < e; i++) {
            uint32_t q0 = ctx->p_j0[i];
            uint32_t q1 = ctx->p_j1[i];
            uint8_t pp = ctx->p_pack[i];
            uint8_t np0 = ctx->n_pack[q0];
            uint8_t np1 = ctx->n_pack[q1];
            if ((pp & 3) != (np0 & 3)) errs++;
            if ((((pp >> 2) & 3) + ((np0 >> 2) & 3)) % 3 != 0) errs++;
            if ((((pp >> 4) & 3) + ((np1 >> 4) & 3)) % 3 != 0) errs++;
            if (ctx->n_j0[q0] != i || ctx->n_j1[q1] != i || ctx->p_j2[i] != i) errs++;
        }
        gw->errs = errs;
    } else if (gw->phase == 6) {
        double *vr = ctx->vr, *vi = ctx->vi;
        double n2 = 0.0;
        int sm = ctx->seed_mode;
        for (uint32_t i = s; i < e; i++) {
            double idx = (double)(i + 1);
            double r, im;
            if (sm == 0) {
                r = cos(idx * 0.6366197723675814) + 0.5 * cos(fmod(idx * idx, 1000003.0) * 0.137);
                im = sin(idx * 1.4142135623730951);
            } else {
                r = sin(idx * 2.23606797749979) + 0.3 * sin((double)((i + 1) % 97) * 0.73);
                im = -0.7 * cos(idx * 3.141592653589793);
            }
            vr[i] = r; vi[i] = im;
            n2 += r * r + im * im;
        }
        gw->partial_norm2 = n2;
    } else if (gw->phase == 2) {
        /* Apply B_+ : V_+ -> V_- (psir, psii = B_+ v) */
        const double *vr = ctx->vr, *vi = ctx->vi;
        double *pr = ctx->psir, *pi = ctx->psii;
        const uint32_t *j0 = ctx->n_j0, *j1 = ctx->n_j1;
        const uint8_t *pk = ctx->n_pack;
        const double inv3 = 1.0 / 3.0;
        if (!ctx->is_hmix) {
            for (uint32_t i = s; i < e; i++) {
                uint32_t k0 = j0[i], k1 = j1[i];
                uint8_t d0 = pk[i] & 3;
                double c = COS3[d0], sn = SIN3_NEG[d0];
                /* omega^(-d0) * conj(v[k0]) = (c + i*sn)*(vr - i*vi) = (c*vr + sn*vi) + i*(sn*vr - c*vi) */
                double r0 = vr[k0], i0 = vi[k0];
                pr[i] = (vr[k1] + vr[i] + c * r0 + sn * i0) * inv3;
                pi[i] = (vi[k1] + vi[i] + sn * r0 - c * i0) * inv3;
            }
        } else {
            for (uint32_t i = s; i < e; i++) {
                uint32_t k0 = j0[i], k1 = j1[i];
                uint8_t pki = pk[i];
                uint8_t m0 = (pki >> 2) & 3;
                uint8_t m1 = (pki >> 4) & 3;
                double c0 = COS3[m0], s0 = SIN3_POS[m0];
                double c1 = COS3[m1], s1 = SIN3_POS[m1];
                double r0 = vr[k0], i0 = vi[k0];
                double r1 = vr[k1], i1 = vi[k1];
                pr[i] = (c0 * r0 - s0 * i0 + c1 * r1 - s1 * i1 + vr[i]) * inv3;
                pi[i] = (s0 * r0 + c0 * i0 + s1 * r1 + c1 * i1 + vi[i]) * inv3;
            }
        }
    } else if (gw->phase == 3) {
        /* Apply B_- : V_- -> V_+ (w = B_- psi - beta * v_prev) and accumulate alpha = <v, w>_R */
        const double *pr = ctx->psir, *pi = ctx->psii;
        const double *vr = ctx->vr, *vi = ctx->vi;
        const double *vpr = ctx->vpr, *vpi = ctx->vpi;
        double *wr = ctx->wr, *wi = ctx->wi;
        const uint32_t *j0 = ctx->p_j0, *j1 = ctx->p_j1;
        const uint8_t *pk = ctx->p_pack;
        const double inv3 = 1.0 / 3.0;
        double beta = (ctx->step_j > 0) ? ctx->beta : 0.0;
        double acc = 0.0;
        if (!ctx->is_hmix) {
            for (uint32_t i = s; i < e; i++) {
                uint32_t k0 = j0[i], k1 = j1[i];
                uint8_t d0 = pk[i] & 3;
                double c = COS3[d0], sn = SIN3_NEG[d0];
                double r0 = pr[k0], i0 = pi[k0];
                double tr = (pr[k1] + pr[i] + c * r0 + sn * i0) * inv3 - beta * vpr[i];
                double ti = (pi[k1] + pi[i] + sn * r0 - c * i0) * inv3 - beta * vpi[i];
                wr[i] = tr; wi[i] = ti;
                acc += vr[i] * tr + vi[i] * ti;
            }
        } else {
            for (uint32_t i = s; i < e; i++) {
                uint32_t k0 = j0[i], k1 = j1[i];
                uint8_t pki = pk[i];
                uint8_t m0 = (pki >> 2) & 3;
                uint8_t m1 = (pki >> 4) & 3;
                double c0 = COS3[m0], s0 = SIN3_POS[m0];
                double c1 = COS3[m1], s1 = SIN3_POS[m1];
                double r0 = pr[k0], i0 = pi[k0];
                double r1 = pr[k1], i1 = pi[k1];
                double tr = (c0 * r0 - s0 * i0 + c1 * r1 - s1 * i1 + pr[i]) * inv3 - beta * vpr[i];
                double ti = (s0 * r0 + c0 * i0 + s1 * r1 + c1 * i1 + pi[i]) * inv3 - beta * vpi[i];
                wr[i] = tr; wi[i] = ti;
                acc += vr[i] * tr + vi[i] * ti;
            }
        }
        gw->partial_re = acc;
    } else if (gw->phase == 4) {
        /* w -= alpha * v and accumulate ||w||^2 */
        const double *vr = ctx->vr, *vi = ctx->vi;
        double *wr = ctx->wr, *wi = ctx->wi;
        double alpha = ctx->alpha;
        double n2 = 0.0;
        for (uint32_t i = s; i < e; i++) {
            double tr = wr[i] - alpha * vr[i];
            double ti = wi[i] - alpha * vi[i];
            wr[i] = tr; wi[i] = ti;
            n2 += tr * tr + ti * ti;
        }
        gw->partial_norm2 = n2;
    } else if (gw->phase == 5) {
        /* Scale v /= beta */
        double *vr = ctx->vr, *vi = ctx->vi;
        double invb = 1.0 / ctx->beta;
        for (uint32_t i = s; i < e; i++) {
            vr[i] *= invb;
            vi[i] *= invb;
        }
    }
    return NULL;
}

static void run_phase(gauge_ctx_t *ctx, int nthreads, int phase, double *out_re, double *out_n2, int *out_errs) {
    pthread_t th[64];
    gworker_t gw[64];
    int nt = (ctx->half < 4096) ? 1 : ((nthreads > 64) ? 64 : nthreads);
    for (int t = 0; t < nt; t++) {
        gw[t].ctx = ctx; gw[t].tid = t; gw[t].nthreads = nt; gw[t].phase = phase;
        gw[t].start = (uint32_t)(((uint64_t)ctx->half * (uint64_t)t) / (uint64_t)nt);
        gw[t].end = (uint32_t)(((uint64_t)ctx->half * (uint64_t)(t + 1)) / (uint64_t)nt);
        gw[t].partial_re = 0.0; gw[t].partial_norm2 = 0.0; gw[t].errs = 0;
        if (nt == 1) gauge_worker(&gw[t]);
        else pthread_create(&th[t], NULL, gauge_worker, &gw[t]);
    }
    double sr = 0.0, sn = 0.0;
    int se = 0;
    for (int t = 0; t < nt; t++) {
        if (nt > 1) pthread_join(th[t], NULL);
        sr += gw[t].partial_re; sn += gw[t].partial_norm2; se += gw[t].errs;
    }
    if (out_re) *out_re = sr;
    if (out_n2) *out_n2 = sn;
    if (out_errs) *out_errs = se;
}

static int run_gauge(int n, int is_hmix, int steps, int seed_mode, int nthreads) {
    double t0 = wall_sec();
    int m = n - 1;
    uint64_t mp = pow3_u64(m);
    uint64_t mod = 3 * mp;
    uint64_t N_prev = 8;
    for (int k = 1; k < m; k++) N_prev *= 9;
    uint32_t half = (uint32_t)(N_prev / 2);

    gauge_ctx_t ctx;
    memset(&ctx, 0, sizeof(ctx));
    ctx.m = m; ctx.mod_prev = mp; ctx.mod = mod; ctx.half = half;
    ctx.is_hmix = is_hmix; ctx.seed_mode = seed_mode;

    /* Allocate ONLY p_j0, p_j1, n_j0, n_j1 (since j2[i] == i identically! Saves 1.4 GB at n=10!) */
    ctx.p_j0 = (uint32_t *)malloc((size_t)half * sizeof(uint32_t));
    ctx.p_j1 = (uint32_t *)malloc((size_t)half * sizeof(uint32_t));
    ctx.p_j2 = (uint32_t *)malloc((size_t)half * sizeof(uint32_t));
    ctx.n_j0 = (uint32_t *)malloc((size_t)half * sizeof(uint32_t));
    ctx.n_j1 = (uint32_t *)malloc((size_t)half * sizeof(uint32_t));
    ctx.n_j2 = (uint32_t *)malloc((size_t)half * sizeof(uint32_t));
    ctx.p_pack = (uint8_t *)malloc((size_t)half);
    ctx.n_pack = (uint8_t *)malloc((size_t)half);
    assert(ctx.p_j0 && ctx.p_j1 && ctx.p_j2 && ctx.n_j0 && ctx.n_j1 && ctx.n_j2 && ctx.p_pack && ctx.n_pack);

    run_phase(&ctx, nthreads, 0, NULL, NULL, NULL);
    int errs = 0;
    run_phase(&ctx, nthreads, 1, NULL, NULL, &errs);
    assert(errs == 0);
    free(ctx.p_j2); free(ctx.n_j2); ctx.p_j2 = NULL; ctx.n_j2 = NULL;
    double dt_build = wall_sec() - t0;

    ctx.vr = (double *)malloc((size_t)half * sizeof(double));
    ctx.vi = (double *)malloc((size_t)half * sizeof(double));
    ctx.vpr = (double *)calloc((size_t)half, sizeof(double));
    ctx.vpi = (double *)calloc((size_t)half, sizeof(double));
    ctx.wr = (double *)malloc((size_t)half * sizeof(double));
    ctx.wi = (double *)malloc((size_t)half * sizeof(double));
    ctx.psir = (double *)malloc((size_t)half * sizeof(double));
    ctx.psii = (double *)malloc((size_t)half * sizeof(double));
    assert(ctx.vr && ctx.vi && ctx.vpr && ctx.vpi && ctx.wr && ctx.wi && ctx.psir && ctx.psii);

    double t1 = wall_sec();
    double n2 = 0.0;
    run_phase(&ctx, nthreads, 6, NULL, &n2, NULL);
    ctx.beta = sqrt(n2);
    run_phase(&ctx, nthreads, 5, NULL, NULL, NULL);

    double *alphas = (double *)malloc((size_t)steps * sizeof(double));
    double *betas = (double *)malloc((size_t)steps * sizeof(double));
    ctx.beta = 0.0;
    int m_done = 0;

    for (int j = 0; j < steps; j++) {
        ctx.step_j = j;
        run_phase(&ctx, nthreads, 2, NULL, NULL, NULL);
        double alpha = 0.0;
        run_phase(&ctx, nthreads, 3, &alpha, NULL, NULL);
        ctx.alpha = alpha;
        double wn2 = 0.0;
        run_phase(&ctx, nthreads, 4, NULL, &wn2, NULL);
        double bn = sqrt(wn2 > 0.0 ? wn2 : 0.0);
        alphas[j] = alpha;
        betas[j] = bn;
        m_done = j + 1;
        if (bn < 1e-13) break;
        /* Rotate pointers: v_prev <- v, v <- w / bn, w <- old v_prev (zero memcpy!) */
        double *tr = ctx.vpr, *ti = ctx.vpi;
        ctx.vpr = ctx.vr; ctx.vpi = ctx.vi;
        ctx.vr = ctx.wr; ctx.vi = ctx.wi;
        ctx.wr = tr; ctx.wi = ti;
        ctx.beta = bn;
        run_phase(&ctx, nthreads, 5, NULL, NULL, NULL);
    }
    double dt_lanczos = wall_sec() - t1;

    printf("GAUGE_META n=%d mode=%s seed=%d half=%u steps_done=%d build_sec=%.3f lanczos_sec=%.3f\n",
           n, is_hmix ? "hmix" : "ha", seed_mode, half, m_done, dt_build, dt_lanczos);
    printf("ALPHAS");
    for (int j = 0; j < m_done; j++) printf(" %.17g", alphas[j]);
    printf("\nBETAS");
    for (int j = 0; j < m_done; j++) printf(" %.17g", betas[j]);
    printf("\n");

    free(alphas); free(betas);
    free(ctx.p_j0); free(ctx.p_j1); free(ctx.n_j0); free(ctx.n_j1);
    free(ctx.p_pack); free(ctx.n_pack);
    free(ctx.vr); free(ctx.vi); free(ctx.vpr); free(ctx.vpi);
    free(ctx.wr); free(ctx.wi); free(ctx.psir); free(ctx.psii);
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "Usage: %s bfs <n> [threads] | gauge <n> <ha|hmix> <steps> <seed> [threads]\n", argv[0]);
        return 1;
    }
    if (strcmp(argv[1], "bfs") == 0) {
        int n = atoi(argv[2]);
        int nt = (argc >= 4) ? atoi(argv[3]) : 16;
        return run_bfs(n, nt);
    }
    if (strcmp(argv[1], "gauge") == 0) {
        int n = atoi(argv[2]);
        int is_hmix = (strcmp(argv[3], "hmix") == 0) ? 1 : 0;
        int steps = atoi(argv[4]);
        int seed = atoi(argv[5]);
        int nt = (argc >= 7) ? atoi(argv[6]) : 16;
        return run_gauge(n, is_hmix, steps, seed, nt);
    }
    return 1;
}
