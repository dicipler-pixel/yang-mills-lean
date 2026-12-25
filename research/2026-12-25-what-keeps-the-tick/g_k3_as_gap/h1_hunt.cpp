// SCRIPT: H1-HUNT. Signs on 16 points: look for N/D below 102/19. args: seconds seed target
#include <bits/stdc++.h>
using namespace std; const int n=16; unsigned g[n];
int N(){int c=0;for(int a=0;a<n;a++)for(int b=a+1;b<n;b++){unsigned x=g[a]^g[b]; if((g[a]>>b)&1)x=~x; c+=__builtin_popcount((x&0xffff)&~((1u<<(b+1))-1));}return c;}
int edges(const unsigned*h){int c=0;for(int a=0;a<n;a++)c+=__builtin_popcount(h[a]);return c/2;}
int exactD(){int best=1e9; int e=edges(g); unsigned s=0; best=e; for(unsigned i=1;i<(1u<<15);i++){int v=__builtin_ctz(i); unsigned r=g[v]^s; if((s>>v)&1) r=~r; r&=0xffff&~(1u<<v); // cut edges at v
  int d=__builtin_popcount(r); e+=15-2*d; s^=1u<<v; best=min(best,e);} return best;}
int main(int c,char**v){double T=atof(v[1]);mt19937_64 R(atoi(v[2]));auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 uniform_real_distribution<double>U(0,1); double best=9; long runs=0,mv=0; map<pair<int,int>,long> hist; unsigned wit[n]={0}; {ifstream f(v[3]); int x,y; string l; vector<int> z; while(f>>x)z.push_back(x); for(size_t i=0;i+1<z.size();i+=2){wit[z[i]]|=1u<<z[i+1];wit[z[i+1]]|=1u<<z[i];}}
 while(el()<T){runs++; double p=0.1+0.3*U(R); for(int a=0;a<n;a++)g[a]=0; 
  if(0){for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)if(U(R)<p){g[a]|=1u<<b;g[b]|=1u<<a;}}
  else{ // start: pentagon heaps (4,2,4,3,3) or the known 38-edge witness, relabelled by nothing, 0 to 6 doors knocked
   if(R()%3){int H[5]={4,2,4,3,3},h[16],q=0; for(int i=0;i<5;i++)for(int z=0;z<H[i];z++)h[q++]=i; for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)if(abs(h[a]-h[b])>2){g[a]|=1u<<b;g[b]|=1u<<a;}}
   else memcpy(g,wit,sizeof g);
   int z=R()%7; while(z--){int a=R()%n,b=(a+1+R()%15)%n;g[a]^=1u<<b;g[b]^=1u<<a;}}
  // score 3N - lam*D over the exact D is dear; use D by single-point descent + pairs, exact check when promising
  auto desc=[&]{bool ch=true;while(ch){ch=false;for(int a=0;a<n;a++)if(__builtin_popcount(g[a])>7){unsigned o=g[a],nw=0xffff&~o&~(1u<<a);for(int b=0;b<n;b++)if(b!=a)g[b]^=1u<<a;g[a]=nw;ch=true;}}};
  desc(); int Nn=N(),e=edges(g); double cur=3.0*Nn-16.0*e; double t0_=3+9*U(R),t=t0_; int steps=20000;
  for(int s=0;s<steps;s++){mv++; t=t0_*pow(1.5/t0_,(double)s/steps); unsigned sv[n];memcpy(sv,g,sizeof g); int a=R()%n,b=R()%(n-1);if(b>=a)b++; g[a]^=1u<<b;g[b]^=1u<<a; if(R()%4==0){int d=R()%n; if(d!=a){g[a]^=1u<<d;g[d]^=1u<<a;}} 
   // random switch of a pair lets the descent see further
   desc(); int N2=N(),e2=edges(g); double sc=3.0*N2-16.0*e2; if(e2<12)sc+=50; // keep away from the empty web
   sc+= e2? 0:1e3; double w=sc+ (e2>=12&&N2/(double)e2<5.42?0:0);
   if(w<=cur||U(R)<exp((cur-w)/t)){cur=w; if(sc<14){int D=exactD(); hist[{N2,D}]++; if(D<e2){ cur=3.0*N2-16.0*D; } double r=N2/(double)D; if(r<best-1e-12){best=r;printf("%.1fs N=%d D=%d ratio %.6f excess %.6f :",el(),N2,D,r,r-16/3.);for(int x=0;x<n;x++)printf(" %x",g[x]);puts("");fflush(stdout);} if(D<e2){memcpy(g,sv,sizeof g);cur=3.0*N()-16.0*edges(g);}}}
   else memcpy(g,sv,sizeof g);
   if(el()>T)break;}
 }
 printf("S=3N-16D even always; better than 102/19 means S=0, or S=2 (D=1 mod 3, D>=22), or S=4 with D>=41\nruns %ld moves %ld best %.6f ; 102/19=%.6f\n",runs,mv,best,102/19.); vector<pair<double,pair<int,int>>> z;for(auto&h:hist)z.push_back({h.first.first/(double)h.first.second,h.first});sort(z.begin(),z.end());for(int i=0;i<12&&i<(int)z.size();i++)printf("%.5f N=%d D=%d seen %ld\n",z[i].first,z[i].second.first,z[i].second.second,hist[z[i].second]);}
