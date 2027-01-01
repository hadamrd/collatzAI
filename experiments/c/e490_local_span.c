/* e490: minimal span for tangency at the closed point of Spec Z_p[[z]] (paper/tangent_pairs_course.md, I92).
 * Words u, v of the same length l <= k+1, a_1 != b_1, min(a_1,b_1) = 1. Local condition (b_u = b_v mod (p,z)^{k+1}):
 *   for j = 0..k:  sum_{i <= min(l-1, k-j)} p^i (c_j(S_i) - c_j(S'_i)) = 0 mod p^{k+1-j},  c_j(S) = (-1)^S C(S,j).
 * Every order-k tangent pair (exact, any length L) truncated to min(L,k+1) levels satisfies it, so the minimal
 * local span (max of the sums used) is a LOWER bound for M_p(k). Pruning: partial sums up to level l are
 * 0 mod p^{min(l+1, k+1-j)}. Usage: ./e490 P K NMAX
 */
#include <stdio.h>
#include <stdlib.h>
typedef __int128 i128;
static int P,K,best; static i128 cj[6000][9], Pp[40]; static long long nodes=0; static int wa[40],wb[40],ba[40],bb[40],bl;
static int imin(int a,int b){return a<b?a:b;}
static void dfs(int l,int S,int Sp,i128*T){ /* l = number of levels placed */
  nodes++;
  if (l == K+1) return;
  for(int a=1;S+a<best;a++){ int S2=S+a;
    for(int b=1;Sp+b<best;b++){
      if (l==0 && (a==b || (a!=1 && b!=1))) continue;
      int Sp2=Sp+b; if ((S2^Sp2)&1) continue;
      i128 T2[9]; int ok=1;
      for(int j=0;j<=K;j++){
        T2[j]=T[j]; if (l <= K-j) T2[j] += Pp[l]*(cj[S2][j]-cj[Sp2][j]);
        int e = imin(l+1, K+1-j); if (T2[j] % Pp[e]) { ok=0; break; }
      }
      if(!ok) continue;
      wa[l]=a; wb[l]=b;
      /* local solution if all conditions hold at full modulus (levels beyond l treated as absent) */
      int full=1; for(int j=0;j<=K;j++) if (T2[j] % Pp[K+1-j]) { full=0; break; }
      if (full){ int sp=S2>Sp2?S2:Sp2; if (sp<best){ best=sp; bl=l+1; for(int i=0;i<=l;i++){ba[i]=wa[i];bb[i]=wb[i];} } }
      dfs(l+1,S2,Sp2,T2);
    }
  }
}
int main(int argc,char**argv){
  P=atoi(argv[1]);K=atoi(argv[2]);best=atoi(argv[3])+1;
  Pp[0]=1; for(int i=1;i<40;i++) Pp[i]=Pp[i-1]*P;
  for(int S=0;S<6000;S++){ i128 c=1; for(int j=0;j<=8;j++){ cj[S][j]=(S&1)?-c:c; c=(j<S)? c*(S-j)/(j+1):0; } }
  i128 T[9]={0}; dfs(0,0,0,T);
  printf("p=%d k=%d: minimal LOCAL span %d (levels %d), nodes %lld; witness:",P,K,best,bl,nodes); for(int i=0;i<bl;i++) printf(" %d",ba[i]); printf(" |"); for(int i=0;i<bl;i++) printf(" %d",bb[i]); printf("\n");
}
