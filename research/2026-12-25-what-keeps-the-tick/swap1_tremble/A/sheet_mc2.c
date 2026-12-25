// rooms on Lx by Ly sheet (periodic), swings with n parts, world lines. S = sum (dx)^2/(4e) + e*V
// V = sum links (|x|^2|y|^2-(x.y)^2) + h (|x|^2-R2)^2 ; h=0 is the lead itself
#include <math.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
static uint64_t s[2]; static inline uint64_t nx(void){uint64_t a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static inline double U(void){return (nx()>>11)*(1.0/9007199254740992.0);}
// out blocks: per block, correlators C[ch][t]: 0 odd x.x local, 1 Q(k=0) 5 comps, 2 Q(kmin), 3 |x|^2 k=0 (raw), then scalars
int OPEN=0; void setopen(int o){OPEN=o;}
int run(int Lx,int Ly,int nt,double e,double h,double R2,int therm,int nblk,int per,int seed,double*out,double*sc){
 int V=Lx*Ly; double*x=malloc(sizeof(double)*V*nt*3); s[0]=seed*7919+1;s[1]=seed*104729+3;for(int i=0;i<50;i++)nx();
 int*nb=malloc(sizeof(int)*V*4),*nn=malloc(sizeof(int)*V);
 for(int a=0;a<Lx;a++)for(int b=0;b<Ly;b++){int i=a*Ly+b,c=0; if(OPEN){if(a+1<Lx)nb[4*i+c++]=((a+1)%Lx)*Ly+b;if(a>0)nb[4*i+c++]=(a-1)*Ly+b;if(b+1<Ly)nb[4*i+c++]=a*Ly+b+1;if(b>0)nb[4*i+c++]=a*Ly+b-1;nn[i]=c;continue;} if(Lx>1){nb[4*i+c++]=((a+1)%Lx)*Ly+b;nb[4*i+c++]=((a+Lx-1)%Lx)*Ly+b;} if(Ly>1){nb[4*i+c++]=a*Ly+(b+1)%Ly;nb[4*i+c++]=a*Ly+(b+Ly-1)%Ly;} nn[i]=c;}
 double R=h>0?sqrt(R2):0.4; for(int i=0;i<V*nt;i++){for(int c=0;c<3;c++)x[3*i+c]=0.3*(U()-.5);x[3*i+2]+=R;}
 double d=0.9*sqrt(e); int nc=5; double*ob=malloc(sizeof(double)*nt*(6+12)); double acc=0,tot=0;
 memset(out,0,sizeof(double)*nblk*4*nt); memset(sc,0,sizeof(double)*nblk*3);
 for(int it=-therm;it<nblk*per;it++){
  for(int t=0;t<nt;t++){double*X=x+3*V*t,*Up=x+3*V*((t+1)%nt),*Dn=x+3*V*((t+nt-1)%nt);
   for(int i=0;i<V;i++){double*p=X+3*i; double M[6]={0,0,0,0,0,0},r2s=0;
    for(int c=0;c<nn[i];c++){double*q=X+3*nb[4*i+c];M[0]+=q[0]*q[0];M[1]+=q[1]*q[1];M[2]+=q[2]*q[2];M[3]+=q[0]*q[1];M[4]+=q[0]*q[2];M[5]+=q[1]*q[2];}
    r2s=M[0]+M[1]+M[2]; double ax=(Up[3*i]+Dn[3*i])/2,ay=(Up[3*i+1]+Dn[3*i+1])/2,az=(Up[3*i+2]+Dn[3*i+2])/2;
    #define ACT(a,b,c) (((a-ax)*(a-ax)+(b-ay)*(b-ay)+(c-az)*(c-az))/(2*e)+e*((a*a+b*b+c*c)*r2s-(a*a*M[0]+b*b*M[1]+c*c*M[2]+2*(a*b*M[3]+a*c*M[4]+b*c*M[5]))+h*(a*a+b*b+c*c-R2)*(a*a+b*b+c*c-R2)))
    double S0=ACT(p[0],p[1],p[2]);
    for(int k=0;k<2;k++){double a=p[0]+2*d*(U()-.5)*1.5,b=p[1]+2*d*(U()-.5)*1.5,c=p[2]+2*d*(U()-.5)*1.5;double S1=ACT(a,b,c);tot++;if(S1<=S0||U()<exp(S0-S1)){p[0]=a;p[1]=b;p[2]=c;S0=S1;acc++;}}
   }}
  // whole-line moves: shift all times of one room, helps slow parts
  for(int i=0;i<V;i++){double g[3],w=0.5;for(int c=0;c<3;c++)g[c]=w*(U()-.5);double dS=0;
    for(int t=0;t<nt;t++){double*X=x+3*V*t,*p=X+3*i;double a[3]={p[0]+g[0],p[1]+g[1],p[2]+g[2]};double r0=p[0]*p[0]+p[1]*p[1]+p[2]*p[2],r1=a[0]*a[0]+a[1]*a[1]+a[2]*a[2];
     for(int c=0;c<nn[i];c++){double*q=X+3*nb[4*i+c];double q2=q[0]*q[0]+q[1]*q[1]+q[2]*q[2],d0=p[0]*q[0]+p[1]*q[1]+p[2]*q[2],d1=a[0]*q[0]+a[1]*q[1]+a[2]*q[2];dS+=e*((r1-r0)*q2-d1*d1+d0*d0);}
     dS+=e*h*((r1-R2)*(r1-R2)-(r0-R2)*(r0-R2));}
    if(dS<=0||U()<exp(-dS))for(int t=0;t<nt;t++)for(int c=0;c<3;c++)x[3*(V*t+i)+c]+=g[c];}
  if(it<0||it%4)continue; int b=it/per; double w=1;
  int dirs=(Lx>1)+(Ly>1);
  for(int t=0;t<nt;t++){double*o=ob+18*t;memset(o,0,18*8);
   for(int i=0;i<V;i++){double*p=x+3*(V*t+i);double r=p[0]*p[0]+p[1]*p[1]+p[2]*p[2];double q[5]={sqrt(2)*p[0]*p[1],sqrt(2)*p[0]*p[2],sqrt(2)*p[1]*p[2],(p[0]*p[0]-p[1]*p[1])/sqrt(2),(2*p[2]*p[2]-p[0]*p[0]-p[1]*p[1])/sqrt(6)};
    double ph=Lx>1?2*M_PI*(i/Ly)/Lx:2*M_PI*(i%Ly)/Ly,C=cos(ph),Sg=sin(ph);
    for(int k=0;k<5;k++){o[k]+=q[k];o[6+k]+=q[k]*C;o[11+k]+=q[k]*Sg;} o[5]+=r;}}
  double*O=out+b*4*nt;
  for(int t=0;t<nt;t++)for(int u=0;u<nt;u++){double*o=ob+18*t,*q=ob+18*((t+u)%nt);double a=0,k2=0;for(int k=0;k<5;k++)a+=o[k]*q[k];for(int k=6;k<16;k++)k2+=o[k]*q[k];O[1*nt+u]+=a/V/nt;O[2*nt+u]+=k2/V/nt;O[3*nt+u]+=o[5]*q[5]/V/nt;}
  for(int i=0;i<V;i+=(OPEN?V:(V>16?V/16:1)))for(int t=0;t<nt;t++)for(int u=0;u<nt;u++){double*p=x+3*(V*t+i),*q=x+3*(V*((t+u)%nt)+i);O[u]+=(p[0]*q[0]+p[1]*q[1]+p[2]*q[2])/nt;}
  double m=0;for(int t=0;t<nt;t++)m+=ob[18*t+5]/V/nt; double qq[5]={0};for(int t=0;t<nt;t++)for(int k=0;k<5;k++)qq[k]+=ob[18*t+k]/V/nt; sc[3*b]+=m;double z=0;for(int k=0;k<5;k++)z+=qq[k]*qq[k];sc[3*b+1]+=z;sc[3*b+2]+=1;
 }
 free(x);free(nb);free(nn);free(ob); return (int)(1000*acc/tot);}
