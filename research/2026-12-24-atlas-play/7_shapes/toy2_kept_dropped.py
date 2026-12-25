# SCRIPT: toy2_kept_dropped
# Kept (P) against dropped (1-P) on any polygon, straight and oblique projectors.
import numpy as np
rng=np.random.default_rng(1)
G=lambda n: rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
for n,k,N in [(2,1,3),(3,1,5),(4,2,4),(6,1,7),(6,3,11)]:
    X=G(n); U=[np.linalg.qr(X+0.5*G(n))[0] for _ in range(N)]
    WP=np.eye(k);WQ=np.eye(n-k)
    for i in range(N):
        a,b=U[i],U[(i+1)%N]
        WP=WP@(a[:,:k].conj().T@b[:,:k]); WQ=WQ@(a[:,k:].conj().T@b[:,k:])
    p,q=np.linalg.det(WP),np.linalg.det(WQ)
    print('straight',n,k,N,'detP',p,'detQ',q,'err',abs(q-np.conj(p)),'traces',np.trace(WP),np.trace(WQ))
for n,k,N in [(2,1,3),(3,1,5),(5,2,6)]:
    base=G(n); S=[base+0.4*G(n) for _ in range(N)]; Si=[np.linalg.inv(s) for s in S]
    F=np.eye(k);B=np.eye(k);Q=np.eye(n-k)
    for i in range(N):
        j=(i+1)%N; F=F@(Si[i][:k]@S[j][:,:k]); Q=Q@(Si[i][k:]@S[j][:,k:])
        a=(-i)%N; b=(-i-1)%N; B=B@(Si[a][:k]@S[b][:,:k])
    f,b,q=map(np.linalg.det,(F,B,Q))
    print('oblique',n,k,N,'kept forward',f,'kept back',b,'dropped forward',q,'err',abs(q-b),'|fwd|/|back|',abs(f)/abs(b))
# smooth non-Hermitian two-level loop: product of the two directions dies, ratio stays
def nh(N,d):
    ts=d*2*np.pi*np.arange(N)/N; R=[];L=[];prev=None
    for t in ts:
        H=np.array([[1+0.3j,0.8*np.cos(t)-0.5j*np.sin(t)],[0.8*np.cos(t)+1.1j*np.sin(t)+0.6,-1-0.3j]])
        w,V=np.linalg.eig(H); Vi=np.linalg.inv(V)
        i=np.argmax(w.real) if prev is None else np.argmin(abs(w-prev)); prev=w[i]; R.append(V[:,i]);L.append(Vi[i])
    return np.prod([L[k]@R[(k+1)%N] for k in range(N)])
for N in [8,32,128,512,2048]:
    f,b=nh(N,1),nh(N,-1); print('N',N,'N*(1-fwd*back)',N*(1-f*b),'fwd/back',f/b)
# three bands: do the three phases cancel at a finite number of corners?
H0=np.diag([0,1,2.5]);A=G(3);A=(A+A.conj().T)/4;Bm=G(3);Bm=(Bm+Bm.conj().T)/4
for N in [3,6,12,24,48,96,192,384]:
    V=[np.linalg.eigh(H0+np.cos(t)*A+np.sin(t)*Bm)[1] for t in 2*np.pi*np.arange(N)/N]
    s=np.angle(np.prod([np.prod([np.vdot(V[i][:,m],V[(i+1)%N][:,m]) for i in range(N)]) for m in range(3)]))
    print('three bands N',N,'left over phase',s,'N^2 times it',s*N*N)
