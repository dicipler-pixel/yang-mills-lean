# SCRIPT: c1_gap.py
# H1 + c sum |x_i-x_j|^2, Gaussian states: w_k^2 = m^2 + (c+2g) * sum 4 sin^2(k/2), m^2 = 2 z (q-g), q own spread, g spread shared with a neighbour
import numpy as np
def gap(d,L,c):
    k=2*np.pi*(np.arange(L)+0.0)/L; s=4*np.sin(k/2)**2; t=s
    for _ in range(d-1): t=np.add.outer(t,s)
    t=t.ravel(); cg=1-t/(2*d); q,g,z=.4,.1,2*d
    for it in range(20000):
        w=np.sqrt(2*z*(q-g)+(c+2*g)*t); Q=(1/(2*w)).mean();G=(cg/(2*w)).mean()
        if abs(Q-q)+abs(G-g)<1e-12:break
        q=.5*q+.5*Q; g=.5*g+.5*G
    return np.sqrt(2*z*(q-g)),q,g
if __name__=='__main__':
    for d,Ls in ((1,(16,64,256,1024)),(2,(8,16,64,256)),(3,(8,16,48))):
        for c in (0,.1,1,3,10,30,100,1000,10000):
            r=[gap(d,L,c)[0] for L in Ls]; print(d,'c',c,'tick at sizes',Ls,np.round(r,4),'x c^(1/4): %.4f'%(r[-1]*c**.25),flush=True)
