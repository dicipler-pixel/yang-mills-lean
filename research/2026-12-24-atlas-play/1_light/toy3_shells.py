# SCRIPT: TOY3-SHELLS
import sys; sys.path.insert(0,'../1_light')
# endless hydrogen-like shell stack: peel ratio n^2/(n-1)^2, Gamma_n=(2n-1)/(n^2+(n-1)^2) (card B99), and the archived atoms
import numpy as np,json,gzip
from stack_core import run,grid
G=lambda n:(2*n-1)/(n*n+(n-1)**2)
exact=2*np.log(2*np.cosh(np.pi/2)/np.pi)
print('exact endless ledger 2 ln(2cosh(pi/2)/pi) =',exact,' colour geometric mean T =',np.exp(-exact))
for M in (2,3,5,10,30,100,1000,10000):
    n=np.arange(2,M+1.); s=-np.log(1-G(n)**2).sum(); row='shells to %5d ledger %.6f route=endpoint 2lnM %.4f'%(M,s,2*np.log(M))
    if M<=1000:
        ph=grid(200001 if M<=100 else 40001); L,r=run(G(n),ph); row+=' | colour avg ln1/T %.6f mean T %.6f  T(0)=%.3e'%(L.mean(),np.exp(-L).mean(),np.exp(-run(G(n),np.array([0.]))[0][0]))
    print(row)
print('near phi=0: T/phi^2 and phase of r')
M=30000; gs=G(np.arange(2,M+1.)); p=np.array([-.1,-.03,-.01,-.003,.003,.01,.03,.1]); L,r=run(gs,p)
for a,l,x in zip(p,L,r): print('phi %+.3f T=%.4e T/phi^2=%.4f |r|=%.5f arg r/pi=%+.5f'%(a,np.exp(-l),np.exp(-l)/a**2,abs(x),np.angle(x)/np.pi))
print('scaling: T at phi=s/M')
for s in (.5,1,2,4):
    print(s,[round(float(M*M*np.exp(-run(G(np.arange(2,M+1.)),np.array([s/M]))[0][0])),4) for M in (100,1000,10000)])
d=json.load(gzip.open('/home/claude/work/ym/repos/votkp-lean/data/element_thresholds_20261011.json.gz')); 
rows=[]
for e in d['records']:
    t=sorted(e['thresholds'],key=lambda x:x['q']); I=np.array([x['IE_eV'] if x['IE_eV'] is not None else np.nan for x in t],float)
    if len(I)!=e['Z'] or e['Z']<2 or np.isnan(I).any(): continue
    g=(I[1:]-I[:-1])/(I[1:]+I[:-1]); rows.append((e['Z'],e['symbol'],-np.log(1-g*g).sum(),2*np.arctanh(abs(g)).sum(),np.log(I[-1]/I[0]),(-1.)**np.arange(len(g))@(2*np.arctanh(g)),g,I))
print('complete ladders used',len(rows))
print('Z sym ledger route endpoint altsum(phi=pi/2) | min ledger at same endpoint, max | n_walls(g>.25) ledger share in 3 largest steps')
for z,s,l,R,E,A,g,I in rows:
    if s in 'He Li Be C N O Ne Na Mg Ar K Ca Fe Kr Rb Xe Cs Gd Au Pb Rn U Og Cf Lr Fm'.split():
        m=len(g); lo=2*m*np.log(np.cosh(E/2/m)); hi=2*np.log(np.cosh(E/2)); q=np.sort(-np.log(1-g*g))[::-1]
        print('%3d %-2s %.4f %.4f %.4f %+.4f | %.4f %.4f | %d %.3f'%(z,s,l,R,E,A,lo,hi,(g>.25).sum(),q[:3].sum()/l))
Z=np.array([r[0] for r in rows]);l=np.array([r[2] for r in rows]);E=np.array([r[4] for r in rows])
for a,b in ((2,10),(11,18),(19,36),(37,54),(55,86),(87,120)):
    k=(Z>=a)&(Z<=b)
    if k.any(): print('Z %d-%d ledger mean %.4f min %.4f (%s) max %.4f (%s) endpoint mean %.3f'%(a,b,l[k].mean(),l[k].min(),rows[np.where(k)[0][l[k].argmin()]][1],l[k].max(),rows[np.where(k)[0][l[k].argmax()]][1],E[k].mean()))
print('one peel atom forwards, backwards, shuffled (colour averages); Ne, Xe')
rng=np.random.default_rng(1)
for z,s,l0,R,E0,A,g,I in rows:
    if s in('Ne','Xe'):
        for nm,h in(('forth',g),('back',g[::-1]),('back, signs turned',-g[::-1]),('shuffled',rng.permutation(g)),('uniform',np.full(len(g),np.tanh(E0/2/len(g))))):
            L,r=run(h,grid(100001)); print(s,nm,'ledger %.6f (sum %.6f) mean T %.5f T(0) %.5f T(pi/2) %.5f mean r %.5f first face %.5f'%(L.mean(),-np.log(1-h*h).sum(),np.exp(-L).mean(),np.exp(-run(h,np.array([0.]))[0][0]),np.exp(-run(h,np.array([np.pi/2]))[0][0]),r.mean().real,h[0]))
