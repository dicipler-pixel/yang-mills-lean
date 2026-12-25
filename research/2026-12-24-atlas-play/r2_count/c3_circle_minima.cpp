// SCRIPT: R2C_03_CIRCLE_MINIMA  smallest N/D over every circle pattern, D = best cut (now proved)
#include <bits/stdc++.h>
#include <thread>
using namespace std; typedef unsigned long long U;
struct R{long N=1,D=0; U s=0;};
int main(int c,char**v){ int kmax=atoi(v[1]); for(int k=(c>2?kmax:3);k<=kmax;k++){
 U tot=1ULL<<(k-1); vector<R> best(2); auto work=[&](int id){ R b; b.N=1000000;b.D=1; U m=(1ULL<<k)-1;
  for(U s=id;s<tot;s+=2){ // word: number of marks ahead within half a turn: ones and zeros
   int n0=k-__builtin_popcountll(s); int cost=0,ones=0; 
   for(U z=s;z;z&=z-1){int i=__builtin_ctzll(z); cost+=i-ones; ones++;} // pairs i<j, s_i=0,s_j=1
   int D=cost,cur=cost; long fw=0,fw2=0; int w1=ones; U w=s; long sumC2=0;
   // rotate through 2k windows; when the front letter is 0 a mark passes the cut
   // front 0: ahead within half turn = zeros after it; behind = ones. it had w1 negative edges; after the pass it has (k-1-w1)
   for(int t=0;t<2*k;t++){ if(!(w&1)){ int neg=w1; int a=k-1-neg; sumC2+=a*(a-1)/2; cur+=a-neg; if(cur<D)D=cur; w=(w>>1)|(1ULL<<(k-1)); w1++; } else { w>>=1; w1--; } }
   if(D==0) continue; long N=(long)k*(k-1)*(k-2)/6-sumC2;
   if(N*b.D<b.N*D){b.N=N;b.D=D;b.s=s;} }
  best[id]=b; };
 thread a(work,0),b(work,1); a.join(); b.join(); R r=best[0]; if(best[1].N*r.D<r.N*best[1].D) r=best[1];
 printf("k=%d N=%ld D=%ld ratio %.6f  minus k/3 = %.6f  word %llx\n",k,r.N,r.D,r.N/(double)r.D,r.N/(double)r.D-k/3.,r.s); fflush(stdout);} }
