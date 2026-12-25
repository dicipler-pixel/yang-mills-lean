// SCRIPT: K3_ANGLE
// Ladder t(k+1)=(2+mu+e f_k)t(k)-t(k-1), f independent kicks. Prints stretch per step, turn per step (radians), angle, block error.
// args: alpha beta e mu log2steps seed   (alpha=2 gaussian; else Chambers-Mallows-Stuck stable, scale 1)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s[4];static inline uint64_t rl(uint64_t x,int k){return(x<<k)|(x>>(64-k));}
static inline uint64_t nx(){uint64_t r=rl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rl(s[3],45);return r;}
static inline double u(){return((nx()>>11)+0.5)*0x1.0p-53;}
int main(int c,char**v){double a=atof(v[1]),b=atof(v[2]),e=atof(v[3]),mu=atof(v[4]);int lg=atoi(v[5]);uint64_t z=atoi(v[6])+12345;
for(int i=0;i<4;i++){z+=0x9e3779b97f4a7c15ULL;uint64_t q=z;q=(q^(q>>30))*0xbf58476d1ce4e5b9ULL;q=(q^(q>>27))*0x94d049bb133111ebULL;s[i]=q^(q>>31);}
long N=1L<<lg,B=N/32;double r=1,th=atan(b*tan(M_PI*a/2))/a,S=pow(1+b*b*pow(tan(M_PI*a/2),2),1/(2*a));double A[32],G=0,W=0;
for(int j=0;j<32;j++){double g=0;long w=0;for(long i=0;i<B;i++){double f;
 if(a==2)f=sqrt(-2*log(u()))*cos(2*M_PI*u());
 else if(a==1&&b==0)f=tan(M_PI*(u()-.5));
 else{double V=M_PI*(u()-.5),E=-log(u());f=S*sin(a*(V+th))/pow(cos(V),1/a)*pow(cos(V-a*(V+th))/E,(1-a)/a);}
 r=2+mu+e*f-1/r;g+=log(fabs(r));w+=r<0;}
 G+=g;W+=w;A[j]=atan2(M_PI*w,g)*180/M_PI;}
double m=0,q=0;for(int j=0;j<32;j++)m+=A[j]/32;for(int j=0;j<32;j++)q+=(A[j]-m)*(A[j]-m);
printf("alpha %.2f beta %+.2f e %.1e mu %+.2e  stretch %.4e turn %.4e angle %.3f +- %.3f\n",a,b,e,mu,G/N,M_PI*W/N,atan2(M_PI*W,G)*180/M_PI,sqrt(q/31/32));}
