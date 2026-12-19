/* e187 (item 187): stationary law on Z_3 of X = 2^{-a}(3X'+1) with NON-geometric weights
 *   P(a=1) = p1, P(a=2) = p2, P(a) = q t^{a-3} for a >= 3, q = (1-p1-p2)(1-t).
 * Same log-coordinate method as e90 geom: 2 is a primitive root mod 3^n, T = 2*3^{n-1},
 *   nu[M] = mu_{n-1}(x) if 2^M = 1 + 3x (mod 3^n), else 0;  G[L] = sum_a P(a) nu[L+a mod T];  mu_n(2^L) = G[L].
 * Tail H[L] = sum_{a>=3} q t^{a-3} nu[L+a] obeys H[L] = q nu[L+3] + t H[L+1] (walk backward around the cycle).
 * usage: e187_w2law p1 p2 t N out.bin      (writes the natural-coordinate law mod 3^N as float32)
 * With p1 = 1-th, p2 = (1-th)th, t = th it must reproduce e90 geom exactly (validation). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t ipow(uint64_t b, int e) { uint64_t r = 1; while (e--) r *= b; return r; }
int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "usage: e187_w2law p1 p2 t N out.bin\n"); return 1; }
    double p1 = atof(argv[1]), p2 = atof(argv[2]), t = atof(argv[3]); int N = atoi(argv[4]);
    double q = (1 - p1 - p2) * (1 - t);
    int amax = (int)ceil(log(1e-40) / log(t)) + 4;
    printf("# e187 p1=%.6f p2=%.6f t=%.6f q=%.6f N=%d\n", p1, p2, t, q, N);
    float *mu = malloc(sizeof(float)); mu[0] = 1.0f;
    for (int n = 1; n <= N; n++) {
        uint64_t mod = ipow(3, n), T = 2 * ipow(3, n - 1);
        float *nu = malloc(T * sizeof(float)), *G = malloc(T * sizeof(float));
        if (!nu || !G) { fprintf(stderr, "alloc failed n=%d\n", n); return 1; }
        uint64_t u = 1;
        for (uint64_t M = 0; M < T; M++) { nu[M] = (u % 3 == 1) ? mu[(u - 1) / 3] : 0.0f; u = (u * 2) % mod; }
        free(mu);
        /* H[T-1] by direct sum */
        double H = 0, w = q;
        for (int a = 3; a <= amax; a++) { H += w * nu[(T - 1 + (uint64_t)a) % T]; w *= t; }
        G[T - 1] = (float)(p1 * nu[(T - 1 + 1) % T] + p2 * nu[(T - 1 + 2) % T] + H);
        for (uint64_t L = T - 1; L-- > 0;) {
            H = q * nu[(L + 3) % T] + t * H;
            G[L] = (float)(p1 * nu[(L + 1) % T] + p2 * nu[(L + 2) % T] + H);
        }
        free(nu);
        double tot = 0; for (uint64_t L = 0; L < T; L++) tot += G[L];
        printf("n=%d mass=%.9f\n", n, tot); fflush(stdout);
        mu = calloc(mod, sizeof(float));
        if (!mu) { fprintf(stderr, "alloc mu failed n=%d\n", n); return 1; }
        u = 1;
        for (uint64_t L = 0; L < T; L++) { mu[u] = G[L]; u = (u * 2) % mod; }
        free(G);
    }
    FILE *fp = fopen(argv[5], "wb"); fwrite(mu, sizeof(float), ipow(3, N), fp); fclose(fp); free(mu);
    return 0;
}
