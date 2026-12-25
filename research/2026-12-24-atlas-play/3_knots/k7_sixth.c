// SCRIPT: K7_SIXTH
// flips per step of r -> T-1/r, T = 1 with prob 1-p, B with prob p. Args: B p log2steps seed
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
int main(int c,char**v){double B=atof(v[1]),p=atof(v[2]);int lg=atoi(v[3]);uint64_t s=atoll(v[4])*0x9e3779b97f4a7c15ULL+1;uint64_t cut=(uint64_t)(p*18446744073709549568.0);
long N=1L<<lg,b=N/64;double r=0.61803+0.2*M_SQRT1_2,m=0,q=0;for(int j=0;j<64;j++){long w=0;for(long i=0;i<b;i++){s+=0x9e3779b97f4a7c15ULL;uint64_t z=s;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;z^=z>>31;r=(z<cut?B:1.0)-1/r;w+=r<0;}double f=(double)w/b;m+=f;q+=f*f;}
m/=64;q=sqrt((q/64-m*m)/63);double Q=1-p;printf("B=%g p=%.4f flips %.7f +- %.7f  hand %.6f  p q^2/(1-q^3)=%.7f\n",B,p,m,q,(1+(B-1)*p)-3+6*m,p*Q*Q/(1-Q*Q*Q));}
