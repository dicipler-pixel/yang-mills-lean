// SCRIPT: c2_doors.c
// rooms x_i (3 directions) on row / sheet / solid: H = sum p^2 + sum_links [ |x_i cross R x_j|^2 + c |x_i - R x_j|^2 ] + kappa E^2 per door + lam sum_faces (3 - tr R_face)
// door mode 0: R = 1. mode 1: turning doors, kinetic kappa, face price lam. usage: d L c mode kappa lam beta nt sweeps seed
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
static uint64_t s[2];static inline uint64_t nx(){uint64_t a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static inline double U(){return ((nx()>>11)+0.5)/9007199254740992.0;}
static inline double G(){double r=sqrt(-2*log(U()));return r*cos(6.283185307179586*U());}
static void inv(const double*A,double*B){double a=A[0],b=A[1],c=A[2],d=A[4],e=A[5],f=A[8];double D=a*(d*f-e*e)-b*(b*f-c*e)+c*(b*e-c*d);
B[0]=(d*f-e*e)/D;B[1]=B[3]=(c*e-b*f)/D;B[2]=B[6]=(b*e-c*d)/D;B[4]=(a*f-c*c)/D;B[5]=B[7]=(b*c-a*e)/D;B[8]=(a*d-b*b)/D;}
static inline void mm(const double*A,const double*B,double*C){for(int i=0;i<3;i++)for(int j=0;j<3;j++)C[3*i+j]=A[3*i]*B[j]+A[3*i+1]*B[3+j]+A[3*i+2]*B[6+j];}
static inline void mmt(const double*A,const double*B,double*C){for(int i=0;i<3;i++)for(int j=0;j<3;j++)C[3*i+j]=A[3*i]*B[3*j]+A[3*i+1]*B[3*j+1]+A[3*i+2]*B[3*j+2];}
static inline void mtm(const double*A,const double*B,double*C){for(int i=0;i<3;i++)for(int j=0;j<3;j++)C[3*i+j]=A[i]*B[j]+A[3+i]*B[3+j]+A[6+i]*B[6+j];}
static void rot(double w,double*R){double a=w*G(),b=w*G(),c=w*G(),n=sqrt(1+a*a+b*b+c*c),q=1/n;a/=n;b/=n;c/=n;
R[0]=1-2*(b*b+c*c);R[1]=2*(a*b-q*c);R[2]=2*(a*c+q*b);R[3]=2*(a*b+q*c);R[4]=1-2*(a*a+c*c);R[5]=2*(b*c-q*a);R[6]=2*(a*c-q*b);R[7]=2*(b*c+q*a);R[8]=1-2*(a*a+b*b);}
#define NB 20
int main(int n,char**v){int d=atoi(v[1]),L=atoi(v[2]);double c=atof(v[3]);int mode=atoi(v[4]);double kap=atof(v[5]),lam=atof(v[6]),beta=atof(v[7]);int T=atoi(v[8]);long NS=atol(v[9]);s[0]=atol(v[10])*7919+1;s[1]=88172645463325252ULL;for(int i=0;i<50;i++)nx();
int V=1;for(int i=0;i<d;i++)V*=L;double e=beta/T,k=1/(2*e);int (*up)[3]=malloc(12*V),(*dn)[3]=malloc(12*V);for(int i=0,m;i<V;i++){m=1;for(int a=0;a<d;a++){int X=i/m%L;up[i][a]=i+((X+1)%L-X)*m;dn[i][a]=i+((X+L-1)%L-X)*m;m*=L;}}
double*x=malloc(24L*V*T),*R=malloc(72L*V*d*T);for(int i=0;i<V;i++)for(int t=0;t<T;t++)for(int a=0;a<3;a++)x[(i*T+t)*3+a]=.5*G();
for(long i=0;i<(long)V*d*T;i++)for(int a=0;a<9;a++)R[9*i+a]=(a%4==0);
#define RR(i,a,t) (R+9L*(((long)(i)*d+(a))*T+(t)))
double*P=malloc(72*T),*h=malloc(24*T);int TM=T/3;double *C[5];for(int o=0;o<5;o++)C[o]=calloc(NB*TM,8);double m1[NB]={0},m2[NB]={0},s0[NB]={0},s1[NB]={0},r4[NB]={0},fc[NB]={0},ct[NB]={0};double (*M)[14]=malloc(14*8*T);double st=.3;long ac=0,tr=0;long eq=NS/5;
for(long sw=-eq;sw<NS;sw++){
 for(int i=0;i<V;i++){double*xi=x+(long)i*T*3;int t0=nx()%T;
  for(int j=1;j<T;j++){int t=(t0+j)%T;double A[9]={2*k,0,0,0,2*k,0,0,0,2*k},hh[3]={0,0,0};
   for(int a=0;a<d;a++)for(int f=0;f<2;f++){double y[3];int o=f?dn[i][a]:up[i][a];double*z=x+((long)o*T+t)*3;if(!mode){y[0]=z[0];y[1]=z[1];y[2]=z[2];}else if(!f){double*r=RR(i,a,t);for(int b=0;b<3;b++)y[b]=r[3*b]*z[0]+r[3*b+1]*z[1]+r[3*b+2]*z[2];}else{double*r=RR(o,a,t);for(int b=0;b<3;b++)y[b]=r[b]*z[0]+r[3+b]*z[1]+r[6+b]*z[2];}
    double yy=y[0]*y[0]+y[1]*y[1]+y[2]*y[2];for(int b=0;b<3;b++){hh[b]+=2*e*c*y[b];for(int g=0;g<3;g++)A[3*b+g]+=2*e*((b==g)*(yy+c)-y[b]*y[g]);}}
   if(j==1)for(int a=0;a<3;a++)hh[a]+=k*xi[t0*3+a];if(j==T-1)for(int a=0;a<3;a++)hh[a]+=k*xi[t0*3+a];
   if(j>1){double*Pp=P+9*(j-1),*hp=h+3*(j-1);for(int a=0;a<9;a++)A[a]-=k*k*Pp[a];for(int a=0;a<3;a++)hh[a]+=k*(Pp[3*a]*hp[0]+Pp[3*a+1]*hp[1]+Pp[3*a+2]*hp[2]);}
   inv(A,P+9*j);memcpy(h+3*j,hh,24);}
  double z[3]={0,0,0};for(int j=T-1;j>=1;j--){int t=(t0+j)%T;double*B=P+9*j,hh[3];for(int a=0;a<3;a++)hh[a]=h[3*j+a]+(j<T-1?k*z[a]:0);
   double l0=sqrt(B[0]),l1=B[3]/l0,l2=B[6]/l0,l3=sqrt(B[4]-l1*l1),l4=(B[7]-l2*l1)/l3,l5=sqrt(fmax(B[8]-l2*l2-l4*l4,0)),g0=G(),g1=G(),g2=G();
   double w[3]={l0*g0,l1*g0+l3*g1,l2*g0+l4*g1+l5*g2};for(int a=0;a<3;a++)z[a]=w[a]+B[3*a]*hh[0]+B[3*a+1]*hh[1]+B[3*a+2]*hh[2];memcpy(xi+3*t,z,24);}
 }
 if(mode)for(int rep=0;rep<3;rep++){for(int i=0;i<V;i++)for(int a=0;a<d;a++)for(int t=0;t<T;t++){double*r=RR(i,a,t),*p=x+((long)i*T+t)*3,*q=x+((long)up[i][a]*T+t)*3;
   double F[9],W[9],N[9];double*rn=RR(i,a,(t+1)%T),*rp=RR(i,a,(t+T-1)%T);double kk=1/(4*kap*e);for(int b=0;b<9;b++)F[b]=kk*(rn[b]+rp[b])+2*e*c*p[b/3]*q[b%3];
   if(lam>0)for(int b=0;b<d;b++)if(b!=a){double t1[9],t2[9];int ia=up[i][a],ib=up[i][b],jb=dn[i][b];mmt(RR(i,b,t),RR(ia,b,t),W);/*dummy*/ mm(RR(i,b,t),RR(ib,a,t),t1);mmt(t1,RR(ia,b,t),t2);for(int g=0;g<9;g++)F[g]+=e*lam*t2[g];
     mtm(RR(jb,b,t),RR(jb,a,t),t1);mm(t1,RR(up[jb][a],b,t),t2);for(int g=0;g<9;g++)F[g]+=e*lam*t2[g];}
   rot((nx()&7)?st:3.,W);mm(W,r,N);double dS=0,u0=0,u1=0;for(int g=0;g<9;g++){dS+=F[g]*(N[g]-r[g]);u0+=p[g/3]*r[g]*q[g%3];u1+=p[g/3]*N[g]*q[g%3];}dS+=e*(u1*u1-u0*u0);tr++;if(dS>0||U()<exp(dS)){memcpy(r,N,72);ac++;}}
   if(sw<0){double q=(double)ac/tr;st*=q>.4?1.05:.95;if(st>2)st=2;ac=tr=0;}}
 if(sw<0)continue;int b=sw*NB/NS;ct[b]++;
 for(int t=0;t<T;t++){double*m=M[t];for(int a=0;a<14;a++)m[a]=0;double w[3]={0},w2[3]={0};for(int i=0;i<V;i++){double*y=x+((long)i*T+t)*3,q=y[0]*y[0]+y[1]*y[1]+y[2]*y[2];double cs=cos(2*M_PI*(i%L)/L),sn=sin(2*M_PI*(i%L)/L);for(int a=0;a<3;a++){m[a]+=y[a];m[3+a]+=y[a]*y[a]-q/3;m[6+a]+=M_SQRT2*y[a]*y[(a+1)%3];w[a]+=cs*y[a];w2[a]+=sn*y[a];}m[9]+=q;r4[b]+=q*q/V/T;
   if(mode)for(int a=0;a<d;a++){double*r=RR(i,a,t),*z=x+((long)up[i][a]*T+t)*3;for(int g=0;g<9;g++)m[10]+=y[g/3]*r[g]*z[g%3];}else for(int a=0;a<d;a++){double*z=x+((long)up[i][a]*T+t)*3;m[10]+=y[0]*z[0]+y[1]*z[1]+y[2]*z[2];}}
  m1[b]+=m[9]/V/T;m2[b]+=m[10]/V/T;for(int a=0;a<3;a++){s0[b]+=m[a]*m[a]/V/T;s1[b]+=(w[a]*w[a]+w2[a]*w2[a])/V/T;}}
 for(int D=0;D<TM;D++)for(int t=0;t<T;t++){double*p=M[t],*q=M[(t+D)%T];for(int a=0;a<3;a++)C[0][b*TM+D]+=p[a]*q[a]/V/T;for(int a=3;a<9;a++)C[1][b*TM+D]+=p[a]*q[a]/V/T;C[2][b*TM+D]+=p[9]*q[9]/V/T;C[3][b*TM+D]+=p[10]*q[10]/V/T;}
}
#define SUM(a) ({double q=0,w=0;for(int b=0;b<NB;b++)if(b!=o){q+=(a);w+=ct[b];}q/w;})
#define JK(name,expr) {double tot=0,j[NB];for(int o=-1;o<NB;o++){double val;{expr}if(o<0)tot=val;else j[o]=val;}double er=0;for(int o=0;o<NB;o++)er+=(j[o]-tot)*(j[o]-tot);printf(" %s %.4f(%.4f)",name,tot,sqrt(er*(NB-1.)/NB));}
printf("d%d L%d c%g mode%d kap%g lam%g beta%g e%.3f acc%.2f:",d,L,c,mode,kap,lam,beta,e,tr?(double)ac/tr:0);JK("x2",val=SUM(m1[b]);)JK("bond",val=SUM(m2[b]);)JK("S(0)",val=SUM(s0[b]);)JK("S(1)",val=SUM(s1[b]);)printf("\n");
double tm[6]={.1,.2,.3,.5,.7,1};for(int q=0;q<6;q++){int D=tm[q]/e+.5,D2=D+(int)(.2/e+.5);if(D2>=TM)break;double dt=(D2-D)*e;printf("  t=%.2f",tm[q]);
if(!mode){JK("lean",val=log(SUM(C[0][b*TM+D])/SUM(C[0][b*TM+D2]))/dt;)JK("turn",val=log(SUM(C[1][b*TM+D])/SUM(C[1][b*TM+D2]))/dt;)}
JK("size",double m=SUM(m1[b]);val=log((SUM(C[2][b*TM+D])-V*m*m)/(SUM(C[2][b*TM+D2])-V*m*m))/dt;)JK("bond",double m=SUM(m2[b]);val=log((SUM(C[3][b*TM+D])-V*m*m)/(SUM(C[3][b*TM+D2])-V*m*m))/dt;)printf("\n");}
}
