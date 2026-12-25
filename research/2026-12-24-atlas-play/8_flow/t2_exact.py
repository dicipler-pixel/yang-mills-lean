# SCRIPT: t2_exact.py
# The exact half-flux field w = sqrt(k) sn(u) on a cell a x b, read as a Smith coordinate and as an offset; its tones.
import sys; sys.path.insert(0,'../8_flow')
import numpy as np
from scipy.special import ellipk, ellipj
from scipy.optimize import brentq
def sn(x,y,m):
    s,c,d,_=ellipj(x,m); s1,c1,d1,_=ellipj(y,1-m); D=c1**2+m*s**2*s1**2
    return (s*d1+1j*c*d*s1*c1)/D
def modulus(a,b):   # door x: u->u+2K, door y: u->u+iK' ; b/a = K'/(2K)
    f=lambda t:ellipk(1-1/(1+np.exp(-t)))/(2*ellipk(1/(1+np.exp(-t))))-b/a
    t=brentq(f,-300,30); return 1/(1+np.exp(-t))
def field(a,b,p=1,sh=(.5,.25)):  # sampled at rooms of an a x b sheet
    m=modulus(a,b); K=ellipk(m); x=(np.arange(a)+sh[0])*2*K/a; y=(np.arange(b)+sh[1])*2*K/a
    X,Y=np.meshgrid(x,y,indexing='ij'); return (m**.25*sn(X,Y,m))**p,m
def nvec(w):
    q=1+abs(w)**2; return np.stack([2*w.real/q,2*w.imag/q,(1-abs(w)**2)/q],-1)
def rolln(n,ax):   # door x = turn pi about 3 ; door y = turn pi about 1
    q=np.roll(n,-1,ax).copy(); s=np.array([-1,-1,1]) if ax==0 else np.array([1,-1,-1])
    if ax==0:q[-1]*=s
    else:q[:,-1]*=s
    return q
def E(n): return sum(.5*np.sum((n-rolln(n,a))**2) for a in(0,1))
if __name__=='__main__':
    for N in (16,64,256): 
        for asp in (1,4,8):
            a,b=N,N*asp
            if b>1024: continue
            print('cell',a,b,'E of exact field %.6f'%E(nvec(field(a,b)[0])),'2pi=%.6f'%(2*np.pi),'k=%.3e'%np.sqrt(modulus(a,b)))
    for p in (1,3,5): print('odd power',p,'E %.5f'%E(nvec(field(256,256,p)[0])),'2pi p %.5f'%(2*np.pi*p))
    p=2; w=field(256,256,2)[0]; print('even power 2 under the SAME doors (does not fit): E %.2f'%E(nvec(w)))
    # long strip: n3 against tanh(tau/2), tau = ln|w|^2
    a,b=32,256; w,m=field(a,b,sh=(.5,0)); n=nvec(w)
    ww,_=field(a,b,sh=(.0,0)); 
    y=np.arange(b); tau=np.log(np.mean(abs(w)**2,0)); g=-np.mean(n[...,2],0)
    # event located where tau crosses 0
    i=np.argmin(abs(tau)); print('strip 32x256 event at row',i,' slope of offset per row at event-+40:',[(round(float(tau[(i+j)%b+0]-tau[(i+j-1)%b]),5)) for j in (-40,-20,-10,10,20,40) if 0<i+j<b],' 2pi/a=%.5f'%(2*np.pi/a))
    print('Gamma=-<n3> vs tanh(tau/2):',[(j,round(float(g[(i+j)]),5),round(float(np.tanh(np.log(np.mean(abs(w)**2,0))[i+j]/2)),5)) for j in (-12,-6,-3,3,6,12) if 0<=i+j<b])
    dens=.5*np.sum((n-rolln(n,0))**2,(0,2))+.5*np.sum((n-rolln(n,1))**2,(0,2))
    cum=[sum(dens[(i+j)%b] for j in range(-h,h)) for h in (4,8,16,32,64)]; print('share of 2pi within +-h rows of the event',np.round(np.array(cum)/(2*np.pi),5))
    # tones over the doubled cell
    a,b=64,64; w,_=field(a,b); n=nvec(w); full=np.concatenate([n,n*np.array([-1,-1,1])],0); F=abs(np.fft.fft(full,axis=0)).mean(1)/a
    for c,nm in enumerate(('n1','n2','n3')): print(nm,'tones 0..7 along x',np.round(F[:8,c],6))
