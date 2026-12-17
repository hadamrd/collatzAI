/* Exp 38b: beta_K = sum_{r<2^K} (-1)^{T^K(r) mod 2}, K <= KMAX.  O(1) memory; time ~ K 2^K. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
int main(int argc, char **argv) {
    int kmin = argc > 1 ? atoi(argv[1]) : 2, kmax = argc > 2 ? atoi(argv[2]) : 26;
    for (int K = kmin; K <= kmax; K++) {
        int64_t beta = 0;
        uint64_t N = 1ULL << K;
        for (uint64_t r = 0; r < N; r++) {
            unsigned __int128 y = r;   /* T^K(r) < 3^K fits in 128 bits for K <= 80 */
            for (int i = 0; i < K; i++) y = (y & 1) ? (3 * y + 1) >> 1 : y >> 1;
            beta += (y & 1) ? -1 : 1;
        }
        printf("K=%2d beta=%12lld  beta/2^(K/2)=%7.3f\n", K, (long long)beta, beta / pow(2.0, K / 2.0));
        fflush(stdout);
    }
    return 0;
}
