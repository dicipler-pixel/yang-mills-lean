# SCRIPT: TOY4-FOLLOW
import sys; sys.path.insert(0,'../1_light')
import numpy as np,json,gzip
from stack_core import run,grid
from scipy.optimize import brentq
print('A. entering an endless stack: closed form against direct fixed point')
def inn(g):
    a=np.arcsin(g); return (2/g**2)*((1-g*g)/2-(2/np.pi)*((.5-g*g)*(np.pi/2-a)+np.sin(2*a)/4))
for g in (.2,.5,1/np.sqrt(2),.9):
    s=np.sin(grid(2000000)); q=np.sqrt(np.maximum(s*s-g*g,0)); d=np.where(s>g,2*q/(s+q),0).mean()
    L,r=run([g]*40000,grid(2001),1e-3); 
    print('g %.4f formula %.6f fixed point %.6f lossy long stack 1-|r|^2 %.5f'%(g,inn(g),d,(1-abs(r)**2).mean()))
print('   at g^2=1/2 :',inn(1/np.sqrt(2)),'1-2/pi =',1-2/np.pi)
print('B. out-and-back resonance width * z^n for other g')
for g in (.3,.5,1/np.sqrt(2)):
    z=(1+g)/(1-g)
    for n in (6,9,12):
        f=lambda p:run([g]*n+[-g]*n,np.array([p]))[0][0]-np.log(2)
        h=.05/z**n
        while f(h)<0: h*=1.2
        w=brentq(f,0,h,xtol=1e-20,rtol=1e-12); print('g %.4f n %d width*z^n %.6f  2g %.6f 2g/(1-g^2) %.6f'%(g,n,w*z**n,2*g,2*g/(1-g*g)))
print('C. ring of L layers: colours that pass vs card B95 cycle modes at threshold eps=g^2')
for L in (3,4,7,12,60,601):
    k=np.arange(L)
    for g in (.5,1/np.sqrt(2)):
        eig=[]
        for kk in k:
            p=np.pi*kk/L; c=1/np.sqrt(1-g*g); M=c*np.array([[1,g],[g,1]])@np.diag([np.exp(-1j*p),np.exp(1j*p)]); eig.append(abs(abs(np.linalg.eigvals(M)).max()-1)<1e-7)
        print(L,'%.4f'%g,'passing',sum(eig),'census',(np.sin(np.pi*k/L)**2>=g*g-1e-12).sum())
print('D. endless shells: law near the dark colour, T*M^2 = 4 s^2/(1 - 2 sin s cos s/s + sin^2 s/s^2), s = M phi')
G=lambda n:(2*n-1)/(n*n+(n-1)**2)
for s in (.5,1,2,4,7):
    M=10000; print(s,M*M*np.exp(-run(G(np.arange(2,M+1.)),np.array([s/M]))[0][0]),4*s*s/(1-2*np.sin(s)*np.cos(s)/s+np.sin(s)**2/s**2))
print('E. disorder at more care: T typical, and the two protected colours')
rng=np.random.default_rng(5); g=.5
for N in (30,100,300,1000):
    x=[]
    for j in range(200):
        L,r=run(g*rng.choice([-1,1],N),np.array([0,.2,np.pi/4,1.2,np.pi/2])); x.append(L)
    x=np.array(x); print(N,'mean ln1/T per face at phi=0,.2,pi/4,1.2,pi/2:',(x.mean(0)/N).round(4),' ln(4/3)=%.4f'%np.log(4/3))
print('F. same electrons, stronger nucleus: ledger of the last N electrons')
d=json.load(gzip.open('/home/claude/work/ym/repos/votkp-lean/data/element_thresholds_20261011.json.gz')); A={}
for e in d['records']:
    t=sorted(e['thresholds'],key=lambda x:x['q']); I=[x['IE_eV'] for x in t]
    if len(I)==e['Z'] and all(v for v in I): A[e['Z']]=np.array(I,float)
for N,lim in ((2,0),(3,'1w'),(10,'1w'),(18,'2w')):
    out=[]
    for Z in (N,N+1,N+2,N+5,20,36,54,79,100):
        if Z>=N and Z in A:
            I=A[Z][Z-N:]; h=(I[1:]-I[:-1])/(I[1:]+I[:-1]); out.append('%d:%.4f'%(Z,-np.log(1-h*h).sum()))
    print(N,'electrons',' '.join(out))
print('hydrogenic walls: one',2*np.log(1.25),' two',2*np.log(1.25)+2*np.log(13/12))
print('G. glue two atoms: atom, atom+itself, atom+its mirror (colour averages)')
for Z in (10,18,54):
    I=A[Z]; h=(I[1:]-I[:-1])/(I[1:]+I[:-1]); ph=grid(200001)
    for nm,v in (('one',h),('twice',np.r_[h,h]),('mirror',np.r_[h,-h[::-1]]),('reverse only',np.r_[h,h[::-1]])):
        L,r=run(v,ph); print(Z,nm,'ledger %.5f mean T %.5f T(0) %.3e T(pi/2) %.4f'%(L.mean(),np.exp(-L).mean(),np.exp(-run(v,np.array([0.]))[0][0]),np.exp(-run(v,np.array([np.pi/2]))[0][0])))
print('H. mean T of the endless shell stack, digits')
for M in (100,200,400,800): 
    L,r=run(G(np.arange(2,M+1.)),grid(40001)); print(M,'%.9f'%np.exp(-L).mean())
