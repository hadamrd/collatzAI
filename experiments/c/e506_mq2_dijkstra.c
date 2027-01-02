/* e506: exact M_q(2) (minimal span of order-2 tangent pairs in base q) by Dijkstra on the carry graph.
 * Companion of experiments/e506_mq2_growth.py (docstring there; write-up paper/drafts_mq2.md).
 *
 * Reformulation (PROVED, paper; see drafts_mq2.md s1).  For a pair with parity coupling x_i = m_i + e_i,
 * y_i = m_i - e_i, put d_i = eps_i e_i (eps_i = (-1)^{x_i}).  Then T_1 = 2 sum q^i d_i, T_2 = 2 sum q^i d_i m_i.
 * The carries G_r = sum_{i<=r} q^i d_i are multiples of q^{r+1}: G_r = q^{r+1} g_r, d_i = q g_i - g_{i-1}
 * (g_{-1} = g_t = 0), and T_2 = 0 <=> sum_{r<t} q^r g_r D_r = 0 with D_r = m_{r+1} - m_r.
 * The sign of e_i is forced: e_i = (-1)^{m_i + d_i} d_i.  Monotonicity <=> D_r >= 1 + |e_{r+1} - e_r|.
 * Normalization (shift, swap): min(x_0, y_0) = 1, g_0 > 0, so m_0 = 1 + q g_0.  Span N = m_t + |g_{t-1}|.
 * State at level r: (g_{r-1}, g_r, m_r mod 2, w_r) with w_r = sum_{i<r} q^{i-r} g_i D_i (an integer);
 * w_{r+1} = (w_r + g_r D_r)/q must be an integer; terminal: g_t = 0, w_t = 0, g_{t-1} != 0.  Cost = m_r.
 * The graph does not depend on r, so Dijkstra gives the exact minimum over ALL lengths (no length cap).
 * Box (rigorous for span <= U): |g| <= G = floor((U-1)/(2(q-1))) since |e_i| <= (N-1)/2;
 * |w_r| <= G (m_r - m_0)/q <= G U / q.
 * Usage: ./e506 Q U [TMAX]  (TMAX>0: only pairs with t <= TMAX, i.e. TMAX+1 levels)  prints  "q=Q M=N t=T g=... m=..." or "q=Q none<=U".
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static long long Q, U, G, W, NG, NW;
static int32_t *dist; static uint32_t *par_; static long long TM=0; /* TM>0: level index in state, t <= TM */
typedef struct { int64_t *a; long long n, cap; } vec;
static vec *bk;

static long long NR=1;
static inline long long IDX(long long r, long long gp, long long gc, long long p, long long w){
  return ((((r*NG)+(gp+G))*NG + (gc+G))*2 + p)*NW + (w+W);
}
static void push(long long c, int64_t s){ vec *v=&bk[c]; if (v->n==v->cap){ v->cap = v->cap? 2*v->cap:16; v->a = realloc(v->a, v->cap*sizeof(int64_t)); if(!v->a){fprintf(stderr,"oom\n"); exit(3);} } v->a[v->n++]=s; }
static long long gcdll(long long a,long long b){ if(a<0)a=-a; if(b<0)b=-b; while(b){long long t=a%b;a=b;b=t;} return a; }
static long long inv_mod(long long a, long long m){ /* a invertible mod m, m>=1 */
  long long g=m, x=0, x1=1, a1=((a%m)+m)%m; if (m==1) return 0;
  long long r0=m, r1=a1, s0=0, s1=1;
  while (r1){ long long qq=r0/r1, t=r0-qq*r1; r0=r1; r1=t; t=s0-qq*s1; s0=s1; s1=t; }
  (void)g;(void)x;(void)x1; return ((s0%m)+m)%m;
}
static inline long long mod(long long a,long long m){ long long r=a%m; return r<0? r+m:r; }
static inline long long absl(long long a){ return a<0?-a:a; }

int main(int argc, char **argv){
  if (argc<3){ fprintf(stderr,"usage: %s Q U\n",argv[0]); return 2; }
  Q=atoll(argv[1]); U=atoll(argv[2]); if (argc>3) TM=atoll(argv[3]); NR = TM>0? TM:1;
  G=(U-1)/(2*(Q-1)); if (G<1) G=1;
  W=G*U/Q+1; NG=2*G+1; NW=2*W+1;
  long long NS = NR*NG*NG*2*NW; if (NS >= 4294967295LL){ fprintf(stderr,"too many states %lld\n",NS); return 3; }
  dist = malloc(NS*sizeof(int32_t)); par_ = malloc(NS*sizeof(uint32_t));
  if(!dist||!par_){ fprintf(stderr,"oom states %lld\n",NS); return 3; }
  for (long long i=0;i<NS;i++){ dist[i]=INT32_MAX; }
  bk = calloc(U+2,sizeof(vec));
  long long best=U+1; int64_t bestpar=-1; long long bestD=0;
  for (long long g0=1; g0<=G; g0++){ long long m0=1+Q*g0; if (m0>U) break; long long s=IDX(0,0,g0,m0&1,0); dist[s]=(int32_t)m0; par_[s]=UINT32_MAX; push(m0,s); }
  long long pops=0, relax=0;
  for (long long c=0; c<=U && c+1<best; c++){
    for (long long ii=0; ii<bk[c].n; ii++){
      int64_t s=bk[c].a[ii]; if (dist[s]!=c) continue; pops++;
      long long t=s; long long w=t%NW - W; t/=NW; long long p=t%2; t/=2; long long gc=t%NG - G; t/=NG; long long gp=t%NG - G; long long rr=t/NG;
      long long m=c, d=Q*gc-gp, e= (mod(m+d,2)==0)? d : -d;
      long long step, res;
      if (gc==0){ if (mod(w,Q)) continue; step=1; res=0; }
      else { long long h=gcdll(gc,Q); if (mod(w,h)) continue; step=Q/h; res = mod(mod(-w/h,step)*inv_mod(gc/h,step),step); }
      long long lc = (step%2==0)? step : 2*step;
      for (long long gn=-G; gn<=G; gn++){
        long long dn=Q*gn-gc;
        for (long long pd=0; pd<2; pd++){
          long long pn=(p+pd)&1; long long en=(mod(pn+dn,2)==0)? dn : -dn;
          long long Lb=1+absl(en-e);
          /* smallest D >= Lb with D = res mod step and D = pd mod 2 */
          long long r2=-1;
          if (step%2==0){ if (mod(res,2)!=pd) continue; r2=res; }
          else { r2 = (mod(res,2)==pd)? res : res+step; }
          long long D = (Lb<=r2)? r2 : r2 + ((Lb-r2+lc-1)/lc)*lc;
          for (; m+D+1<best && m+D<=U; D+=lc){
            long long mn=m+D; long long num=w+gc*D; long long wn=num/Q; relax++;
            if (gn==0){
              if (wn==0){ if (gc!=0){ long long N=mn+absl(gc); if (N<best){ best=N; bestpar=s; bestD=D; } } continue; }
            }
            if (gn==0 && gc==0 && wn==0) continue;
            if (absl(wn)>W) continue;
            if (TM>0 && rr+1>=TM) continue;   /* level rr+1 would be t-1 >= TM: too long */
            long long sn=IDX(TM>0? rr+1:0, gc,gn,pn,wn);
            if (mn<dist[sn]){ dist[sn]=(int32_t)mn; par_[sn]=s; push(mn,sn); }
          }
        }
      }
    }
    free(bk[c].a); bk[c].a=NULL; bk[c].n=bk[c].cap=0;
  }
  if (bestpar<0){ printf("q=%lld none<=%lld G=%lld W=%lld pops=%lld relax=%lld\n",Q,U,G,W,pops,relax); return 0; }
  /* reconstruct: chain of states from bestpar back to root */
  long long gs[4096], ms[4096]; int n=0; int64_t s=bestpar;
  while (s!=UINT32_MAX && s>=0 && n<4000){ long long t=s; t/=NW; t/=2; long long gc=t%NG - G; gs[n]=gc; ms[n]=dist[s]; n++; s=par_[s]; }
  printf("q=%lld M=%lld t=%d G=%lld W=%lld pops=%lld relax=%lld g=", Q, best, n, G, W, pops, relax);
  for (int i=n-1;i>=0;i--) printf("%lld%s",gs[i], i? ",":"");
  printf(" m=");
  for (int i=n-1;i>=0;i--) printf("%lld,",ms[i]);
  printf("%lld\n", ms[0]+bestD);
  return 0;
}
