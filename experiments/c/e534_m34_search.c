/* e534: exhaustive search for base-3 tangent pairs of order k and span <= S, ALL lengths (no length cap).
 * Companion: experiments/e534_m34.py (driver + exact verifier), write-up paper/drafts_m34.md.
 *
 * Definition (tangent_pairs_course.md, Def. II.1.1; Lean TangentPair.IsTangentPair): x_0<..<x_t, y_0<..<y_t
 * positive integers, x_0 != y_0, x_t != y_t, T_j = sum_i 3^i((-1)^{x_i}C(x_i,j) - (-1)^{y_i}C(y_i,j)) = 0, j<=k.
 * Span N = max(x_t, y_t).
 *
 * Search = bottom-up DFS over levels, state (x_L, y_L, g) with the normalised carry
 *   g_j = T_j^{(<=L)} / 3^{L+1}   (T_j^{(<=L)} = partial sum over levels 0..L).
 * Pruning rules (each is a NECESSARY condition; justification in drafts_m34.md s2):
 *  (R0) symmetry: translate so min(x_0,y_0) = 1, swap so x_0 = 1 < y_0 (translation invariance of the
 *       polynomial space of degree <= k; swap negates all T_j).
 *  (R1) 3-adic carry integrality, level by level: 3^{L+1} | T_j^{(<=L)} for every L and j <= k (the suffix
 *       sum is a multiple of 3^{L+1}). Implemented exactly as: (g_j + c(x)_j - c(y)_j) == 0 mod 3.
 *       At j = 0 with g_0 = 0 this is parity coupling (Lemma II.1.2, Lean TangentPair.parity_coupling);
 *       at L = 0 it is Theorem F (delta_0 == 0 mod 18 for k in {3,4}; Lean TangentLucas.thmF).
 *  (R2) span: all points <= S.
 *  Closure: g = 0 after a level with x_L != y_L  =>  the levels 0..L form a tangent pair (record it).
 *  (R3) (flag stop=1): do not extend a closed prefix (valid for the MINIMUM: any extension has span
 *       >= the prefix's span, and the trimmed prefix is itself a pair). stop=0 lists all pairs of span <= S.
 *  Optional wrong variant (flag wrong=54): additionally demand delta_0 == 0 mod 54 (NOT valid; control).
 * Optional (R3', flag cheb=R0): state-Chebyshev pruning, see prune() below. By default no archimedean pruning is
 * used inside the tree (drafts_m34.md s2/s5: the available bounds bite weakly
 * bottom-up); the tree is exactly the set of 3-adically consistent prefixes in [1,S].
 *
 * Parallelism: OpenMP over the (y_0, x_1, y_1) subtrees (dynamic schedule).
 * Usage: ./e534 k S [stop=0|1] [wrong=0|54] [threads] [maxprint] [cheb=0|R0]  (cheb=R0>0: apply (R3') at nodes with room S-max >= R0)
 * Output: one line per pair "PAIR N=.. t=.. X=a,b,.. Y=c,d,.." and a summary "SUMMARY k S nodes minspan npairs secs".
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
#include <math.h>
#ifdef _OPENMP
#include <omp.h>
#endif

#define MAXS 400
#define MAXK 6
#define MAXD 512

static int K, S, STOP = 0, WRONG = 0, MAXPRINT = 1000000;
static int64_t C[MAXS + 1][MAXK + 1];   /* (-1)^n C(n,j) */
static int KEY[MAXS + 1];               /* residue key: packs (C mod 3, j=1..K) and parity */
static int NEXTY[3 * 3 * 3 * 3 * 3 * 3 * 2][18][19]; /* tau-code, x mod 18 -> list of y mod 18 (count first) */
static int KEYOF18[18];
static long long g_minspan;
static long long g_npairs;

static inline int md3(int64_t a) { int r = (int)(a % 3); return r < 0 ? r + 3 : r; }

static int keycode_vals(const int *v) { /* v[1..K] in 0..2 */
  int c = 0; for (int j = K; j >= 1; j--) c = c * 3 + v[j]; return c;
}

typedef struct { long long pruned; long long nodes; long long pairs; long long minspan; int X[MAXD], Y[MAXD]; } ctx_t;

static void report(ctx_t *cx, int L, int N) {
  #pragma omp critical
  {
    g_npairs++;
    if (N < g_minspan) g_minspan = N;
    if (g_npairs <= MAXPRINT) {
      printf("PAIR N=%d t=%d X=", N, L);
      for (int i = 0; i <= L; i++) printf(i ? ",%d" : "%d", cx->X[i]);
      printf(" Y=");
      for (int i = 0; i <= L; i++) printf(i ? ",%d" : "%d", cx->Y[i]);
      printf("\n"); fflush(stdout);
    }
  }
}

/* tau code from carries g[1..K] : need key(y) = key(x) + g (mod 3) componentwise, parity(y)=parity(x) */
static inline int taucode(const int64_t *g) {
  int c = 0; for (int j = K; j >= 1; j--) c = c * 3 + md3(g[j]); return c;
}

/* (R3') state-Chebyshev lemma (drafts_m34.md s2, R3'; optional, valid, not cost-effective at k = 4).  After level L with carry g (functional
 * g(P) = sum_{i<=L} 3^{i-L-1} eps_i (P(x_i)-P(y_i))), the future levels L+1..t satisfy g(P) = -F(P),
 * F(P) = sum_{n=0}^{u} 3^n d_{L+1+n}(P).  All future points lie in [lo, N], lo = min(x_L,y_L)+1, N = top.
 * If |Q| <= B on [lo,N] and |Q(N)-Q(N-s)| >= B (s = top gap), then |g(Q)| >= |Q(N)-Q(N-s)|.
 * Test polynomials: Q = W^m T_m((2x-A-N)/W), W = N-A, A <= lo, m <= k (B = W^m).  Exact integer arithmetic.
 * The node is pruned iff EVERY candidate top (N, s) is killed by some test.  Candidates: M < N <= S
 * (M = max(x_L,y_L)), s even, 2 <= s <= N - lo, and s < (N-1)(1-cos(pi/2k))/2 (Corollary II.3.2, Lean corC). */
static int CHEB = 0;
static long long g_pruned = 0;
typedef __int128 i128;
static double COSK[8];
static inline i128 Tm_hom(int m, i128 u, i128 W) { /* W^m T_m(u/W) */
  switch (m) {
    case 1: return u;
    case 2: return 2 * u * u - W * W;
    case 3: return 4 * u * u * u - 3 * u * W * W;
    default: return 8 * u * u * u * u - 8 * u * u * W * W + W * W * W * W;
  }
}
static inline i128 gQ(int m, const i128 *mo, i128 sg, i128 W) { /* g(W^m T_m((2x - sg)/W)) */
  i128 gu1 = 2 * mo[1];
  i128 gu2 = 4 * mo[2] - 4 * sg * mo[1];
  switch (m) {
    case 1: return gu1;
    case 2: return 2 * gu2;
    case 3: { i128 gu3 = 8 * mo[3] - 12 * sg * mo[2] + 6 * sg * sg * mo[1]; return 4 * gu3 - 3 * W * W * gu1; }
    default: { i128 gu4 = 16 * mo[4] - 32 * sg * mo[3] + 24 * sg * sg * mo[2] - 8 * sg * sg * sg * mo[1];
               return 8 * gu4 - 8 * W * W * gu2; }
  }
}
static inline i128 ab(i128 a) { return a < 0 ? -a : a; }
/* does test (m, A) kill candidate (N, s)?  requires A <= lo (caller) */
static inline int kills(int m, const i128 *mo, int A, int N, int s) {
  i128 W = N - A; if (W <= 0) return 0;
  i128 Wm = 1; for (int i = 0; i < m; i++) Wm *= W;
  i128 dt = Wm - Tm_hom(m, W - 2 * s, W);   /* Q(N) - Q(N-s) */
  if (ab(dt) < Wm) return 0;                  /* lemma needs |d_t(Q)| >= B */
  i128 gq = gQ(m, mo, (i128)A + N, W);
  return ab(gq) < ab(dt);
}
static int prune(const int64_t *g, int lo, int M) {
  i128 mo[5] = {0};
  mo[1] = g[1];
  if (K >= 2) mo[2] = 2 * (i128)g[2] + g[1];
  if (K >= 3) mo[3] = 6 * (i128)g[3] + 6 * (i128)g[2] + g[1];
  if (K >= 4) mo[4] = 24 * (i128)g[4] + 36 * (i128)g[3] + 14 * (i128)g[2] + g[1];
  int mmax = K < 4 ? K : 4;
  for (int N = S; N > M; N--) {
    double smaxd = (N - 1) * (1 - COSK[K]) / 2;
    for (int s = 2; s <= N - lo && s < smaxd; s += 2) {
      int killed = 0;
      for (int m = mmax; m >= 1 && !killed; m--) {
        /* A1: widest window allowed by |d_t| >= B ; A2: A = lo */
        int Wmax = (int)(2.0 * s / (1 - cos(M_PI / (2.0 * m)))) + 1;
        int A1 = N - Wmax;
        for (int A = A1; A <= A1 + 2 && !killed; A++) if (A <= lo && kills(m, mo, A, N, s)) killed = 1;
        if (!killed && kills(m, mo, lo, N, s)) killed = 1;
      }
      if (!killed) return 0;   /* candidate survives: cannot prune */
    }
  }
  return 1;
}

static int NPR[729]; static unsigned char PRX[729][324], PRY[729][324]; /* valid (x mod 18, y mod 18) per tau */
static void dfs(ctx_t *cx, int L, int px, int py, const int64_t *g) {
  /* choose level L: x > px, y > py, all <= S; only residue pairs allowed by (R1) are visited */
  int tc = taucode(g);
  int64_t g2[MAXK + 1];
  int np = NPR[tc];
  for (int q = 0; q < np; q++) {
    int rx = PRX[tc][q], ry = PRY[tc][q];
    int xs = px + 1 + ((rx - (px + 1)) % 18 + 18) % 18;
    int ys = py + 1 + ((ry - (py + 1)) % 18 + 18) % 18;
    for (int x = xs; x <= S; x += 18) for (int y = ys; y <= S; y += 18) {
      cx->nodes++;
      int zero = 1;
      for (int j = 1; j <= K; j++) {
        int64_t v = g[j] + C[x][j] - C[y][j];
        g2[j] = v / 3;            /* exact by construction */
        if (g2[j]) zero = 0;
      }
      cx->X[L] = x; cx->Y[L] = y;
      if (zero && x != y) {
        int N = x > y ? x : y;
        report(cx, L, N);
        if (STOP) continue;
      }
      if (x == S || y == S) continue;   /* no room for another level */
      if (CHEB && S - (x > y ? x : y) >= CHEB && prune(g2, (x < y ? x : y) + 1, x > y ? x : y)) { cx->pruned++; continue; }
      if (L + 1 < MAXD) dfs(cx, L + 1, x, y, g2);
    }
  }
}

int main(int argc, char **argv) {
  if (argc < 3) { fprintf(stderr, "usage: %s k S [stop] [wrong] [threads] [maxprint]\n", argv[0]); return 2; }
  K = atoi(argv[1]); S = atoi(argv[2]);
  if (argc > 3) STOP = atoi(argv[3]);
  if (argc > 4) WRONG = atoi(argv[4]);
  int nth = argc > 5 ? atoi(argv[5]) : 1;
  if (argc > 6) MAXPRINT = atoi(argv[6]);
  if (argc > 7) CHEB = atoi(argv[7]);
  for (int kk = 1; kk < 8; kk++) COSK[kk] = cos(M_PI / (2.0 * kk));
  if (K < 1 || K > 5 || S > MAXS) { fprintf(stderr, "k in 1..5, S <= %d\n", MAXS); return 2; }
  /* the key must depend only on n mod 18: needs C(n,j) mod 3 to have period dividing 9, i.e. j < 9 */
  for (int n = 0; n <= S; n++) {
    int64_t b = 1;
    for (int j = 0; j <= K; j++) {
      if (j > 0) b = b * (n - j + 1) / j;   /* C(n,j), exact */
      C[n][j] = (n & 1) ? -b : b;
    }
  }
  /* key of residue r mod 18 (computed from n = r + 18*big, checked periodic below) */
  for (int r = 0; r < 18; r++) {
    int v[MAXK + 1]; for (int j = 1; j <= K; j++) v[j] = md3(C[r][j]);
    KEYOF18[r] = keycode_vals(v) * 2 + (r & 1);
  }
  for (int n = 0; n <= S; n++) {
    int v[MAXK + 1]; for (int j = 1; j <= K; j++) v[j] = md3(C[n][j]);
    KEY[n] = keycode_vals(v) * 2 + (n & 1);
    if (KEY[n] != KEYOF18[n % 18]) { fprintf(stderr, "key not 18-periodic at n=%d\n", n); return 3; }
  }
  /* NEXTY[tau][rx] */
  int ntau = 1; for (int j = 1; j <= K; j++) ntau *= 3;
  for (int t = 0; t < ntau; t++) for (int rx = 0; rx < 18; rx++) {
    NEXTY[t][rx][0] = 0;
    int tv[MAXK + 1], tt = t; for (int j = 1; j <= K; j++) { tv[j] = tt % 3; tt /= 3; }
    int cnt = 0;
    for (int ry = 0; ry < 18; ry++) {
      if ((ry & 1) != (rx & 1)) continue;
      int ok = 1;
      for (int j = 1; j <= K; j++) if (md3(tv[j] + C[rx][j] - C[ry][j]) != 0) { ok = 0; break; }
      if (ok) { NEXTY[t][rx][++cnt] = ry; NEXTY[t][rx][0] = cnt; }
    }
    if (K >= 3 && cnt > 1) { fprintf(stderr, "non-unique y residue (k=%d)\n", K); return 3; }
  }
  for (int t = 0; t < ntau; t++) { NPR[t] = 0;
    for (int rx = 0; rx < 18; rx++) for (int q = 1; q <= NEXTY[t][rx][0]; q++) {
      PRX[t][NPR[t]] = rx; PRY[t][NPR[t]] = NEXTY[t][rx][q]; NPR[t]++; } }
  g_minspan = 1LL << 40; g_npairs = 0;
  clock_t c0 = clock(); time_t w0 = time(NULL);
  /* level 0: x_0 = 1, y_0 in (1, S], y_0 == 1 mod 18 (R1 at L=0); WRONG: also delta_0 == 0 mod WRONG */
  long long totnodes = 0;
  /* enumerate level-0 and level-1 choices as tasks */
  int ntask = 0; static int TY0[20000], TX1[20000], TY1[20000];
  {
    int64_t g0[MAXK + 1] = {0};
    int tc0 = taucode(g0);
    for (int y = 2; y <= S; y++) {
      { int ok = 0; for (int q = 1; q <= NEXTY[tc0][1][0]; q++) if (y % 18 == NEXTY[tc0][1][q]) ok = 1; if (!ok) continue; }
      if (WRONG && (y - 1) % WRONG != 0) continue;
      int64_t g1[MAXK + 1]; int zero = 1;
      for (int j = 1; j <= K; j++) { g1[j] = (C[1][j] - C[y][j]) / 3; if (g1[j]) zero = 0; }
      totnodes++;
      if (zero) { printf("PAIR N=%d t=0 X=1 Y=%d\n", y, y); g_npairs++; if (y < g_minspan) g_minspan = y; if (STOP) continue; }
      int tc1 = taucode(g1);
      for (int x1 = 2; x1 <= S; x1++) {
        for (int q = 1; q <= NEXTY[tc1][x1 % 18][0]; q++) {
        int ry = NEXTY[tc1][x1 % 18][q];
        int yy = y + 1; yy += (((ry - yy) % 18) + 18) % 18;
        for (; yy <= S; yy += 18) { TY0[ntask] = y; TX1[ntask] = x1; TY1[ntask] = yy; ntask++; if (ntask >= 20000) { fprintf(stderr, "too many tasks\n"); return 3; } }
        }
      }
    }
  }
#ifdef _OPENMP
  omp_set_num_threads(nth);
#endif
  #pragma omp parallel for schedule(dynamic, 1) reduction(+:totnodes)
  for (int tk = 0; tk < ntask; tk++) {
    ctx_t *cx = malloc(sizeof(ctx_t)); cx->nodes = 0; cx->pruned = 0;
    int y0 = TY0[tk], x1 = TX1[tk], y1 = TY1[tk];
    int64_t g1[MAXK + 1], g2[MAXK + 1]; int zero = 1;
    for (int j = 1; j <= K; j++) g1[j] = (C[1][j] - C[y0][j]) / 3;
    for (int j = 1; j <= K; j++) { g2[j] = (g1[j] + C[x1][j] - C[y1][j]) / 3; if (g2[j]) zero = 0; }
    cx->X[0] = 1; cx->Y[0] = y0; cx->X[1] = x1; cx->Y[1] = y1; cx->nodes++;
    int skip = 0;
    if (zero && x1 != y1) { report(cx, 1, x1 > y1 ? x1 : y1); if (STOP) skip = 1; }
    if (!skip && CHEB && prune(g2, (x1 < y1 ? x1 : y1) + 1, x1 > y1 ? x1 : y1)) { skip = 1; cx->pruned++; }
    if (!skip) dfs(cx, 2, x1, y1, g2);
    totnodes += cx->nodes;
    #pragma omp atomic
    g_pruned += cx->pruned;
    free(cx);
  }
  (void)nth;
  double secs = difftime(time(NULL), w0);
  printf("SUMMARY k=%d S=%d stop=%d wrong=%d nodes=%lld minspan=%lld npairs=%lld wall=%.0fs cpu=%.1fs tasks=%d cheb=%d pruned=%lld\n",
         K, S, STOP, WRONG, totnodes, g_minspan == (1LL << 40) ? -1LL : g_minspan, g_npairs, secs,
         (double)(clock() - c0) / CLOCKS_PER_SEC, ntask, CHEB, g_pruned);
  return 0;
}
