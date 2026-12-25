// circle doors on L^3 x T, S = -b sum cos(loop). Metropolis + reflection. out: slice readings
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
static uint64_t s[2]; static inline uint64_t nx(void){uint64_t a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static inline double U(void){return ((nx()>>11)+.5)*(1.0/9007199254740992.0);}
int run(int L,int T,double b,int therm,int nblk,int per,int seed,double*wave,double*even,double*vac){
 int V=L*L*L*T;double*a=calloc(4*V,8);int*up=malloc(16*V),*dn=malloc(16*V);s[0]=seed*7919+1;s[1]=seed*104729+3;for(int i=0;i<50;i++)nx();
 int S[4]={1,L,L*L,L*L*L},N[4]={L,L,L,T};for(int i=0;i<V;i++)for(int m=0;m<4;m++){int x=(i/S[m])%N[m];up[4*i+m]=i+((x+1)%N[m]-x)*S[m];dn[4*i+m]=i+((x+N[m]-1)%N[m]-x)*S[m];}
 memset(wave,0,8*nblk*T);memset(even,0,8*nblk*T);memset(vac,0,8*nblk);double*R=malloc(8*T*13);
 for(int it=-therm;it<nblk*per;it++){
  for(int sw=0;sw<4;sw++)for(int i=0;i<V;i++)for(int m=0;m<4;m++){double c=0,z=0;int im=up[4*i+m];
    for(int n=0;n<4;n++)if(n!=m){int in=up[4*i+n],d=dn[4*i+n];double f=a[4*im+n]-a[4*in+m]-a[4*i+n];c+=cos(f);z+=sin(f);f=-a[4*up[4*d+m]+n]-a[4*d+m]+a[4*d+n];c+=cos(f);z+=sin(f);}
    double k=b*hypot(c,z),p=atan2(z,c),q=a[4*i+m]; if(sw){q=-2*p-q;} else for(int h=0;h<4;h++){double r=q+1.2*(U()-.5)*2/sqrt(b);if(log(U())<k*(cos(r+p)-cos(q+p)))q=r;}
    a[4*i+m]=remainder(q,2*M_PI);}
  if(it<0)continue;int B=it/per;memset(R,0,8*T*13);int A=L*L*L;
  for(int i=0;i<V;i++){int t=i/A;for(int m=0,w=0;m<3;m++)for(int n=m+1;n<3;n++,w++){double f=a[4*i+m]+a[4*up[4*i+m]+n]-a[4*up[4*i+n]+m]-a[4*i+n];double S1=sin(f);R[13*t]+=cos(f);double x=2*M_PI*((i/S[m])%L)/L,y=2*M_PI*((i/S[n])%L)/L;R[13*t+1+4*w]+=S1*cos(x);R[13*t+2+4*w]+=S1*sin(x);R[13*t+3+4*w]+=S1*cos(y);R[13*t+4+4*w]+=S1*sin(y);}}
  for(int t=0;t<T;t++){vac[B]+=R[13*t]/T/per;for(int u=0;u<T;u++){double*p=R+13*t,*q=R+13*((t+u)%T);even[B*T+u]+=p[0]*q[0]/T/per;double z=0;for(int k=1;k<13;k++)z+=p[k]*q[k];wave[B*T+u]+=z/T/per;}}
 }
 free(a);free(up);free(dn);free(R);return 0;}
