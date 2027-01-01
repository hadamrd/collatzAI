/* e491: minimal span for b_u = b_v mod (p^m, z^{k+1}) (precision ladder; lower bound for M_p(k) for every m).
 * T_j = sum_{i<m} p^i (c_j(S_i)-c_j(S'_i)) = 0 mod p^m for j <= k; a_1 != b_1, min = 1. Usage: ./e491 P K M NMAX
 */
#include <stdio.h>
#include <stdlib.h>
typedef __int128 i128;
static int P,K,MM,best; static i128 cj[6000][9], Pp[40]; static long long nodes=0; static int wa[40],wb[40],ba[40],bb[40],bl;
static int imin(int a,int b){return a<b?a:b;}
static void dfs(int l,int S,int Sp,i128*T){ /* l = number of levels placed */
  nodes++;
  if (l == MM) return;
  for(int a=1;S+a<best;a++){ int S2=S+a;
    for(int b=1;Sp+b<best;b++){
      if (l==0 && (a==b || (a!=1 && b!=1))) continue;
      int Sp2=Sp+b; if ((S2^Sp2)&1) continue;
      i128 T2[9]; int ok=1;
      for(int j=0;j<=K;j++){
        T2[j]=T[j]+Pp[l]*(cj[S2][j]-cj[Sp2][j]);
        int e = imin(l+1, MM); if (T2[j] % Pp[e]) { ok=0; break; }
      }
      if(!ok) continue;
      wa[l]=a; wb[l]=b;
      /* local solution if all conditions hold at full modulus (levels beyond l treated as absent) */
      int full=1; for(int j=0;j<=K;j++) if (T2[j] % Pp[MM]) { full=0; break; }
      if (full){ int sp=S2>Sp2?S2:Sp2; if (sp<best){ best=sp; bl=l+1; for(int i=0;i<=l;i++){ba[i]=wa[i];bb[i]=wb[i];} } }
      dfs(l+1,S2,Sp2,T2);
    }
  }
}
int main(int argc,char**argv){
  P=atoi(argv[1]);K=atoi(argv[2]);MM=atoi(argv[3]); best=atoi(argv[4])+1;
  Pp[0]=1; for(int i=1;i<40;i++) Pp[i]=Pp[i-1]*P;
  for(int S=0;S<6000;S++){ i128 c=1; for(int j=0;j<=8;j++){ cj[S][j]=(S&1)?-c:c; c=(j<S)? c*(S-j)/(j+1):0; } }
  i128 T[9]={0}; dfs(0,0,0,T);
  printf("p=%d k=%d m=%d: minimal span mod (p^m,z^{k+1}) %d (levels %d), nodes %lld; witness:",P,K,MM,best,bl,nodes); for(int i=0;i<bl;i++) printf(" %d",ba[i]); printf(" |"); for(int i=0;i<bl;i++) printf(" %d",bb[i]); printf("\n");
}
