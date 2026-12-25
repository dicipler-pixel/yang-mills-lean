# SCRIPT: toy1_price_of_phase
# Regular and random N-corner loops: price = -log|ordered product|, phase = its argument.
import numpy as np
rng=np.random.default_rng(1)
def bound(g,N): return N*np.log(np.cos((np.pi-g)/N)/np.cos(np.pi/N))
def frames(n,N,spread):
    X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    return [np.linalg.qr(X+spread*(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))))[0] for _ in range(N)]
err=0
for th in [0.2,1.0,np.pi/2,2.3]:
    for N in [3,4,7,50]:
        z=(np.cos(th/2)**2+np.sin(th/2)**2*np.exp(2j*np.pi/N))**N
        g=np.angle(z)%(2*np.pi)
        err=max(err,abs(-np.log(abs(z))-bound(g,N)),abs(np.tan((np.pi-g)/N)-np.cos(th)*np.tan(np.pi/N)))
print('closed form error',err)
for n,k in [(2,1),(3,1),(4,2)]:
    for N in [3,4,7]:
        worst=1e9
        for t in range(40000):
            U=frames(n,N,10**rng.uniform(-1.3,0.7)); z=1
            for i in range(N): z*=np.linalg.det(U[i][:,:k].conj().T@U[(i+1)%N][:,:k])
            worst=min(worst,-np.log(abs(z))-bound(np.angle(z)%(2*np.pi),N))
        print('n',n,'k',k,'N',N,'min(price-bound)',worst)
def ket(v):
    th=np.arccos(v[2]);ph=np.arctan2(v[1],v[0]); return np.array([np.cos(th/2),np.sin(th/2)*np.exp(1j*ph)])
def loop(vs):
    K=[ket(v) for v in vs]; return np.prod([np.vdot(K[i],K[(i+1)%len(K)]) for i in range(len(K))])
tri=[np.array(v,float)/np.linalg.norm(v) for v in [(1,0,0.2),(0,1,0.3),(0.1,0.2,1)]]
def sub(vs,m):
    out=[]
    for i in range(len(vs)):
        a,b=vs[i],vs[(i+1)%len(vs)]; w=np.arccos(a@b)
        out+=[(np.sin((1-j/m)*w)*a+np.sin(j/m*w)*b)/np.sin(w) for j in range(m)]
    return out
L=sum(np.arccos(tri[i]@tri[(i+1)%3])/2 for i in range(3))
for m in [1,2,10,100,1000]:
    z=loop(sub(tri,m)); print('cuts per side',m,'phase',np.angle(z),'price',-np.log(abs(z)),'corners*price',-3*m*np.log(abs(z)),'L^2/2',L*L/2)
