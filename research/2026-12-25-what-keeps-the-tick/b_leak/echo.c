// SCRIPT: echo.c   one kick on a reading of the endless row, then cut back to width r
#include <complex.h>
#include <stdlib.h>
#include <string.h>
typedef double complex C;
void kick(int r,double*R,int nw,int*wi,int*wj,double*wv,double kr,double ki,C*v,C*out,C*T,C*Q){
 long n=r+2,N=1L<<(2*n),d=1L<<(2*r); memset(T,0,N*sizeof(C));
 for(long i=d/4;i<d;i++)T[i*4]=v[i-d/4];
 for(int b=0;b<n-1;b++){long s=1L<<(2*(n-2-b)); memset(Q,0,N*sizeof(C));
  for(long a=0;a<N;a+=16*s)for(int w=0;w<nw;w++){C*q=Q+a+wi[w]*s,*t=T+a+wj[w]*s;double x=wv[w];for(long c=0;c<s;c++)q[c]+=x*t[c];}
  C*z=T;T=Q;Q=z;}
 for(int b=0;b<n;b++){long s=1L<<(2*(n-1-b));
  for(long a=0;a<N;a+=4*s)for(long c=0;c<s;c++){C*t=T+a+c;C x=t[s],y=t[2*s],z=t[3*s];
   t[s]=R[5]*x+R[6]*y+R[7]*z;t[2*s]=R[9]*x+R[10]*y+R[11]*z;t[3*s]=R[13]*x+R[14]*y+R[15]*z;}}
 memset(out,0,(d-d/4)*sizeof(C)); C ph=kr+I*ki; C f[40]; f[0]=conj(ph); for(int p=1;p<n;p++)f[p]=f[p-1]*ph;
 for(int p=0;p<n;p++){int ln=n-p; long m=1L<<(2*ln);
  if(ln>r){long st=1L<<(2*(ln-r)); for(long i=d/4;i<d;i++)out[i-d/4]+=f[p]*T[i*st];}
  else{long st=1L<<(2*(r-ln)); for(long i=m/4;i<m;i++)out[i*st-d/4]+=f[p]*T[i];}}
}
