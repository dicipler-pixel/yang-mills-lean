// SCRIPT: R2C_02_CIRCLE_EXHAUSTIVE  is the best cut the best re-signing? every circle pattern, every gauge
// A circle pattern = word s of k bits (which end of each diameter holds the mark). mark angle = (i+.5)*pi/k + pi*s_i.
// KILL (written first): one word where some re-signing beats all cuts. Also tests the proof's step: every gauge with
// more than one sign change has a block whose flip does not raise the cost.
#include <bits/stdc++.h>
using namespace std; typedef unsigned u;
int main(){ for(int k=3;k<=13;k++){ long bad=0,badblock=0,words=0;
 for(u s=0;s<(1u<<(k-1));s++){ words++;           // s and its complement are the same pattern turned by half
  vector<int> p; for(int i=0;i<k;i++) if(!((s>>i)&1)) p.push_back(i); for(int i=0;i<k;i++) if((s>>i)&1) p.push_back(i+k);
  // marks now in circle order; negative edge iff difference > k
  vector<u> neg(k,0); for(int i=0;i<k;i++)for(int j=0;j<k;j++) if(i!=j&&abs(p[i]-p[j])>k) neg[i]|=1u<<j;
  vector<short> cost(1u<<k); int e=0; for(int i=0;i<k;i++) e+=__builtin_popcount(neg[i]); cost[0]=e/2;
  for(u g=1;g<(1u<<k);g++){ int i=__builtin_ctz(g); u h=g&(g-1); // flip i in gauge h
    u cur=neg[i]^h; if((h>>i)&1) cur=~cur; cur&=((1u<<k)-1)&~(1u<<i); cost[g]=cost[h]+(k-1)-2*__builtin_popcount(cur);}
  int D=999,cut=999; for(u g=0;g<(1u<<k);g++) D=min<int>(D,cost[g]); for(int r=0;r<k;r++) cut=min<int>(cut,cost[(1u<<r)-1]);
  bad+=cut!=D;
  if(k<=11) for(u g=0;g<(1u<<(k-1));g++){ // block structure, last mark unflipped; wrap: last and first joined with a sign turn
    vector<int> st; for(int i=0;i<k;i++){int a=(g>>i)&1; int b= i? (g>>(i-1))&1 : !((g>>(k-1))&1); if(a!=b) st.push_back(i);}
    int m=st.size(); if(m<3) continue; bool ok=false;
    for(int q=0;q<m&&!ok;q++){u B=0; for(int i=st[q];i!=st[(q+1)%m];i=(i+1)%k) B|=1u<<i; ok=cost[g^B]<=cost[g];}
    badblock+=!ok; } }
 printf("k=%d words %ld  cut not best: %ld  gauges with no good block: %ld%s\n",k,words,bad,badblock,k<=11?"":" (not run)"); fflush(stdout);} }
