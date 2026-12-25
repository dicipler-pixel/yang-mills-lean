# SCRIPT: t7_tilt_log.py
# Tilted doors: does the floor climb by pi x^2 ln2 per doubling, x = distance of 2 beta/pi to a whole number? And where does the departure go?
import sys; sys.path.insert(0,'../8_flow')
from doors import *
from t5_tilt_H import H
C,S=clock_shift(2)
def up(P):
    w,v=np.linalg.eigh(P); V=v[...,1:]; # doubled sheet from the coarse one, projector copied to 2x2 blocks
    return np.repeat(np.repeat(V,2,0),2,1)
for b in (0,10,20,30,40,45,50,60,70,80,90):
    t=np.radians(b); B=np.cos(t)*C+np.sin(t)*S; x=2*t/np.pi; x=abs(x-round(x)); out=[]
    e,P=min((solve((8,8),2,1,(C,B),seed=s) for s in range(4)),key=lambda q:q[0]); out.append(e)
    for L in (16,32,64): e,P=solve((L,L),2,1,(C,B),V0=up(P),maxiter=8000); out.append(e)
    print('beta',b,'E at 8,16,32,64',np.round(out,4),'steps',np.round(np.diff(out),4),'pi x^2 ln2 = %.4f'%(np.pi*x*x*np.log(2)),flush=True)
P=None
for L in (12,16,24,32):
    e,P=solve((L,L),2,1,(C,S),seed=0,maxiter=8000); h=H(P,(C,S)); lam=np.linalg.eigvals(h); dep=np.sum(abs(h)**2)-np.sum(abs(lam)**2)
    print('L',L,'E- %.5f'%e,'departure from normality %.5f'%dep,'8pi=%.4f'%(8*np.pi),'dep/E- %.4f'%(dep/e),flush=True)
