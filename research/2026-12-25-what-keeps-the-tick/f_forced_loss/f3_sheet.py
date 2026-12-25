# SCRIPT: F3_SHEET
# Flat square sheet, four neighbours per room, fixed coupling, no field, no mass. Strip width L (closed ring), time 6L.
# Tick = decay rate of the total turning along time. Cluster updates in C; checked against exact transfer matrices.
import subprocess,os,sys,numpy as np
d=os.environ.get('TMPDIR','/tmp'); src=r'''
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <time.h>
#include <stdint.h>
static uint64_t s[4];static inline uint64_t rl(uint64_t x,int k){return(x<<k)|(x>>(64-k));}
static inline double U(){uint64_t r=rl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rl(s[3],45);return (r>>11)*1.1102230246251565e-16;}
static double g(){double a=sqrt(-2*log(1-U()));return a*cos(6.283185307179586*U());}
int main(int c,char**v){int n=atoi(v[1]),L=atoi(v[2]);double be=atof(v[3]),sec=atof(v[4]);int T=atoi(v[5]),V=L*T;for(int i=0;i<4;i++)s[i]=(i+1)*0x9E3779B97F4A7C15ULL+n*1000003ULL*L+(uint64_t)(be*1e6);
double*S=malloc(V*n*8);int*st=malloc(V*4);int*mk=calloc(V,4);double*pr=malloc(V*8);for(int i=0;i<V;i++){for(int a=0;a<n;a++)S[i*n+a]=(a==0);}
double*P=calloc(T,8);int H=T/2+1,B=20;double*C=calloc(H*B,8);int stamp=0;double r[8];
clock_t t0=clock();long k=0;double tot=0;int b=-1;
while(1){double el=(double)(clock()-t0)/CLOCKS_PER_SEC;if(el>sec)break;b=(int)((el/sec*1.2-0.2)*B);if(el<sec/6)b=-1;if(b>=B)b=B-1;
 for(int rep=0;rep<20;rep++){double nn=0;for(int a=0;a<n;a++){r[a]=g();nn+=r[a]*r[a];}nn=1/sqrt(nn);for(int a=0;a<n;a++)r[a]*=nn;
 stamp++;int i=(int)(U()*V),sp=0,size=0;st[sp++]=i;mk[i]=stamp;for(int t=0;t<T;t++)P[t]=0;
 while(sp){i=st[--sp];size++;int x=i%L,t=i/L;double p=0;for(int a=0;a<n;a++)p+=S[i*n+a]*r[a];P[t]+=p;
  int nb[4]={t*L+(x+1)%L,t*L+(x+L-1)%L,((t+1)%T)*L+x,((t+T-1)%T)*L+x};
  for(int q=0;q<4;q++){int j=nb[q];if(mk[j]==stamp)continue;double pj=0;for(int a=0;a<n;a++)pj+=S[j*n+a]*r[a];double z=2*be*p*pj;if(z>0&&U()<1-exp(-z)){mk[j]=stamp;st[sp++]=j;}}
  for(int a=0;a<n;a++)S[i*n+a]-=2*p*r[a];}
 tot+=size;k++;
 if(b>=0)for(int h=0;h<H;h++){double q=0;for(int t=0;t<T;t++){int u=t+h;if(u>=T)u-=T;q+=P[t]*P[u];}C[b*H+h]+=q/size;}}}
printf("%ld %g\n",k,tot/k);for(int b=0;b<B;b++){for(int h=0;h<H;h++)printf("%.12g ",C[b*H+h]);printf("\n");}}
'''
open(d+'/w.c','w').write(src); subprocess.run(['gcc','-O3','-march=native','-ffast-math',d+'/w.c','-o',d+'/w','-lm'],check=True)
from scipy.optimize import brentq
def meff(C,T,a,b):
    R=C[a]/C[b]; f=lambda m:np.cosh(m*(T/2-a))/np.cosh(m*(T/2-b))-R
    return brentq(f,1e-7,min(20,600/T))
def meas(n,L,be,sec,T=None):
    T=T or 6*L; o=subprocess.run([d+'/w',str(n),str(L),str(be),str(sec),str(T)],capture_output=True,text=True).stdout.split('\n')
    X=np.array([[float(z) for z in l.split()] for l in o[1:] if l.strip()]); X=X[X[:,0]>0]
    out=[]
    for a,b in ((max(1,L//2),max(2,L)),(max(1,L),max(2,3*L//2) if L>1 else 2)):
        try:
            m=meff(X.sum(0),T,a,b); J=[meff(X.sum(0)-X[i],T,a,b) for i in range(len(X))]; out.append((m,np.sqrt((len(J)-1)*np.var(J))))
        except Exception: out.append((np.nan,np.nan))
    return out
# exact strips
from scipy.special import iv,sph_harm_y,spherical_in
def exact2(L,be,N=5):
    import itertools
    def sec(Q):
        S=[c for c in itertools.product(range(-N,N+1),repeat=L) if sum(c)==Q and sum(abs(z) for z in c)<=2*N]; ix={c:i for i,c in enumerate(S)}
        M=np.eye(len(S))
        for b in range(L):
            K=np.zeros_like(M)
            for c,i in ix.items():
                for k in range(-2*N,2*N+1):
                    e=list(c);e[b]+=k;e[(b+1)%L]-=k;j=ix.get(tuple(e))
                    if j is not None:K[j,i]=iv(k,be)
            M=K@M
        D=np.array([np.prod(iv(np.array(c),be)) for c in S])**.5
        return np.linalg.eigvalsh(D[:,None]*(M+M.T)/2*D[None])[-1]
    return np.log(sec(0)/sec(1))
def exact3_L2(be,lm=7):
    x,w=np.polynomial.legendre.leggauss(24);ph=2*np.pi*np.arange(48)/48
    TH,PH=np.meshgrid(np.arccos(x),ph,indexing='ij');WW=np.repeat(w,48)*2*np.pi/48
    lab=[(l,m) for l in range(lm+1) for m in range(-l,l+1)]
    Y=np.array([sph_harm_y(l,m,TH.ravel(),PH.ravel()) for l,m in lab])
    st=[(i,j) for i in range(len(lab)) for j in range(len(lab)) if lab[i][1]+lab[j][1]==0]
    I=np.array([a for a,_ in st]);Jx=np.array([b for _,b in st]);M=np.zeros((len(st),)*2,complex)
    for l in range(13):
        for m in range(-l,l+1):
            y=sph_harm_y(l,m,TH.ravel(),PH.ravel()); A=(Y.conj()*(WW*y))@Y.T; Bm=(Y.conj()*(WW*y.conj()))@Y.T
            M+=4*np.pi*spherical_in(l,2*be)*A[np.ix_(I,I)]*Bm[np.ix_(Jx,Jx)]
    D=np.array([spherical_in(lab[i][0],be)*spherical_in(lab[j][0],be) for i,j in st])**.5
    e=np.linalg.eigvalsh(D[:,None]*(M+M.conj().T)/2*D[None]); return np.log(e[-1]/e[-2])
print('CHECK two ways: exact strip, cluster run (two windows)')
print('n=2 L=2 b=1.3',exact2(2,1.3,8),meas(2,2,1.3,3,T=24)); print('n=2 L=4 b=1.3',exact2(4,1.3,4),meas(2,4,1.3,3,T=40)); print('n=3 L=2 b=1.5',exact3_L2(1.5),meas(3,2,1.5,3,T=24))
sys.stdout.flush()
for n,be in ((2,1.3),(2,0.95),(3,1.4),(3,1.6),(3,2.0),(4,2.0),(4,2.8)):
    row=[]
    for L in (8,16,32,64):
        r=meas(n,L,be,5); row.append('L%d tick %.5f(%.5f)|%.5f u=%.4f'%(L,*r[0],r[1][0],L*r[0][0]))
    print(n,be,'; '.join(row)); sys.stdout.flush()

