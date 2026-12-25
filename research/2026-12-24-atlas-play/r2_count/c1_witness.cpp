// SCRIPT: R2C_01_WITNESS  recheck of 204/38 from the edge list only, all 2^15 gauges
#include <bits/stdc++.h>
using namespace std;
int main(){ string s; ifstream f("../6_rulers/f2_k16_witness.txt"); getline(f,s); getline(f,s);
 for(char&c:s) if(!isdigit(c)) c=' '; istringstream is(s); int a,b; int A[16][16]={},ne=0;
 vector<int> nums; while(is>>a) nums.push_back(a); int mn=99; for(int x:nums) mn=min(mn,x);
 for(size_t i=0;i+1<nums.size();i+=2){a=nums[i];b=nums[i+1]; A[a][b]=A[b][a]=1; ne++;}
 printf("negative edges %d, smallest label %d\n",ne,mn);
 int N=0,C[16]={}; for(int i=0;i<16;i++)for(int j=0;j<i;j++)for(int k=0;k<j;k++) if((A[i][j]^A[j][k]^A[i][k])){N++;C[i]++;C[j]++;C[k]++;}
 int D=999,cnt=0; for(int g=0;g<32768;g++){int d=0; for(int i=0;i<16;i++)for(int j=0;j<i;j++) d+=A[i][j]^((g>>i)&1)^((g>>j)&1); if(d<D){D=d;cnt=0;} cnt+=d==D;}
 printf("N=%d D=%d (%d best gauges) stars:",N,D,cnt); int sm=0; for(int x:C){printf(" %d",x);sm+=x;} printf(" sum=%d 3N=%d\n",sm,3*N);
 printf("16-point ratio %.10f  102/19=%.10f  excess %.10f  2/57=%.10f\n",N/(double)D,102/19.,N/(double)D-16/3.,2/57.);}
