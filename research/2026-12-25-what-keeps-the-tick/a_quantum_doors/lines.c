// SCRIPT: lines.c   rooms holding a LINE in three-space (real rank-one projector, n and -n the same). weight exp(c sum (n.R m)^2)
// sheet W x L x T, short door = turn about z by angle th; else plain. channels (20 blocks):
// t: nz(nx+i ny) slowest wave; p: (nx+i ny)^2 slowest wave; v: nz^2 connected
// args W L T c thdeg sweeps seed start(0 wild, 1 all z)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
typedef unsigned long long u64; static u64 s[2];
static inline u64 nx(){u64 a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static inline double U(){return (nx()>>11)*1.1102230246251565e-16;}
#define NB 20
int main(int c,char**v){int W=atoi(v[1]),L=atoi(v[2]),T=atoi(v[3]);double be=atof(v[4]),th=atof(v[5])*M_PI/180;int sw=atoi(v[6]);s[0]=atoi(v[7])*7919ULL+1;s[1]=88172645463325252ULL;for(int i=0;i<50;i++)nx();
 int S=W*L,V=S*T,TM=T/2+1;float(*n)[3]=malloc(V*12);double co=cos(th),si=sin(th);
 for(int i=0;i<V;i++){double z=2*U()-1,p=6.2831853*U(),q=sqrt(1-z*z);if(atoi(v[8])){z=1;q=0;}n[i][0]=q*cos(p);n[i][1]=q*sin(p);n[i][2]=z;}
 double k1=th/W,t2=fmod(2*th,2*M_PI);if(t2>M_PI)t2-=2*M_PI;double k2=t2/W;
 double complex*e1=malloc(W*16),*e2=malloc(W*16);for(int x=0;x<W;x++){e1[x]=cexp(I*k1*x);e2[x]=cexp(I*k2*x);}
 double*C=calloc(3*NB*TM,8),av=0,ord=0;double complex*M=malloc(3*T*16);double step=1.5/sqrt(be);int thm=sw/4;
 #define RT(m,a) {double q0=m[0],q1=m[1];m[0]=co*q0-(a)*si*q1;m[1]=(a)*si*q0+co*q1;}
 for(int t=0;t<sw+thm;t++){
  for(int i=0;i<V;i++){int x=i%W,y=i/W%L,z=i/S;double nn[6][3];int j[6]={i+(x==W-1?-(W-1):1),i+(x==0?W-1:-1),i+(y==L-1?-(L-1)*W:W),i+(y==0?(L-1)*W:-W),i+(z==T-1?-(T-1)*S:S),i+(z==0?(T-1)*S:-S)};
   // field convention: value past the seam at x=W is R n(0): n(x+W)=R n(x)
   double Q[6]={0};for(int k=0;k<6;k++){double m[3]={n[j[k]][0],n[j[k]][1],n[j[k]][2]};if(k==0&&x==W-1)RT(m,1);if(k==1&&x==0)RT(m,-1);
     Q[0]+=m[0]*m[0];Q[1]+=m[1]*m[1];Q[2]+=m[2]*m[2];Q[3]+=2*m[0]*m[1];Q[4]+=2*m[0]*m[2];Q[5]+=2*m[1]*m[2];}
   #define EN(a) (Q[0]*a[0]*a[0]+Q[1]*a[1]*a[1]+Q[2]*a[2]*a[2]+Q[3]*a[0]*a[1]+Q[4]*a[0]*a[2]+Q[5]*a[1]*a[2])
   double E0=EN(n[i]);for(int h=0;h<4;h++){double m[3],q=0;for(int a=0;a<3;a++){m[a]=n[i][a]+step*(U()-.5);q+=m[a]*m[a];}q=1/sqrt(q);for(int a=0;a<3;a++)m[a]*=q;double E1=EN(m);
     if(E1>=E0||U()<exp(be*(E1-E0))){for(int a=0;a<3;a++)n[i][a]=m[a];E0=E1;}}}
  if(t<thm)continue;int bk=(long)(t-thm)*NB/sw;
  for(int z=0;z<T;z++){double complex a=0,b=0;double q=0;for(int i=z*S;i<(z+1)*S;i++){int x=i%W;double complex u=n[i][0]+I*n[i][1];a+=n[i][2]*u*conj(e1[x]);b+=u*u*conj(e2[x]);q+=n[i][2]*n[i][2];}
   M[z]=a/S;M[T+z]=b/S;M[2*T+z]=q/S;av+=q/S/T;}
  for(int g=0;g<3;g++)for(int d=0;d<TM;d++){double q=0;for(int z=0;z<T;z++)q+=creal(M[g*T+z]*conj(M[g*T+(z+d)%T]));C[(g*NB+bk)*TM+d]+=q/T;}}
 av/=sw;double per=(double)sw/NB;const char*nm="tpv";
 for(int g=0;g<3;g++){printf("%c",nm[g]);for(int b=0;b<NB;b++){printf(" |");for(int d=0;d<TM;d++)printf(" %.9g",C[(g*NB+b)*TM+d]/per-(g==2?av*av:0));}printf("\n");}
 printf("#%g\n",av);}
