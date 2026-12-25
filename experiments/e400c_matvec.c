// e400c kernel: y = 3^-m sum_lifts Pi_g^* Pi_g x, Pi_g = G_k ... G_{k-m+1}; phase table, OpenMP over lifts.
// Build: gcc -O3 -march=native -fopenmp -fPIC -shared -o e400c_matvec.so e400c_matvec.c -lm
#include <complex.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef long long L; typedef double complex C;
static L ip(L a,L e,L N){L r=1;a%=N;while(e){if(e&1)r=(__int128)r*a%N;a=(__int128)a*a%N;e>>=1;}return r;}
static inline L uid(L s){return s-s/3-1;}
static inline L unit(L i){return i+i/2+1;}
static C*TB=0;static L TN=0;                              // TB[s] = e(s/3^k); level i uses stride 3^(k-i)
static void fwd(L g,int i,L st,const C*v,C*o,const double*w,int J){L N=TN/st,n=2*N/3,n1=N/3,gi=ip(g%N,2*N/3-1,N);
 for(L a=0;a<n;a++){L s=unit(a);C acc=0;for(int j=0;j<J;j++){s=s*gi%N;acc+=w[j]*TB[s*st]*v[uid(s%n1)];}o[a]=acc;}}
static void adj(L g,int i,L st,const C*y,C*o,const double*w,int J){L N=TN/st,n=2*N/3,n1=N/3,gi=ip(g%N,2*N/3-1,N);
 memset(o,0,sizeof(C)*2*n1/3);for(L a=0;a<n;a++){L s=unit(a);C ya=y[a];for(int j=0;j<J;j++){s=s*gi%N;o[uid(s%n1)]+=w[j]*conj(TB[s*st])*ya;}}}
void matvec(L r,int m,int k,double t,int J,const C*x,C*y){double w[200];for(int j=0;j<J;j++)w[j]=(1-t)*pow(t,j);
 L Nk=1;for(int q=0;q<k;q++)Nk*=3;
 if(TN!=Nk){free(TB);TB=malloc(sizeof(C)*Nk);for(L s=0;s<Nk;s++)TB[s]=cexp(2*M_PI*I*(double)s/Nk);TN=Nk;}
 L base=1;for(int q=0;q<k-m;q++)base*=3;L n0=2*base/3;L nl=1;for(int q=0;q<m;q++)nl*=3;
 memset(y,0,sizeof(C)*n0);
 #pragma omp parallel
 {C*a=malloc(sizeof(C)*2*Nk/3),*b=malloc(sizeof(C)*2*Nk/3),*acc=calloc(n0,sizeof(C));
  #pragma omp for schedule(dynamic)
  for(L s=0;s<nl;s++){L g=r+s*base;memcpy(a,x,sizeof(C)*n0);L st=Nk;for(int i=0;i<k-m;i++)st/=3;
   for(int i=k-m+1;i<=k;i++){st/=3;fwd(g,i,st,a,b,w,J);C*z=a;a=b;b=z;}
   for(int i=k;i>k-m;i--){adj(g,i,st,a,b,w,J);st*=3;C*z=a;a=b;b=z;}
   for(L q=0;q<n0;q++)acc[q]+=a[q]/nl;}
  #pragma omp critical
  for(L q=0;q<n0;q++)y[q]+=acc[q];
  free(a);free(b);free(acc);}}
