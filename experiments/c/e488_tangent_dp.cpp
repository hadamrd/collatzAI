// e488: mass-pushing DP over normalized states (delta, F) for G_k at h = -1 (paper/tangent_pairs_course.md, I91).
// Future of a node depends only on (delta = S - S', F = exact vector the future must produce, in coordinates
// shifted so S' = 0). Forward step (a,b) from (delta,F): need F = Dc (mod 3), Dc = c(delta+a) - c(b);
// F' = (-1)^b V(-b) (F - Dc)/3, delta' = delta + a - b. F' = 0, delta' != 0: core end (mass * eqf); continue.
// F' = 0, delta' = 0: closure, dropped. First step: a != b, min(a,b) = 1. States merged; the state with the
// largest pending mass is expanded first; pending mass < eps is not expanded (partial sums = lower bounds).
// Usage: ./e488 K THETA EPS [AMAX]
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <queue>
#include <unordered_map>
#include <array>
typedef __int128 i128; typedef long long ll;
int K, AMAX; double th, eps; std::vector<double> p;
static i128 cj[6000][9]; static int cm3[18][9]; static int res[20000][18], nres[20000];
static i128 Vn[600][9][9]; // V(-b)_{j,i} = C(-b, j-i)
struct Key { int d; ll f[5]; bool operator==(const Key&o) const { if(d!=o.d) return false; for(int j=0;j<5;j++) if(f[j]!=o.f[j]) return false; return true; } };
struct H { size_t operator()(const Key&k) const { size_t h=(size_t)k.d*0x9E3779B97F4A7C15ULL; for(int j=0;j<5;j++){ h^=(size_t)k.f[j]+0x9E3779B97F4A7C15ULL+(h<<6)+(h>>2);} return h; } };
struct St { double pend; };
std::unordered_map<Key,St,H> mp; std::priority_queue<std::pair<double,Key>, std::vector<std::pair<double,Key>>, bool(*)(const std::pair<double,Key>&,const std::pair<double,Key>&)> *pq;
double Gtot=0, bucket[400]; ll ncoreends=0, expansions=0, overflow=0, childpush=0;
static double eqf(long d){ if(d<0) d=-d; return 3*(1-th)*pow(th,(double)d)/(1+th); }
static int vecidx(int *v){ int s=0,m=1; for(int j=0;j<=K;j++){ s+=((v[j]%3+3)%3)*m; m*=3;} return s; }
static inline i128 cval(long s, int j){ // polynomial (-1)^s C(s,j), s may be negative
  if (s>=0) return cj[s][j];
  // C(s,j) for negative s: (-1)^j C(-s+j-1, j); sign (-1)^s
  i128 v = cj[-s+j-1][j]; if ((-s+j-1)&1) v=-v; // cj includes (-1)^{-s+j-1}; remove it
  if (j&1) v=-v; if (s&1) v=-v; return v; }
static void add(long d, i128 *F, double m){
  Key k; k.d=(int)d; for(int j=0;j<5;j++) k.f[j]=0;
  for(int j=0;j<=K;j++){ if (F[j] > ((i128)1<<62) || -F[j] > ((i128)1<<62)){ overflow++; return; } k.f[j]=(ll)F[j]; }
  auto it=mp.find(k);
  if (it==mp.end()){ mp[k]={m}; if (m>=eps) pq->push({m,k}); }
  else { double old=it->second.pend; it->second.pend+=m; if (old<eps && it->second.pend>=eps) pq->push({it->second.pend,k}); else if (old>=eps) pq->push({it->second.pend,k}); }
  childpush++;
}
static void step(long d, i128 *F, double m, bool first){
  expansions++;
  int t[9]; for(int j=0;j<=K;j++) t[j]=(int)(((F[j]%3)+3)%3);
  for(int a=1;a<=AMAX;a++){
    double mA=m*3*p[a]; if (mA*p[1]<eps*1e-3) break;
    long s=d+a; int v[9]; int sm=(int)(((s%18)+18)%18);
    for(int j=0;j<=K;j++) v[j]=cm3[sm][j]-t[j]; // need c(b) = c(s) - F mod 3
    int id=vecidx(v);
    for(int r=0;r<nres[id];r++){
      int b0=res[id][r]; if(b0==0) b0=18;
      for(int b=b0;b<=AMAX;b+=18){
        if (first && (a==b || (a!=1 && b!=1))) continue;
        double m2=mA*p[b]; if (m2<eps*1e-3) break;
        i128 R[9]; for(int j=0;j<=K;j++){ i128 dc=cval(s,j)-cj[b][j]; i128 x=F[j]-dc; if (x%3){ fprintf(stderr,"residue error\n"); exit(1);} R[j]=x/3; }
        i128 Fp[9]; int zero=1; for(int j=0;j<=K;j++){ i128 acc=0; for(int i=0;i<=j;i++) acc+=Vn[b][j][i]*R[i]; Fp[j]=(b&1)? -acc: acc; if(Fp[j]) zero=0; }
        long dp=s-b;
        if (zero && dp==0) continue;
        if (zero){ double g=m2*eqf(dp)/(1-th*th); Gtot+=g; int dec=(int)floor(-log10(m2)); if(dec<0)dec=0; if(dec>399)dec=399; bucket[dec]+=g; ncoreends++; }
        add(dp,Fp,m2);
      }
    }
  }
}
static bool cmp(const std::pair<double,Key>&x,const std::pair<double,Key>&y){ return x.first<y.first; }
int main(int argc,char**argv){
  K=atoi(argv[1]); th=atof(argv[2]); eps=atof(argv[3]); AMAX=argc>4?atoi(argv[4]):500;
  p.assign(AMAX+1,0); for(int a=1;a<=AMAX;a++) p[a]=(1-th)*pow(th,a-1);
  for(int S=0;S<6000;S++){ i128 c=1; for(int j=0;j<=8;j++){ cj[S][j]=(S&1)?-c:c; c=(j<S)? c*(S-j)/(j+1):0; } }
  for(int S=0;S<18;S++) for(int j=0;j<=K;j++) cm3[S][j]=(int)(((cj[S][j]%3)+3)%3);
  for(int r=0;r<18;r++){ int v[9]; for(int j=0;j<=K;j++) v[j]=cm3[r][j]; int id=vecidx(v); res[id][nres[id]++]=r; }
  for(int b=0;b<600;b++) for(int j=0;j<=K;j++) for(int i=0;i<=j;i++) Vn[b][j][i]= (b==0)? (i==j) : cval(-b, j-i) * (((-b)&1)? -1: 1); // C(-b,m) = cval(-b,m)*(-1)^{-b}
  pq = new std::priority_queue<std::pair<double,Key>, std::vector<std::pair<double,Key>>, bool(*)(const std::pair<double,Key>&,const std::pair<double,Key>&)>(cmp);
  i128 F0[9]={0}; step(0,F0,1.0,true);
  while(!pq->empty()){
    auto top=pq->top(); pq->pop(); auto it=mp.find(top.second);
    if (it==mp.end()) continue; double m=it->second.pend; if (m<eps || fabs(m-top.first)>1e-12*m) continue;
    it->second.pend=0; i128 F[9]; for(int j=0;j<=K;j++) F[j]=top.second.f[j];
    step(top.second.d,F,m,false);
  }
  printf("k=%d theta=%.9g eps=%g: states %zu, expansions %lld, pushes %lld, core-end events %lld, overflow %lld\n",K,th,eps,mp.size(),expansions,childpush,ncoreends,overflow);
  double cum=0; for(int d=0;d<399;d++){ cum+=bucket[d]; if(bucket[d]>0) printf("  mass decade 1e-%02d..: cum G_%d = %.6e\n",d+1,K,cum); }
  printf("  G_%d = %.6e  theta^(%d)-1/2 ~ %.4e\n",K,Gtot,K,(1+0.5)*Gtot/4);
}
