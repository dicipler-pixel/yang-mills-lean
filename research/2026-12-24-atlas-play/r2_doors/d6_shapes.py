# SCRIPT: d6_shapes.py
# Rebuild of 7_shapes toys 1, 2, 4 by other roads.
import numpy as np
rng=np.random.default_rng(3)
def cg(*s):return rng.normal(size=s)+1j*rng.normal(size=s)
print('--- toy 1'); 
def gon(N,th):
    ph=2*np.pi*np.arange(N)/N;v=np.stack([np.cos(th/2)*np.ones(N)+0j,np.sin(th/2)*np.exp(1j*ph)],1);return np.prod(np.sum(v.conj()*np.roll(v,-1,0),1))
for N,th in((3,1.),(5,.4),(12,1.3)):
    z=gon(N,th);g=abs(np.angle(z));f=np.cos(np.pi/N)/np.cos((np.pi-g)/N)
    print(N,'size of W %.12f'%abs(z),' formula to the Nth power %.12f'%f**N,' without the power %.6f'%f)
# proof check: hull of the N-th roots of unity. Random Grams averaged round the ring.
worst=9
for N in(3,4,5,7):
    for D in(2,3,5):
        for _ in range(4000):
            v=cg(N,D)+rng.choice([0,3])*cg(1,D);v/=np.linalg.norm(v,axis=1)[:,None]
            w=np.prod(np.sum(v.conj()*np.roll(v,-1,0),1));g=np.angle(w)%(2*np.pi)
            worst=min(worst,-np.log(abs(w))-N*np.log(np.cos((np.pi-g)/N)/np.cos(np.pi/N)))
print('smallest price minus bound, 48000 random polygons: %.3e'%worst)
A=[np.array([1,0j]),np.array([1,.8+0j])/np.sqrt(1.64),np.array([1,.3+.9j])/np.sqrt(1.9)]
def cut(m):
    out=[]
    for a,b in zip(A,A[1:]+A[:1]):
        o=np.vdot(a,b);b=b*np.conj(o)/abs(o);t=np.arccos(min(1,abs(o)))
        for j in range(m): out.append((np.sin((1-j/m)*t)*a+np.sin(j/m*t)*b)/np.sin(t))
    v=np.array(out);z=np.sum(v.conj()*np.roll(v,-1,0),1);return -np.log(abs(z)).sum(),np.angle(np.prod(z/abs(z)))
l=[np.arccos(abs(np.vdot(a,b))) for a,b in zip(A,A[1:]+A[:1])]
for m in(1,10,1000):
    p,g=cut(m);print('sides cut in',m,'phase %.12f'%g,'corners*price %.5f'%(3*m*p),' limit 3/2 sum l^2 %.5f'%(1.5*sum(q*q for q in l)),' L^2/2 %.5f'%(sum(l)**2/2))
print('--- toy 2')
def dets(N,r,k,obl):
    F=[];B=[]
    for _ in range(N):
        M=cg(r,r); M=M if obl else np.linalg.qr(M)[0]
        F.append(M);B.append(np.linalg.inv(M))
    def loop(sl,rev):
        o=range(N) if not rev else range(N-1,-1,-1);o=list(o);W=1
        for a,b in zip(o,o[1:]+o[:1]): W=W*np.linalg.det((B[a]@F[b])[sl,sl])
        return W
    K=slice(0,k);D=slice(k,r);return loop(K,0),loop(K,1),loop(D,0),loop(D,1)
e=0
for obl in(0,1):
    for r,k in((2,1),(4,2),(5,2),(6,4)):
        for N in(3,4,7):
            kf,kb,df,db=dets(N,r,k,obl);e=max(e,abs(df-kb)/abs(kb),abs(db-kf)/abs(kf))
print('dropped forward = kept backward, worst relative miss %.1e'%e)
print('--- toy 4')
for nm,F,p,mom in(('tetra',4,3,3),('cube',6,4,4),('octa',8,3,4),('dodeca',12,5,6),('icosa',20,3,6)):
    print(nm,'%.4f'%(F*p*np.log(np.cos((np.pi-2*np.pi/F)/p)/np.cos(np.pi/p))/2/np.pi))
f=(1+5**.5)/2
V=np.array([[0,s,t*f] for s in(1,-1) for t in(1,-1)]);V=np.concatenate([V,V[:,[1,2,0]],V[:,[2,0,1]]]);V/=np.linalg.norm(V[0])
T=[(a,b,c) for a in range(12) for b in range(a+1,12) for c in range(b+1,12) if min(V[a]@V[b],V[b]@V[c],V[a]@V[c])>.4]
T=np.array([t if np.linalg.det(V[list(t)])>0 else (t[0],t[2],t[1]) for t in T])
g=lambda y,p:p*np.log(np.cos((np.pi-y)/p)/np.cos(np.pi/p))
def solid(a,b,c):return 2*np.arctan2(np.einsum('ij,ij->i',a,np.cross(b,c)),1+np.sum(a*b,1)+np.sum(b*c,1)+np.sum(a*c,1))
for lev in range(0,8):
    if lev:
        E=np.sort(np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]),1);u,inv=np.unique(E,axis=0,return_inverse=True);inv=inv.ravel()
        m=V[u].sum(1);m/=np.linalg.norm(m,axis=1)[:,None];n0=len(V);V=np.concatenate([V,m]);k=len(T);a,b,c=inv[:k]+n0,inv[k:2*k]+n0,inv[2*k:]+n0
        T=np.concatenate([np.stack(q,1) for q in((T[:,0],a,c),(T[:,1],b,a),(T[:,2],c,b),(a,b,c))])
    pt=lambda x,y:-.5*np.log((1+np.sum(x*y,1))/2)
    tri=2*(pt(V[T[:,0]],V[T[:,1]])+pt(V[T[:,1]],V[T[:,2]])+pt(V[T[:,2]],V[T[:,0]])).sum()/2   # face sum
    c=V[T].sum(1);c/=np.linalg.norm(c,axis=1)[:,None]
    e=np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]);fc=np.tile(np.arange(len(T)),3)
    o1=np.argsort(e[:,0]*10**7+e[:,1]);o2=np.argsort(e[:,1]*10**7+e[:,0]);A1=fc[o1];A2=fc[o2];v=e[o1][:,0]  # directed edge v->w, faces both sides
    ph=solid(V[v],c[A2],c[A1]);area=np.bincount(v,ph,len(V));area=np.abs(area);pr=np.bincount(v,pt(c[A1],c[A2]),len(V));deg=np.bincount(v)
    ideal=g(area/2,deg)   # phase = half the solid angle, exact bound for a face with that phase
    tot=pr.sum()/(2*np.pi);pent=deg==5
    print('faces',len(T),'tri total/2pi %.5f'%(tri/2/np.pi),'| dual %.5f'%tot,'= bound for its own faces %.5f'%(ideal.sum()/2/np.pi),'(12 pentagons add %.5f over hexagon rate)'%((ideal[pent]-area[pent]/2*np.tan(np.pi/6)).sum()/2/np.pi),'+ uneven sides %.5f'%((pr-ideal).sum()/2/np.pi),flush=True)
