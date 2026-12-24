
# SCRIPT: referee_transport.py
import numpy as np, time
from scipy.integrate import cumulative_simpson
from scipy.optimize import minimize
# Part 1. One SU(2) link, metric with |X|^2 from tr t t = 1/2: sphere of radius 2, Ricci 1/2.
# polar angle p in (0,pi), U=exp(i 2p t3), length = 2p. w = B cos p + D cos 2p ; e^{-w} Haar.
# The heat-flow map of a class function keeps the polar angle order, so it is the monotone rearrangement.
p=np.linspace(0,np.pi,200001)
def run(B,D):
    w=B*np.cos(p)+D*np.cos(2*p); w1=-B*np.sin(p)-2*D*np.sin(2*p); w2=-B*np.cos(p)-4*D*np.cos(2*p)
    # derivatives in length l=2p: radial w''/4; tangential cot(p) w'/4; ordered matrix adds antisymmetric part w'/4 in tangential plane (|grad|/2 with grad=w'/2)
    with np.errstate(all='ignore'): tang=np.where(np.sin(p)>1e-9,np.cos(p)/np.sin(p)*w1,w2)/4
    anti=w1/4
    r=max(abs(w2/4).max(),np.sqrt(tang**2+anti**2).max())
    th=1-2*r/0.5
    ha=np.sin(p)**2; nu=ha*np.exp(-w)
    Fn=cumulative_simpson(nu,x=p,initial=0); Fh=(p-np.sin(p)*np.cos(p))/np.pi; Fn/=Fn[-1]
    j=slice(6000,-6000)
    S=np.interp(Fn[j],Fh,p); q=p[j]
    dS=np.gradient(S,q); tS=np.sin(S)/np.sin(q)
    mx=max(dS.max(),tS.max()); mn=min(dS.min(),tS.min())
    return r,th,mx,1/mn
for B,D in ((0.05,0),(0.2,0),(-0.2,0),(0.6,0),(0.9,0),(0,0.05),(0.3,-0.05),(0,0.11)):
    r,th,mx,imn=run(B,D)
    print('B %5.2f D %5.2f r %.4f theta %.4f | largest stretch %.5f, of the inverse %.5f, allowed %.5f | wrong control theta=1-r/rho allows %.5f'%(B,D,r,th,mx,imn,th**-.5 if th>0 else np.inf,(1-r/0.5)**-.5))
# Part 2. sup || (X_a X_b sum_f Re tr U_f) ||, period-2 SU(2) configurations of Z^3; claimed <= 6.1516
s=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)/2
I=np.eye(2)
L=2; idx=lambda x,m:3*((x[0]%L)*L*L+(x[1]%L)*L+(x[2]%L))+m
faces=[]
for x in np.ndindex(L,L,L):
    for m in range(3):
        for n in range(m+1,3):
            y=list(x);y[m]+=1;z=list(x);z[n]+=1
            faces.append((idx(x,m),idx(y,n),idx(z,m),idx(x,n)))
faces=np.array(faces); n=3*L**3
def expm(v):
    a=np.linalg.norm(v,axis=-1)[...,None,None]; k=np.einsum('...a,aij->...ij',v,s)*2
    return np.cos(a/2)*I+1j*np.sinc(a/2/np.pi)/2*k
def mat(U):
    A,B,C,D=[U[faces[:,k]] for k in range(4)]
    Cd=np.conj(np.swapaxes(C,1,2)); Dd=np.conj(np.swapaxes(D,1,2))
    # tr A B C^+ D^+ ; X acts as e^{ist}U: insertion it before A,B ; -it after C^+, D^+
    # positions along cycle: [a]A [b]B C+[c] D+[d]
    seg=[A,B@Cd,Dd,None]  # between slots a->b, b->c, c->d, d->a = identity
    sg=[1,1,-1,-1]; M=np.zeros((n,3,n,3))
    order=[A,B@Cd,Dd,np.broadcast_to(I,A.shape)]
    for i in range(4):
        for j in range(i,4):
            G=np.broadcast_to(I,A.shape)
            for k in range(i,j): G=G@order[k]
            H=np.broadcast_to(I,A.shape)
            for k in range(j,4): H=H@order[k]
            for k in range(0,i): H=H@order[k]
            val=-sg[i]*sg[j]*np.einsum('aij,fjk,bkl,fli->fab',s,G,s,H).real
            if i==j and i>=2: val=np.swapaxes(val,1,2) # order of the two derivatives on an inverse link
            for f in range(len(faces)):
                e,g=faces[f,i],faces[f,j]
                M[e,:,g,:]+=val[f]
                if i!=j: M[g,:,e,:]+=val[f].T
    return M.reshape(3*n,3*n)
rng=np.random.default_rng(1)
def top(U): return np.linalg.norm(mat(U),2)
# derivative check of mat by finite differences
U=expm(rng.normal(size=(n,3))*2)
def S(U):
    A,B,C,D=[U[faces[:,k]] for k in range(4)]
    return np.einsum('fij,fjk,flk,fil->',A,B,C.conj(),D.conj()).real
e1=np.eye(3);h=1e-3;bad=0
for _ in range(12):
    i,j=rng.integers(n,size=2)
    if _<4:j=i
    a,b=rng.integers(3,size=2)
    def sh(sa,sb):
        V=U.copy(); V[i]=expm(sa*h*e1[a])@V[i]; V[j]=expm(sb*h*e1[b])@V[j]; return S(V)   # d_a inner, d_b outer
    fd=(sh(1,1)-sh(1,-1)-sh(-1,1)+sh(-1,-1))/4/h/h
    bad=max(bad,min(abs(fd-mat(U)[3*i+a,3*j+b]),abs(fd-mat(U)[3*j+b,3*i+a])))
print('finite-difference check, worst error',bad)
print('identity configuration',top(np.broadcast_to(I,(n,2,2)).copy()))
t0=time.time();best=0;c=0
while time.time()-t0<60:
    c+=1; U=expm(rng.normal(size=(n,3))*rng.choice([0.2,0.7,2,4])); v=top(U); st=0.3
    for it in range(60):
        g=np.zeros((n,3)); u,sv,vt=np.linalg.svd(mat(U)); u=u[:,0];vv=vt[0]
        for i in rng.choice(n,8,replace=False):
            for a in range(3):
                V=U.copy();V[i]=expm(1e-4*e1[a])@V[i]; g[i,a]=(u@mat(V)@vv-sv[0])/1e-4
        g/=np.linalg.norm(g)+1e-12
        V=expm(st*g)@U; nv=top(V)
        if nv>v: U,v=V,nv; st*=1.3
        else: st/=2
        if st<1e-4 or time.time()-t0>60: break
    best=max(best,v)
print('starts',c,'largest norm found',best,'claimed bound 6.1516')
