/* e486: OpenMP version of e485 (core formula for G_k at h = -1), parallel over level-2 subtrees.
 * Same definitions and output as e485; LMAX caps core length (paths hitting it are counted and dropped,
 * so partial sums stay lower bounds). Usage: OMP_NUM_THREADS=N ./e486 K THETA EPS_MIN [AMAX] [LMAX]
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <omp.h>
typedef __int128 i128;
static int K, AMAX, LMAX = 40; static double th, eps, p[4000];
static i128 cj[8000][9]; static int cm3[18][9]; static int res[20000][18], nres[20000]; static i128 P3[64];
typedef struct { double bucket[200]; long long ncore[200], nodes, hitL, maxS; int pa[64], pb[64]; } Ctx;
static double eqf(long d){ if(d<0) d=-d; return 3*(1-th)*pow(th,(double)d)/(1+th); }
static int vecidx(int *v){ int s=0,m=1; for(int j=0;j<=K;j++){ s+=((v[j]%3+3)%3)*m; m*=3;} return s; }
typedef struct { int L; long S, Sp; i128 T[9]; double w; int a0,b0,a1,b1; } Task;
static Task *tasks; static long ntasks = 0, cap = 0;
static void push(int L,long S,long Sp,i128*T,double w,int*pa,int*pb){
  if (ntasks==cap){ cap = cap? 2*cap : 1<<16; tasks = realloc(tasks, cap*sizeof(Task)); }
  Task *t=&tasks[ntasks++]; t->L=L; t->S=S; t->Sp=Sp; for(int j=0;j<9;j++) t->T[j]=T[j]; t->w=w; t->a0=pa[0]; t->b0=pb[0]; t->a1=pa[1]; t->b1=pb[1]; }
/* mode 0: full dfs; mode 1: collect nodes at level 2 as tasks */
static void dfs(Ctx *c, int L, long S, long Sp, i128 *T, double w, int mode){
  c->nodes++;
  if (mode==1 && L==2){ push(L,S,Sp,T,w,c->pa,c->pb); return; }
  if (L+1 > LMAX){ c->hitL++; return; }
  i128 m = P3[L+1], pw = P3[L];
  int t[9]; for(int j=0;j<=K;j++){ i128 q = T[j]/pw; t[j] = (int)(((q%3)+3)%3); }
  for(int a=1; a<=AMAX; a++){
    double wA = w*3*p[a]; if (wA*p[1] < eps) break;
    long S2 = S + a; if (S2 >= 7999) break;
    int v[9]; for(int j=0;j<=K;j++) v[j] = t[j] + cm3[S2%18][j];
    int id = vecidx(v);
    for(int r=0;r<nres[id];r++){
      long b0 = ((res[id][r] - Sp) % 18 + 18) % 18; if (b0==0) b0 = 18;
      for(long b=b0; b<=AMAX; b+=18){
        if (L==0 && (a==b || (a!=1 && b!=1))) continue;
        double w2 = wA*p[b]; if (w2 < eps) break;
        long Sp2 = Sp + b; if (Sp2 >= 7999) break;
        i128 T2[9]; int zero = 1;
        for(int j=0;j<=K;j++){ i128 dc = cj[S2][j]-cj[Sp2][j]; if (dc > ((i128)1<<118)/pw || -dc > ((i128)1<<118)/pw){ fprintf(stderr,"overflow\n"); exit(2);} T2[j] = T[j] + pw*dc; if (T2[j]%m){ fprintf(stderr,"residue logic error\n"); exit(1);} if (T2[j]) zero=0; }
        if (zero && S2==Sp2) continue;
        c->pa[L]=a; c->pb[L]=(int)b;
        if (zero){ int dec=(int)floor(-log10(w2)); if(dec<0)dec=0; if(dec>199)dec=199; c->bucket[dec]+=w2*eqf(Sp2-S2)/(1-th*th); c->ncore[dec]++; if(S2>c->maxS)c->maxS=S2;
          if (mode==0){
            #pragma omp critical
            { printf("  core w=%.4e d=%ld:", w2, Sp2-S2); for(int i=0;i<=L;i++) printf(" %d", c->pa[i]); printf(" |"); for(int i=0;i<=L;i++) printf(" %d", c->pb[i]); printf("\n"); fflush(stdout); }
          } }
        dfs(c, L+1, S2, Sp2, T2, w2, mode);
      }
    }
  }
}
int main(int argc, char**argv){
  K=atoi(argv[1]); th=atof(argv[2]); eps=atof(argv[3]); AMAX = argc>4? atoi(argv[4]) : 1500; if (argc>5) LMAX=atoi(argv[5]);
  for(int a=1;a<=AMAX;a++) p[a]=(1-th)*pow(th,a-1);
  P3[0]=1; for(int i=1;i<64;i++) P3[i]=P3[i-1]*3;
  for(int S=0;S<8000;S++){ i128 c=1; for(int j=0;j<=8;j++){ cj[S][j]=(S&1)?-c:c; c=(j<S)? c*(S-j)/(j+1):0; } }
  for(int S=0;S<18;S++) for(int j=0;j<=K;j++) cm3[S][j]=(int)(((cj[S][j]%3)+3)%3);
  for(int S=18;S<8000;S++) for(int j=0;j<=K;j++) if ((int)(((cj[S][j]%3)+3)%3)!=cm3[S%18][j]){ printf("period fail\n"); return 1; }
  for(int r=0;r<18;r++){ int v[9]; for(int j=0;j<=K;j++) v[j]=cm3[r][j]; int id=vecidx(v); res[id][nres[id]++]=r; }
  Ctx *c0 = calloc(1,sizeof(Ctx)); i128 T[9]={0}; dfs(c0,0,0,0,T,1.0,1);
  int nt = omp_get_max_threads(); Ctx *cs = calloc(nt,sizeof(Ctx));
  #pragma omp parallel for schedule(dynamic,1)
  for(long i=0;i<ntasks;i++){ Ctx *c=&cs[omp_get_thread_num()]; c->pa[0]=tasks[i].a0; c->pb[0]=tasks[i].b0; c->pa[1]=tasks[i].a1; c->pb[1]=tasks[i].b1;
    c->nodes--; dfs(c, 2, tasks[i].S, tasks[i].Sp, tasks[i].T, tasks[i].w, 0); }
  double A=3*(1-th)/(1+th), cum=0; long long cc=0, nodes=c0->nodes, hit=c0->hitL; long long maxS=c0->maxS;
  for(int d=0;d<200;d++){ for(int q=0;q<nt;q++){ c0->bucket[d]+=cs[q].bucket[d]; c0->ncore[d]+=cs[q].ncore[d]; } }
  for(int q=0;q<nt;q++){ nodes+=cs[q].nodes; hit+=cs[q].hitL; if(cs[q].maxS>maxS)maxS=cs[q].maxS; }
  printf("k=%d theta=%.9g eps=%g AMAX=%d LMAX=%d threads=%d tasks=%ld nodes=%lld hitLMAX=%lld maxS=%lld 1-A=%.6e\n",K,th,eps,AMAX,LMAX,nt,ntasks,nodes,hit,maxS,1-A);
  for(int d=0; d<199 && pow(10,-(d+1))>=eps*0.999; d++){ cum+=c0->bucket[d]; cc+=c0->ncore[d]; if(cc) printf("  core cut 1e-%02d: G_%d = %.6e (%lld cores)\n", d+1, K, cum, cc); }
  if (cum>0) printf("  theta^(%d) approx 1/2 + (1+theta)G/4 = 1/2 + %.4e\n", K, (1+0.5)*cum/4);
  return 0;
}
