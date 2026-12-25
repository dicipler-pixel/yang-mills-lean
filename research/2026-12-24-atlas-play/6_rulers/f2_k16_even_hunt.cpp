// SCRIPT: f2_k16_even_hunt  (only links with all degrees even: forced if h=16/3; moves = triangle toggles)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <ctime>
#include <random>
#include <algorithm>
#define G 32768
static int16_t P[120][G], V[G];
int ea[120],eb[120],id[16][16],s[16][16];
int main(int argc,char**argv){
  int budget=atoi(argv[1]); std::mt19937_64 rng(atoi(argv[2]));
  int m=0; for(int i=0;i<16;i++)for(int j=i+1;j<16;j++){ea[m]=i;eb[m]=j;id[i][j]=id[j][i]=m;m++;}
  for(int g=0;g<G;g++){int x[16];x[0]=1;for(int i=1;i<16;i++)x[i]=(g>>(i-1))&1?-1:1; for(int e=0;e<120;e++)P[e][g]=x[ea[e]]*x[eb[e]];}
  time_t t0=time(0); double bestr=99; long it=0,restarts=0; int bestE=1<<30;
  int bs[120]; bool have=false; int T[455][3],nt=0; for(int a=1;a<16;a++)for(int b=a+1;b<16;b++)for(int c=b+1;c<16;c++){T[nt][0]=id[a][b];T[nt][1]=id[b][c];T[nt][2]=id[a][c];nt++;}
  while(time(0)-t0<budget){
    restarts++; int S[120];
    if(have && rng()%2){memcpy(S,bs,sizeof S); int f=1+rng()%5; while(f--){int t=rng()%nt; for(int q=0;q<3;q++)S[T[t][q]]*=-1;}}
    else {for(int e=0;e<120;e++)S[e]=1; int f=20+rng()%60; while(f--){int t=rng()%nt; for(int q=0;q<3;q++)S[T[t][q]]*=-1;}}
    for(int i=0;i<16;i++)for(int j=0;j<16;j++) s[i][j]= i==j?0:S[id[i][j]];
    memset(V,0,sizeof V); for(int e=0;e<120;e++)for(int g=0;g<G;g++)V[g]+=S[e]*P[e][g];
    static int16_t W[G]; int tabu[455]={0}; int stall=0; double mine=1e18;
    auto stats=[&](int&N,int&over,int&spread){ N=0;over=0; int Cx[16]={0}; for(int a=0;a<16;a++)for(int b=a+1;b<16;b++){int co=0; for(int c=0;c<16;c++) if(c!=a&&c!=b&&s[a][b]*s[b][c]*s[a][c]<0)co++; N+=co; Cx[a]+=co; Cx[b]+=co; if(co>6)over+=co-6;} N/=3; int mx=0; for(int a=0;a<16;a++){Cx[a]/=2; if(Cx[a]>mx)mx=Cx[a];} spread=mx;};
    for(int step=0;step<600 && time(0)-t0<budget;step++,it++){
      double bv=1e18; int bt=-1,bN=0,bD=0,bov=0;
      for(int m2=0;m2<200;m2++){
        int t=rng()%nt; int a=T[t][0],b=T[t][1],c=T[t][2]; int sa=2*S[a],sb=2*S[b],sc=2*S[c]; int16_t mx=-1000; int cnt=0;
        for(int g=0;g<G;g++){int16_t v=V[g]-sa*P[a][g]-sb*P[b][g]-sc*P[c][g]; W[g]=v; mx=v>mx?v:mx;}
        int D=(120-mx)/2; if(D<30) continue; for(int g=0;g<G;g++)cnt+=W[g]==mx;
        for(int q=0;q<3;q++){int e=T[t][q]; S[e]*=-1; s[ea[e]][eb[e]]=s[eb[e]][ea[e]]=S[e];}
        int N,over,sp; stats(N,over,sp);
        for(int q=0;q<3;q++){int e=T[t][q]; S[e]*=-1; s[ea[e]][eb[e]]=s[eb[e]][ea[e]]=S[e];}
        int sur=3*N-16*D;
        double val=sur + 1.5*over + 0.9*log((double)cnt) + (rng()%1000)*1e-3;
        if(tabu[t]>step && !(sur<bestE)) continue;
        if(val<bv){bv=val;bt=t;bN=N;bD=D;bov=over;}
      }
      if(bt<0)continue;
      for(int q=0;q<3;q++){int e=T[bt][q]; int sg=2*S[e]; for(int g=0;g<G;g++)V[g]-=sg*P[e][g]; S[e]*=-1; s[ea[e]][eb[e]]=s[eb[e]][ea[e]]=S[e];}
      tabu[bt]=step+10+rng()%25;
      if(bv<mine-0.01){mine=bv;stall=0;} else stall++;
      int sur=3*bN-16*bD;
      if(sur<bestE || (sur==bestE && (double)bN/bD<bestr-1e-9)){bestE=sur;bestr=(double)bN/bD; memcpy(bs,S,sizeof S); have=true; printf("t=%ld N=%d D=%d N/D=%.5f surplus=%d codeg-over-6=%d\n",(long)(time(0)-t0),bN,bD,(double)bN/bD,sur,bov); fflush(stdout);
          FILE*f=fopen("../6_rulers/f2_k16_even_witness.txt","w"); fprintf(f,"N %d D %d\nnegative edges:",bN,bD); for(int e=0;e<120;e++) if(S[e]<0)fprintf(f," %d-%d",ea[e],eb[e]); fprintf(f,"\n"); fclose(f);
          if(sur==0){printf("EQUALITY FOUND\n"); return 0;}}
      if(stall>120)break;
    }
  }
  printf("done restarts=%ld steps=%ld best surplus=%d N/D=%.5f\n",restarts,it,bestE,bestr);
}
