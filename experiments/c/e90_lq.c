/* e90: exact L^q norms of mu_theta mod p^N for the IFS phi_a(y) = 2^{-a}(p y + 1) on Z_p,
 * a >= 1 with P(a) = (1-theta) theta^{a-1}; p = 3 (Collatz/Syrac family) or p = 5 ((2,5) control).
 *
 * Method (exact up to float storage + truncation of theta^a < 1e-40):
 *   X = 2^{-a}(pX'+1), X' ~ mu independent.  mod p^n, X depends on X' mod p^{n-1}.
 *   2 is a primitive root mod p^n (p = 3, 5), units have discrete logs in Z/T, T = (p-1)p^{n-1}.
 *   nu[M] := mu_{n-1}(x) if 2^M = 1 + p x (mod p^n), else 0      (log coordinates of u = pX'+1)
 *   G[L]  := sum_{a>=1} (1-theta) theta^{a-1} nu[L+a mod T]      (law of X in log coords)
 *          = (1-theta) nu[L+1] + theta G[L+1]                     (backward recurrence, O(T))
 *   then mu_n(2^L mod p^n) = G[L].
 * Output per level n: D_n(q) = log( p^{n(q-1)} sum_y mu_n(y)^q ), increments d_n = D_n - D_{n-1},
 * and the prediction g(q) = max(0, (q-1) log p + log sum_a p_a^q).
 *
 * Mode "ifs": generic digit IFS y -> p*y + d_i (no rotation), uniform weights, for the overlap control.
 *
 * usage: e90_lq geom p theta Nmax q1 q2 ...
 *        e90_lq ifs  p Nmax "d1,d2,..." q1 q2 ...
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>

static uint64_t ipow(uint64_t b, int e) { uint64_t r = 1; while (e--) r *= b; return r; }

static void report(int n, double p, const float *g, uint64_t len, int nq, const double *qs, double *prevD) {
    double tot = 0;
    double *S = calloc(nq, sizeof(double));
    for (uint64_t i = 0; i < len; i++) {
        float v = g[i];
        if (v <= 0) continue;
        tot += v;
        double lv = log((double)v);
        for (int j = 0; j < nq; j++) S[j] += exp(qs[j] * lv);
    }
    /* local information I(y) = -log mu(y) under mu: mean = H_n, sd -> sqrt(n) scale if exact-dimensional */
    double m1 = 0, m2 = 0;
    for (uint64_t i = 0; i < len; i++) {
        double v = g[i];
        if (v <= 0) continue;
        double I = -log(v);
        m1 += v * I; m2 += v * I * I;
    }
    printf("n=%2d mass=%.9f H=%.6f sdI=%.6f", n, tot, m1, sqrt(fmax(0, m2 - m1 * m1)));
    for (int j = 0; j < nq; j++) {
        double D = n * (qs[j] - 1) * log(p) + log(S[j]);
        printf(" | q=%.3f D=%.10f d=%.10f", qs[j], D, D - prevD[j]);
        prevD[j] = D;
    }
    printf("\n");
    fflush(stdout);
    free(S);
}

static int run_geom(int p, double theta, int Nmax, int nq, double *qs) {
    double *prevD = calloc(nq, sizeof(double));
    printf("# geom p=%d theta=%.4f Nmax=%d\n", p, theta, Nmax);
    for (int j = 0; j < nq; j++) {
        double s = pow(1 - theta, qs[j]) / (1 - pow(theta, qs[j]));
        double gq = (qs[j] - 1) * log(p) + log(s);
        printf("# q=%.4f predicted g=%.6f\n", qs[j], gq > 0 ? gq : 0.0);
    }
    /* level 0: Z/1, mu_0 = delta */
    float *mu = malloc(sizeof(float));
    mu[0] = 1.0f;
    int amax = (int)ceil(log(1e-40) / log(theta)) + 2;
    for (int n = 1; n <= Nmax; n++) {
        uint64_t mod = ipow(p, n), modprev = ipow(p, n - 1), T = (uint64_t)(p - 1) * modprev;
        float *G = malloc(T * sizeof(float));
        if (!G) { fprintf(stderr, "alloc G failed n=%d\n", n); return 1; }
        /* nu into G (log coords) */
        uint64_t u = 1;
        for (uint64_t M = 0; M < T; M++) {
            G[M] = (u % p == 1) ? mu[(u - 1) / p] : 0.0f;
            u = (u * 2) % mod;
        }
        free(mu);
        /* geometric convolution, backward, in place: need nu[L+1] before overwriting G[L+1].
           Keep nu values in a rolling scalar. */
        double Gnext = 0; /* G[T-1] = sum_{a>=1} (1-th) th^{a-1} nu[(T-1+a) mod T] = nu[a-1] */
        {
            double w = 1 - theta;
            for (int a = 1; a <= amax && (uint64_t)a <= T * 64; a++) {
                Gnext += w * G[(uint64_t)(a - 1) % T];
                w *= theta;
            }
        }
        /* G[L] = (1-th) nu[L+1] + th G[L+1]; walk L = T-2..0; nu[L+1] still stored in G[L+1]
           until we overwrite it, so read it first. */
        double nu_last = G[T - 1];
        (void)nu_last;
        float nuL1 = G[T - 1];   /* nu[T-1] */
        G[T - 1] = (float)Gnext;
        for (uint64_t L = T - 1; L-- > 0;) {
            float nu_here = G[L]; /* nu[L] */
            Gnext = (1 - theta) * nuL1 + theta * Gnext;
            G[L] = (float)Gnext;
            nuL1 = nu_here;
        }
        report(n, p, G, T, nq, qs, prevD);
        if (n == Nmax) {
            const char *dp = getenv("E90_DUMP");
            if (dp) { /* write natural-coordinate law mod p^n as float32 */
                float *nat = calloc(mod, sizeof(float));
                uint64_t uu = 1;
                for (uint64_t L = 0; L < T; L++) { nat[uu] = G[L]; uu = (uu * 2) % mod; }
                FILE *fp = fopen(dp, "wb"); fwrite(nat, sizeof(float), mod, fp); fclose(fp); free(nat);
            }
            free(G); break;
        }
        /* back to natural coords */
        mu = calloc(mod, sizeof(float));
        if (!mu) { fprintf(stderr, "alloc mu failed n=%d\n", n); return 1; }
        u = 1;
        for (uint64_t L = 0; L < T; L++) { mu[u] = G[L]; u = (u * 2) % mod; }
        free(G);
    }
    free(prevD);
    return 0;
}

/* geomg: phi_a(y) = g^{-a} (p y + 1) with geometric weights; g a unit, g = 2^s mod p^n (s found by
   brute-force discrete log at each level).  G[L] = sum_a p_a nu[L + s a]; computed out of place by the
   recurrence G[L] = (1-th) nu[L+s] + th G[L+s] along each cycle of L -> L+s mod T.  (p = 3 only.) */
static int run_geomg(int p, double theta, int Nmax, long gen, int nq, double *qs) {
    double *prevD = calloc(nq, sizeof(double));
    printf("# geomg p=%d theta=%.4f gen=%ld Nmax=%d\n", p, theta, gen, Nmax);
    float *mu = malloc(sizeof(float)); mu[0] = 1.0f;
    int amax = (int)ceil(log(1e-40) / log(theta)) + 2;
    for (int n = 1; n <= Nmax; n++) {
        uint64_t mod = ipow(p, n), modprev = ipow(p, n - 1), T = (uint64_t)(p - 1) * modprev;
        uint64_t s = 0, u = 1, gm = ((uint64_t)gen) % mod;
        while (u != gm) { u = (u * 2) % mod; s++; if (s > T) { fprintf(stderr, "gen not a power of 2 mod p^n\n"); return 1; } }
        float *nu = malloc(T * sizeof(float)), *G = malloc(T * sizeof(float));
        char *done = calloc(T, 1);
        if (!nu || !G || !done) { fprintf(stderr, "alloc failed n=%d\n", n); return 1; }
        u = 1;
        for (uint64_t M = 0; M < T; M++) { nu[M] = (u % p == 1) ? mu[(u - 1) / p] : 0.0f; u = (u * 2) % mod; }
        free(mu);
        for (uint64_t start = 0; start < T; start++) {
            if (done[start]) continue;
            /* cycle start, start+s, ...; value at start by direct sum, then walk backward:
               G[L - s] = (1-th) nu[L] + th G[L]. */
            double acc = 0, w = 1 - theta;
            for (int a = 1; a <= amax; a++) { acc += w * nu[(start + (uint64_t)a * s) % T]; w *= theta; }
            G[start] = (float)acc; done[start] = 1;
            uint64_t L = start; double Gv = acc;
            for (;;) {
                uint64_t Lm = (L + T - (s % T)) % T;
                if (done[Lm]) break;
                Gv = (1 - theta) * nu[L] + theta * Gv;
                G[Lm] = (float)Gv; done[Lm] = 1; L = Lm;
            }
        }
        free(nu); free(done);
        report(n, p, G, T, nq, qs, prevD);
        if (n == Nmax) {
            const char *dp = getenv("E90_DUMP");
            if (dp) {
                float *nat = calloc(mod, sizeof(float)); uint64_t uu = 1;
                for (uint64_t L = 0; L < T; L++) { nat[uu] = G[L]; uu = (uu * 2) % mod; }
                FILE *fp = fopen(dp, "wb"); fwrite(nat, sizeof(float), mod, fp); fclose(fp); free(nat);
            }
            free(G); break;
        }
        mu = calloc(mod, sizeof(float));
        u = 1;
        for (uint64_t L = 0; L < T; L++) { mu[u] = G[L]; u = (u * 2) % mod; }
        free(G);
    }
    free(prevD);
    return 0;
}

static int run_ifs(int p, int Nmax, const char *dlist, int nq, double *qs) {
    int d[64], nd = 0;
    char buf[512]; strncpy(buf, dlist, 511); buf[511] = 0;
    for (char *t = strtok(buf, ","); t && nd < 64; t = strtok(NULL, ",")) d[nd++] = atoi(t);
    double *prevD = calloc(nq, sizeof(double));
    printf("# ifs p=%d digits=%s Nmax=%d (uniform weights)\n", p, dlist, Nmax);
    float *mu = malloc(sizeof(float)); mu[0] = 1.0f;
    for (int n = 1; n <= Nmax; n++) {
        uint64_t mod = ipow(p, n), modprev = ipow(p, n - 1);
        float *nm = calloc(mod, sizeof(float));
        for (uint64_t x = 0; x < modprev; x++) {
            float v = mu[x];
            if (v == 0) continue;
            for (int i = 0; i < nd; i++) nm[(p * x + (uint64_t)d[i]) % mod] += v / nd;
        }
        free(mu); mu = nm;
        report(n, p, mu, mod, nq, qs, prevD);
    }
    free(mu); free(prevD);
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: see header\n"); return 2; }
    double qs[64]; int nq = 0;
    if (!strcmp(argv[1], "geom")) {
        int p = atoi(argv[2]); double th = atof(argv[3]); int N = atoi(argv[4]);
        for (int i = 5; i < argc && nq < 64; i++) qs[nq++] = atof(argv[i]);
        return run_geom(p, th, N, nq, qs);
    } else if (!strcmp(argv[1], "geomg")) {   /* geomg p theta Nmax gen q... */
        int p = atoi(argv[2]); double th = atof(argv[3]); int N = atoi(argv[4]); long g = atol(argv[5]);
        for (int i = 6; i < argc && nq < 64; i++) qs[nq++] = atof(argv[i]);
        return run_geomg(p, th, N, g, nq, qs);
    } else if (!strcmp(argv[1], "ifs")) {
        int p = atoi(argv[2]); int N = atoi(argv[3]);
        for (int i = 5; i < argc && nq < 64; i++) qs[nq++] = atof(argv[i]);
        return run_ifs(p, N, argv[4], nq, qs);
    }
    return 2;
}
