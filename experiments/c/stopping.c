/* stopping.c -- verify Collatz below N and record stopping-time records.
 *
 * Terras map T(n) = n/2 (n even), (3n+1)/2 (n odd).
 * sigma(n): stopping time, least j >= 1 with T^j(n) < n.
 * chi(n):   coefficient stopping time, least j with 3^{k_j} < 2^j, where k_j is the
 *           number of odd steps among the first j.  (The parity prefix of length
 *           chi(n)-1 is "1-heavy": every partial product 3^{k_i}/2^i >= 1.)
 * If every 2 <= n < N has finite sigma(n), then every n < N reaches 1 (induction),
 * so there is no cycle with minimum in [2,N) and no divergent orbit starting below N.
 *
 * Usage: stopping LOG2N   -> prints records (n, sigma, chi) and the histogram of sigma.
 * Arithmetic in unsigned __int128; aborts loudly if a value would overflow.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>

typedef unsigned __int128 u128;
#define MAXJ 4096

int main(int argc, char **argv) {
    int lg = argc > 1 ? atoi(argv[1]) : 30;
    uint64_t N = (uint64_t)1 << lg;
    static uint64_t hist[MAXJ];
    int rec_sigma = 0, rec_chi = 0;
    const double LOG2_3 = 1.5849625007211562;
    u128 LIMIT = ((u128)1) << 125;
    printf("# N = 2^%d\n# kind n sigma chi\n", lg);
    for (uint64_t n = 2; n < N; n++) {
        u128 x = n;
        int j = 0, k = 0, chi = 0;
        while (x >= n) {
            if (x & 1) { if (x > LIMIT) { fprintf(stderr, "overflow at n=%llu\n", (unsigned long long)n); return 2; }
                         x = (3 * x + 1) >> 1; k++; }
            else x >>= 1;
            j++;
            if (!chi && k * LOG2_3 < j) chi = j;   /* 3^k < 2^j  <=>  k log2 3 < j */
            if (j >= MAXJ) { fprintf(stderr, "no drop within %d steps: n=%llu\n", MAXJ, (unsigned long long)n); return 3; }
        }
        hist[j]++;
        if (j > rec_sigma) { rec_sigma = j; printf("S %llu %d %d\n", (unsigned long long)n, j, chi); fflush(stdout); }
        if (chi > rec_chi) { rec_chi = chi; printf("C %llu %d %d\n", (unsigned long long)n, j, chi); fflush(stdout); }
        if (chi != j) printf("TERRAS_MISMATCH %llu %d %d\n", (unsigned long long)n, j, chi);
    }
    printf("# verified: every 2 <= n < 2^%d drops below itself (hence reaches 1)\n", lg);
    printf("# hist sigma count\n");
    for (int j = 0; j < MAXJ; j++) if (hist[j]) printf("H %d %llu\n", j, (unsigned long long)hist[j]);
    return 0;
}
