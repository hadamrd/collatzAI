/* basins.c -- basin counting functions for T(n) = n/2 or (q n + d)/2 on 1..X.
 *
 * For every n <= X, find the cycle its orbit enters (or "escape" if a value exceeds 2^120
 * or no cycle is found within MAXSTEPS steps).  Prints, for each cycle (identified by its
 * minimum element and length) the number of n <= x in its basin, for x = 2^8, 2^9, ..., X.
 * Also mode "tree": for q=3,d=1 count n <= x whose orbit contains a given a (pi_a(x)).
 *
 * usage: basins q d LOG2X                -> basin table
 *        basins tree LOG2X a1 a2 ...     -> pi_a(x) table for 3x+1
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef __int128 i128;
#define MAXSTEPS 100000
#define MAXCYC 4096

static int32_t *lab;              /* lab[n] = cycle id + 1, or -1 escape, 0 unknown */
static i128 cyc_min[MAXCYC]; static int cyc_len[MAXCYC]; static int ncyc = 0;
static long long q_, d_;

static i128 step(i128 x) { return (x & 1) ? (q_ * x + d_) / 2 : x / 2; }

static int cycle_id_of(i128 start) {   /* start is on a cycle; find its min and length */
    i128 m = start, x = step(start); int len = 1;
    while (x != start) { if (x < m) m = x; x = step(x); len++; if (len > MAXSTEPS) return -1; }
    for (int i = 0; i < ncyc; i++) if (cyc_min[i] == m) return i;
    if (ncyc >= MAXCYC) { fprintf(stderr, "too many cycles\n"); exit(2); }
    cyc_min[ncyc] = m; cyc_len[ncyc] = len; return ncyc++;
}

static void print128(i128 v) {
    char buf[64]; int i = 63; buf[i] = 0; int neg = v < 0; unsigned __int128 u = neg ? -v : v;
    if (!u) buf[--i] = '0';
    while (u) { buf[--i] = '0' + (int)(u % 10); u /= 10; }
    if (neg) buf[--i] = '-';
    printf("%s", buf + i);
}

int basins(long long q, long long d, int lg) {
    q_ = q; d_ = d;
    int64_t X = (int64_t)1 << lg;
    lab = calloc(X + 1, sizeof(int32_t));
    i128 LIM = ((i128)1) << 120;
    for (int64_t n = 1; n <= X; n++) {
        if (lab[n]) continue;
        /* Brent cycle detection, stopping early if we reach a labelled smaller value */
        i128 power = 1, lam = 1, tort = n, hare = step(n);
        int res = 0, steps = 0;
        for (;;) {
            if (hare > 0 && hare <= X && hare < n && lab[hare]) { res = lab[hare]; break; }
            if (hare > LIM || hare < -LIM || steps > MAXSTEPS) { res = -1; break; }
            if (tort == hare) { int id = cycle_id_of(hare); res = id < 0 ? -1 : id + 1; break; }
            if (power == lam) { tort = hare; power *= 2; lam = 0; }
            hare = step(hare); lam++; steps++;
        }
        lab[n] = res;
    }
    printf("# map %lldx%+lld on 1..2^%d ; columns: cycle_min cycle_len then counts at x=2^8..2^%d\n", q, d, lg, lg);
    for (int c = -1; c < ncyc; c++) {
        int id = c < 0 ? -1 : c + 1;
        if (c < 0) printf("escape 0"); else { printf("cycle "); print128(cyc_min[c]); printf(" %d", cyc_len[c]); }
        int64_t cnt = 0, nxt = 256;
        for (int64_t n = 1; n <= X; n++) { if (lab[n] == id) cnt++; if (n == nxt) { printf(" %lld", (long long)cnt); nxt *= 2; } }
        printf("\n");
    }
    free(lab);
    return 0;
}

int tree(int lg, int na, long long *as) {
    int64_t X = (int64_t)1 << lg;
    int64_t cnt[64] = {0}; int64_t nxt = 256;
    printf("# 3x+1: pi_a(x) = #{n <= x : a in orbit(n)} ; columns a then counts at x=2^8..2^%d\n", lg);
    int64_t *table = calloc((size_t)na * (lg + 1), sizeof(int64_t)); int col = 0;
    for (int64_t n = 1; n <= X; n++) {
        uint64_t hit = 0; unsigned __int128 x = n;
        for (;;) {
            for (int i = 0; i < na; i++) if (x == (unsigned __int128)as[i]) hit |= 1ULL << i;
            if (x == 1) break;
            x = (x & 1) ? (3 * x + 1) / 2 : x / 2;
        }
        for (int i = 0; i < na; i++) if (hit >> i & 1) cnt[i]++;
        if (n == nxt) { for (int i = 0; i < na; i++) table[i * (lg + 1) + col] = cnt[i]; col++; nxt *= 2; }
    }
    for (int i = 0; i < na; i++) { printf("tree %lld", as[i]); for (int c = 0; c < col; c++) printf(" %lld", (long long)table[i * (lg + 1) + c]); printf("\n"); }
    return 0;
}

int main(int argc, char **argv) {
    if (argc > 1 && !strcmp(argv[1], "tree")) {
        int lg = atoi(argv[2]); int na = argc - 3; long long as[64];
        for (int i = 0; i < na; i++) as[i] = atoll(argv[3 + i]);
        return tree(lg, na, as);
    }
    if (argc < 4) { fprintf(stderr, "usage\n"); return 1; }
    return basins(atoll(argv[1]), atoll(argv[2]), atoi(argv[3]));
}
