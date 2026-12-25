// swings on rooms with: cross cost to listed neighbours, plain join c|x-y|^2 to listed neighbours, triple product t x.(y x z). World lines, Metropolis + shifts.
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
static uint64_t s[2]; static inline uint64_t nx(void){uint64_t a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static inline double U(void){return (nx()>>11)*(1.0/9007199254740992.0);}
// xn: V x 6 cross nbrs (-1 end), jn: V x 6 join nbrs, tr: V x 6 (pairs) oriented; meas rooms 0..Vm-1
int run(int V,int Vm,const int*xn,const int*jn,const int*tr,int nt,double e,double c,double t3,int therm,int nblk,int per,int seed,double*out,double*sc){
 double*x=calloc(3*V*nt,8),*o=malloc(8*nt*10); s[0]=seed*7919+1;s[1]=seed*104729+3;for(int i=0;i<50;i++)nx();
 for(int i=0;i<3*V*nt;i++)x[i]=.6*(U()-.5); double d=1.3*sqrt(e); memset(out,0,8*nblk*3*nt);memset(sc,0,8*nblk*2);
 for(int it=-therm;it<nblk*per;it++){
  for(int t=0;t<nt;t++){double*X=x+3*V*t,*Up=x+3*V*((t+1)%nt),*Dn=x+3*V*((t+nt-1)%nt);
   for(int i=0;i<V;i++){double*p=X+3*i,M[6]={0},h[3]={0},r=0;int nj=0;
    for(int k=0;k<6&&xn[6*i+k]>=0;k++){double*q=X+3*xn[6*i+k];M[0]+=q[0]*q[0];M[1]+=q[1]*q[1];M[2]+=q[2]*q[2];M[3]+=q[0]*q[1];M[4]+=q[0]*q[2];M[5]+=q[1]*q[2];}
    r=M[0]+M[1]+M[2]; for(int k=0;k<6&&jn[6*i+k]>=0;k++){double*q=X+3*jn[6*i+k];nj++;for(int a=0;a<3;a++)h[a]-=2*c*q[a];}
    if(t3!=0)for(int k=0;k<6;k+=2)if(tr[6*i+k]>=0){double*y=X+3*tr[6*i+k],*z=X+3*tr[6*i+k+1];h[0]+=t3*(y[1]*z[2]-y[2]*z[1]);h[1]+=t3*(y[2]*z[0]-y[0]*z[2]);h[2]+=t3*(y[0]*z[1]-y[1]*z[0]);}
    double m[3];for(int a=0;a<3;a++)m[a]=(Up[3*i+a]+Dn[3*i+a])/2; r+=c*nj;
    #define ACT(a,b,g) (((a-m[0])*(a-m[0])+(b-m[1])*(b-m[1])+(g-m[2])*(g-m[2]))/(2*e)+e*((a*a+b*b+g*g)*r-(a*a*M[0]+b*b*M[1]+g*g*M[2]+2*(a*b*M[3]+a*g*M[4]+b*g*M[5]))+a*h[0]+b*h[1]+g*h[2]))
    double S=ACT(p[0],p[1],p[2]);for(int k=0;k<2;k++){double a=p[0]+2*d*(U()-.5),b=p[1]+2*d*(U()-.5),g=p[2]+2*d*(U()-.5),S1=ACT(a,b,g);if(S1<=S||U()<exp(S-S1)){p[0]=a;p[1]=b;p[2]=g;S=S1;}}}}
  // common shift of a whole layer over a random stretch of time: cost from cross, triple and the two ends
  for(int rep=0;rep<6;rep++){int l=V/Vm>1?(nx()>>40)%(V/Vm):0,t0=(nx()>>40)%nt,len=1+(nx()>>40)%nt;double w=1.2/sqrt(Vm),g[3];for(int a=0;a<3;a++)g[a]=2*w*(U()-.5);double dS=0;
   double*sv=malloc(8*3*V*len);
   for(int q=0;q<len;q++){double*X=x+3*V*((t0+q)%nt);memcpy(sv+3*V*q,X,8*3*V);}
   #define SL(S,X) {for(int i=0;i<V;i++){double*p=X+3*i;for(int k=0;k<6&&xn[6*i+k]>=0;k++){double*y=X+3*xn[6*i+k];double D=p[0]*y[0]+p[1]*y[1]+p[2]*y[2];S+=.5*((p[0]*p[0]+p[1]*p[1]+p[2]*p[2])*(y[0]*y[0]+y[1]*y[1]+y[2]*y[2])-D*D);} if(t3!=0&&tr[6*i]>=0){double*y=X+3*tr[6*i],*z=X+3*tr[6*i+1];S+=t3*(p[0]*(y[1]*z[2]-y[2]*z[1])+p[1]*(y[2]*z[0]-y[0]*z[2])+p[2]*(y[0]*z[1]-y[1]*z[0]));}}}
   double A=0,B=0;for(int q=0;q<len;q++){double*X=x+3*V*((t0+q)%nt);SL(A,X)for(int i=l*Vm;i<(l+1)*Vm;i++)for(int a=0;a<3;a++)X[3*i+a]+=g[a];SL(B,X)}
   dS=e*(B-A);
   if(len<nt){double*F=x+3*V*t0,*F0=sv,*P=x+3*V*((t0+nt-1)%nt),*E=x+3*V*((t0+len-1)%nt),*E0=sv+3*V*(len-1),*N=x+3*V*((t0+len)%nt);
     for(int j=3*l*Vm;j<3*(l+1)*Vm;j++)dS+=((F[j]-P[j])*(F[j]-P[j])-(F0[j]-P[j])*(F0[j]-P[j])+(E[j]-N[j])*(E[j]-N[j])-(E0[j]-N[j])*(E0[j]-N[j]))/(4*e);}
   if(!(dS<=0||U()<exp(-dS)))for(int q=0;q<len;q++)memcpy(x+3*V*((t0+q)%nt),sv+3*V*q,8*3*V);
   free(sv);}
  if(it<0||it%4)continue;int b=it/per;double w=4./per;
  for(int t=0;t<nt;t++){double*O=o+10*t;memset(O,0,80);for(int i=0;i<Vm;i++){double*p=x+3*(V*t+i);for(int a=0;a<3;a++)O[a]+=p[a];O[3]+=sqrt(2)*p[0]*p[1];O[4]+=sqrt(2)*p[0]*p[2];O[5]+=sqrt(2)*p[1]*p[2];O[6]+=(p[0]*p[0]-p[1]*p[1])/sqrt(2);O[7]+=(2*p[2]*p[2]-p[0]*p[0]-p[1]*p[1])/sqrt(6);O[8]+=p[0]*p[0]+p[1]*p[1]+p[2]*p[2];}}
  for(int t=0;t<nt;t++){sc[2*b]+=w*o[10*t+8]/Vm/nt;for(int u=0;u<nt;u++){double*p=o+10*t,*q=o+10*((t+u)%nt);double A=0,B=0;for(int a=0;a<3;a++)A+=p[a]*q[a];for(int a=3;a<8;a++)B+=p[a]*q[a];out[(b*3)*nt+u]+=w*A/Vm/nt;out[(b*3+1)*nt+u]+=w*B/Vm/nt;out[(b*3+2)*nt+u]+=w*p[8]*q[8]/Vm/nt;}}
 }
 free(x);free(o);return 0;}
