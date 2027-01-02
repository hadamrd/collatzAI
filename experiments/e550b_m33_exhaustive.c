/* Independent exhaustive top-down search for base-3 tangent pairs of order K=3 and span exactly N.
   Pair: x_0<..<x_t, y_0<..<y_t positive, x_0!=y_0, x_t!=y_t, T_j = sum 3^i (c_j(x_i)-c_j(y_i)) = 0, j=0..3,
   c_j(a) = (-1)^a C(a,j).  WLOG x_t = N > y_t (swap negates all T_j).
   Top-down carries: G_{L-1} = 3 G_L - Delta_L, G_t = 0; G_{L-1} = sum_{i<=L-1} 3^{i-L} Delta_i, so
   |G_{L-1}| < (1/2) max_{a<=x_L-1, b<=y_L-1} |c(a)-c(b)|  (we use the safe non-strict 2|G| <= B).
   Closure: level L is level 0 iff G_{L-1} = 0 and x_L != y_L.
   No parity assumption, no top-gap assumption, no Theorem F, no budget. */
#include <stdio.h>
#include <stdlib.h>
#define K 3
#define MAXN 80
typedef long long ll;
static ll c[K+1][MAXN+1];
static ll B[K+1][MAXN+1][MAXN+1];
static int N; static ll nodes, found;
static int xs[MAXN+2], ys[MAXN+2]; static int depth;
static ll binom(int a,int j){ ll r=1; for(int i=0;i<j;i++){ r=r*(a-i)/(i+1);} return r; }
static void report(void){
  found++;
  if(found<=20){ printf("  FOUND N=%d t=%d x=(",N,depth-1);
    for(int i=depth-1;i>=0;i--) printf("%d%s",xs[i],i?",":""); printf(") y=(");
    for(int i=depth-1;i>=0;i--) printf("%d%s",ys[i],i?",":""); printf(")\n"); }
}
static void dfs(int xL,int yL,ll *G){
  nodes++;
  if(xL<=1||yL<=1) return;
  for(int j=0;j<=K;j++) if(2*llabs(G[j])>B[j][xL-1][yL-1]) return;
  for(int a=1;a<xL;a++) for(int b=1;b<yL;b++){
    ll Gn[K+1]; int zero=1;
    for(int j=0;j<=K;j++){ Gn[j]=3*G[j]-(c[j][a]-c[j][b]); if(Gn[j]) zero=0; }
    xs[depth]=a; ys[depth]=b; depth++;
    if(zero && a!=b) report();
    dfs(a,b,Gn);
    depth--;
  }
}
int main(int argc,char**argv){
  int N0=atoi(argv[1]), N1=atoi(argv[2]);
  for(int j=0;j<=K;j++) for(int a=0;a<=MAXN;a++) c[j][a]=((a%2)?-1:1)*binom(a,j);
  for(int j=0;j<=K;j++) for(int X=1;X<=MAXN;X++) for(int Y=1;Y<=MAXN;Y++){
    ll m=0; for(int a=1;a<=X;a++) for(int b=1;b<=Y;b++){ ll d=llabs(c[j][a]-c[j][b]); if(d>m)m=d; } B[j][X][Y]=m; }
  for(N=N0;N<=N1;N++){
    nodes=0; found=0;
    for(int yt=1;yt<N;yt++){
      ll G[K+1]; for(int j=0;j<=K;j++) G[j]=-(c[j][N]-c[j][yt]);
      xs[0]=N; ys[0]=yt; depth=1;
      /* single-level pair impossible: needs x_0!=y_0 and T=0 => Delta=0 */
      dfs(N,yt,G);
    }
    printf("N=%d pairs=%lld nodes=%lld\n",N,found,nodes); fflush(stdout);
  }
  return 0;
}
