/* e485k: e485 variant that dumps the normalized state (delta, F) of every node to a file (6th arg), used for the state-repeat measurement (2.13M nodes -> 783k distinct states at k=3, eps 1e-34; LOG 2027-01-01). */
/* e485: G_k(theta) for closed excursions of order k at h = -1 via the core formula (paper/tangent_pairs_course.md, I91).
 * An excursion = core + free equalizing step, up to a common shift of the first letters.
 * core: letter pairs (a_i,b_i), i = 1..Lc, min(a_1,b_1) = 1, a_1 != b_1, with
 *   T_j(l) = sum_{i<=l} 3^{i-1}(c_j(S_i) - c_j(S'_i)) = 0 mod 3^l for all l, j <= k, c_j(S) = (-1)^S C(S,j),
 *   and at the end T_j = 0 exactly, S != S'. No earlier closure (S = S' with T = 0 stops a path).
 * G_k = 1/(1-theta^2) * sum_cores 3^Lc prod p(a_i)p(b_i) * 3(1-theta) theta^|S-S'| / (1+theta).
 * Cut: core weight 3^Lc prod p p >= eps. The mod-3 step condition depends on S mod 18 only (Lucas, j <= 8),
 * so b is drawn from admissible residues. Output: partial sums by decade of the core cut.
 * Usage: ./e485 K THETA EPS_MIN [AMAX]
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef __int128 i128;
static int K, AMAX; static double th, eps, p[2000];
static i128 cj[4000][9];           /* exact (-1)^S C(S,j) */
static int cm3[18][9];              /* c_j(S) mod 3 for S mod 18 */
static int res[20000][18], nres[20000]; /* residues mod 18 with given c-vector mod 3 */
static double bucket[64]; static long long ncore[64], nodes = 0, maxS = 0, maxL = 0;
static double eqf(long d){ if(d<0) d=-d; return 3*(1-th)*pow(th,(double)d)/(1+th); }
static int vecidx(int *v){ int s=0,m=1; for(int j=0;j<=K;j++){ s+=((v[j]%3+3)%3)*m; m*=3;} return s; }
static i128 P3[64]; static FILE *KEYF = NULL;
static i128 binom_neg(long n, int m){ /* C(-n, m) = (-1)^m C(n+m-1, m) */ i128 c=1; for(int i=0;i<m;i++) c = c*(n+m-1-i)/(i+1); return (m&1)? -c : c; } static int LMAX = 40; static long long hitL = 0; static int pa[64], pb[64]; static double PRINTW = 1e300;
static void dfs(int L, long S, long Sp, i128 *T, double w){
  nodes++;
  if (L+1 > LMAX){ hitL++; return; }
  i128 m = P3[L+1], pw = P3[L];
  int t[9]; for(int j=0;j<=K;j++){ i128 q = T[j]/pw; t[j] = (int)(((q%3)+3)%3); }
  for(int a=1; a<=AMAX; a++){
    double wA = w*3*p[a];
    if (wA*p[1] < eps) break;
    long S2 = S + a; if (S2 >= 3999) break;
    int v[9]; for(int j=0;j<=K;j++) v[j] = t[j] + cm3[S2%18][j];
    int id = vecidx(v);
    for(int r=0;r<nres[id];r++){
      int rr = res[id][r];
      long b0 = ((rr - Sp) % 18 + 18) % 18; if (b0==0) b0 = 18;
      for(long b=b0; b<=AMAX; b+=18){
        if (L==0 && (a==b || (a!=1 && b!=1))) continue;
        double w2 = wA*p[b]; if (w2 < eps) break;
        long Sp2 = Sp + b; if (Sp2 >= 3999) break;
        i128 T2[9]; int zero = 1, ok = 1;
        for(int j=0;j<=K;j++){ i128 dc = cj[S2][j]-cj[Sp2][j]; i128 lim = ((i128)1<<120)/ (pw>0?pw:1); if (dc > lim || -dc > lim){ fprintf(stderr,"overflow risk\n"); exit(2);} T2[j] = T[j] + pw*dc; if (T2[j]%m) { ok=0; break; } if (T2[j]) zero=0; }
        if(!ok){ fprintf(stderr,"residue logic error\n"); exit(1); }
        if (zero && S2==Sp2) continue;               /* closure: counted via its core */
        if (zero){ int dec = (int)floor(-log10(w2)); if(dec<0)dec=0; if(dec>63)dec=63;
                   bucket[dec] += w2*eqf(Sp2-S2)/(1-th*th); ncore[dec]++;
                   if (S2>maxS) maxS=S2; if (L+1>maxL) maxL=L+1; }
        pa[L]=a; pb[L]=(int)b;
        if (zero && w2 >= PRINTW){ printf("  core w=%.4e d=%ld:", w2, Sp2-S2); for(int i=0;i<=L;i++) printf(" %d", pa[i]); printf(" |"); for(int i=0;i<=L;i++) printf(" %d", pb[i]); printf("\n"); }
        if (KEYF){ /* normalized state: delta, F = -(-1)^{Sp2} V^{-1} t, t = T2/3^{L+1} */
          i128 t[9], F[9]; for(int j=0;j<=K;j++) t[j]=T2[j]/P3[L+1];
          for(int j=0;j<=K;j++){ i128 acc=0; for(int mm=0;mm<=j;mm++) acc += binom_neg(Sp2, j-mm)*t[mm]; F[j] = (Sp2&1)? acc : -acc; }
          fprintf(KEYF, "%ld", S2-Sp2); for(int j=1;j<=K;j++) fprintf(KEYF, " %lld", (long long)F[j]); fprintf(KEYF, "\n"); }
        dfs(L+1, S2, Sp2, T2, w2);
      }
    }
  }
}
int main(int argc, char**argv){
  K = atoi(argv[1]); th = atof(argv[2]); eps = atof(argv[3]); AMAX = argc>4 ? atoi(argv[4]) : 400; if (argc>5) PRINTW = atof(argv[5]); if (argc>6) KEYF = fopen(argv[6],"w");
  for(int a=1;a<=AMAX;a++) p[a] = (1-th)*pow(th,a-1);
  P3[0]=1; for(int i=1;i<64;i++) P3[i]=P3[i-1]*3;
  for(int S=0;S<4000;S++){ i128 c=1; for(int j=0;j<=8;j++){ cj[S][j] = (S&1)? -c : c; c = (j<S)? c*(S-j)/(j+1) : 0; } }
  /* check periodicity of c mod 3 with period 18 */
  for(int S=0;S<18;S++) for(int j=0;j<=K;j++) cm3[S][j] = (int)(((cj[S][j]%3)+3)%3);
  for(int S=18;S<4000;S++) for(int j=0;j<=K;j++) if ((int)(((cj[S][j]%3)+3)%3) != cm3[S%18][j]) { printf("period fail\n"); return 1; }
  for(int r=0;r<18;r++){ int v[9]; for(int j=0;j<=K;j++) v[j]=cm3[r][j]; int id=vecidx(v); res[id][nres[id]++]=r; }
  i128 T[9]={0}; dfs(0,0,0,T,1.0); if (KEYF) fclose(KEYF);
  double A = 3*(1-th)/(1+th), cum=0; long long cc=0;
  printf("k=%d theta=%.9g eps=%g AMAX=%d nodes=%lld maxS=%lld maxLcore=%lld hitLMAX=%lld 1-A=%.6e\n",K,th,eps,AMAX,nodes,maxS,maxL,hitL,1-A);
  for(int d=0; d<63 && pow(10,-(d+1)) >= eps*0.999; d++){ cum += bucket[d]; cc += ncore[d];
    if (cc) printf("  core cut 1e-%02d: G_%d = %.6e (%lld cores)\n", d+1, K, cum, cc); }
  if (cum>0) printf("  theta^(%d) approx 1/2 + (1+theta)G/4 = 1/2 + %.4e\n", K, 1.5*cum/4);
  return 0;
}
