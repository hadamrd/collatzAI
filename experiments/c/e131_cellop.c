/* e131 (queue item 78): matrix-free cell-AVERAGED pair operator T_j as a DLL for ctypes + ARPACK.
   (L h)(refinement (a1,b1) mod 3^{j+1}) = 3 sum_{r,r2} P_r P_r2 1[3 | b1 - 2^-r + a1 2^-r2] h(a1 2^{r-r2}, 2^r (b1 - 2^-r + a1 2^-r2)/3)
   T_j h (cell) = (1/9) sum over the 9 refinements of the cell.  Same tables as c/e101_supersol.c (max -> average).
   build: gcc -O2 -shared -o bin/e131_cellop.dll c/e131_cellop.c                                                   */
#include <stdlib.h>
#include <math.h>
#include <stdint.h>

static int64_t pw(int64_t b, int64_t e, int64_t m) { int64_t r = 1 % m; b %= m; if (b < 0) b += m;
    while (e > 0) { if (e & 1) r = r * b % m; b = b * b % m; e >>= 1; } return r; }

static int64_t Mj, Mj1, L, nS; static int *uidx; static double *P; static int64_t *tr, *er, *p2;

__declspec(dllexport) int64_t cell_init(double th, int j) {
    Mj = 1; for (int i = 0; i < j; i++) Mj *= 3;
    Mj1 = 3 * Mj; L = 2 * Mj;
    uidx = malloc(sizeof(int) * Mj);
    { int k = 0; for (int64_t a = 0; a < Mj; a++) uidx[a] = (a % 3) ? k++ : -1; }
    nS = (2 * Mj / 3) * Mj;
    P = malloc(sizeof(double) * L);
    for (int64_t r = 1; r <= L; r++) P[r - 1] = (1 - th) * pow(th, (double)(r - 1)) / (1 - pow(th, (double)L));
    int64_t inv2 = (Mj1 + 1) / 2;
    tr = malloc(sizeof(int64_t) * L); er = malloc(sizeof(int64_t) * L); p2 = malloc(sizeof(int64_t) * L);
    for (int64_t r = 1; r <= L; r++) { tr[r - 1] = pw(inv2, r, Mj1); er[r - 1] = pw(2, r, Mj); }
    for (int64_t d = 0; d < L; d++) p2[d] = pw(2, d, Mj);
    return nS;
}

__declspec(dllexport) int64_t cell_index(int64_t al, int64_t be) { return (int64_t)uidx[((al % Mj) + Mj) % Mj] * Mj + ((be % Mj) + Mj) % Mj; }

__declspec(dllexport) void cell_matvec(const double *h, double *out) {
    for (int64_t s = 0; s < nS; s++) out[s] = 0.0;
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
            out[pa * Mj + (b1 % Mj)] += acc / 9.0;
        }
    }
}
