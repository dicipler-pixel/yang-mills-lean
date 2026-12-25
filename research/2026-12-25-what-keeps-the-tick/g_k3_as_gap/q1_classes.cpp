// SCRIPT: Q1-CLASSES. Sign patterns on the complete web of k points, up to re-signing and renaming.
// Output: per class: odd triangles N, then flips to other classes (class:count).
// The number of classes must equal 7,16,54,243,2038,33120 for k=5..10 (known count of two-graphs), else the label is not complete.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64;
static inline u64 mx(u64 x){x+=0x9e3779b97f4a7c15ULL;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);}
int k; typedef array<unsigned,12> G;
u64 label(const G&g){ u64 T=0; int m=k-1;
 for(int v=0;v<k;v++){ // isolate v
  unsigned h[12]; int id[12],c=0; for(int u=0;u<k;u++) if(u!=v) id[c++]=u;
  for(int a=0;a<m;a++){h[a]=0;for(int b=0;b<m;b++)if(a!=b){int x=id[a],y=id[b];int s=((g[x]>>y)^(g[x]>>v)^(g[y]>>v))&1; h[a]|=s<<b;}}
  u64 S=0; for(int w=0;w<m;w++){ u64 col[12],n[12]; for(int a=0;a<m;a++) col[a]=(a==w)?7:((h[w]>>a)&1)?3:5;
   for(int r=0;r<3;r++){ for(int a=0;a<m;a++){u64 s=0,t=0;for(int b=0;b<m;b++)if(b!=a){ if((h[a]>>b)&1)s+=mx(col[b]);else t+=mx(col[b]^0x55);} n[a]=mx(col[a]*3+mx(s)*5+mx(t)*7);} memcpy(col,n,sizeof n);}
   u64 q=0; for(int a=0;a<m;a++) q+=mx(col[a]); S+=mx(q);} T+=mx(S);} return T;}
int main(int c,char**v){k=atoi(v[1]); unordered_map<u64,int> id; vector<G> rep; G z; z.fill(0); id[label(z)]=0; rep.push_back(z); vector<map<int,int>> W;
 for(size_t i=0;i<rep.size();i++){ map<int,int> w; for(int a=0;a<k;a++)for(int b=a+1;b<k;b++){G g=rep[i];g[a]^=1u<<b;g[b]^=1u<<a;u64 l=label(g);auto it=id.find(l);int j;if(it==id.end()){j=rep.size();id[l]=j;rep.push_back(g);}else j=it->second;w[j]++;} W.push_back(w);}
 printf("%zu\n",rep.size()); for(size_t i=0;i<rep.size();i++){int N=0;for(int a=0;a<k;a++)for(int b=a+1;b<k;b++)for(int d=b+1;d<k;d++)N+=((rep[i][a]>>b)^(rep[i][b]>>d)^(rep[i][a]>>d))&1; printf("%d %zu",N,W[i].size());for(auto&p:W[i])printf(" %d %d",p.first,p.second);puts("");}}
