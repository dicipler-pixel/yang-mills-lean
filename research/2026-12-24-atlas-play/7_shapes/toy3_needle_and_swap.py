# SCRIPT: toy3_needle_and_swap
# A needle turned by half a turn, and a loop round an exceptional point walked twice.
import numpy as np
for N in [3,6,12,100,10000]:
    v=[np.array([np.cos(np.pi*k/N),np.sin(np.pi*k/N)]) for k in range(N)]
    z=np.prod([v[i]@v[i+1] for i in range(N-1)])*(v[-1]@v[0])
    print('needle N',N,'product',z,'N*price',-N*np.log(abs(z)),'pi^2/2',np.pi**2/2)
def ep(N,d):
    s=[np.exp(1j*d*np.pi*k/N) for k in range(2*N)]
    R=[np.array([1,x]) for x in s]; L=[np.array([1,1/x])/2 for x in s]
    return np.prod([L[i]@R[(i+1)%(2*N)] for i in range(2*N)])
for N in [3,5,12,100]:
    print('swap loop N',N,'forward',ep(N,1),'backward',ep(N,-1),'-cos^2N(pi/2N)',-np.cos(np.pi/2/N)**(2*N))
def ket(v):
    v=np.array(v,float);v/=np.linalg.norm(v); th=np.arccos(v[2]);ph=np.arctan2(v[1],v[0])
    return np.array([np.cos(th/2),np.sin(th/2)*np.exp(1j*ph)])
def loop(K): return np.prod([np.vdot(K[i],K[(i+1)%len(K)]) for i in range(len(K))])
a,b,c,cm=ket((1,0,0.2)),ket((0.2,0,1)),ket((0.3,0.9,0.5)),ket((0.3,-0.9,0.5))
for name,l in [('triangle',[a,b,c]),('mirror',[a,b,cm]),('glued quadrilateral a c b cm',[a,c,b,cm]),('walked abc then abcm',[a,b,c,a,b,cm])]:
    z=loop(l); print(name,'phase',np.angle(z),'price',-np.log(abs(z)))
