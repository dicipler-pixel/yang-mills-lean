// SCRIPT: b6_corner.c (b5_paths.c, one-room reading taken at the corner room only)
// imaginary-time paths for H = sum p^2 + sum_bonds |x_i cross x_j|^2, 3 directions. Given its neighbours a room's whole path is Gaussian: drawn exactly, no rejection.
// usage: Lx Ly open(1/0) beta nt sweeps seed   (Ly=1: row)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
static uint64_t s[2];static inline uint64_t nx(){uint64_t a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static inline double U(){return ((nx()>>11)+0.5)/9007199254740992.0;}
static inline double G(){static int h=0;static double g;if(h){h=0;return g;}double r=sqrt(-2*log(U())),t=6.283185307179586*U();h=1;g=r*sin(t);return r*cos(t);}
static int inv(const double*A,double*B){double a=A[0],b=A[1],c=A[2],d=A[4],e=A[5],f=A[8];double D=a*(d*f-e*e)-b*(b*f-c*e)+c*(b*e-c*d);
B[0]=(d*f-e*e)/D;B[1]=B[3]=(c*e-b*f)/D;B[2]=B[6]=(b*e-c*d)/D;B[4]=(a*f-c*c)/D;B[5]=B[7]=(b*c-a*e)/D;B[8]=(a*d-b*b)/D;return 0;}
int main(int n,char**v){int Lx=atoi(v[1]),Ly=atoi(v[2]),op=atoi(v[3]);double beta=atof(v[4]);int T=atoi(v[5]);long NS=atol(v[6]);s[0]=atol(v[7])*7919+1;s[1]=88172645463325252ULL;for(int i=0;i<50;i++)nx();
int V=Lx*Ly;double e=beta/T;double*x=malloc(sizeof(double)*V*T*3);for(int i=0;i<V*T*3;i++)x[i]=0;for(int i=0;i<V;i++){double g[3]={G(),G(),G()};for(int t=0;t<T;t++)for(int a=0;a<3;a++)x[(i*T+t)*3+a]=.6*g[a];}
int nb[V][4],nn[V];for(int i=0;i<V;i++){nn[i]=0;int X=i%Lx,Y=i/Lx;for(int k=0;k<4;k++){int a=X+(k==0)-(k==1),b=Y+(k==2)-(k==3);if(op){if(a<0||a>=Lx||b<0||b>=Ly)continue;}else{a=(a+Lx)%Lx;b=(b+Ly)%Ly;if(a+Lx*b==i)continue;}nb[i][nn[i]++]=a+Lx*b;}}
int TM=(int)(2.3/e)+1;if(TM>T/2+1)TM=T/2+1;int NB=20;double*c2=calloc(NB*TM,8),*c0=calloc(NB*TM,8),*cx=calloc(NB*TM,8),*sg=calloc(NB*TM,8),*cs=calloc(NB*TM,8);double m0[NB],r2[NB],q0[NB],q1[NB],qs[NB],cnt[NB];memset(m0,0,sizeof m0);memset(r2,0,sizeof r2);memset(q0,0,sizeof q0);memset(q1,0,sizeof q1);memset(qs,0,sizeof qs);memset(cnt,0,sizeof cnt);
double*K=malloc(8*9*T),*P=malloc(8*9*T),*h=malloc(8*3*T);double k=1/(2*e);double (*S)[6]=malloc(48*T),(*Z)[6]=malloc(48*T);double*R=malloc(8*T);double C=cos(2*M_PI/Lx);long eq=NS/10;
for(long sw=-eq;sw<NS;sw++){
 for(int i=0;i<V;i++){double*xi=x+i*T*3;int t0=nx()%T;
  // precision A_t = 2k I + 2e sum(|y|^2-yy^T); chain t0+1..t0+T-1 with ends fixed at x(t0)
  for(int j=1;j<T;j++){int t=(t0+j)%T;double A[9]={2*k,0,0,0,2*k,0,0,0,2*k};for(int q=0;q<nn[i];q++){double*y=x+(nb[i][q]*T+t)*3;double yy=y[0]*y[0]+y[1]*y[1]+y[2]*y[2];for(int a=0;a<3;a++)for(int b=0;b<3;b++)A[3*a+b]+=2*e*((a==b)*yy-y[a]*y[b]);}
   double hh[3]={0,0,0};if(j==1)for(int a=0;a<3;a++)hh[a]=k*xi[t0*3+a];if(j==T-1)for(int a=0;a<3;a++)hh[a]+=k*xi[t0*3+a];
   if(j>1){double*Pp=P+9*(j-1),*hp=h+3*(j-1);for(int a=0;a<9;a++)A[a]-=k*k*Pp[a];for(int a=0;a<3;a++)hh[a]+=k*(Pp[3*a]*hp[0]+Pp[3*a+1]*hp[1]+Pp[3*a+2]*hp[2]);}
   inv(A,P+9*j);memcpy(h+3*j,hh,24);}
  double z[3]={0,0,0};for(int j=T-1;j>=1;j--){int t=(t0+j)%T;double*B=P+9*j,hh[3];for(int a=0;a<3;a++)hh[a]=h[3*j+a]+(j<T-1?k*z[a]:0);
   double l0=sqrt(B[0]),l1=B[3]/l0,l2=B[6]/l0,l3=sqrt(B[4]-l1*l1),l4=(B[7]-l2*l1)/l3,l5=sqrt(fmax(B[8]-l2*l2-l4*l4,0));double g0=G(),g1=G(),g2=G();
   double w[3]={l0*g0,l1*g0+l3*g1,l2*g0+l4*g1+l5*g2};for(int a=0;a<3;a++)z[a]=w[a]+B[3*a]*hh[0]+B[3*a+1]*hh[1]+B[3*a+2]*hh[2];memcpy(xi+3*t,z,24);}
 }
 if(sw<0)continue;int b=sw*NB/NS;cnt[b]++;
 for(int t=0;t<T;t++){double c[6]={0},w[6]={0},d[6]={0},r=0;for(int i=0;i<V;i++){double*y=x+(i*T+t)*3;double q=y[0]*y[0]+y[1]*y[1]+y[2]*y[2];double f[6]={y[0]*y[0]-q/3,y[1]*y[1]-q/3,y[2]*y[2]-q/3,y[0]*y[1]*M_SQRT2,y[0]*y[2]*M_SQRT2,y[1]*y[2]*M_SQRT2};int X=i%Lx,Y=i/Lx;double p=cos(2*M_PI*X/Lx),g=((X+Y)&1)?-1:1;r+=q;for(int a=0;a<6;a++){c[a]+=f[a];w[a]+=p*f[a];d[a]+=g*f[a];}}
  R[t]=r;m0[b]+=r/V/T;for(int a=0;a<6;a++){S[t][a]=c[a];Z[t][a]=d[a];q0[b]+=c[a]*c[a]/V/T;q1[b]+=(Lx>2?2:1)*w[a]*w[a]/V/T;qs[b]+=d[a]*d[a]/V/T;}}
 for(int d=0;d<TM;d++){double a=0,z=0,o=0,g=0;for(int t=0;t<T;t++){int u=(t+d)%T;for(int q=0;q<6;q++){a+=S[t][q]*S[u][q];g+=Z[t][q]*Z[u][q];}z+=R[t]*R[u];}
  for(int i=0;i<1;i++)for(int t=0;t<T;t++){double*p=x+(i*T+t)*3,*q=x+(i*T+(t+d)%T)*3;o+=p[0]*q[0]+p[1]*q[1]+p[2]*q[2];}
  c2[b*TM+d]+=a/V/T;cs[b*TM+d]+=g/V/T;c0[b*TM+d]+=z/V/T;cx[b*TM+d]+=o/V/T;}
}
#define JK(name,expr) {double tot=0,j[NB];for(int o=-1;o<NB;o++){double N=0;(void)N;double acc_dummy=0;(void)acc_dummy;double val;{expr}if(o<0)tot=val;else j[o]=val;}double er=0;for(int o=0;o<NB;o++)er+=(j[o]-tot)*(j[o]-tot);printf(" %s %.4f(%.4f)",name,tot,sqrt(er*(NB-1.)/NB));}
#define SUM(a) ({double q=0,w=0;for(int b=0;b<NB;b++)if(b!=o){q+=(a);w+=cnt[b];}q/w;})
printf("%dx%d open%d beta%.1f e%.3f:",Lx,Ly,op,beta,e);JK("r2",val=SUM(m0[b]);)JK("S(0)",val=SUM(q0[b]);)JK("S(kmin)",val=SUM(q1[b]);)JK("S(alt)",val=SUM(qs[b]);)printf("\n");
for(double tt=0.25;tt<=2.01;tt+=0.25){int d=(int)(tt/e+.5),d2=d+(int)(0.25/e+.5);if(d2>=TM)break;double dt=(d2-d)*e;printf("  t=%.2f",tt);JK("turn",val=log(SUM(c2[b*TM+d])/SUM(c2[b*TM+d2]))/dt;)JK("alternating",val=log(SUM(cs[b*TM+d])/SUM(cs[b*TM+d2]))/dt;)JK("plain",double m=SUM(m0[b]);val=log((SUM(c0[b*TM+d])-V*m*m)/(SUM(c0[b*TM+d2])-V*m*m))/dt;)JK("one-room",val=log(SUM(cx[b*TM+d])/SUM(cx[b*TM+d2]))/dt;)printf("\n");}
}
