// SCRIPT: V1-VACUA. Rank of the triangle map mod p, after one door per tree step is fixed. free turns left = columns - rank.
#include <bits/stdc++.h>
using namespace std; typedef uint8_t u8;
template<int P> int rk(vector<vector<u8>>&A,int n){int r=0,m=A.size();for(int c=0;c<n&&r<m;c++){int q=-1;for(int i=r;i<m;i++)if(A[i][c]){q=i;break;}if(q<0)continue;swap(A[q],A[r]);int inv=1;while(inv*A[r][c]%P!=1)inv++;u8*y=A[r].data();for(int j=c;j<n;j++)y[j]=y[j]*inv%P;
 for(int i=r+1;i<m;i++)if(A[i][c]){u8 f=P-A[i][c];u8*x=A[i].data();for(int j=c;j<n;j++)x[j]=(u8)(x[j]+f*y[j])%P;}r++;}return r;}
int main(int c,char**v){int P,m,n;scanf("%d%d%d",&P,&m,&n);vector<vector<u8>>A(m,vector<u8>(n));int a,b,s;while(scanf("%d%d%d",&a,&b,&s)==3)A[a][b]=((s%P)+P)%P;int r=P==2?rk<2>(A,n):P==3?rk<3>(A,n):rk<5>(A,n);printf("columns %d rank %d left %d\n",n,r,n-r);}
