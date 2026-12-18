/* e101: C version of e98_supersol.py (pair transfer operator, finite-digit growth certificate).
   (L K)(al,be) = 3 sum_{b,b'} p_b p_b' 1[3 | be - 2^-b + al 2^-b'] K(al 2^{b-b'}, 2^b (be - 2^-b + al 2^-b')/3)
   h is a function of (al mod 3^j, be mod 3^j); C h (cell) = max over refinements mod 3^{j+1} of L h.
   Normalized power iteration h <- Ch / max(Ch); after each sweep rho_hat = max_cell (Ch)/h is a valid
   certificate  =>  dim_2 mu_theta >= 1 - log(rho_hat)/log 3.  Reports the best (smallest) rho_hat.
   usage: e101_supersol theta j iters                                                              */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <fenv.h>

static int64_t pw(int64_t b, int64_t e, int64_t m) { int64_t r = 1 % m; b %= m; if (b < 0) b += m;
    while (e > 0) { if (e & 1) r = r * b % m; b = b * b % m; e >>= 1; } return r; }

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: e101 theta j iters\n"); return 2; }
    double th = atof(argv[1]); int j = atoi(argv[2]); int iters = atoi(argv[3]);
    int64_t Mj = 1; for (int i = 0; i < j; i++) Mj *= 3;
    int64_t Mj1 = 3 * Mj, L = 2 * Mj;
    int64_t nU = 2 * Mj / 3;                 /* units mod 3^j */
    int *uidx = malloc(sizeof(int) * Mj);
    { int k = 0; for (int64_t a = 0; a < Mj; a++) uidx[a] = (a % 3) ? k++ : -1; }
    int64_t nS = nU * Mj;
    double *P = malloc(sizeof(double) * L);
    for (int64_t r = 1; r <= L; r++) P[r - 1] = (1 - th) * pow(th, (double)(r - 1)) / (1 - pow(th, (double)L));
    int64_t inv2 = (Mj1 + 1) / 2;            /* 2^{-1} mod 3^{j+1} */
    int64_t *tr = malloc(sizeof(int64_t) * L), *er = malloc(sizeof(int64_t) * L), *p2 = malloc(sizeof(int64_t) * L);
    for (int64_t r = 1; r <= L; r++) { tr[r - 1] = pw(inv2, r, Mj1); er[r - 1] = pw(2, r, Mj); }
    for (int64_t d = 0; d < L; d++) p2[d] = pw(2, d, Mj);   /* 2^d mod 3^j, d = r - r2 mod L */
    double *h = malloc(sizeof(double) * nS), *Ch = malloc(sizeof(double) * nS);
    for (int64_t s = 0; s < nS; s++) h[s] = 1.0;
    double best = 1e300; int bestit = -1;
    int64_t start = (int64_t)uidx[1] * Mj + 0;
    for (int it = 0; it < iters; it++) {
        for (int64_t s = 0; s < nS; s++) Ch[s] = 0.0;
        for (int64_t a1 = 1; a1 < Mj1; a1++) {
            if (a1 % 3 == 0) continue;
            int64_t pa = uidx[a1 % Mj];
            for (int64_t b1 = 0; b1 < Mj1; b1++) {
                double acc = 0.0;
                for (int64_t r = 1; r <= L; r++) {
                    int64_t base = (b1 - tr[r - 1]) % Mj1; if (base < 0) base += Mj1;
                    double wr = 3.0 * P[r - 1];
                    for (int64_t r2 = 1; r2 <= L; r2++) {
                        int64_t num = (base + a1 * tr[r2 - 1]) % Mj1;
                        if (num % 3) continue;
                        int64_t d = ((r - r2) % L + L) % L;
                        int64_t al2 = a1 % Mj * p2[d] % Mj;
                        int64_t be2 = er[r - 1] * (num / 3) % Mj;
                        acc += wr * P[r2 - 1] * h[(int64_t)uidx[al2] * Mj + be2];
                    }
                }
                int64_t cell = pa * Mj + (b1 % Mj);
                if (acc > Ch[cell]) Ch[cell] = acc;
            }
        }
        double rho = 0, mx = 0;
        for (int64_t s = 0; s < nS; s++) { double q = Ch[s] / h[s]; if (q > rho) rho = q; if (Ch[s] > mx) mx = Ch[s]; }
        if (rho < best) { best = rho; bestit = it; }
        if (it % 10 == 0 || it == iters - 1) {
            printf("it=%d rho_hat=%.9f best=%.9f  dim2>=%.7f  h(1,0)/max=%.4f\n", it, rho, best,
                   1 - log(best > 1 ? best : 1) / log(3.0), Ch[start] / mx);
            fflush(stdout);
        }
        for (int64_t s = 0; s < nS; s++) h[s] = Ch[s] / mx;
    }
    /* rigorous final pass (directed rounding) for rational theta = num/den: E101_RIG="num/den" */
    { const char *rg = getenv("E101_RIG");
      if (rg) {
        long nn, dd; if (sscanf(rg, "%ld/%ld", &nn, &dd) != 2) { fprintf(stderr, "bad E101_RIG\n"); return 2; }
        volatile double t_up, om_up, x_up, Dlow, *Pu = malloc(sizeof(double) * L);
        fesetround(FE_UPWARD);
        t_up = (double)nn / (double)dd;                   /* >= theta */
        om_up = (double)(dd - nn) / (double)dd;           /* >= 1 - theta */
        x_up = 1.0; for (int64_t i = 0; i < L; i++) x_up = x_up * t_up;   /* >= theta^L */
        fesetround(FE_DOWNWARD); Dlow = 1.0 - x_up;        /* <= 1 - theta^L */
        fesetround(FE_UPWARD);
        { volatile double pw = 1.0;
          for (int64_t r = 0; r < L; r++) { Pu[r] = om_up * pw / Dlow; pw = pw * t_up; } }
        double rho_up = 0;
        for (int64_t s = 0; s < nS; s++) Ch[s] = 0.0;
        for (int64_t a1 = 1; a1 < Mj1; a1++) {
            if (a1 % 3 == 0) continue;
            int64_t pa = uidx[a1 % Mj];
            for (int64_t b1 = 0; b1 < Mj1; b1++) {
                volatile double acc = 0.0;
                for (int64_t r = 1; r <= L; r++) {
                    int64_t base = (b1 - tr[r - 1]) % Mj1; if (base < 0) base += Mj1;
                    volatile double wr = 3.0 * Pu[r - 1];
                    for (int64_t r2 = 1; r2 <= L; r2++) {
                        int64_t num = (base + a1 * tr[r2 - 1]) % Mj1;
                        if (num % 3) continue;
                        int64_t d = ((r - r2) % L + L) % L;
                        int64_t al2 = a1 % Mj * p2[d] % Mj;
                        int64_t be2 = er[r - 1] * (num / 3) % Mj;
                        acc = acc + (wr * Pu[r2 - 1]) * h[(int64_t)uidx[al2] * Mj + be2];
                    }
                }
                int64_t cell = pa * Mj + (b1 % Mj);
                volatile double q = acc / h[cell];
                if (q > rho_up) rho_up = q;
            }
        }
        fesetround(FE_TONEAREST);
        printf("RIGOROUS theta=%ld/%ld j=%d: rho_up=%.12f => dim_2 >= %.9f (directed rounding; log margin 1e-12)\n",
               nn, dd, j, rho_up, 1 - log(rho_up) / log(3.0) - 1e-12);
      } }
    { const char *dp = getenv("E101_DUMP_H");   /* final h (doubles, cell index = uidx(al)*3^j + be) */
      if (dp) { FILE *fp = fopen(dp, "wb"); fwrite(h, sizeof(double), nS, fp); fclose(fp); } }
    double A2 = 3 * (1 - th) / (1 + th);
    printf("CERT theta=%.4f j=%d: best rho_hat=%.9f (it %d) => dim_2 >= %.7f ; A2=%.4f\n", th, j, best, bestit,
           1 - log(best > 1 ? best : 1) / log(3.0), A2);
    return 0;
}
