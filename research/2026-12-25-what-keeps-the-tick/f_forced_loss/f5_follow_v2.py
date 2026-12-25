# SCRIPT: F5_FOLLOW_v2
# v1 read the ledger as -2 ln r instead of 1/(-2 ln r); that run is void for the two-direction part.
import numpy as np
from scipy.special import eval_chebyu
th=np.pi*(np.arange(2000)+.5)/2000
def loss2(t):
    k=sum(np.exp(-(th+2*np.pi*q)**2/(4*t)) for q in range(-8,9))**2; r=(k@np.cos(th))/k.sum(); return 1/t+1/(2*np.log(r))
print('two directions: loss of one joining, derived 8 exp(-pi^2/2t)/t^2')
for t in (1.,.8,.6,.5,.4,.3): print(t,loss2(t),8*np.exp(-np.pi**2/2/t)/t**2)
print('two directions: joinings until the ledger is under 0.3 (kernel refreshed to a heat kernel each time)')
for W in (1.0,1.25,1.5,1.75,2.,2.25):
    w=W;k=0
    while w>.3 and k<20000: w-=loss2(1/w);k+=1
    print(W,k,'left',round(w,4))
x=np.cos(th); l=np.arange(120); chi=np.array([eval_chebyu(i,x) for i in l])/(l[:,None]+1); w=np.sin(th)**2
def fate(W,bs,bp,top):
    r=np.exp(-l*(l+2)/(2*W))
    for k in range(200):
        f=np.clip(((l+1)**2*r**bs)@chi,1e-300,None); f=(f/f.max())**bp; c=chi@(w*f); r=np.clip(c/c[0],0,None); v=3/(-2*np.log(max(r[1],1e-200)))
        if v<.1: return -1
        if v>top: return 1
    return 0
for bs,bp in ((2,3),(4,5),(8,9),(10,11)):
    h=(bp-1)/3/(bp/bs-1); a,b=.1,2*h+1
    for _ in range(30):
        c=(a+b)/2
        if fate(c,bs,bp,2*h+1.5)>0:b=c
        else:a=c
    print('n=4 rows of',bs,'times',bp,'balance W',round(c,4),'hand',round(h,4))
print('flat sheet: W=(n-1)/(2u); W lost per doubling, one-loop (n-2)ln2/2pi, with next order +(n-2)ln2/(4 pi^2 W)')
D={(2,1.3):[.06798,.03343,.01673,.00836,.00013,.00020,.00015,.00015],(2,.95):[.14662,.09444,.07102,.06437,.00023,.00035,.00046,.00069],(3,1.6):[.14367,.09027,.06403,.05281,.00027,.00026,.00038,.00079],(3,2.0):[.09442,.05160,.02952,.01671,.0002,.00019,.00022,.00018],(4,2.8):[.10231,.05893,.03481,.02142,.00015,.0002,.00024,.0003]}
for (n,be),v in D.items():
    m=np.array(v[:4]);e=np.array(v[4:]);W=(n-1)/(2*m*np.array([8,16,32,64]));dW=W*e/m
    print(n,be,'W',np.round(W,4),'lost',np.round(-np.diff(W),4),'+-',np.round(np.hypot(dW[1:],dW[:-1]),4),'one-loop',round((n-2)*np.log(2)/2/np.pi,4),'two',np.round((n-2)*np.log(2)/2/np.pi*(1+1/(2*np.pi*W[:3])),4))

