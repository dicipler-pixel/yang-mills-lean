// SCRIPT: f2_k16_degree_classes  (every degree sequence a 16/3 link could have; degree-keeping edge swaps)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <ctime>
#include <random>
#include <algorithm>
#include <vector>
#define G 32768
static int16_t P[120][G], V[G];
int ea[120],eb[120],id[16][16],s[16][16];
int main(int argc,char**argv){
  int budget=atoi(argv[1]); std::mt19937_64 rng(atoi(argv[2]));
  int m=0; for(int i=0;i<16;i++)for(int j=i+1;j<16;j++){ea[m]=i;eb[m]=j;id[i][j]=id[j][i]=m;m++;}
  for(int g=0;g<G;g++){int x[16];x[0]=1;for(int i=1;i<16;i++)x[i]=(g>>(i-1))&1?-1:1; for(int e=0;e<120;e++)P[e][g]=x[ea[e]]*x[eb[e]];}
  // Equality h=16/3 forces: link L of point 0 even graph on 15 points, degrees 0,2,4,6, e=3j,
  // sum d^2 = 32j+4t (t = triangles of L), hence #(deg 2 or 4) = m = (j-t)/2, and D = e(L) exactly.
  struct C{int j,n6,a,b;}; std::vector<C> cl;
  for(int j=1;j<=15;j++)for(int n6=0;n6<=15;n6++)for(int a=0;a<=15-n6;a++)for(int b=0;a+b<=15-n6;b++){
    if(6*n6+2*a+4*b!=6*j) continue; int m=a+b; if(j-2*m<0)continue;
    std::vector<int>d; for(int i=0;i<n6;i++)d.push_back(6); for(int i=0;i<b;i++)d.push_back(4); for(int i=0;i<a;i++)d.push_back(2);
    bool ok=true; int n=d.size(); for(int k=1;k<=n;k++){int l=0,r=k*(k-1); for(int i=0;i<k;i++)l+=d[i]; for(int i=k;i<n;i++)r+=std::min(d[i],k); if(l>r)ok=false;} if(ok&&n>0)cl.push_back({j,n6,a,b}); }
  printf("degree classes allowed: %zu\n",cl.size()); time_t t0=time(0); std::vector<int> best(cl.size(),1<<30),bD(cl.size(),0),bt(cl.size(),0); long it=0;
  double slice=(double)budget/cl.size();
  for(size_t q=0;q<cl.size();q++){
    C c=cl[q]; int e3=3*c.j, m=c.a+c.b, target=c.j-2*m; std::vector<int>d; for(int i=0;i<c.n6;i++)d.push_back(6); for(int i=0;i<c.b;i++)d.push_back(4); for(int i=0;i<c.a;i++)d.push_back(2); d.resize(15,0);
    clock_t s0=clock();
    while((clock()-s0)/(double)CLOCKS_PER_SEC<slice && best[q]>0){
      // Havel-Hakimi start
      int A[16][16]={{0}}; {std::vector<std::pair<int,int>>r; for(int i=0;i<15;i++)r.push_back({d[i],i+1});
        for(;;){std::shuffle(r.begin(),r.end(),rng); std::stable_sort(r.begin(),r.end(),[](auto&x,auto&y){return x.first>y.first;}); if(r[0].first==0)break; int k=r[0].first; r[0].first=0; for(int i=1;i<=k;i++){r[i].first--; A[r[0].second][r[i].second]=A[r[i].second][r[0].second]=1;}}}
      auto doswap=[&](int*w)->bool{ for(int tries=0;tries<200;tries++){int a=1+rng()%15,b=1+rng()%15,cc=1+rng()%15,dd=1+rng()%15; if(a==b||cc==dd||a==cc||a==dd||b==cc||b==dd)continue; if(!A[a][b]||!A[cc][dd]||A[a][cc]||A[b][dd])continue; w[0]=a;w[1]=b;w[2]=cc;w[3]=dd;return true;} return false;};
      auto apply=[&](int*w){int a=w[0],b=w[1],cc=w[2],dd=w[3]; A[a][b]=A[b][a]=0;A[cc][dd]=A[dd][cc]=0;A[a][cc]=A[cc][a]=1;A[b][dd]=A[dd][b]=1;};
      for(int k=0;k<200;k++){int w[4]; if(!doswap(w))break; apply(w);}
      int S[120]; for(int e=0;e<120;e++)S[e]=A[ea[e]][eb[e]]?-1:1; memset(V,0,sizeof V); for(int e=0;e<120;e++)for(int g=0;g<G;g++)V[g]+=S[e]*P[e][g];
      auto tri=[&](){int t=0; for(int a=1;a<16;a++)for(int b=a+1;b<16;b++)if(A[a][b])for(int cc=b+1;cc<16;cc++)t+=A[a][cc]&&A[b][cc]; return t;};
      auto evalV=[&](int&D,int&cnt){int16_t mx=-1000; for(int g=0;g<G;g++)mx=V[g]>mx?V[g]:mx; cnt=0; for(int g=0;g<G;g++)cnt+=V[g]==mx; D=(120-mx)/2;};
      auto flip=[&](int u,int v){int e=id[u][v]; int sg=2*S[e]; for(int g=0;g<G;g++)V[g]-=sg*P[e][g]; S[e]*=-1;};
      int D,cnt; evalV(D,cnt); int t=tri(); double E=2.0*std::abs(t-target)+4.0*(e3-D)+0.5*log((double)cnt); double T=4.0;
      for(int step=0;step<1500;step++,it++){
        int w[4]; if(!doswap(w))break; apply(w); flip(w[0],w[1]);flip(w[2],w[3]);flip(w[0],w[2]);flip(w[1],w[3]);
        int D2,c2; evalV(D2,c2); int t2=tri(); double E2=2.0*std::abs(t2-target)+4.0*(e3-D2)+0.5*log((double)c2);
        int hard=std::abs(t2-target)+(e3-D2);
        if(hard<best[q]){best[q]=hard;bD[q]=D2;bt[q]=t2; if(hard==0){printf("EQUALITY FOUND j=%d edges:",c.j); for(int e=0;e<120;e++)if(S[e]<0)printf(" %d-%d",ea[e],eb[e]); printf("\n"); return 0;}}
        if(E2<=E || (rng()%1000000)/1e6<exp((E-E2)/T)){E=E2;} else {flip(w[0],w[1]);flip(w[2],w[3]);flip(w[0],w[2]);flip(w[1],w[3]); A[w[0]][w[2]]=A[w[2]][w[0]]=0;A[w[1]][w[3]]=A[w[3]][w[1]]=0;A[w[0]][w[1]]=A[w[1]][w[0]]=1;A[w[2]][w[3]]=A[w[3]][w[2]]=1;}
        T*=0.996; if(T<0.3)T=0.3;
      }
    }
    printf("j=%2d deg6=%2d deg4=%d deg2=%d  want D=%d t=%d : closest miss %d (D=%d t=%d)\n",c.j,c.n6,c.b,c.a,e3,target,best[q],bD[q],bt[q]); fflush(stdout);
  }
  printf("steps %ld\n",it);
}
