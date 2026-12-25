# SCRIPT: F1_LEDGER
# Sphere model (rotors with very many directions). Ledger W = 1/t must equal the sum over modes of 1/(sum 4 sin^2(k/2) + m^2)/V.
# m is not put in: it is what the equation leaves. Tick mu: 2 sinh(mu/2) = m, on a strip of width L, endless in time.
import numpy as np, itertools
from scipy.optimize import brentq
from scipy.special import ellipk
def modes(d,L):   # spatial energies, d-1 space directions of width L
    e=4*np.sin(np.pi*np.arange(L)/L)**2
    E=np.zeros(1)
    for _ in range(d-1): E=(E[:,None]+e[None,:]).ravel()
    return E
def G(m2,E): # time direction endless: int dk/2pi 1/(4sin^2(k/2)+a)=1/sqrt(a(a+4))
    a=E+m2; return np.mean(1/np.sqrt(a*(a+4)))
def tick(W,E):
    f=lambda x:G(np.exp(x),E)-W
    x=brentq(f,-400,8,xtol=1e-13); return 2*np.arcsinh(np.exp(x/2)/2)
def G2(m2): return ellipk((4/(4+m2))**2)*2/np.pi/(4+m2)   # second way, closed form for the endless sheet
print('sheet (d=2): tick at width L, endless value by elliptic integral, and sqrt32 exp(-2 pi W)')
for W in (0.4,0.6,0.8):
    x=brentq(lambda x:G2(np.exp(x))-W,-60,5,xtol=1e-13); inf=2*np.arcsinh(np.exp(x/2)/2)
    print(W,[float('%.7g'%tick(W,modes(2,L))) for L in (4,16,64,256,1024,4096,16384)],'endless %.8g'%inf,'log law %.8g'%(np.sqrt(32)*np.exp(-2*np.pi*W)))
print('line (d=1): ',[(W,round(tick(W,modes(1,1)),6)) for W in (0.4,0.8,2)])
print('solid (d=3): tick*L^? at W below and above 0.252731')
for W in (0.2,0.24,0.252731,0.27,0.35):
    print(W,[float('%.5g'%tick(W,modes(3,L))) for L in (4,8,16,32,64,128,256)])
print('ledger used per peel (halving the kept momentum range), endless, m=0: shells max|k| in [pi/2^(j+1),pi/2^j]')
rng=np.random.default_rng(1)
for d in (1,2,3):
    out=[]
    n={1:4000,2:600,3:120}[d]
    x,w=np.polynomial.legendre.leggauss(n)
    for j in range(8):
        K=np.pi/2**j
        # cube minus half cube, by symmetric pieces: first coordinate is the largest
        a=(3*K/4+K/4*x); wa=K/4*w
        if d==1: s=2*np.sum(wa/(4*np.sin(a/2)**2))/(2*np.pi)
        else:
            u=x[:,None] if d==2 else None
            s=0
            for ai,wi in zip(a,wa):
                e=4*np.sin(ai*x/2)**2
                if d==2: s+=wi*ai*np.sum(w/(4*np.sin(ai/2)**2+e))
                else: s+=wi*ai**2*np.sum(w[:,None]*w[None,:]/(4*np.sin(ai/2)**2+e[:,None]+e[None,:]))
            s*=2*d/(2*np.pi)**d
        out.append(s)
    print('d',d,np.round(out,6),'sum',round(sum(out),6), 'ln2/2pi',round(np.log(2)/2/np.pi,6) if d==2 else '')
print('zero and span: add a to the ledger, the size stretches by exp(2 pi a); a=0.1 ->',np.exp(0.2*np.pi))
for W in (0.4,0.6,0.8,1.2):
    g=lambda W:np.exp(brentq(lambda x:G2(np.exp(x))-W,-60,5,xtol=1e-13)/2)
    print(W,g(W)/g(W+0.1))

