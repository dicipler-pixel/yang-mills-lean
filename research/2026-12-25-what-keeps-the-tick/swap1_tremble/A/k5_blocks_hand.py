# SCRIPT: k5_blocks_hand
import numpy as np
print('wall of the charged partners for one common swing C in every block, n x n blocks. n | plain join C=.5, pi | join turning with the swing: highest over C, times n')
for n in (4,8,16,32,64):
    k=2*np.pi*np.arange(n)/n; W=lambda a,b:np.sqrt(4*np.sin((k[:,None]+a)/2)**2+4*np.sin(k[None]/2)**2+b*b).sum(); z=W(0,0)
    h=max(W(c,0)-z for c in np.linspace(0,2*np.pi/n,41)); print(n,f'{W(0,.5)-z:.3f} {W(0,np.pi)-z:.2f} | {h:.4f} {h*n:.4f}')
def tick(c,d,n=24):   # self-consistent springs: w_k^2 = 2 s + c*lattice, s = mean 1/(2w); block of two swings, H=p^2+V
    g=4*np.sin(np.pi*np.arange(n)/n)**2; S=0
    for _ in range(d): S=np.add.outer(S,g).ravel() if np.ndim(S) else g
    lo,hi=1e-12,2.
    for _ in range(100):
        s=np.sqrt(lo*hi); f=np.mean(1/(2*np.sqrt(2*s+c*S))); lo,hi=(s,hi) if f>s else (lo,s)
    return 2*np.sqrt(2*s)
print('hand (each swing held by the spread of the others): lean tick of joined blocks'); 
for c in (0,.3,1,4,100): print('c',c,{f'{d} dirs':round(tick(c,d,24 if d<4 else 14),3) for d in (2,3,4)})
print('sheet: real c = x^(-2/3), x = g2 x block side. tick/g2 = lean/(2 x^(2/3)); it should not depend on the cut')
for x in (.125,.5,1,2,4,8): c=x**(-2/3); t=tick(c,2); print('x',x,'c',round(c,2),'lean',round(t,3),'tick/g2',round(t/2/x**(2/3),3))
