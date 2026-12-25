// SCRIPT: spin_mv.c   H = sum_b 1/4 (ax XX + ay YY + az ZZ), spin one-half rooms, bond list. real.
#include <omp.h>
void mv(int N,int nb,const int*I,const int*J,const double*ax,const double*ay,const double*az,const double*v,double*w){
  long D=1L<<N;
  #pragma omp parallel for num_threads(1) schedule(static)
  for(long s=0;s<D;s++){ double d=0,o=0;
    for(int b=0;b<nb;b++){ int si=(s>>I[b])&1,sj=(s>>J[b])&1; int same=(si==sj);
      d+= same?az[b]:-az[b];
      // XX flips both with +1 ; YY flips both with -1 if same, +1 if different
      o+=(ax[b]+(same?-ay[b]:ay[b]))*v[s^(1L<<I[b])^(1L<<J[b])]; }
    w[s]=0.25*(d*v[s]+o);} }
