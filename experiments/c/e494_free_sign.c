/* e489: minimal span of order-k tangent pairs at x = -1 for weights q^i (paper/tangent_pairs_course.md, I92).
 * Pair of words u, v (letters >= 1), same length, a_1 != b_1, min(a_1,b_1) = 1 (shift normalization),
 * D = sum_i q^i (x^{S_i} - x^{S'_i}); order-k core: T_j = sum_i q^i ((-1)^{S_i} C(S_i,j) - (-1)^{S'_i} C(S'_i,j)) = 0
 * for j <= k exactly, S_L != S'_L (equivalently (x+1)^{k+1} | D). Necessary prefix condition q^l | T_j(l).
 * Exhaustive DFS over sums <= NMAX, pruning by the prefix condition and by the best span found.
 * Prints the minimal span max(S_L, S'_L) and one witness. Usage: ./e489 Q K NMAX
 */
#include <stdio.h>
#include <stdlib.h>
typedef __int128 i128;
static int Q, K, NMAX, best, FREE=0; static i128 cj[5000][9], cu[5000][9], Pq[200]; static long long nodes=0;
static int wa[400], wb[400], ba[400], bb[400], bl;
static void dfs(int L, int S, int Sp, i128 *T){
  nodes++;
  if (L+1 >= 60) return;
  i128 m = Pq[L+1], pw = Pq[L];
  for (int a=1; S+a<best; a++){
    int S2=S+a;
    for (int b=1; Sp+b<best; b++){
      if (L==0 && (a==b || (a!=1 && b!=1))) continue;
      int Sp2=Sp+b;
      if (!FREE && ((S2^Sp2)&1)) continue;              /* parity (j = 0) */
      for (int e = 1; e >= (FREE && L>0 ? -1 : 1); e -= 2){
      i128 T2[9]; int ok=1, zero=1;
      for (int j=0;j<=K;j++){ T2[j]= FREE ? T[j]+pw*e*(cu[S2][j]-cu[Sp2][j]) : T[j]+pw*(cj[S2][j]-cj[Sp2][j]); if (T2[j]%m){ok=0;break;} if (T2[j]) zero=0; }
      if (!ok) continue;
      if (zero && S2==Sp2) continue;
      wa[L]=a; wb[L]=b;
      if (zero){ int sp = S2>Sp2? S2:Sp2; if (sp<best){ best=sp; bl=L+1; for(int i=0;i<=L;i++){ba[i]=wa[i];bb[i]=wb[i];} } continue; }
      dfs(L+1,S2,Sp2,T2);
      }
    }
  }
}
int main(int argc,char**argv){
  Q=atoi(argv[1]); K=atoi(argv[2]); NMAX=atoi(argv[3]); best=NMAX+1; if (argc>4) FREE=atoi(argv[4]);
  Pq[0]=1; for(int i=1;i<200;i++){ Pq[i]=Pq[i-1]*Q; if (Pq[i] > ((i128)1<<100)) Pq[i]=Pq[i-1]; }
  for(int S=0;S<5000;S++){ i128 c=1; for(int j=0;j<=8;j++){ cj[S][j]=(S&1)?-c:c; cu[S][j]=c; c=(j<S)? c*(S-j)/(j+1):0; } }
  i128 T[9]={0}; dfs(0,0,0,T);
  if (best<=NMAX){ printf("q=%d k=%d: minimal core span %d (L=%d), nodes %lld; witness:", Q,K,best,bl,nodes); for(int i=0;i<bl;i++) printf(" %d",ba[i]); printf(" |"); for(int i=0;i<bl;i++) printf(" %d",bb[i]); printf("\n"); }
  else printf("q=%d k=%d: no core with span <= %d, nodes %lld\n",Q,K,NMAX,nodes);
  return 0;
}
