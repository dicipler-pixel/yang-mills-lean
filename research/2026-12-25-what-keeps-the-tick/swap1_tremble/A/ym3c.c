// SU(2) doors on Ls x Ls x Lt, one coupling b=4/g^2 (lattice units). heat bath + over-relaxation
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
typedef struct{double a,b,c,d;}Q; static uint64_t s[2];
static inline uint64_t nx(void){uint64_t a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static inline double U(void){return ((nx()>>11)+0.5)*(1.0/9007199254740992.0);}
static inline Q mul(Q x,Q y){Q r={x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d,x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c,x.a*y.c+x.c*y.a+x.d*y.b-x.b*y.d,x.a*y.d+x.d*y.a+x.b*y.c-x.c*y.b};return r;}
static inline Q cj(Q x){Q r={x.a,-x.b,-x.c,-x.d};return r;} static inline Q add(Q x,Q y){Q r={x.a+y.a,x.b+y.b,x.c+y.c,x.d+y.d};return r;}
static inline Q nrm(Q x){double n=1/sqrt(x.a*x.a+x.b*x.b+x.c*x.c+x.d*x.d);Q r={x.a*n,x.b*n,x.c*n,x.d*n};return r;}
static int L,T,U1=0,CON=0; void setcon(int k){CON=k;} static double *PL; static double ACCN=0,ACCD=0; double rej(void){return ACCN/ACCD;} void setu1(int k){U1=k;} 
static inline int st(int i,int m,int dir){int x=i%L,y=(i/L)%L,t=i/(L*L); if(m==0)x=(x+dir+L)%L;else if(m==1)y=(y+dir+L)%L;else t=(t+dir+T)%T;return x+L*(y+L*t);}
static double line(Q*u,int*up,int i,int m,Q q){Q r=q;int j=up[3*i+m];while(j!=i){r=mul(r,u[3*j+m]);j=up[3*j+m];}return r.a;}
static inline int lid(int i,int m){int x=i%L,y=(i/L)%L,t=i/(L*L);return m==0?y:x;}
// CON 1: slice mean of the once-round loops stays >0 in each direction. CON 2: every single loop stays >0
static int okset(Q*u,int*up,int i,int m,Q q){ if(!CON||m==2){u[3*i+m]=q;return 1;} int t=i/(L*L),k=(2*t+m)*L+lid(i,m);double p=line(u,up,i,m,q);ACCD++;
 if(CON==2){if(p<=0){ACCN++;return 0;}} else {double S=0;for(int j=0;j<L;j++)S+=PL[(2*t+m)*L+j];if(S-PL[k]+p<=0){ACCN++;return 0;}} PL[k]=p;u[3*i+m]=q;return 1;}
// ops per slice: 0..NS-1 flux dir x at NS smears, then dir y; then even: small loops, 2x2 loops, P^2 sums
int run(int L_,int T_,double b,int therm,int nblk,int per,int seed,int NS,int step,double al,double*out,double*vac){
 L=L_;T=T_;int V=L*L*T,A=L*L;Q*u=malloc(sizeof(Q)*3*V),*v=malloc(sizeof(Q)*3*V),*w=malloc(sizeof(Q)*3*V);int*up=malloc(sizeof(int)*3*V),*dn=malloc(sizeof(int)*3*V);
 s[0]=seed*7919+1;s[1]=seed*104729+3;for(int i=0;i<50;i++)nx();for(int i=0;i<V;i++)for(int m=0;m<3;m++){up[3*i+m]=st(i,m,1);dn[3*i+m]=st(i,m,-1);}
 for(int i=0;i<3*V;i++){Q q={1,.2*(U()-.5),U1?0:.2*(U()-.5),U1?0:.2*(U()-.5)};u[i]=nrm(q);}
 PL=malloc(8*2*T*L);for(int t=0;t<T;t++)for(int m=0;m<2;m++)for(int j=0;j<L;j++){int i=(m==0?L*j:j)+L*L*t;PL[(2*t+m)*L+j]=line(u,up,i,m,u[3*i+m]);} int NO=2*NS+3*NS; double*o=malloc(sizeof(double)*T*NO); memset(out,0,sizeof(double)*nblk*2*T*(3*NS)*(3*NS));memset(vac,0,sizeof(double)*nblk*3*NS);
 int NE=3*NS;
 for(int it=-therm;it<nblk*per;it++){
  for(int sw=0;sw<4;sw++)for(int i=0;i<V;i++)for(int m=0;m<3;m++){Q S={0,0,0,0};int im=up[3*i+m];
    for(int n=0;n<3;n++)if(n!=m){int in=up[3*i+n],dnn=dn[3*i+n];
      S=add(S,mul(mul(u[3*im+n],cj(u[3*in+m])),cj(u[3*i+n]))); S=add(S,mul(mul(cj(u[3*up[3*dnn+m]+n]),cj(u[3*dnn+m])),u[3*dnn+n]));}
    if(U1){double kk=sqrt(S.a*S.a+S.b*S.b);Q*z=u+3*i+m;if(sw){Q sh={S.a/kk,-S.b/kk,0,0};Q r=mul(mul(sh,cj(*z)),sh);*z=nrm(r);continue;}for(int h=0;h<8;h++){double ph=2.0*(U()-.5);Q g={cos(ph),sin(ph),0,0};Q n=mul(*z,g);double dl=b*(mul(n,S).a-mul(*z,S).a);if(dl>=0||U()<exp(dl))*z=nrm(n);}continue;}
    double k=sqrt(S.a*S.a+S.b*S.b+S.c*S.c+S.d*S.d);Q sh={S.a/k,S.b/k,S.c/k,S.d/k};
    if(sw){Q r=mul(mul(cj(sh),cj(u[3*i+m])),cj(sh));okset(u,up,i,m,nrm(r));continue;}
    double be=b*k,x0;for(;;){double r1=U(),r2=cos(2*M_PI*U()),r3=U();double l2=-(log(r1)+r2*r2*log(r3))/(2*be);double r=U();if(r*r<=1-l2){x0=1-2*l2;break;}}
    double rr=sqrt(1-x0*x0),z=2*U()-1,ph=2*M_PI*U(),q=sqrt(1-z*z);Q X={x0,rr*q*cos(ph),rr*q*sin(ph),rr*z};okset(u,up,i,m,nrm(mul(X,cj(sh))));}
  if(it<0)continue; int blk=it/per; memcpy(v,u,sizeof(Q)*3*V);
  for(int ns=0;ns<NS;ns++){ if(ns)for(int q=0;q<step;q++){ for(int i=0;i<V;i++)for(int m=0;m<2;m++){int n=1-m,im=up[3*i+m],in=up[3*i+n],d=dn[3*i+n];Q S=mul(mul(v[3*i+n],v[3*in+m]),cj(v[3*im+n]));S=add(S,mul(mul(cj(v[3*d+n]),v[3*d+m]),v[3*up[3*d+m]+n]));Q c=v[3*i+m];Q r={c.a+al*S.a,c.b+al*S.b,c.c+al*S.c,c.d+al*S.d};w[3*i+m]=nrm(r);} for(int i=0;i<V;i++){v[3*i]=w[3*i];v[3*i+1]=w[3*i+1];}}
   for(int t=0;t<T;t++){double px=0,py=0,p1=0,p2=0,pp=0;
    for(int j=0;j<L;j++){Q q={1,0,0,0};int i=L*(j+L*t);for(int k=0;k<L;k++){q=mul(q,v[3*i]);i=up[3*i];}px+=q.a;pp+=q.a*q.a; Q r={1,0,0,0};i=j+A*t;for(int k=0;k<L;k++){r=mul(r,v[3*i+1]);i=up[3*i+1];}py+=r.a;pp+=r.a*r.a;}
    for(int i=A*t;i<A*(t+1);i++){Q q=mul(mul(v[3*i],v[3*up[3*i]+1]),mul(cj(v[3*up[3*i+1]]),cj(v[3*i+1])));p1+=q.a;
      int x1=up[3*i],x2=up[3*x1],y1=up[3*i+1],y2=up[3*y1+1];Q a=mul(v[3*i],v[3*x1]),bb=mul(v[3*x2+1],v[3*up[3*x2+1]+1]),c=mul(v[3*y2],v[3*up[3*y2]]),dd=mul(v[3*i+1],v[3*y1+1]);p2+=mul(mul(a,bb),mul(cj(c),cj(dd))).a;}
    double*O=o+t*NO;O[ns]=px/L;O[NS+ns]=py/L;O[2*NS+ns]=p1/A;O[3*NS+ns]=CON?(px+py)/L:p2/A;O[4*NS+ns]=(px*px+py*py)/A;}}
  double*F=out+(size_t)blk*2*T*NE*NE,*E=F+T*NE*NE;
  for(int t=0;t<T;t++){for(int a=0;a<NE;a++)vac[blk*NE+a]+=o[t*NO+2*NS+a]/T;for(int d=0;d<T/2+1;d++){double*x=o+t*NO,*y=o+((t+d)%T)*NO;
    for(int a=0;a<NS;a++)for(int c=0;c<NS;c++)F[d*NE*NE+a*NE+c]+=(x[a]*y[c]+x[NS+a]*y[NS+c])/T;
    for(int a=0;a<NE;a++)for(int c=0;c<NE;c++)E[d*NE*NE+a*NE+c]+=x[2*NS+a]*y[2*NS+c]/T;}}
 }
 free(u);free(v);free(w);free(up);free(dn);free(o);return 0;}
