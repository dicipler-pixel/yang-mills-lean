// SCRIPT: rotn.c   rooms = unit arrows with NC parts (2 circle, 3 sphere, 4 = SU(2) matrices, doors by conjugation keep part 4)
// lattice A x B x L x T, weight exp(beta sum n.R m), doors = sign strings. Channels printed (20 blocks):
//  l<a> : part a, slowest wave allowed by doors;  s<a><k> : square of part a, wave k=0, one turn along A, one turn along B
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef unsigned long long u64; static u64 s[2];
static inline u64 nx(){u64 a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static inline double U(){return (nx()>>11)*1.1102230246251565e-16;}
#define NB 20
int main(int c,char**v){int len[4];for(int i=0;i<4;i++)len[i]=atoi(v[1+i]);double be=atof(v[5]);
 int D[4][NC];for(int m=0;m<4;m++)for(int a=0;a<NC;a++)D[m][a]=(m<3&&v[6+m][a]=='-')?-1:1;
 int sw=atoi(v[9]);s[0]=atoi(v[10])*7919ULL+1;s[1]=88172645463325252ULL;for(int i=0;i<50;i++)nx();
 int st[4]={1,len[0],len[0]*len[1],len[0]*len[1]*len[2]},S=st[3],T=len[3],V=S*T,deg=0;
 float(*n)[NC]=malloc(V*4*NC);int(*nb)[8]=malloc(V*32);signed char(*dr)[8]=malloc(V*8);int one[NC];for(int a=0;a<NC;a++)one[a]=1;
 for(int m=0;m<4;m++)if(len[m]>1){for(int i=0;i<V;i++){int x=(i/st[m])%len[m],f=x==len[m]-1,g=x==0;
   nb[i][deg]=i+(f?-(len[m]-1):1)*st[m];dr[i][deg]=f?m:3;nb[i][deg+1]=i+(g?(len[m]-1):-1)*st[m];dr[i][deg+1]=g?m:3;}deg+=2;}
 for(int i=0;i<V;i++){double q=0;for(int a=0;a<NC;a++){n[i][a]=U()-.5;q+=n[i][a]*n[i][a];}q=1/sqrt(q);for(int a=0;a<NC;a++)n[i][a]*=q;}
 int nch=0;char nm[128][8];double*W=malloc(128*S*8);int typ[128],part[128],grp[128];int ng=0;
 for(int a=0;a<NC;a++){int k0=nch;for(int k=0;k<8;k++){int ok=1;for(int m=0;m<3;m++)if((k>>m&1)&&!(len[m]>1&&D[m][a]<0))ok=0;if(!ok)continue;
   for(int i=0;i<S;i++){double f=1;for(int m=0;m<3;m++)if(len[m]>1&&D[m][a]<0){double t=M_PI*((i/st[m])%len[m])/len[m];f*=(k>>m&1)?sin(t):cos(t);}W[nch*S+i]=f/S;}
   typ[nch]=1;part[nch]=a;grp[nch]=ng;nch++;}sprintf(nm[ng++],"l%d",a+1);}
 for(int a=0;a<NC;a++)for(int k=0;k<3;k++){if(k&&(len[k-1]<2))continue;for(int q=0;q<(k?2:1);q++){
   for(int i=0;i<S;i++){double t=k?2*M_PI*((i/st[k-1])%len[k-1])/len[k-1]:0;W[nch*S+i]=(q?sin(t):cos(t))/S;}
   typ[nch]=2;part[nch]=a;grp[nch]=ng;nch++;}sprintf(nm[ng++],"s%d%d",a+1,k);}
 int TM=T/2+1;double*C=calloc((size_t)ng*NB*TM,8),*AV=calloc(nch*NB,8),*M=malloc(nch*T*8),E=0;
 int*stk=malloc(V*4);char*in=malloc(V);int th=sw/4;double step=1.2/sqrt(be*2+.3);
 for(int t=0;t<sw+th;t++){
  for(int r=0;r<3;r++)for(int i=0;i<V;i++){float h[NC];for(int a=0;a<NC;a++)h[a]=0;for(int k=0;k<deg;k++){int*d=D[(int)dr[i][k]];float*m=n[nb[i][k]];for(int a=0;a<NC;a++)h[a]+=d[a]*m[a];}
   if(r){double hh=0,nh=0;for(int a=0;a<NC;a++){hh+=h[a]*h[a];nh+=h[a]*n[i][a];}if(hh<1e-9)continue;double p=2*nh/hh;for(int a=0;a<NC;a++)n[i][a]=p*h[a]-n[i][a];}
   else for(int hit=0;hit<2;hit++){float m[NC];double q=0,d=0;for(int a=0;a<NC;a++){m[a]=n[i][a]+step*(U()-.5)*2;q+=m[a]*m[a];}q=1/sqrt(q);for(int a=0;a<NC;a++){m[a]*=q;d+=h[a]*(m[a]-n[i][a]);}
     if(d>=0||U()<exp(be*d))for(int a=0;a<NC;a++)n[i][a]=m[a];}}
  for(int a=0;a<NC;a++)for(int rep=0;rep<3;rep++){memset(in,0,V);int p=0,i0=nx()%V;stk[p++]=i0;in[i0]=1;
   while(p){int i=stk[--p];for(int k=0;k<deg;k++){int j=nb[i][k];if(in[j])continue;double e=2*be*D[(int)dr[i][k]][a]*n[i][a]*n[j][a];if(e>0&&U()<1-exp(-e)){in[j]=1;stk[p++]=j;}}}
   for(int i=0;i<V;i++)if(in[i])n[i][a]=-n[i][a];}
  if(t%50==0)for(int i=0;i<V;i++){double q=0;for(int a=0;a<NC;a++)q+=n[i][a]*n[i][a];q=1/sqrt(q);for(int a=0;a<NC;a++)n[i][a]*=q;}
  if(t<th)continue;int bk=(long)(t-th)*NB/sw;
  for(int k=0;k<nch;k++){int a=part[k];double*w=W+k*S;for(int x=0;x<T;x++){double q=0;float(*nn)[NC]=n+x*S;if(typ[k]==1)for(int i=0;i<S;i++)q+=w[i]*nn[i][a];else for(int i=0;i<S;i++)q+=w[i]*nn[i][a]*nn[i][a];M[k*T+x]=q;AV[k*NB+bk]+=q/T;}
   for(int d=0;d<TM;d++){double q=0;for(int x=0;x<T;x++)q+=M[k*T+x]*M[k*T+(x+d)%T];C[(grp[k]*NB+bk)*TM+d]+=q/T;}}
 }
 double per=(double)sw/NB;
 for(int g=0;g<ng;g++){double av2=0;for(int k=0;k<nch;k++)if(grp[k]==g&&typ[k]==2){double q=0;for(int b=0;b<NB;b++)q+=AV[k*NB+b]/per/NB;av2+=q*q;}
  printf("%s",nm[g]);for(int b=0;b<NB;b++){printf(" |");for(int d=0;d<TM;d++)printf(" %.9g",C[(g*NB+b)*TM+d]/per-av2);}printf("\n");}
}
