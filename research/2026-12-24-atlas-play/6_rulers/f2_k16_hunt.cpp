// SCRIPT: f2_k16_hunt  (hunt for surplus 3N-16D = 0 with D>=24, i.e. h = 16/3 on K16 over F2)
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
  time_t t0=time(0); double bestr=99; int bestsur=1000000; long it=0,restarts=0;
  int sz[5]={3,3,3,3,4};
  int bs[120]; bool have=false;
  while(time(0)-t0<budget){
    restarts++;
    int S[120];
    if(have && rng()%2){ memcpy(S,bs,sizeof S); int f=2+rng()%8; while(f--){int e=15+rng()%105;S[e]*=-1;} }
    else { int cl[16],n=0; int q[5]={2,3,3,4,4}; if(rng()%2){q[0]=3;q[1]=3;q[2]=3;q[3]=3;q[4]=4;} std::shuffle(q,q+5,rng);
      for(int c=0;c<5;c++)for(int t=0;t<q[c];t++)cl[n++]=c;
      for(int e=0;e<120;e++){int a=cl[ea[e]],b=cl[eb[e]]; if(a>b)std::swap(a,b); S[e]=((a==1&&b==2)||(a==1&&b==4)||(a==2&&b==3))?-1:1;}
      int x[16]; x[0]=1; for(int v=1;v<16;v++)x[v]=S[id[0][v]];  for(int e=0;e<120;e++)S[e]*=x[ea[e]]*x[eb[e]];
      int f=rng()%12; while(f--){int e=15+rng()%105;S[e]*=-1;} }
    for(int i=0;i<16;i++)for(int j=0;j<16;j++) s[i][j]= i==j?0:S[id[i][j]];
    memset(V,0,sizeof V); for(int e=0;e<120;e++)for(int g=0;g<G;g++)V[g]+=S[e]*P[e][g];
    int N=0; for(int a=0;a<16;a++)for(int b=a+1;b<16;b++)for(int c=b+1;c<16;c++) if(s[a][b]*s[b][c]*s[a][c]<0)N++;
    int tabu[120]={0}; int stall=0; double mine=1e18;
    for(int step=0;step<1500 && time(0)-t0<budget;step++,it++){
      double bv=1e18; int be=-1,bN=0,bD=0;
      for(int e=15;e<120;e++){
        int i=ea[e],j=eb[e]; int co=0; for(int c=0;c<16;c++) if(c!=i&&c!=j && s[i][j]*s[j][c]*s[i][c]<0) co++;
        int N2=N+14-2*co; int sg=2*S[e]; int16_t mx=-1000; int cnt=0;
        const int16_t*p=P[e];
        if(sg>0){ for(int g=0;g<G;g++){int16_t v=V[g]-2*p[g]; mx=v>mx?v:mx;} for(int g=0;g<G;g++) cnt+=((int16_t)(V[g]-2*p[g])==mx);}
        else    { for(int g=0;g<G;g++){int16_t v=V[g]+2*p[g]; mx=v>mx?v:mx;} for(int g=0;g<G;g++) cnt+=((int16_t)(V[g]+2*p[g])==mx);}
        int D=(120-mx)/2; int sur=3*N2-16*D;
        double val=sur + 0.9*log((double)cnt) + (D<36? 8.0*(36-D):0) + (rng()%1000)*1e-3;
        bool isbest= D>=24 && (double)N2/D < bestr-1e-9;
        if(tabu[e]>step && !isbest) continue;
        if(val<bv){bv=val;be=e;bN=N2;bD=D;}
      }
      if(be<0)break;
      {int sg=2*S[be]; for(int g=0;g<G;g++)V[g]-=sg*P[be][g]; S[be]*=-1; s[ea[be]][eb[be]]=s[eb[be]][ea[be]]=S[be]; N=bN; tabu[be]=step+8+rng()%20;}
      if(bv<mine-0.01){mine=bv;stall=0;} else stall++;
      if(bD>=24){ double r=(double)bN/bD; int sur=3*bN-16*bD;
        if(r<bestr-1e-9){bestr=r; memcpy(bs,S,sizeof S); have=true; printf("t=%ld new best N=%d D=%d N/D=%.5f surplus=%d\n",(long)(time(0)-t0),bN,bD,r,sur); fflush(stdout);
          FILE*f=fopen("../6_rulers/f2_k16_witness.txt","w"); fprintf(f,"N %d D %d\nnegative edges:",bN,bD); for(int e=0;e<120;e++) if(S[e]<0)fprintf(f," %d-%d",ea[e],eb[e]); fprintf(f,"\n"); fclose(f);
          if(sur==0){printf("EQUALITY FOUND\n"); return 0;} }
      }
      if(stall>200)break;
    }
  }
  printf("done restarts=%ld steps=%ld best=%.5f\n",restarts,it,bestr);
}
