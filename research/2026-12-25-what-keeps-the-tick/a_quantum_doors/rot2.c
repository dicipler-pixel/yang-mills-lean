// SCRIPT: rot2.c  rotor rooms (unit 3-arrows) on A x B x L x T, doors = half turns (sign triples), time plain.
// weight exp(beta sum n.R m).  Time step transfer matrix; ticks read from correlators in time.
// channel q: signed area (triple products) of the short faces, summed over a slice.
// axis Wolff clusters + heat bath + overrelaxation. args: A B L T beta doorA doorB doorL sweeps seed
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef unsigned long long u64; static u64 s[2];
static inline u64 nx(){u64 a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static inline double U(){return (nx()>>11)*1.1102230246251565e-16;}
static const int DT[4][3]={{1,1,1},{-1,-1,1},{1,-1,-1},{-1,1,-1}}; // 1 z x y
int id(char c){return c=='1'?0:c=='z'?1:c=='x'?2:3;}
int A,B,L,T,V;double be;float(*n)[3];int(*nb)[8];signed char(*dr)[8];int deg;int len[4];
int main(int c,char**v){A=atoi(v[1]);B=atoi(v[2]);L=atoi(v[3]);T=atoi(v[4]);be=atof(v[5]);int D[4]={id(v[6][0]),id(v[7][0]),id(v[8][0]),0};
 int sw=atoi(v[9]);s[0]=atoi(v[10])*7919ULL+1;s[1]=88172645463325252ULL;for(int i=0;i<50;i++)nx();
 len[0]=A;len[1]=B;len[2]=L;len[3]=T;V=A*B*L*T;n=malloc(V*12);nb=malloc(V*32);dr=malloc(V*8);
 int st[4]={1,A,A*B,A*B*L};
 deg=0;for(int m=0;m<4;m++)if(len[m]>1){for(int i=0;i<V;i++){int x=(i/st[m])%len[m];
   int f=x==len[m]-1,g=x==0;nb[i][deg]=i+(f?-(len[m]-1):1)*st[m];dr[i][deg]=f?D[m]:0;
   nb[i][deg+1]=i+(g?(len[m]-1):-1)*st[m];dr[i][deg+1]=g?D[m]:0;}deg+=2;}
 for(int i=0;i<V;i++){double z=2*U()-1,p=2*M_PI*U(),q=sqrt(1-z*z);n[i][0]=q*cos(p);n[i][1]=q*sin(p);n[i][2]=z;}
 int*stk=malloc(V*4);char*in=malloc(V);
 // slice modes: component a, transverse phases allowed by doors: momentum pi/len if that door flips a. cos/sin each.
 int S=A*B*L;double*w=malloc(S*3*8*8);int nm[3];
 for(int a=0;a<3;a++){int fl[3];for(int m=0;m<3;m++)fl[m]=len[m]>1&&DT[D[m]][a]<0;nm[a]=0;
  for(int k=0;k<8;k++){int ok=1;for(int m=0;m<3;m++)if((k>>m&1)&&!fl[m])ok=0;if(!ok)continue;
   for(int i=0;i<S;i++){double f=1;for(int m=0;m<3;m++)if(fl[m]){double t=M_PI*((i/st[m])%len[m])/len[m];f*=(k>>m&1)?sin(t):cos(t);}w[(a*8+nm[a])*S+i]=f;}nm[a]++;}}
 int TM=T/2+1;static double C[4][4096];static double Cq[20][4096];memset(Cq,0,sizeof Cq);int m1=0,m2=B>1?1:2;static double Cb[4][20][4096];int nbk=20;memset(C,0,sizeof C);memset(Cb,0,sizeof Cb);
 double*M=malloc(T*8*8);double*Q=malloc(T*8);double E=0;long nmeas=0;
 int th=sw/5;
 for(int t=0;t<sw+th;t++){
  // heat bath sweep then 2 overrelax
  for(int r=0;r<3;r++)for(int i=0;i<V;i++){double h[3]={0,0,0};for(int k=0;k<deg;k++){const int*d=DT[(int)dr[i][k]];float*m=n[nb[i][k]];for(int a=0;a<3;a++)h[a]+=d[a]*m[a];}
   double H=sqrt(h[0]*h[0]+h[1]*h[1]+h[2]*h[2]);if(H<1e-9)continue;
   if(r){double p=2*(n[i][0]*h[0]+n[i][1]*h[1]+n[i][2]*h[2])/(H*H);for(int a=0;a<3;a++)n[i][a]=p*h[a]-n[i][a];}
   else{double g=be*H,u=U();double z=1+log(u+(1-u)*exp(-2*g))/g;if(z<-1)z=-1;double q=sqrt(fmax(0,1-z*z)),p=2*M_PI*U();
    double e[3]={h[0]/H,h[1]/H,h[2]/H},t1[3],t2[3];int j=fabs(e[0])<.7?0:1;double x[3]={0,0,0};x[j]=1;
    t1[0]=e[1]*x[2]-e[2]*x[1];t1[1]=e[2]*x[0]-e[0]*x[2];t1[2]=e[0]*x[1]-e[1]*x[0];double l=sqrt(t1[0]*t1[0]+t1[1]*t1[1]+t1[2]*t1[2]);for(int a=0;a<3;a++)t1[a]/=l;
    t2[0]=e[1]*t1[2]-e[2]*t1[1];t2[1]=e[2]*t1[0]-e[0]*t1[2];t2[2]=e[0]*t1[1]-e[1]*t1[0];
    double nn=0;for(int a=0;a<3;a++){n[i][a]=z*e[a]+q*(cos(p)*t1[a]+sin(p)*t2[a]);nn+=n[i][a]*n[i][a];}nn=1/sqrt(nn);for(int a=0;a<3;a++)n[i][a]*=nn;}}
  // clusters on each axis (doors keep every axis up to sign): several single clusters
  for(int a=0;a<3;a++)for(int rep=0;rep<4;rep++){memset(in,0,V);int p=0,i0=nx()%V;stk[p++]=i0;in[i0]=1;
   while(p){int i=stk[--p];for(int k=0;k<deg;k++){int j=nb[i][k];if(in[j])continue;double e=2*be*DT[(int)dr[i][k]][a]*n[i][a]*n[j][a];if(e>0&&U()<1-exp(-e)){in[j]=1;stk[p++]=j;}}}
   for(int i=0;i<V;i++)if(in[i])n[i][a]=-n[i][a];}
  if(t<th)continue;
  int bk=(long)(t-th)*nbk/sw;nmeas++;
  for(int x=0;x<T;x++){double q=0;for(int i=x*S;i<(x+1)*S;i++){int d1=2*m1,d2=(A>1?2:0)+(m2==2&&B>1?2:0);if(A<2)break;
     int j=nb[i][d1],k=nb[i][d2];const int*D1=DT[(int)dr[i][d1]],*D2=DT[(int)dr[i][d2]];int l=nb[j][d2];const int*D3=DT[(int)dr[j][d2]];
     double u[3],v[3],w3[3];for(int a=0;a<3;a++){u[a]=D1[a]*n[j][a];v[a]=D2[a]*n[k][a];w3[a]=D1[a]*D3[a]*n[l][a];}
     #define TR(p,q,r) (p[0]*(q[1]*r[2]-q[2]*r[1])+p[1]*(q[2]*r[0]-q[0]*r[2])+p[2]*(q[0]*r[1]-q[1]*r[0]))
     double n0[3]={n[i][0],n[i][1],n[i][2]};q+=TR(n0,u,w3)+TR(n0,w3,v);}M[x]=q/S;}
  for(int d=0;d<TM;d++){double q=0;for(int x=0;x<T;x++)q+=M[x]*M[(x+d)%T];Cq[bk][d]+=q/T;}
  for(int a=0;a<3;a++)for(int k=0;k<nm[a];k++){double*W=w+(a*8+k)*S;for(int x=0;x<T;x++){double q=0;float(*nn)[3]=n+x*S;for(int i=0;i<S;i++)q+=W[i]*nn[i][a];M[x]=q;}
   for(int d=0;d<TM;d++){double q=0;for(int x=0;x<T;x++)q+=M[x]*M[(x+d)%T];Cb[a][bk][d]+=q/T/S/S;}}
 }
 double per=(double)sw/nbk;
 for(int a=0;a<3;a++){printf("C%c",'x'+a);for(int b=0;b<nbk;b++){printf(" |");for(int d=0;d<TM;d++)printf(" %.8g",Cb[a][b][d]/per);}printf("\n");}
 printf("Cq");for(int b=0;b<nbk;b++){printf(" |");for(int d=0;d<TM;d++)printf(" %.8g",Cq[b][d]/per);}printf("\n");
}
