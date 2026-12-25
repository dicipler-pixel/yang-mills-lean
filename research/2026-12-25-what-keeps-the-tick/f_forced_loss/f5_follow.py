# SCRIPT: F5_FOLLOW
import numpy as np
th=np.pi*(np.arange(2000)+.5)/2000
def loss2(t):
    k=sum(np.exp(-(th+2*np.pi*q)**2/(4*t)) for q in range(-8,9))**2; r=(k@np.cos(th))/k.sum(); return 1/t+2*np.log(r)
print('two directions: loss of one joining, derived 8 exp(-pi^2/2t)/t^2')
for t in (1.,.8,.6,.4,.3): print(t,loss2(t),8*np.exp(-np.pi**2/2/t)/t**2)
# joinings needed to empty the ledger on the ladder, two directions, from dW/dk=-8W^2 exp(-pi^2 W/2)
print('two directions, joinings to empty from W (heat start):')
for W in (1.0,1.25,1.5,1.75,2.,2.5):
    w=W;k=0
    while w>.3 and k<2e5: w-=loss2(1/w);k+=1
    print(W,k,'left',round(w,4))
# n=4 balance point with 3 rows of 2 found by bisection, against hand value 4/3 (leading order)
from scipy.special import eval_chebyu
x=np.cos(th); l=np.arange(60); chi=np.array([eval_chebyu(i,x) for i in l])/(l[:,None]+1); w=np.sin(th)**2
def step(r,bs,bp):
    f=np.clip(((l+1)**2*r**bs)@chi,1e-300,None)**bp; c=chi@(w*f); return np.clip(c/c[0],0,None)
def fate(W,bs,bp):
    r=np.exp(-l*(l+2)/(2*W))
    for k in range(80):
        r=step(r,bs,bp); v=3/(-2*np.log(max(r[1],1e-200)))
        if v<.1: return -1
        if v>8: return 1
    return 0
for bs,bp in ((2,3),(4,5),(8,9),(10,11)):
    a,b=.1,8.
    for _ in range(30):
        c=(a+b)/2
        if fate(c,bs,bp)>0:b=c
        else:a=c
    print('n=4 rows of',bs,'times',bp,'balance W',round(c,4),'hand',(bp-1)/3/(bp/bs-1))

