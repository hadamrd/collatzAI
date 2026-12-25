// R_m(r)=3^m sum_c P(c)^2, c=(X,X') mod 3^m ; X=g^-a(1+3Y), X'=-a g^-(a+1)(1+3Y)+3 g^-a Z
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef long long L;
int main(int c,char**v){double th=atof(v[1]);int m=atoi(v[2]);L M=1;for(int i=0;i<m;i++)M*=3;
 int A=(int)(-40/log(th))+1; if(A>60)A=60;
 double A2=3*(1-th)/(1+th),M6=A2*(1+pow(th,6))/(1-pow(th,6));double mx=0,mn=9,av=0;L am=0;int cnt=0;
 for(int q=3;q<=c||q==3;q++){ L lo=2,hi=M; if(c>3){ if(q>=c)break; lo=atoll(v[q]);hi=lo+1;}
 for(L g0=lo;g0<hi;g0+=(c>3?1:3)){L g=((g0%M)+M)%M; if(c<=3&&g%9==8)continue;
  double*p=calloc(1,8);p[0]=1;L N=1;double prev=1;
  for(int l=1;l<=m;l++){L N1=N*3;double*n=calloc(N1*N1,8);
   L G=g%N1,gi=1;for(L t=1;t<N1;t++)if(t*G%N1==1%N1){gi=t;break;}
   L ga=1;double w=1-th;
   for(int a=1;a<=A;a++,w*=th){ga=ga*gi%N1;L d=(N1-(a%N1)*(ga*gi%N1)%N1)%N1;
    for(L y=0;y<N;y++){L o=(1+3*y)%N1,x=ga*o%N1,b=d*o%N1,s=3*ga%N1;double*r=n+x*N1;const double*pp=p+y*N;
     for(L z=0;z<N;z++){r[b]+=w*pp[z];b+=s;if(b>=N1)b-=N1;}}}
   free(p);p=n;N=N1;
   double S=0;for(L i=0;i<N*N;i++)S+=p[i]*p[i];S*=N;
   if(c>3)printf("g=%lld l=%d R=%.6f c=%.6f\n",g0,l,S,S/(M6*pow(A2,l-1)));prev=S;}
  free(p);if(prev>mx){mx=prev;am=g;}if(prev<mn)mn=prev;av+=prev;cnt++;}
 if(c<=3)break;}
 if(c<=3)printf("th=%g m=%d residues=%d max R=%.6f at %lld (c=%.5f) min=%.6f mean=%.6f\n",th,m,cnt,mx,am,mx/(M6*pow(A2,m-1)),mn,av/cnt);}
