// SCRIPT: R2C_05_HEAPS  circle patterns at k=2^m from unequal heaps on a regular n-gon; D = best cut (theorem); S=3N-kD = sum of star excess
#include <bits/stdc++.h>
using namespace std; typedef long long L;
struct V{L N,D,S;};
V ev(const vector<int>&h){int n=h.size(),t=(n-1)/2; L k=0;for(int x:h)k+=x; L N=k*(k-1)*(k-2)/6; // marks in circle order; heap i ahead of i+1..i+t
 vector<L> F(n); L cost=0; for(int i=0;i<n;i++){L a=0;for(int d=1;d<=t;d++)a+=h[(i+d)%n];F[i]=a; for(int r=0;r<h[i];r++){L A=a+r; N-=A*(A-1)/2;}}
 for(int i=0;i<n;i++)for(int j=i+t+1;j<n;j++)cost+=(L)h[i]*h[j]; L cur=cost,D=cost;
 for(int i=0;i<n;i++){ // pass marks of heap i one by one; min over a heap is at its ends or inside: check all
  for(int r=0;r<h[i];r++){ L ahead=F[i]+h[i]-1-r + r; /*own heap-mates: those passed sit behind the cut end*/ 
   L own_neg=0; L neg=(k-h[i])-F[i]; // negative edges of this mark to other heaps before passing
   L posO=F[i]; // after pass: other heaps flip; same-heap: unpassed mates positive before, become negative; passed mates negative before, become positive
   L chg=posO-neg + (h[i]-1-r) - r; cur+=chg; if(cur<D)D=cur; (void)ahead;(void)own_neg;} }
 return {N,D,3*N-k*D};}
int main(){ mt19937_64 g(5); 
 {auto v=ev({2,3,3,4,4});printf("check pentagon (2,3,3,4,4): N=%lld D=%lld\n",v.N,v.D); v=ev({4,4,4,4,4,3,2,3,4}); printf("check k=32: N=%lld D=%lld S=%lld\n",v.N,v.D,v.S);}
 for(int m=2;m<=9;m++){int k=1<<m; double bS=1e18; vector<int> bh; V bv{}; 
  for(int n=3;n<=min(k-1,121);n+=2){ int rounds= m<=6?300:60; for(int rep=0;rep<rounds;rep++){ vector<int> h(n,k/n); int rem=k-n*(k/n); if(rep%2){for(int&x:h)x++; rem-=n;} 
    while(rem>0){h[g()%n]++;rem--;} while(rem<0){int i=g()%n; if(h[i]>0){h[i]--;rem++;}}
    auto val=[&](V v){return v.D? (double)v.S/(3.0*v.D):1e9;}; V cv=ev(h); double c=val(cv);
    bool imp=true; while(imp){imp=false; double bb=c;int bi=-1,bj=-1; for(int i=0;i<n;i++)if(h[i])for(int d=1;d<n;d++){ if(n>41&&d>6&&g()%8)continue; int j=(i+d)%n;h[i]--;h[j]++;double z=val(ev(h)); if(z<bb-1e-13){bb=z;bi=i;bj=j;} h[i]++;h[j]--;}
      if(bi>=0){h[bi]--;h[bj]++;c=bb;imp=true;}}
    if(c<bS-1e-13){bS=c;bh=h;bv=ev(h);} } if(m>=8&&n>61)break; }
  printf("k=%d N=%lld D=%lld excess %.8f  S=3N-kD=%lld  D/(k^2/8)=%.4f excess*k^2=%.3f heaps(%zu):",k,bv.N,bv.D,bS,bv.S,bv.D*8.0/k/k,bS*k*k,bh.size()); for(int x:bh)printf(" %d",x); puts("");fflush(stdout);} }
